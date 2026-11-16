package service

import (
	"errors"
	"net/http"
	"net/http/httptest"
	"testing"

	"github.com/QuantumNous/new-api/common"
	"github.com/QuantumNous/new-api/relaykit/types"
	"github.com/QuantumNous/new-api/setting/operation_setting"
	"github.com/gin-gonic/gin"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
)

func setupChannelErrorRulesFixture(t *testing.T, rules []operation_setting.ChannelErrorKeywordRule) {
	t.Helper()
	origRules := operation_setting.ChannelErrorKeywordActions
	origAutoEnabled := common.AutomaticDisableChannelEnabled
	origKeywords := operation_setting.AutomaticDisableKeywords
	operation_setting.ChannelErrorKeywordActions = rules
	t.Cleanup(func() {
		operation_setting.ChannelErrorKeywordActions = origRules
		common.AutomaticDisableChannelEnabled = origAutoEnabled
		operation_setting.AutomaticDisableKeywords = origKeywords
	})
}

// newRetryTestContext 构造 ShouldRetryRelayError 所需的最小 gin context。
func newRetryTestContext(t *testing.T) *gin.Context {
	t.Helper()
	gin.SetMode(gin.TestMode)
	c, _ := gin.CreateTestContext(httptest.NewRecorder())
	c.Request = httptest.NewRequest("POST", "/v1/chat/completions", nil)
	return c
}

func newRelayErr(message string, statusCode int) *types.NewAPIError {
	return types.NewErrorWithStatusCode(errors.New(message), types.ErrorCodeUpdateDataError, statusCode)
}

// newUpstreamErr 构造上游返回的错误：其错误类型不是 new-api 自有类型，
// RelayErrorSource 归类为 "upstream"，错误关键字规则引擎对它生效。
// new-api 自抛的 local 源错误（newRelayErr）不得触发禁用（upstream 1c63cc8c9
// 的不变量：请求自身触发的错误不计入渠道健康，其消息可携带客户端输入）。
func newUpstreamErr(message string, statusCode int) *types.NewAPIError {
	return types.WithOpenAIError(types.OpenAIError{Message: message, Type: "upstream_error"}, statusCode)
}

var threeActionRules = []operation_setting.ChannelErrorKeywordRule{
	{Keywords: []string{"余额不足", "insufficient quota"}, Action: operation_setting.ChannelErrorActionDisable},
	{Keywords: []string{"限流", "rate limit"}, Action: operation_setting.ChannelErrorActionRetryNext},
	{Keywords: []string{"内容安全"}, Action: operation_setting.ChannelErrorActionPassthrough},
}

func TestMatchChannelErrorActionFirstMatchWins(t *testing.T) {
	setupChannelErrorRulesFixture(t, threeActionRules)

	action, ok := MatchChannelErrorAction(newRelayErr("上游返回:余额不足或无可用资源包,请充值。", http.StatusForbidden))
	require.True(t, ok)
	assert.Equal(t, operation_setting.ChannelErrorActionDisable, action)

	action, ok = MatchChannelErrorAction(newRelayErr("rate limit exceeded", http.StatusTooManyRequests))
	require.True(t, ok)
	assert.Equal(t, operation_setting.ChannelErrorActionRetryNext, action)
}

func TestMatchChannelErrorActionNoMatch(t *testing.T) {
	setupChannelErrorRulesFixture(t, threeActionRules)

	_, ok := MatchChannelErrorAction(newRelayErr("connection reset by peer", http.StatusBadGateway))
	assert.False(t, ok)
}

func TestMatchChannelErrorActionNilOrEmptyRules(t *testing.T) {
	setupChannelErrorRulesFixture(t, nil)
	_, ok := MatchChannelErrorAction(newRelayErr("anything", http.StatusInternalServerError))
	assert.False(t, ok)

	_, ok = MatchChannelErrorAction(nil)
	assert.False(t, ok)
}

func TestDisableActionShortCircuitsShouldDisableChannel(t *testing.T) {
	setupChannelErrorRulesFixture(t, threeActionRules)
	common.AutomaticDisableChannelEnabled = false // 规则命中时不依赖全局开关

	assert.True(t, ShouldDisableChannel(newUpstreamErr("余额不足", http.StatusForbidden)))
}

func TestLocalErrorNeverDisablesChannel(t *testing.T) {
	// upstream 1c63cc8c9 不变量: new-api 自抛的 local 源错误不得禁用渠道,
	// 即使其消息(可能携带客户端输入)命中了 disable 规则或禁用关键词。
	setupChannelErrorRulesFixture(t, threeActionRules)
	common.AutomaticDisableChannelEnabled = true
	operation_setting.AutomaticDisableKeywords = []string{"余额不足"}

	assert.False(t, ShouldDisableChannel(newRelayErr("余额不足", http.StatusForbidden)), "规则关键词不得禁用")
	assert.False(t, ShouldDisableChannel(newRelayErr("余额不足", http.StatusForbidden), 34), "带渠道 ID 同样不得禁用")
}

func TestRetryNextActionForcesRetryAndSkipsDisable(t *testing.T) {
	setupChannelErrorRulesFixture(t, threeActionRules)
	common.AutomaticDisableChannelEnabled = true

	err := newUpstreamErr("请求触发限流", http.StatusTooManyRequests)
	assert.False(t, ShouldDisableChannel(err))
	assert.True(t, ShouldRetryRelayError(newRetryTestContext(t), err, 1))
}

func TestPassthroughActionBlocksRetryAndDisable(t *testing.T) {
	setupChannelErrorRulesFixture(t, threeActionRules)
	common.AutomaticDisableChannelEnabled = true

	err := newUpstreamErr("内容安全审核未通过", http.StatusBadRequest)
	assert.False(t, ShouldDisableChannel(err))
	assert.False(t, ShouldRetryRelayError(newRetryTestContext(t), err, 1))
}

func TestUnmatchedErrorFallsBackToExistingLogic(t *testing.T) {
	setupChannelErrorRulesFixture(t, threeActionRules)
	common.AutomaticDisableChannelEnabled = true
	operation_setting.AutomaticDisableKeywords = []string{"provider exploded"}

	err := newUpstreamErr("provider exploded upstream", http.StatusInternalServerError)
	assert.True(t, ShouldDisableChannel(err), "falls back to AutomaticDisableKeywords")
	assert.True(t, ShouldRetryRelayError(newRetryTestContext(t), err, 1), "falls back to status-code retry rules")
}

// scopedQuotaRule: 首条为带 channel_ids + http_status_codes 限定的配额耗尽规则,
// 第二条为不限定的通用限流规则, 用于验证限定条件 AND 语义与"首条命中生效"顺序。
var scopedQuotaRule = []operation_setting.ChannelErrorKeywordRule{
	{Keywords: []string{"已达到每周使用上限", "已达到每月使用上限"}, ChannelIDs: []int{34, 30, 35}, HTTPStatusCodes: []int{429}, Action: operation_setting.ChannelErrorActionDisable},
	{Keywords: []string{"限流", "rate limit"}, Action: operation_setting.ChannelErrorActionRetryNext},
}

func TestMatchChannelErrorActionScopedConditions(t *testing.T) {
	setupChannelErrorRulesFixture(t, scopedQuotaRule)

	cases := []struct {
		name      string
		channelID int
		err       *types.NewAPIError
		wantOK    bool
		want      operation_setting.ChannelErrorAction
	}{
		{"channel 34 + 429 + weekly keyword", 34, newRelayErr("已达到每周使用上限", http.StatusTooManyRequests), true, operation_setting.ChannelErrorActionDisable},
		{"channel 30 + 429 + monthly keyword", 30, newRelayErr("已达到每月使用上限,请下月再试", http.StatusTooManyRequests), true, operation_setting.ChannelErrorActionDisable},
		{"channel 35 + 429 + weekly keyword", 35, newRelayErr("upstream: 已达到每周使用上限", http.StatusTooManyRequests), true, operation_setting.ChannelErrorActionDisable},
		{"other channel skipped", 14, newRelayErr("已达到每周使用上限", http.StatusTooManyRequests), false, ""},
		{"right channel wrong status skipped", 34, newRelayErr("已达到每周使用上限", http.StatusForbidden), false, ""},
		{"right channel right status no keyword skipped", 34, newRelayErr("connection reset", http.StatusTooManyRequests), false, ""},
		{"unscoped rule still matches any channel", 14, newRelayErr("rate limit exceeded", http.StatusTooManyRequests), true, operation_setting.ChannelErrorActionRetryNext},
	}

	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			action, ok := MatchChannelErrorAction(tc.err, tc.channelID)
			assert.Equal(t, tc.wantOK, ok)
			assert.Equal(t, tc.want, action)
		})
	}
}

func TestMatchChannelErrorActionScopedRuleWithoutChannelID(t *testing.T) {
	setupChannelErrorRulesFixture(t, scopedQuotaRule)

	// 未传渠道 ID 时, 带 channel_ids 限定的规则一律不命中, 防止误伤其他渠道
	_, ok := MatchChannelErrorAction(newRelayErr("已达到每周使用上限", http.StatusTooManyRequests))
	assert.False(t, ok)
}

func TestShouldDisableChannelScopedRule(t *testing.T) {
	setupChannelErrorRulesFixture(t, scopedQuotaRule)
	common.AutomaticDisableChannelEnabled = false // 规则命中时不依赖全局开关

	quotaErr := newUpstreamErr("已达到每周使用上限", http.StatusTooManyRequests)
	assert.True(t, ShouldDisableChannel(quotaErr, 34))
	assert.False(t, ShouldDisableChannel(quotaErr, 14))
	assert.False(t, ShouldDisableChannel(quotaErr), "不带渠道 ID 时限定规则不命中,回落全局开关(关闭)")
}

func TestDecideRelayRetryScopedRuleByContextChannel(t *testing.T) {
	setupChannelErrorRulesFixture(t, []operation_setting.ChannelErrorKeywordRule{
		{Keywords: []string{"已达到每周使用上限"}, ChannelIDs: []int{34}, Action: operation_setting.ChannelErrorActionPassthrough},
	})
	common.AutomaticDisableChannelEnabled = true

	err := newRelayErr("已达到每周使用上限", http.StatusTooManyRequests)

	matched := newRetryTestContext(t)
	matched.Set("channel_id", 34)
	assert.Equal(t, "stop", DecideRelayRetry(matched, err, 1).Action, "渠道命中 -> passthrough 短路停止")

	other := newRetryTestContext(t)
	other.Set("channel_id", 99)
	assert.Equal(t, "retry", DecideRelayRetry(other, err, 1).Action, "渠道不命中 -> 回落 429 状态码重试规则")
}
