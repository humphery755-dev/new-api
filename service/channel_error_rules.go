package service

import (
	"slices"
	"strings"

	"github.com/QuantumNous/new-api/relaykit/types"
	"github.com/QuantumNous/new-api/setting/operation_setting"
)

// MatchChannelErrorAction 按规则表顺序匹配错误消息,返回首条命中规则的动作。
// 匹配输入为小写化错误文本,检索复用 AC 自动机 AcSearch;无规则或未命中返回 ok=false。
// 规则的 channel_ids 与 http_status_codes 是可选限定条件:非空时必须同时满足,
// 否则该规则跳过。channelID 缺省(未传)时,带渠道限定的规则一律不命中,
// 避免拿不到渠道时误伤其他渠道。
func MatchChannelErrorAction(err *types.NewAPIError, channelID ...int) (operation_setting.ChannelErrorAction, bool) {
	if err == nil || len(operation_setting.ChannelErrorKeywordActions) == 0 {
		return "", false
	}
	var id int
	if len(channelID) > 0 {
		id = channelID[0]
	}
	lowerMessage := strings.ToLower(err.Error())
	for _, rule := range operation_setting.ChannelErrorKeywordActions {
		if len(rule.ChannelIDs) > 0 && !slices.Contains(rule.ChannelIDs, id) {
			continue
		}
		if len(rule.HTTPStatusCodes) > 0 && !slices.Contains(rule.HTTPStatusCodes, err.StatusCode) {
			continue
		}
		matched, _ := AcSearch(lowerMessage, rule.Keywords, true)
		if matched {
			return rule.Action, true
		}
	}
	return "", false
}
