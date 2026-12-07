# changes-todo.md — v1alpha0.1 定制功能登记簿

> **用途**：本分支（v1alpha0.1）在 upstream（QuantumNous/new-api）main 之上的定制功能登记簿。
> **AI 必读**：每次合并 upstream 或修改任何定制功能之前，先通读本文档，确认定制点分布，避免误删/漏合。
> 最后更新：2026-10-27（错误规则引擎支持渠道/状态码限定：规则新增 channel_ids + http_status_codes 可选 AND 条件，本机配置渠道 30/34/35 + 429 + "已达到每周/每月使用上限" → disable；渠道 ID 经 ShouldDisableChannel/DecideRelayRetry 各调用点接线；missing-thinking patch 占位块修复：空串 `thinking:""` 被 tydic 的 Pydantic 网关判为字段缺失反而 400，改为非空 `"."`，跨渠道形状矩阵 5/10/30 互喂 9/9 全 200；实测确认生产者 GLM 渠道 30/34/35 接受自己产生的 server_tool_use 毒历史形状 → server-tool-use 白名单维持 [5,10,14]，无需改动；2026-10-26 新增 Claude server-tool-use 修复：GLM 编码端点产生的 server_tool_use + 内嵌 tool_result 历史在 MiniMax 等严格上游报 400 "tool id not found (2013)"，列入白名单的渠道改写为标准配对）

---

## 一、合并 upstream 标准流程

```bash
# 0. 全程在仓库根执行！子目录里跑 git pathspec/ls-tree/diff -- <path> 会静默假阴性
cd /home/humphery/workspace/proxy/new-api-dev

# 1. 保护未提交的定制修改（如 adaptor.go）
git stash push -m "WIP: pre-upstream-merge $(date +%F)"

# 2. 拉取并合并
git fetch upstream
git merge upstream/main --no-edit

# 3. 冲突处理原则（见下方"冲突高发点"）

# 4. 验证
go build ./...
go test ./router/... ./middleware/... ./service/... ./setting/... ./model/... ./relay/channel/claude/...
# locale JSON 有效性（若自动合并过 web/src/i18n/）
cd web && for f in src/i18n/locales/*.json; do python3 -m json.tool "$f" >/dev/null || echo "BAD: $f"; done && cd ..

# 5. 恢复 stash
git stash pop
```

### 冲突高发点与处理原则

| 冲突点 | 原则 |
|---|---|
| `.github/workflows/*` | **一律取 ours（HEAD）**。fork 凭据缺 workflow scope，workflows 内容相对 origin 有变更的推送会被拒。合并后 `git diff origin/v1alpha0.1 HEAD -- .github/` 必须为空 |
| `router/task-plugin-protocol-router.go` | 我们插入了 `ConcurrencyQueue()`；upstream 曾把 `PinTaskPluginEndpoint` 改为 `RouteTaskPluginEndpoint`（880211326）。合并时两者都要保留：upstream 新中间件名 + 我们的 ConcurrencyQueue |
| `relay/channel/claude/adaptor.go` | missing-thinking patch 的**接线点**（import + `ConvertClaudeRequest` 内 4 行调用判断）所在文件；patch 实现已外移到 `adaptor_missing_thinking.go`。upstream 也常改此文件（billing），冲突时保留接线点与 `setting.PatchMissingThinkingChannels` |
| `service/channel.go` `ShouldDisableChannel` | 错误规则引擎在此短路 upstream 逻辑 |
| `web/src/i18n/locales/*.json` | 自动合并后必须验证 JSON 有效性；upstream 有 `chore(web): sort locale keys` 类提交 |

### 已知陷阱

- **git pathspec cwd 陷阱**：`cd web` 等操作后，子目录里带路径参数的 git 命令（diff/ls-tree/grep -- path）会静默返回空，造成"文件丢失"假象。git 命令前先回仓库根。
- **推送前检查**：`git diff origin/v1alpha0.1 HEAD --stat -- .github/` 为空才可推送。

---

## 二、定制功能登记

### 1. 用户排行榜（保留前端界面）

- **状态**：✅ 完成
- **行为**：rankings 页新增用户用量排行榜区块，users 表 JOIN 取当前用户名，排序稳定化 + 非空契约锁定。**2026-12-07 更新**：用户榜数据源从 `quota_data` 切至 `logs`（type=2 消费日志，走 `LOG_DB`，与主库 users 内存合并补名），TOKEN 列显示总量 + 次行「输入 / 输出 / 调用次数」，Share 分母改为同口径的全体用户总量；模型/供应商等其余排行榜区块仍用 `quota_data`。
- **文件**（定制实现已全部外移到新文件，upstream 已有文件仅留接线）：
  - 后端接线：`service/rankings.go`（+6：`Users` 字段 + 数据获取 + 响应组装）
  - 后端新文件：`service/rankings_users.go`（RankedUser/buildRankedUsers/常量）、`service/rankings_test.go`（+59）、`model/usedata_rankings_users.go`（RankingUserTotal/GetRankingUserTotals；原 `model/usedata_rankings.go` 已还原 upstream）
  - 前端：`web/src/features/rankings/`（users-section.tsx 新文件 +98；index.tsx/types.ts/components/index.ts 各 1-10 行接线）
  - i18n：7 locale 各有排行榜 keys（**清理 locale 时保留这部分**）
- **合并注意**：与 upstream 的 rankings 改动冲突时保留功能侧。

### 2. Claude missing-thinking patch

- **状态**：✅ 完成（配置并入 custom-config.yaml，见下）
- **行为**：会校验"思考链"的 Anthropic 兼容上游（DeepSeek `/anthropic` 端点、GLM 风格端点）在 **thinking 开启 + 请求以 `tool_result` 结尾 + 发起 tool_use 的 assistant 回合缺 thinking 块** 时返回 400 `The content[].thinking in the thinking mode must be passed back to the API`。同一会话被负载均衡轮换到不产生 thinking 块的上游（如 MiniMax adaptive 模式下的 tool_use 回合）时，历史中会残留缺 thinking 的 tool_use 回合，下一次落到严格上游且以 tool_result 结尾的请求即命中；**必须修复历史中全部此类回合**（实测只修一处仍 400，全部修复才 200）。列入 `claude_missing_thinking_patch.channel_ids` 的渠道，为历史中每个"含 tool_use 但无 thinking"的 assistant 回合插入占位 thinking 块。**占位文本必须非空（`"."`，2026-10-27 修复）**：tydic-glm 的 Pydantic 网关把空串 `thinking:""` 判为字段缺失，反而报 400 `thinking.thinking: Field required`——实测 tydic 根本不校验思考链（无 thinking 块也 200），空占位块纯属帮倒忙；非空占位后 MiniMax/DeepSeek/tydic 三家全部兼容。**官方 Anthropic 渠道禁止列入**（占位块无 signature 会被拒）。临时 workaround，上游不再校验思考链透传后移除。
- **文件**：
  - 接线：`relay/channel/claude/adaptor.go`（+8：import + `ConvertClaudeRequest` 内调用判断）
  - 新文件：`relay/channel/claude/adaptor_missing_thinking.go`（`patchMissingThinkingBlock` / `contentHasThinkingBlock` / `contentHasToolResultBlock` / `contentHasToolUseBlock`）、`relay/channel/claude/adaptor_missing_thinking_test.go`（测试；原 `adaptor_test.go` 已还原 upstream）
- **配置**：`custom-config.yaml` → `claude_missing_thinking_patch.channel_ids`（默认空 = 不 patch；本机现为 `[5, 10, 14]`）
- **合并注意**：upstream 常改 adaptor.go（billing），冲突时保留接线点与 patch 函数。

### 3. 并发队列（per-client concurrency queue）

- **状态**：✅ 完成（配置并入 custom-config.yaml）
- **行为**：同一客户端（按 user 或 token 维度）并发超限时排队等待，超时返回超时错误；WebSocket 旁路。**per-instance（进程内存态），单实例部署精确生效**。
- **文件**：
  - `middleware/concurrency_queue.go`（139 行）+ `middleware/concurrency_queue_test.go`（280 行）
  - 挂载：`router/relay-router.go`（2 处）、`router/plugin-router.go`、`router/video-router.go`、`router/task-plugin-protocol-router.go`（2 处）
- **配置**：`custom-config.yaml` → `concurrency_queue.{enabled,scope,default_limit,timeout_seconds,group_limits}`，默认 enabled=false
- **合并注意**：upstream 改这些 router 文件的中间件链时，保留 `ConcurrencyQueue()` 插入。

### 4. SWRR 加权轮询渠道选择（per-client weighted polling）

- **状态**：✅ 完成（配置并入 custom-config.yaml）
- **行为**：开启后同一客户端对同一模型在同优先级候选渠道内按权重平滑轮询（SWRR），关闭时保持 upstream 加权随机。内存缓存关闭（DB 直查）路径不参与轮询。
- **文件**：
  - `model/channel_cache_swrr.go`（82 行）+ 测试（91 行）
  - `model/channel_cache.go`：`GetRandomSatisfiedChannel` 增加可选 variadic 参数 `pollingClientKey ...string` + 轮询分支（+10/-2；**不再有 WithClient wrapper**，upstream 函数体保持原位）
  - `service/channel_select.go`：`pollingClientKey` 获取与传入（+3）
  - `service/channel_select_polling.go`（新）：`GetPollingClientKey` 外移至此（与 channel_select_polling_test.go 配对）
- **配置**：`custom-config.yaml` → `channel_polling.{enabled,scope}`，默认 enabled=false
- **合并注意**：`model/channel_cache.go` 的 `GetRandomSatisfiedChannel` 是 upstream 热点函数，冲突时保留 variadic 参数与轮询分支。

### 5. 渠道错误关键词规则引擎（channel error keyword rules）

- **状态**：✅ 完成（配置并入 custom-config.yaml）
- **行为**：按序匹配错误消息关键词，首条命中执行动作：`disable`（禁用渠道）/ `retry_next`（换渠道重试）/ `passthrough`（原样返回）。命中即短路 `ShouldDisableChannel` 原生逻辑；**未命中回落 upstream 原生行为**。**独立于 `AutomaticDisableChannelEnabled` 全局开关**——`retry_next`/`passthrough` 在全局自动禁用关闭时仍生效。**2026-10-27 扩展**：每条规则新增可选限定条件 `channel_ids`（只对指定渠道生效）与 `http_status_codes`（只对指定 HTTP 状态码生效），条件间为 AND、关键词间为 OR，空表示不限；本机现配置配额耗尽规则（渠道 30/34/35 + 429 + "已达到每周/每月使用上限" → disable），必须排在通用限流规则之前（否则文案若含 "限流/rate limit" 先命中 retry_next）。渠道 ID 取自 `MatchChannelErrorAction` 的可选 variadic 参数（`ShouldDisableChannel` 透传；`DecideRelayRetry` 取 context `channel_id`，拿不到时带限定的规则不命中 = fail-safe）。**2026-11-16 合并 upstream 1c63cc8c9 时的集成约束**：upstream 把「new-api 自抛的 local 源错误不禁用渠道」中心化进 `ShouldDisableChannel`（`RelayErrorSource` 判定），但**本规则引擎的短路在该判定之前**——若不隔离，local 错误消息（可携带客户端输入回显）命中 disable 规则/禁用关键词会误禁渠道，正是 upstream 该修复要防的事故。故 `ShouldDisableChannel` 在调用规则引擎**之前**先 `RelayErrorSource(err) == "local"` 直接返回 false；规则引擎只对 upstream/transport/channel 源错误生效。`DecideRelayRetry` 的规则引擎短路未加此限制（重试无害，且本机规则面向上游文案）。对应测试见 `service/channel_error_rules_test.go`（`newUpstreamErr` 走引擎路径，`TestLocalErrorNeverDisablesChannel` 锁定负向契约）。
- **默认规则**（配置缺失/未配置 rules 时使用）：余额类（"余额不足"、"无可用资源包"、"insufficient quota"）→ disable；限流类（"限流"、"rate limit"、"too many requests"）→ retry_next；内容安全类（"内容安全"、"sensitive content"）→ passthrough。
- **文件**：
  - `setting/operation_setting/channel_error_actions.go`（类型 + 默认规则 + 新条件字段）
  - `service/channel_error_rules.go`（MatchChannelErrorAction，复用 AcSearch，渠道/状态码条件过滤）+ 测试（110 行）
  - `service/channel.go` `ShouldDisableChannel` 接入（+8，可选渠道参数透传）
  - 渠道 ID 接线（各 +1）：`service/relay_error.go`（ProcessChannelError 传 `channelError.ChannelId`、DecideRelayRetry 取 context）、`service/request_policy.go`、`controller/channel-test.go`
- **配置**：`custom-config.yaml` → `channel_error_rules.rules[]`（keywords + 可选 channel_ids/http_status_codes + action）

### 6. DisableTokenGroupOverride（令牌分组不覆盖账户分组）

- **状态**：✅ 完成（配置并入 custom-config.yaml）
- **行为**：开启后 API token 上设置的分组不再覆盖用户账户分组，渠道分发强制按账户分组。默认 false 保持 upstream 行为。
- **文件**：`setting/token_group_override.go`、`middleware/auth.go`（TokenAuth 内 1 处判断）
- **配置**：`custom-config.yaml` → `token_group_override.disable`

### 7. Claude server-tool-use 修复（server_tool_use / mcp_tool_use + 内嵌结果块归一化）

- **状态**：✅ 完成（配置并入 custom-config.yaml）
- **行为**：GLM 编码端点（bigmodel glm-coding-plan）把客户端工具调用回成 assistant 消息内的 `server_tool_use` 块、把服务端执行结果以 `tool_result` 块**内嵌在同一 assistant 回合**（而非标准 user 回合）；对 MCP 连接器调用（Claude Code 经请求体 `mcp_servers` 字段声明 MCP 服务器，`relaykit/dto/claude.go` 透传）则产生同构的 `mcp_tool_use` + `mcp_tool_result`（同一 assistant 回合，块序 `[thinking, text, mcp_tool_use, mcp_tool_result, text, ...]`）。Claude Code 原样回放该历史；严格校验的上游拒绝它——实测拒绝方式：MiniMax 400 `invalid params, tool result's tool id(...) not found (2013)`（server_tool_use 形状）/ 400 `invalid params, messages.N.content.K: unsupported content type 'mcp_tool_use' (2013)`（mcp 形状，2026-11-16 生产实锤 + 直连重放逐字节复现），只从 `tool_use` 块登记 id，且含内嵌 `tool_result` 的 assistant 消息整条不登记；DeepSeek 400 `` `tool_use` ids were found without `tool_result` blocks immediately after `` / 422 ``unknown variant `mcp_tool_use` ``（Rust serde）；tydic-glm（172.168.5.101:9088，TYDIC-LLM 平台）400 Pydantic 校验 `Input tag 'server_tool_use' found using 'type' does not match any of the expected tags`（不认识该块类型）。列入 `claude_server_tool_use_patch.channel_ids` 的渠道改写：`server_tool_use`/`mcp_tool_use`→`tool_use`（mcp 变体额外删除 `server_name` 字段），内嵌 `tool_result`/`mcp_tool_result`→`tool_result` 按 tool_use_id 配对提取，并把该 assistant 回合按每个 `tool_use` 切分为「`tool_use` 结尾 + 紧随 user 消息携带其 `tool_result`」的标准配对（连续 assistant 回合合并，避免角色连排）。实测改写后 MiniMax、DeepSeek、tydic 在 thinking+stream 真实条件下均 200；2026-11-16 又以真实转录毒消息（8 块完整载荷）经 `ConvertClaudeRequest` 实际 patch 输出直连 MiniMax/DeepSeek 重放 200（含带 `mcp_servers` 字段）。**产生该形状的 GLM 渠道不要列入**（改写反伤 prompt cache）——2026-10-27 实测确认：渠道 30/34/35 直连上游 + 经网关端到端重放完整毒历史均 200（每渠道各中一次），如预期接受自己产生的形状，无需改写。防御性 patch：任何上游产生该形状都会毒化 MiniMax/DeepSeek/tydic 等严格上游。
- **文件**：
  - 接线：`relay/channel/claude/adaptor.go`（+8：import 已复用 `setting`，`ConvertClaudeRequest` 内调用判断）
  - 新文件：`relay/channel/claude/adaptor_server_tool_use.go`（`patchServerToolUseHistory`）、`relay/channel/claude/adaptor_server_tool_use_test.go`（测试）
  - 配置结构：`setting/custom_config.go`（`ClaudeServerToolUsePatch` + `PatchServerToolUseChannels`）
- **配置**：`custom-config.yaml` → `claude_server_tool_use_patch.channel_ids`（默认空 = 不 patch；本机现为 `[5, 10, 14]`）
- **合并注意**：与 missing-thinking patch 同处 `relay/channel/claude/adaptor.go`，冲突时保留两个接线点。

### 8. 渠道请求格式白名单（relay_formats）

- **状态**：✅ 完成（2026-12-07）
- **行为**：渠道 `settings` JSON（`dto.ChannelOtherSettings`，列 `channels.settings`，**不是 `other` 列**）新增 `relay_formats` 字段（字符串数组，如 `["claude"]`）。非空时渠道只在匹配的客户端请求格式下参与选渠，其余请求被过滤；为空保持原行为（全格式可用）。选渠阶段（`middleware.Distribute`）按请求路径推导 `RelayFormat` 并添加 `FilterRelayFormat` 过滤器，两条选渠路径（内存缓存 `filterCandidateIDs` / DB 直查 `filterAbilitiesByConstraints`）均生效。**背景**：DeepSeek 渠道同一映射值 `deepseek-v4-pro[1m]` 在 Anthropic 端点（`{base}/anthropic/v1/messages`）合法、在 OpenAI 端点（`{base}/v1/chat/completions`）400；同组轮询时 OpenAI 协议请求命中该渠道必 400。本机渠道 #10 已配 `relay_formats:["claude"]`。
- **文件**：
  - `relaykit/dto/channel_settings.go`：`ChannelOtherSettings.RelayFormats` 字段
  - `dto/channel_constraints.go`：`FilterRelayFormat` kind + `ChannelFilter.RelayFormat`
  - `model/channel_constraint.go`：`filterEvalOrder` + `channelMatchesFilter` case
  - `relay/constant/relay_mode.go`：`Path2RelayFormat`（路径→RelayFormat，复用 `Path2RelayMode`；`/v1/messages`→claude 单独分支）
  - `middleware/distributor.go`：选渠前 `GetChannelConstraints().AddFilter`（+8）
- **测试**：`model/channel_constraint_test.go` `TestRelayFormatFilter`、`relay/constant/relay_mode_test.go` `TestPath2RelayFormat`
- **前端**：未加 UI 编辑项；`web/src/features/channels/lib/channel-form.ts` 的 `buildSettingsJSON` 只增删其认识的字段，`relay_formats` 会原样保留。直接改 DB 配置。
- **合并注意**：`filterEvalOrder` 新增 `dto.FilterRelayFormat`（排在 `FilterRequestPath` 之后），冲突时保留；`Path2RelayFormat` 的路径分支需与 `router/relay-router.go` 注册对齐。

---

## 三、统一配置文件

全部定制功能共用**一个**配置文件（用户明确要求不分散）：

- 路径：env `CUSTOM_CONFIG_PATH` 覆盖，默认 `./custom-config.yaml`
- 加载：`main.go` `InitResources()`（godotenv 之后）→ `setting.LoadCustomConfig`（`setting/custom_config.go`）
- 语义：**文件不存在 → 各功能内置默认值（除错误规则引擎用默认规则外全部关闭）；文件存在但解析/校验失败 → 启动 FatalLog 退出**（禁止静默降级）
- 修改配置需**重启**进程生效（不支持热重载）
- 示例：`custom-config.example.yaml`（仓库根）

### 从旧 DB option 迁移

配置外置化前，功能 3/4/5/6 走 DB 系统设置（option keys：`ConcurrencyQueue*`、`ChannelPolling*`、`ChannelErrorKeywordActions`、`DisableTokenGroupOverride`）。这些 key 已从 `model/option.go` 移除，DB 中的旧值被忽略。迁移：从管理界面或 `options` 表抄当前值到 `custom-config.yaml` 对应区块。missing-thinking patch 原独立文件 `patch_missing_thinking.yaml`（顶层 `channel_ids`）已并入 `claude_missing_thinking_patch.channel_ids`。

---

## 四、待办（TODO）

- [x] 2026-10-23：配置外置化重构（本文件第二节所列 5 项配置全部并入 custom-config.yaml；删除前端 3 个设置区块、恢复 model/option.go 与 web/src/features/system-settings/ 为 upstream 原样）
- [x] 2026-10-26：新增 Claude server-tool-use 修复（见第二节 7）
- [ ] missing-thinking patch 为临时 workaround：上游不再校验思考链透传后移除（adaptor.go 内 grep "GLM"）
- [ ] server-tool-use 修复为防御性 patch：若 GLM 编码端点不再内联 tool_result / MiniMax 不再校验该形状，可复测后考虑移除（生产者侧 30/34/35 已于 2026-10-27 实测无需 patch）
- [ ] 排行榜区块的 admin 权限细化（如需对非 root 隐藏，当前跟随 rankings 页权限）
