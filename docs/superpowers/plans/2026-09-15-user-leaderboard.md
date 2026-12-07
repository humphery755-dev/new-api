# 排行榜页面 · 用户排行榜区块 实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 在 `/rankings` 页面最下方新增"用户排行榜"区块：全站用户按 Token 用量排名，固定 top 20，跟随页面周期切换。

**Architecture:** 扩展现有 `/api/rankings` 快照响应（方案 A）：`quota_data` 表按 `user_id` 聚合（LEFT JOIN `users` 取当前用户名），`RankingsResponse` 追加 `users` 字段，前端新增纯展示组件 `UsersSection` 挂载在 `PulseSection` 之后。缓存/加载态/周期切换全部复用现有机制。

**Tech Stack:** Go 1.22 + Gin + GORM v2（三库兼容）；React 19 + TypeScript + Tailwind + i18next；Bun。

**规格文档:** `docs/superpowers/specs/2026-09-15-user-leaderboard-design.md`

## Global Constraints

- 数据库代码必须同时兼容 SQLite / MySQL >= 5.7.8 / PostgreSQL >= 9.6（GORM 方法优先；`COALESCE`/`NULLIF`/`LEFT JOIN`/`LIMIT` 三库均支持，可放心使用）。
- 后端测试必须使用 `github.com/stretchr/testify/require`（fatal 断言）+ `github.com/stretchr/testify/assert`（非 fatal 值检查）；表驱动、确定性输入输出。
- 禁止吞异常：查询错误直接上抛，不 `if err != nil { log... }` 后继续。
- Rule 8（add over modify）：现有文件每个插入点只做一次聚焦插入，不重排既有代码。
- JSON 序列化走 `common.*` 包装（本计划仅添加 struct json tag，无手动 marshal，天然满足）。
- 前端：Bun 为包管理器；用户可见文案必须走 `useTranslation()` + `t('English key')`，key 写入 `web/src/i18n/locales/en.json`（英文原文为 key）。
- 不修改 `controller/rankings.go`、`router/api-router.go`、middleware、现有缓存逻辑。
- 不触碰 new-api / QuantumNous 品牌相关内容。
- 每个任务结束提交一次 git commit（仓库根目录执行；当前分支 `v1alpha0.1`）。

---

### Task 1: 后端 model 层 — 用户 token 聚合查询

**Files:**
- Modify: `model/usedata_rankings.go`（两处插入：结构体 + 函数）

**Interfaces:**
- Consumes: 现有 `DB`（GORM 主库句柄）、`quota_data` 表（列：`user_id`, `username`, `created_at`, `token_used`）、`users` 表（列：`id`, `username`）。
- Produces: `model.RankingUserTotal{UserID int; Username string; TotalTokens int64}` 与 `model.GetRankingUserTotals(startTime int64, endTime int64, limit int) ([]RankingUserTotal, error)` — Task 2/3 依赖。

**背景（为什么 JOIN）：** 用户改名不会同步回写 `quota_data.username`（写入时是快照）。若按 `quota_data.username` 分组，改名用户的 token 会在榜单上被拆成两条。因此以 `users.username`（当前名）为准，`quota_data.username` 兜底已注销用户。JOIN 后两表存在同名列（`created_at`/`username`），所有引用必须限定表名，故时间边界条件内联（不能用未限定列名的 `applyRankingQuotaTimeRange`）。

- [ ] **Step 1: 添加 `RankingUserTotal` 结构体**

在 `model/usedata_rankings.go` 中，紧接 `RankingQuotaBucket` 结构体（第 15-19 行）之后、`GetRankingQuotaTotals`（第 21 行）之前插入：

```go
type RankingUserTotal struct {
	UserID      int    `json:"user_id"`
	Username    string `json:"username"`
	TotalTokens int64  `json:"total_tokens"`
}
```

- [ ] **Step 2: 添加 `GetRankingUserTotals` 函数**

在 `GetRankingQuotaBuckets` 函数结束（第 49 行 `}`）之后、`rankingBucketExpr`（第 51 行）之前插入：

```go
const defaultRankingUserLimit = 20

func GetRankingUserTotals(startTime int64, endTime int64, limit int) ([]RankingUserTotal, error) {
	if limit <= 0 {
		limit = defaultRankingUserLimit
	}
	usernameExpr := "coalesce(nullif(users.username, ''), quota_data.username)"
	var rows []RankingUserTotal
	query := DB.Table("quota_data").
		Select("quota_data.user_id as user_id, "+usernameExpr+" as username, sum(quota_data.token_used) as total_tokens").
		Joins("LEFT JOIN users ON users.id = quota_data.user_id").
		Where("quota_data.username <> ''").
		Group("quota_data.user_id, " + usernameExpr).
		Having("sum(quota_data.token_used) > 0").
		Order("total_tokens DESC").
		Limit(limit)
	if startTime > 0 {
		query = query.Where("quota_data.created_at >= ?", startTime)
	}
	if endTime > 0 {
		query = query.Where("quota_data.created_at <= ?", endTime)
	}
	err := query.Find(&rows).Error
	return rows, err
}
```

说明：
- `LIMIT` 走 GORM `Limit()`，三库兼容；`limit <= 0` 守卫避免 GORM `Limit(0)` 语义含糊时静默返回空榜单。
- `Order("total_tokens DESC")` 用 select 别名排序，三库均支持（现有 `GetRankingQuotaTotals` 同款写法）。
- `Where("quota_data.username <> ''")` 过滤空用户名脏数据。

- [ ] **Step 3: 构建与格式验证**

Run（仓库根目录）:
```bash
gofmt -l model/ && go build ./model/ && go vet ./model/
```
Expected: 无输出（gofmt 无未格式化文件），build/vet 退出码 0。

- [ ] **Step 4: Commit**

```bash
git add model/usedata_rankings.go
git commit -m "feat(rankings): add user token totals query for user leaderboard

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 2: 后端 service 层 — `buildRankedUsers` 纯函数（TDD）

**Files:**
- Create: `service/rankings_test.go`
- Modify: `service/rankings.go`（两处插入：结构体 + 函数）

**Interfaces:**
- Consumes: `model.RankingUserTotal`、现有 `rankingShare(value, total int64) float64`（service/rankings.go:557）。
- Produces: `service.RankedUser` 结构体与 `buildRankedUsers(totals []model.RankingUserTotal, totalTokens int64) []RankedUser` — Task 3 依赖。

- [ ] **Step 1: 编写失败测试**

创建 `service/rankings_test.go`：

```go
package service

import (
	"testing"

	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"

	"github.com/QuantumNous/new-api/model"
)

func TestBuildRankedUsers(t *testing.T) {
	tests := []struct {
		name        string
		totals      []model.RankingUserTotal
		totalTokens int64
		expected    []RankedUser
	}{
		{
			name: "assigns sequential ranks and share of total",
			totals: []model.RankingUserTotal{
				{UserID: 1, Username: "alice", TotalTokens: 600},
				{UserID: 2, Username: "bob", TotalTokens: 400},
			},
			totalTokens: 1000,
			expected: []RankedUser{
				{Rank: 1, UserID: 1, Username: "alice", TotalTokens: 600, Share: 0.6},
				{Rank: 2, UserID: 2, Username: "bob", TotalTokens: 400, Share: 0.4},
			},
		},
		{
			name:        "empty totals yields empty slice",
			totals:      []model.RankingUserTotal{},
			totalTokens: 500,
			expected:    []RankedUser{},
		},
		{
			name: "zero total tokens yields zero share",
			totals: []model.RankingUserTotal{
				{UserID: 3, Username: "carol", TotalTokens: 100},
			},
			totalTokens: 0,
			expected: []RankedUser{
				{Rank: 1, UserID: 3, Username: "carol", TotalTokens: 100, Share: 0},
			},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			rows := buildRankedUsers(tt.totals, tt.totalTokens)
			require.Len(t, rows, len(tt.expected))
			for i, want := range tt.expected {
				assert.Equal(t, want, rows[i])
			}
		})
	}
}
```

- [ ] **Step 2: 运行测试确认失败**

Run（仓库根目录）:
```bash
go test ./service/ -run TestBuildRankedUsers -v
```
Expected: 编译失败，报 `undefined: buildRankedUsers`（及 `undefined: RankedUser`）。

- [ ] **Step 3: 最小实现**

在 `service/rankings.go` 中：

（a）紧接 `RankedVendor` 结构体（第 44-53 行）之后插入：

```go
type RankedUser struct {
	Rank        int     `json:"rank"`
	UserID      int     `json:"user_id"`
	Username    string  `json:"username"`
	TotalTokens int64   `json:"total_tokens"`
	Share       float64 `json:"share"`
}
```

（b）紧接 `buildRankedModels` 函数结束（第 289 行 `}`）之后插入：

```go
func buildRankedUsers(totals []model.RankingUserTotal, totalTokens int64) []RankedUser {
	rows := make([]RankedUser, 0, len(totals))
	for idx, item := range totals {
		rows = append(rows, RankedUser{
			Rank:        idx + 1,
			UserID:      item.UserID,
			Username:    item.Username,
			TotalTokens: item.TotalTokens,
			Share:       rankingShare(item.TotalTokens, totalTokens),
		})
	}
	return rows
}
```

说明：
- `Rank` 取输入顺序序号（查询已按 `total_tokens DESC` 排序），与 `buildRankedModels` 的 `idx+1` 模式一致。
- `share` 复用现有 `rankingShare`（对 0 分母返回 0，四舍五入到 4 位小数）。

- [ ] **Step 4: 运行测试确认通过**

Run（仓库根目录）:
```bash
go test ./service/ -run TestBuildRankedUsers -v
```
Expected: `PASS`，3 个子测试全部通过。

- [ ] **Step 5: Commit**

```bash
git add service/rankings.go service/rankings_test.go
git commit -m "feat(rankings): add buildRankedUsers to assemble user leaderboard rows

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 3: 后端 service 层 — 接入快照响应

**Files:**
- Modify: `service/rankings.go`（三处插入：常量、响应字段、快照组装）

**Interfaces:**
- Consumes: Task 1 的 `model.GetRankingUserTotals`、Task 2 的 `buildRankedUsers`、现有 `sumRankingTokens(currentTotals)`（全量 token 总和，作 share 分母）。
- Produces: `RankingsResponse.Users []RankedUser`（JSON 字段 `users`，元素含 `rank`/`user_id`/`username`/`total_tokens`/`share`）— Task 4 前端依赖此契约。

- [ ] **Step 1: 添加常量**

在 `service/rankings.go` 常量块（第 13-21 行）`rankingLeaderboardLimit = 20` 之后插入一行：

```go
	rankingUserLeaderboardLimit = 20
```

注意：新常量名比 `rankingLeaderboardLimit` 长，gofmt 会重排该块内 `=` 对齐——属预期，跑 `gofmt -w` 即可。

- [ ] **Step 2: 给 `RankingsResponse` 加字段**

在第 25 行 `Vendors []RankedVendor `json:"vendors"`` 之后插入：

```go
	Users              []RankedUser       `json:"users"`
```

（gofmt 会对齐整个 struct 的字段名列，属预期。）

- [ ] **Step 3: 在 `buildRankingsSnapshot` 中查询并组装**

（a）在第 187-190 行 `currentBuckets` 查询块之后插入：

```go
	userTotals, err := model.GetRankingUserTotals(startTime, endTime, rankingUserLeaderboardLimit)
	if err != nil {
		return nil, err
	}
```

（b）在函数末尾 return 字面量中，`Vendors: vendors,`（第 214 行）之后插入一行：

```go
		Users:              buildRankedUsers(userTotals, totalTokens),
```

（gofmt 会对齐 return 字面量的 `:`，属预期。）

- [ ] **Step 4: 构建与全量 service 测试**

Run（仓库根目录）:
```bash
gofmt -w service/rankings.go && go build ./... && go test ./service/
```
Expected: build 成功，`ok`（service 包全部测试通过，含 Task 2 新增测试）。

- [ ] **Step 5: Commit**

```bash
git add service/rankings.go
git commit -m "feat(rankings): include top users in rankings snapshot

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 4: 前端 — 类型 + `UsersSection` 组件 + 挂载

**Files:**
- Modify: `web/src/features/rankings/types.ts`（两处插入）
- Create: `web/src/features/rankings/components/users-section.tsx`
- Modify: `web/src/features/rankings/components/index.ts`（一行导出）
- Modify: `web/src/features/rankings/index.tsx`（导入 + 挂载，两处插入）

**Interfaces:**
- Consumes: Task 3 的 JSON 契约（`users` 数组）、现有 `formatTokens`/`formatShare`（`../lib/format`）、`cn`（`@/lib/utils`）、lucide `Users` 图标。
- Produces: `UserRanking` 类型、`UsersSection` 组件（props: `{ rows: UserRanking[] }`）。

- [ ] **Step 1: `types.ts` 添加类型**

在 `RankingMover` 类型结束（第 79 行 `}`）之后插入：

```ts
export type UserRanking = {
  rank: number
  user_id: number
  username: string
  total_tokens: number
  share: number
}
```

- [ ] **Step 2: `types.ts` 的 `RankingsSnapshot` 加字段**

在 `vendors: VendorRanking[]`（第 129 行）之后插入：

```ts
  /** Top users by token usage in the period. */
  users: UserRanking[]
```

- [ ] **Step 3: 创建 `users-section.tsx`**

创建 `web/src/features/rankings/components/users-section.tsx`（文件头带 AGPL 许可注释，与同目录其他组件一致）：

```tsx
/*
Copyright (C) 2023-2026 QuantumNous

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as
published by the Free Software Foundation, either version 3 of the
License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.

For commercial licensing, please contact support@quantumnous.com
*/
import { Users } from 'lucide-react'
import { useTranslation } from 'react-i18next'

import { cn } from '@/lib/utils'

import { formatShare, formatTokens } from '../lib/format'
import type { UserRanking } from '../types'

type UsersSectionProps = {
  rows: UserRanking[]
}

const TOP_RANK_STYLES: Record<number, string> = {
  1: 'bg-amber-500/15 text-amber-600 dark:text-amber-400',
  2: 'bg-slate-400/15 text-slate-600 dark:text-slate-300',
  3: 'bg-orange-700/10 text-orange-700 dark:text-orange-400',
}

/**
 * User leaderboard: top users by token usage in the selected period.
 */
export function UsersSection(props: UsersSectionProps) {
  const { t } = useTranslation()

  return (
    <section className='bg-card overflow-hidden rounded-lg border'>
      <header className='border-b px-5 py-4'>
        <h2 className='text-foreground inline-flex items-center gap-2 text-base font-semibold'>
          <Users className='text-primary size-4' />
          {t('User leaderboard')}
        </h2>
        <p className='text-muted-foreground mt-1 text-sm'>
          {t('Top users by token usage in this period')}
        </p>
      </header>
      {props.rows.length === 0 ? (
        <div className='text-muted-foreground/80 px-5 py-8 text-center text-sm'>
          {t('No user activity in this period')}
        </div>
      ) : (
        <table className='w-full text-sm'>
          <thead>
            <tr className='text-muted-foreground/80 border-b text-left text-xs tracking-wider uppercase'>
              <th className='px-5 py-2 font-medium'>{t('Rank')}</th>
              <th className='px-3 py-2 font-medium'>{t('User')}</th>
              <th className='px-3 py-2 text-right font-medium'>{t('Tokens')}</th>
              <th className='px-5 py-2 text-right font-medium'>{t('Share')}</th>
            </tr>
          </thead>
          <tbody>
            {props.rows.map((row) => (
              <tr key={row.user_id} className='border-b last:border-b-0'>
                <td className='px-5 py-2.5'>
                  <span
                    className={cn(
                      'inline-flex h-6 w-6 items-center justify-center rounded-full font-mono text-xs font-semibold tabular-nums',
                      TOP_RANK_STYLES[row.rank] ??
                        'text-muted-foreground/80'
                    )}
                  >
                    {row.rank}
                  </span>
                </td>
                <td className='text-foreground max-w-0 truncate px-3 py-2.5 font-mono font-medium'>
                  {row.username}
                </td>
                <td className='text-foreground px-3 py-2.5 text-right font-mono font-semibold tabular-nums'>
                  {formatTokens(row.total_tokens)}
                </td>
                <td className='text-muted-foreground px-5 py-2.5 text-right font-mono tabular-nums'>
                  {formatShare(row.share)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  )
}
```

说明：
- 卡片/标题风格与 `ModelsSection` 一致（`bg-card rounded-lg border` + `h2 text-base` + `text-primary` 图标）。
- `key={row.user_id}`：后端按 `user_id` 聚合保证唯一（见 Task 1 的 JOIN 设计）。
- 复用已存在的 i18n key `User`/`Tokens`/`Share`（Task 5 补新增的 4 个 key）。

- [ ] **Step 4: 导出组件**

在 `web/src/features/rankings/components/index.ts` 的 `export * from './rankings-hero'`（第 25 行）之后插入：

```ts
export * from './users-section'
```

- [ ] **Step 5: 挂载到页面**

在 `web/src/features/rankings/index.tsx`：

（a）第 26-31 行 import 块中 `RankingsHero,` 之后插入：

```tsx
  UsersSection,
```

（b）`PulseSection` 挂载块（第 103-106 行）之后插入：

```tsx

              <UsersSection rows={snapshot.users} />
```

- [ ] **Step 6: 类型与 lint 验证**

Run:
```bash
cd web && bun run typecheck && bun run lint
```
Expected: 两者退出码 0（t() 的 key 是 string，缺 i18n key 不会导致 typecheck 失败）。

- [ ] **Step 7: Commit**

```bash
git add web/src/features/rankings/types.ts web/src/features/rankings/components/users-section.tsx web/src/features/rankings/components/index.ts web/src/features/rankings/index.tsx
git commit -m "feat(web): add user leaderboard section to rankings page

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 5: i18n 文案 + 同步 + 端到端验证

**Files:**
- Modify: `web/src/i18n/locales/en.json`（1 处插入，4 个 key）
- Modify: `web/src/i18n/locales/zh.json`（1 处插入，4 个 key）
- 由 `bun run i18n:sync` 自动更新: `web/src/i18n/locales/{zh-TW,fr,ru,ja,vi}.json`

**Interfaces:**
- Consumes: Task 4 组件中的 4 个新 t() key。
- Produces: 全部 7 个 locale 文件包含新 key。

- [ ] **Step 1: en.json 添加 4 个 key**

在 `web/src/i18n/locales/en.json` 第 5050 行 `"User": "User",` 之后插入：

```json
    "User leaderboard": "User leaderboard",
    "Top users by token usage in this period": "Top users by token usage in this period",
    "No user activity in this period": "No user activity in this period",
    "Rank": "Rank",
```

- [ ] **Step 2: zh.json 添加对应翻译**

在 `web/src/i18n/locales/zh.json` 第 5050 行 `"User": "用户",` 之后插入：

```json
    "User leaderboard": "用户排行榜",
    "Top users by token usage in this period": "本期 Token 用量最高的用户",
    "No user activity in this period": "本周期暂无用户活跃数据",
    "Rank": "排名",
```

- [ ] **Step 3: 运行同步脚本**

Run:
```bash
cd web && bun run i18n:sync
```
Expected: 脚本正常退出（非零则读取报错修复后重跑）。脚本以 key 最多的 locale 为 base 重排所有文件、填充缺失 key、写 `_reports/`。git diff 应显示 fr/ru/ja/vi/zh-TW 获得新 key。**注意**：检查 diff 中除 4 个新 key 外是否有意外改动——sync 脚本会顺手修复既有不一致，如 diff 噪音过大（数百行与本次无关的改动）则还原其余 locale 文件、只保留新 key 相关行，并在任务报告中说明。

- [ ] **Step 4: 前后端全量验证**

Run（web 目录）:
```bash
bun run typecheck && bun run lint
```
Run（仓库根目录）:
```bash
go build ./... && go test ./service/ ./model/
```
Expected: 全部退出码 0。

- [ ] **Step 5: Commit**

```bash
git add web/src/i18n/locales/
git commit -m "i18n(web): add user leaderboard translations

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

## 验收清单（计划完成后人工/自动核对）

- [ ] `GET /api/rankings?period=week` 响应含 `data.users`（≤20 条，`rank` 从 1 连续递增，`share` 之和 ≤ 1）
- [ ] 同一用户改名前后只出现一条榜单记录（users 表 JOIN 生效）
- [ ] 页面最下方渲染用户排行榜卡片，周期切换时随之刷新（5 分钟缓存窗口内为缓存值，属预期）
- [ ] 空数据周期显示空态文案，页面其余区块不受影响
- [ ] `go build ./...`、`go test ./service/ ./model/`、`bun run typecheck`、`bun run lint` 全部通过
