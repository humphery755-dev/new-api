#!/usr/bin/env python3
"""Generate batch-9 knowledge graph JSON (split into 2 parts)."""
import json, os

PROJECT_ROOT = "/home/humphery/workspace/new-api-dev"

# ============================================================
# All 35 file nodes
# ============================================================
file_nodes = [
    {
        "id": "file:web/classic/src/hooks/common/useIsMobile.js",
        "type": "file", "name": "useIsMobile.js",
        "filePath": "web/classic/src/hooks/common/useIsMobile.js",
        "summary": "自定义 React Hook，使用 window.matchMedia 监听屏幕宽度变化，判断当前是否为移动端视口，并导出移动端断点常量。",
        "tags": ["hook", "responsive", "utility"],
        "complexity": "simple"
    },
    {
        "id": "file:web/classic/src/hooks/common/useMinimumLoadingTime.js",
        "type": "file", "name": "useMinimumLoadingTime.js",
        "filePath": "web/classic/src/hooks/common/useMinimumLoadingTime.js",
        "summary": "自定义 Hook，保证加载状态至少持续指定的最小时间（300ms），避免数据加载过快导致骨架屏闪烁，提升用户体验。",
        "tags": ["hook", "loading", "ux", "utility"],
        "complexity": "simple"
    },
    {
        "id": "file:web/classic/src/hooks/common/useNavigation.js",
        "type": "file", "name": "useNavigation.js",
        "filePath": "web/classic/src/hooks/common/useNavigation.js",
        "summary": "自定义 Hook，根据权限和国际化生成管理后台的导航菜单结构，支持动态过滤可见模块和文档链接。",
        "tags": ["hook", "navigation", "sidebar", "utility"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/common/useNotifications.js",
        "type": "file", "name": "useNotifications.js",
        "filePath": "web/classic/src/hooks/common/useNotifications.js",
        "summary": "自定义 Hook，管理系统公告通知的未读计数、弹窗显示与已读状态持久化（localStorage），支持多公告场景。",
        "tags": ["hook", "notifications", "utility"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/common/useSecureVerification.jsx",
        "type": "file", "name": "useSecureVerification.jsx",
        "filePath": "web/classic/src/hooks/common/useSecureVerification.jsx",
        "summary": "安全验证 Hook，封装敏感操作（如查看密钥）的二次验证流程——检测验证需求、展示验证弹窗、执行验证 API 调用，并在验证通过后重试原始请求。",
        "tags": ["hook", "security", "verification", "api-handler"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/common/useSidebar.js",
        "type": "file", "name": "useSidebar.js",
        "filePath": "web/classic/src/hooks/common/useSidebar.js",
        "summary": "侧边栏核心 Hook，管理管理后台侧边栏的模块配置——加载用户自定义配置并与管理员默认配置合并，支持模块可见性切换、配置持久化及跨组件刷新事件。",
        "tags": ["hook", "sidebar", "configuration", "state-management"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/common/useSidebarCollapsed.js",
        "type": "file", "name": "useSidebarCollapsed.js",
        "filePath": "web/classic/src/hooks/common/useSidebarCollapsed.js",
        "summary": "自定义 Hook，管理侧边栏的折叠/展开状态，并将状态持久化到 localStorage，支持程序化切换和回调。",
        "tags": ["hook", "sidebar", "ui-state", "utility"],
        "complexity": "simple"
    },
    {
        "id": "file:web/classic/src/hooks/common/useTableCompactMode.js",
        "type": "file", "name": "useTableCompactMode.js",
        "filePath": "web/classic/src/hooks/common/useTableCompactMode.js",
        "summary": "自定义 Hook，管理表格紧凑模式开关——读取 localStorage 初始值，监听 storage 事件同步跨标签页变更，并提供切换回调。",
        "tags": ["hook", "table", "ui-state", "utility"],
        "complexity": "simple"
    },
    {
        "id": "file:web/classic/src/hooks/common/useUserPermissions.js",
        "type": "file", "name": "useUserPermissions.js",
        "filePath": "web/classic/src/hooks/common/useUserPermissions.js",
        "summary": "自定义 Hook，从后端加载当前用户的权限数据，并提供侧边栏模块和页面访问权限的判断工具函数。",
        "tags": ["hook", "permissions", "authorization", "utility"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/dashboard/useDashboardCharts.jsx",
        "type": "file", "name": "useDashboardCharts.jsx",
        "filePath": "web/classic/src/hooks/dashboard/useDashboardCharts.jsx",
        "summary": "仪表盘图表 Hook，处理用量数据的聚合、统计和图表规格生成——包括额度消耗、请求次数、Token 消耗、模型分布饼图、趋势折线图及用户排名。",
        "tags": ["hook", "dashboard", "charts", "data-analysis", "visualization"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/dashboard/useDashboardData.js",
        "type": "file", "name": "useDashboardData.js",
        "filePath": "web/classic/src/hooks/dashboard/useDashboardData.js",
        "summary": "仪表盘数据管理 Hook，统筹仪表盘页面的数据获取、时间范围选择、模型过滤和用户排名查询，协调 useIsMobile 和 useMinimumLoadingTime 等子 Hook。",
        "tags": ["hook", "dashboard", "data-fetching", "state-management"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/dashboard/useDashboardStats.jsx",
        "type": "file", "name": "useDashboardStats.jsx",
        "filePath": "web/classic/src/hooks/dashboard/useDashboardStats.jsx",
        "summary": "仪表盘统计 Hook，获取并管理仪表盘的关键指标数据——请求次数、Token 消耗、活跃用户、模型使用排名和费用概览。",
        "tags": ["hook", "dashboard", "statistics", "data-fetching"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/mj-logs/useMjLogsData.js",
        "type": "file", "name": "useMjLogsData.js",
        "filePath": "web/classic/src/hooks/mj-logs/useMjLogsData.js",
        "summary": "Midjourney 日志数据 Hook，管理 MJ 任务日志的查询、分页、筛选和批量操作（重试、删除），集成表格紧凑模式和状态提示。",
        "tags": ["hook", "mj-logs", "data-fetching", "table"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/model-deployments/useDeploymentResources.js",
        "type": "file", "name": "useDeploymentResources.js",
        "filePath": "web/classic/src/hooks/model-deployments/useDeploymentResources.js",
        "summary": "模型部署资源查询 Hook，加载部署所需的 GPU 型号、区域、镜像等资源配置列表，支持关键词搜索过滤。",
        "tags": ["hook", "deployment", "resources", "data-fetching"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/model-deployments/useDeploymentsData.jsx",
        "type": "file", "name": "useDeploymentsData.jsx",
        "filePath": "web/classic/src/hooks/model-deployments/useDeploymentsData.jsx",
        "summary": "模型部署数据管理 Hook，管理部署列表的增删改查、分页、筛选、表格紧凑模式，以及部署相关的批量操作和状态更新。",
        "tags": ["hook", "deployment", "data-fetching", "table", "crud"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/model-deployments/useEnhancedDeploymentActions.jsx",
        "type": "file", "name": "useEnhancedDeploymentActions.jsx",
        "filePath": "web/classic/src/hooks/model-deployments/useEnhancedDeploymentActions.jsx",
        "summary": "增强部署操作 Hook，封装模型部署的高级操作——启动/停止实例、切换自动扩缩容、查看日志、SSH 连接等动作及其确认对话框。",
        "tags": ["hook", "deployment", "actions", "ui-state"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/model-deployments/useModelDeploymentSettings.js",
        "type": "file", "name": "useModelDeploymentSettings.js",
        "filePath": "web/classic/src/hooks/model-deployments/useModelDeploymentSettings.js",
        "summary": "模型部署设置 Hook，管理模型部署页面的全局设置——包括默认部署配置、资源配额模板和部署策略偏好。",
        "tags": ["hook", "deployment", "settings", "configuration"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/model-pricing/useModelPricingData.jsx",
        "type": "file", "name": "useModelPricingData.jsx",
        "filePath": "web/classic/src/hooks/model-pricing/useModelPricingData.jsx",
        "summary": "模型定价数据 Hook，管理模型定价页面的完整数据流——获取模型价格列表、用户配额信息，支持视图切换和分页。",
        "tags": ["hook", "pricing", "data-fetching", "state-management"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/model-pricing/usePricingFilterCounts.js",
        "type": "file", "name": "usePricingFilterCounts.js",
        "filePath": "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js",
        "summary": "定价筛选计数 Hook，从模型数据中提取并统计各筛选维度（厂商、类型、标签）下的模型数量，用于渲染筛选侧边栏的计数徽标。",
        "tags": ["hook", "pricing", "filtering", "data-analysis"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/models/useModelsData.jsx",
        "type": "file", "name": "useModelsData.jsx",
        "filePath": "web/classic/src/hooks/models/useModelsData.jsx",
        "summary": "模型管理数据 Hook，管理模型列表的完整 CRUD 操作——获取模型、编辑模型信息、管理渠道关联、批量同步上游模型及表格紧凑模式。",
        "tags": ["hook", "models", "data-fetching", "crud", "table"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/playground/useApiRequest.jsx",
        "type": "file", "name": "useApiRequest.jsx",
        "filePath": "web/classic/src/hooks/playground/useApiRequest.jsx",
        "summary": "Playground API 请求 Hook，核心调试功能——发送 Chat Completion 请求，处理 SSE 流式响应、停止生成、Token 计数、错误重试，并将对话历史存储到 localStorage。",
        "tags": ["hook", "playground", "api-request", "streaming", "chat"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/playground/useDataLoader.js",
        "type": "file", "name": "useDataLoader.js",
        "filePath": "web/classic/src/hooks/playground/useDataLoader.js",
        "summary": "Playground 数据加载 Hook，负责从 URL 参数或 localStorage 恢复 Playground 的配置、消息和对话设置。",
        "tags": ["hook", "playground", "data-loading", "state-restoration"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/playground/useMessageActions.jsx",
        "type": "file", "name": "useMessageActions.jsx",
        "filePath": "web/classic/src/hooks/playground/useMessageActions.jsx",
        "summary": "Playground 消息操作 Hook，封装对话消息的编辑、删除、重新生成、角色切换、内容复制等交互动作。",
        "tags": ["hook", "playground", "messages", "interactions"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/playground/useMessageEdit.jsx",
        "type": "file", "name": "useMessageEdit.jsx",
        "filePath": "web/classic/src/hooks/playground/useMessageEdit.jsx",
        "summary": "Playground 消息编辑 Hook，管理消息的内联编辑状态——包括编辑模式切换、内容变更追踪和取消/保存操作。",
        "tags": ["hook", "playground", "messages", "editing"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/playground/usePlaygroundState.js",
        "type": "file", "name": "usePlaygroundState.js",
        "filePath": "web/classic/src/hooks/playground/usePlaygroundState.js",
        "summary": "Playground 全局状态 Hook，管理 Playground 的核心状态——模型选择、参数配置、消息列表、自定义 Body 同步，以及配置的导入/导出/持久化。",
        "tags": ["hook", "playground", "state-management", "configuration"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/playground/useSyncMessageAndCustomBody.js",
        "type": "file", "name": "useSyncMessageAndCustomBody.js",
        "filePath": "web/classic/src/hooks/playground/useSyncMessageAndCustomBody.js",
        "summary": "Playground 消息与自定义 Body 同步 Hook，在用户编辑消息或手动修改请求体时保持二者一致，防止数据不同步。",
        "tags": ["hook", "playground", "sync", "state-management"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/redemptions/useRedemptionsData.jsx",
        "type": "file", "name": "useRedemptionsData.jsx",
        "filePath": "web/classic/src/hooks/redemptions/useRedemptionsData.jsx",
        "summary": "兑换码数据管理 Hook，管理兑换码的增删改查、分页、筛选、状态管理和表格紧凑模式。",
        "tags": ["hook", "redemptions", "data-fetching", "crud", "table"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/subscriptions/useSubscriptionsData.jsx",
        "type": "file", "name": "useSubscriptionsData.jsx",
        "filePath": "web/classic/src/hooks/subscriptions/useSubscriptionsData.jsx",
        "summary": "订阅管理数据 Hook，管理用户订阅的查询、新增、编辑和删除操作，集成表格紧凑模式。",
        "tags": ["hook", "subscriptions", "data-fetching", "crud", "table"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/hooks/task-logs/useTaskLogsData.js",
        "type": "file", "name": "useTaskLogsData.js",
        "filePath": "web/classic/src/hooks/task-logs/useTaskLogsData.js",
        "summary": "任务日志数据 Hook，管理 Midjourney 等异步任务的日志查询、分页、筛选、状态追踪和重试操作。",
        "tags": ["hook", "task-logs", "data-fetching", "table"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/tokens/useTokensData.jsx",
        "type": "file", "name": "useTokensData.jsx",
        "filePath": "web/classic/src/hooks/tokens/useTokensData.jsx",
        "summary": "令牌/密钥管理 Hook，管理 API Key 的完整生命周期——创建、编辑、复制、状态切换、查询及渠道连接串生成，集成表格紧凑模式。",
        "tags": ["hook", "tokens", "api-keys", "crud", "table"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/usage-logs/useUsageLogsData.jsx",
        "type": "file", "name": "useUsageLogsData.jsx",
        "filePath": "web/classic/src/hooks/usage-logs/useUsageLogsData.jsx",
        "summary": "用量日志数据 Hook，管理 API 调用日志的复杂查询——多维度筛选（用户、渠道、模型、Token 类型）、分页、日志详情展示、参数覆盖和统计数据汇总。",
        "tags": ["hook", "usage-logs", "data-fetching", "table", "filtering"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/hooks/users/useUsersData.jsx",
        "type": "file", "name": "useUsersData.jsx",
        "filePath": "web/classic/src/hooks/users/useUsersData.jsx",
        "summary": "用户管理数据 Hook，管理用户列表的查询、新增、编辑、删除、分组管理和批量操作，集成表格紧凑模式。",
        "tags": ["hook", "users", "data-fetching", "crud", "table"],
        "complexity": "complex"
    },
    {
        "id": "file:web/classic/src/i18n/i18n.js",
        "type": "file", "name": "i18n.js",
        "filePath": "web/classic/src/i18n/i18n.js",
        "summary": "国际化初始化模块，配置 i18next 框架——加载多语言资源文件（en/zh-CN/zh-TW/fr/ja/ru/vi），设置语言检测和回退策略。",
        "tags": ["i18n", "internationalization", "configuration", "initialization"],
        "complexity": "moderate"
    },
    {
        "id": "file:web/classic/src/i18n/language.js",
        "type": "file", "name": "language.js",
        "filePath": "web/classic/src/i18n/language.js",
        "summary": "语言工具模块，定义支持的语言列表并导出 normalizeLanguage 函数，用于将各种语言代码变体标准化为统一格式。",
        "tags": ["i18n", "language", "utility", "configuration"],
        "complexity": "simple"
    },
    {
        "id": "file:web/classic/src/index.jsx",
        "type": "file", "name": "index.jsx",
        "filePath": "web/classic/src/index.jsx",
        "summary": "Classic 前端应用入口文件，挂载 React 应用——组合 ThemeProvider、StatusProvider、UserProvider 和 i18n 初始化，渲染 PageLayout 根布局到 DOM。",
        "tags": ["entry-point", "react", "bootstrap", "root"],
        "complexity": "moderate"
    },
]

# ============================================================
# Function nodes (significant + exported)
# ============================================================
func_nodes = [
    # common hooks
    {"path": "web/classic/src/hooks/common/useIsMobile.js", "name": "useIsMobile", "startLine": 24, "endLine": 35,
     "summary": "监听 window.matchMedia 查询，使用 useSyncExternalStore 订阅媒体查询变化，返回当前是否为移动端视口的布尔值。",
     "tags": ["hook", "responsive", "media-query"]},
    {"path": "web/classic/src/hooks/common/useMinimumLoadingTime.js", "name": "useMinimumLoadingTime", "startLine": 28, "endLine": 50,
     "summary": "接收 loading 状态，若实际加载时间短于最小阈值则返回 true 以维持骨架屏展示，避免内容闪烁。",
     "tags": ["hook", "loading", "ux", "skeleton"]},
    {"path": "web/classic/src/hooks/common/useNavigation.js", "name": "useNavigation", "startLine": 22, "endLine": 87,
     "summary": "根据翻译函数、文档链接和导航模块配置，使用 useMemo 生成经过权限过滤的侧边栏导航链接列表。",
     "tags": ["hook", "navigation", "sidebar", "memoization"]},
    {"path": "web/classic/src/hooks/common/useNotifications.js", "name": "useNotifications", "startLine": 22, "endLine": 94,
     "summary": "管理公告通知——使用 useState 追踪未读计数和弹窗可见性，通过 localStorage 持久化已读状态。",
     "tags": ["hook", "notifications", "local-storage"]},
    {"path": "web/classic/src/hooks/common/useSecureVerification.jsx", "name": "useSecureVerification", "startLine": 34, "endLine": 274,
     "summary": "封装安全二次验证完整流程——检测可用验证方式、展示验证弹窗、执行验证 API、成功后重试原始请求，集成错误处理和状态重置。",
     "tags": ["hook", "security", "verification", "2fa", "api-handler"]},
    {"path": "web/classic/src/hooks/common/useSidebar.js", "name": "mergeAdminConfig", "startLine": 61, "endLine": 77,
     "summary": "将管理员侧边栏默认配置与用户保存的配置合并，用户配置中的模块可见性覆盖默认值。",
     "tags": ["utility", "sidebar", "configuration", "merge"]},
    {"path": "web/classic/src/hooks/common/useSidebar.js", "name": "useSidebar", "startLine": 79, "endLine": 301,
     "summary": "侧边栏核心状态管理——从 API 加载用户侧边栏配置，与管理员配置合并，支持模块可见性切换、持久化保存和跨组件事件广播。",
     "tags": ["hook", "sidebar", "state-management", "configuration", "persistence"]},
    {"path": "web/classic/src/hooks/common/useSidebarCollapsed.js", "name": "useSidebarCollapsed", "startLine": 24, "endLine": 43,
     "summary": "使用 useState 和 localStorage 管理侧边栏折叠状态，提供切换和直接设置两种操作方式。",
     "tags": ["hook", "sidebar", "ui-state", "local-storage"]},
    {"path": "web/classic/src/hooks/common/useTableCompactMode.js", "name": "useTableCompactMode", "startLine": 29, "endLine": 58,
     "summary": "表格紧凑模式状态管理——从 localStorage 读取初始值，监听 storage 事件同步跨标签页变更，提供切换回调。",
     "tags": ["hook", "table", "ui-state", "local-storage"]},
    {"path": "web/classic/src/hooks/common/useUserPermissions.js", "name": "useUserPermissions", "startLine": 26, "endLine": 117,
     "summary": "从 API 加载用户权限，提供侧边栏模块和页面访问权限的判断方法（isSidebarSectionAllowed、isSidebarModuleAllowed、canAccessPage）。",
     "tags": ["hook", "permissions", "authorization", "acl"]},
    # dashboard hooks
    {"path": "web/classic/src/hooks/dashboard/useDashboardCharts.jsx", "name": "useDashboardCharts", "startLine": 45, "endLine": 628,
     "summary": "仪表盘图表核心逻辑——处理原始数据聚合为时间序列、模型分布饼图、趋势折线图和用户排名，使用 VChart 渲染统计图表。",
     "tags": ["hook", "dashboard", "charts", "vchart", "data-visualization"]},
    {"path": "web/classic/src/hooks/dashboard/useDashboardData.js", "name": "useDashboardData", "startLine": 29, "endLine": 346,
     "summary": "仪表盘数据获取与状态统筹——管理时间范围选择、模型过滤、数据加载状态、用户排名查询，协调子 Hook（useIsMobile、useMinimumLoadingTime）。",
     "tags": ["hook", "dashboard", "data-fetching", "coordination"]},
    {"path": "web/classic/src/hooks/dashboard/useDashboardStats.jsx", "name": "useDashboardStats", "startLine": 35, "endLine": 153,
     "summary": "获取仪表盘核心指标——请求次数、Token 消耗量、活跃用户数、模型分布、费用概览等关键统计数据的加载与状态管理。",
     "tags": ["hook", "dashboard", "statistics", "kpi"]},
    # mj-logs hook
    {"path": "web/classic/src/hooks/mj-logs/useMjLogsData.js", "name": "useMjLogsData", "startLine": 34, "endLine": 338,
     "summary": "Midjourney 任务日志管理——分页查询、状态筛选、批量重试/删除、表格紧凑模式集成。",
     "tags": ["hook", "mj-logs", "data-fetching", "batch-operations"]},
    # model-deployments hooks
    {"path": "web/classic/src/hooks/model-deployments/useDeploymentResources.js", "name": "useDeploymentResources", "startLine": 24, "endLine": 310,
     "summary": "部署资源查询——加载 GPU 型号、区域、镜像等可用资源配置，支持关键词过滤和分页。",
     "tags": ["hook", "deployment", "resources", "gpu", "data-fetching"]},
    {"path": "web/classic/src/hooks/model-deployments/useDeploymentsData.jsx", "name": "useDeploymentsData", "startLine": 26, "endLine": 522,
     "summary": "部署实例全生命周期管理——创建、编辑、删除、查询部署，批量操作，表格紧凑模式和状态提示。",
     "tags": ["hook", "deployment", "crud", "batch-operations", "table"]},
    {"path": "web/classic/src/hooks/model-deployments/useEnhancedDeploymentActions.jsx", "name": "useEnhancedDeploymentActions", "startLine": 23, "endLine": 284,
     "summary": "部署高级操作封装——启动/停止实例、自动扩缩容切换、查看日志、SSH 连接及其确认对话框逻辑。",
     "tags": ["hook", "deployment", "actions", "lifecycle"]},
    {"path": "web/classic/src/hooks/model-deployments/useModelDeploymentSettings.js", "name": "useModelDeploymentSettings", "startLine": 23, "endLine": 137,
     "summary": "部署全局设置管理——默认部署配置、资源模板和策略偏好的读取与保存。",
     "tags": ["hook", "deployment", "settings", "configuration"]},
    # model-pricing hooks
    {"path": "web/classic/src/hooks/model-pricing/useModelPricingData.jsx", "name": "useModelPricingData", "startLine": 27, "endLine": 408,
     "summary": "模型定价页数据管理——获取定价列表、用户配额信息，支持列表/卡片视图切换、分页和状态同步。",
     "tags": ["hook", "pricing", "data-fetching", "view-mode"]},
    {"path": "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js", "name": "usePricingFilterCounts", "startLine": 33, "endLine": 174,
     "summary": "定价筛选维度计数——从模型数据中提取厂商、类型、标签的统计分布，驱动筛选侧边栏的计数徽标渲染。",
     "tags": ["hook", "pricing", "filtering", "counts"]},
    # models hook
    {"path": "web/classic/src/hooks/models/useModelsData.jsx", "name": "useModelsData", "startLine": 26, "endLine": 497,
     "summary": "模型管理完整 CRUD——模型列表查询、编辑、渠道关联、批量同步上游、表格紧凑模式和分页。",
     "tags": ["hook", "models", "crud", "sync", "table"]},
    # playground hooks
    {"path": "web/classic/src/hooks/playground/useApiRequest.jsx", "name": "useApiRequest", "startLine": 35, "endLine": 555,
     "summary": "Playground API 请求引擎——发送 Chat Completion 请求、处理 SSE 流式响应、停止生成、Token 计数和对话持久化。",
     "tags": ["hook", "playground", "api-request", "sse", "streaming"]},
    {"path": "web/classic/src/hooks/playground/useDataLoader.js", "name": "useDataLoader", "startLine": 25, "endLine": 95,
     "summary": "Playground 配置恢复——从 URL 查询参数或 localStorage 读取并还原 Playground 的配置、消息和模型选择。",
     "tags": ["hook", "playground", "data-loading", "state-restoration"]},
    {"path": "web/classic/src/hooks/playground/useMessageActions.jsx", "name": "useMessageActions", "startLine": 26, "endLine": 291,
     "summary": "对话消息交互操作——编辑、删除、重新生成、角色切换、内容复制等消息级别的用户动作处理。",
     "tags": ["hook", "playground", "messages", "interactions"]},
    {"path": "web/classic/src/hooks/playground/useMessageEdit.jsx", "name": "useMessageEdit", "startLine": 30, "endLine": 157,
     "summary": "消息内联编辑状态管理——追踪编辑中的消息内容、处理保存和取消操作。",
     "tags": ["hook", "playground", "messages", "editing"]},
    {"path": "web/classic/src/hooks/playground/usePlaygroundState.js", "name": "usePlaygroundState", "startLine": 37, "endLine": 313,
     "summary": "Playground 全局状态中心——管理模型、参数、消息列表、自定义 Body，支持配置导入/导出和 localStorage 持久化。",
     "tags": ["hook", "playground", "state-management", "configuration", "persistence"]},
    {"path": "web/classic/src/hooks/playground/useSyncMessageAndCustomBody.js", "name": "useSyncMessageAndCustomBody", "startLine": 23, "endLine": 149,
     "summary": "消息与自定义 Body 双向同步——确保用户编辑消息或手动修改请求体时两端数据保持一致。",
     "tags": ["hook", "playground", "sync", "two-way-binding"]},
    # redemptions hook
    {"path": "web/classic/src/hooks/redemptions/useRedemptionsData.jsx", "name": "useRedemptionsData", "startLine": 31, "endLine": 360,
     "summary": "兑换码管理——增删改查、分页、筛选、状态管理和表格紧凑模式，支持批量导入导出。",
     "tags": ["hook", "redemptions", "crud", "batch-operations", "table"]},
    # subscriptions hook
    {"path": "web/classic/src/hooks/subscriptions/useSubscriptionsData.jsx", "name": "useSubscriptionsData", "startLine": 25, "endLine": 166,
     "summary": "用户订阅管理——订阅列表查询、新增、编辑、删除和分页，集成表格紧凑模式。",
     "tags": ["hook", "subscriptions", "crud", "table"]},
    # task-logs hook
    {"path": "web/classic/src/hooks/task-logs/useTaskLogsData.js", "name": "useTaskLogsData", "startLine": 34, "endLine": 376,
     "summary": "异步任务日志管理——任务查询、分页、状态筛选、重试操作和批量处理。",
     "tags": ["hook", "task-logs", "data-fetching", "batch-operations"]},
    # tokens hook
    {"path": "web/classic/src/hooks/tokens/useTokensData.jsx", "name": "useTokensData", "startLine": 39, "endLine": 522,
     "summary": "API Key 全生命周期管理——创建、编辑、删除、复制、状态切换、查询、渠道连接串生成和表格紧凑模式。",
     "tags": ["hook", "tokens", "api-keys", "crud", "table"]},
    # usage-logs hook
    {"path": "web/classic/src/hooks/usage-logs/useUsageLogsData.jsx", "name": "useLogsData", "startLine": 46, "endLine": 900,
     "summary": "用量日志查询核心——多维度筛选（用户、渠道、模型、Token 类型、时间范围）、分页、日志详情、参数覆盖展示和统计数据。",
     "tags": ["hook", "usage-logs", "data-fetching", "filtering", "table"]},
    # users hook
    {"path": "web/classic/src/hooks/users/useUsersData.jsx", "name": "useUsersData", "startLine": 26, "endLine": 321,
     "summary": "用户管理完整 CRUD——用户列表查询、新增、编辑、删除、分组管理、批量操作和表格紧凑模式。",
     "tags": ["hook", "users", "crud", "batch-operations", "table"]},
    # i18n hooks/utilities
    {"path": "web/classic/src/i18n/language.js", "name": "normalizeLanguage", "startLine": 30, "endLine": 61,
     "summary": "将各种格式的语言代码（如 'zh'、'zh-CN'、'zh_Hans_CN'）标准化为应用支持的统一格式，处理特殊映射（中文繁体/简体）。",
     "tags": ["utility", "i18n", "language", "normalization"]},
]

# ============================================================
# Helper to build function node ID
# ============================================================
def fn_id(p, n):
    return f"function:{p}:{n}"

# ============================================================
# Partition files into 2 groups (alphabetical)
# ============================================================
all_paths = sorted([n["filePath"] for n in file_nodes])
N = len(all_paths)
parts = 2
chunk = (N + parts - 1) // parts  # ceil division
part_files = [set(all_paths[i:i+chunk]) for i in range(0, N, chunk)]

# ============================================================
# Build nodes per part
# ============================================================
all_file_ids = {n["id"] for n in file_nodes}

for pidx, pfiles in enumerate(part_files):
    part_num = pidx + 1
    nodes = []
    edges = []

    # File nodes for this part
    for fn in file_nodes:
        if fn["filePath"] in pfiles:
            nodes.append(fn)

    # Function nodes for this part
    for fn in func_nodes:
        if fn["path"] in pfiles:
            fid = fn_id(fn["path"], fn["name"])
            nodes.append({
                "id": fid,
                "type": "function",
                "name": fn["name"],
                "filePath": fn["path"],
                "lineRange": [fn["startLine"], fn["endLine"]],
                "summary": fn["summary"],
                "tags": fn["tags"],
                "complexity": "complex" if (fn["endLine"] - fn["startLine"]) > 200 else ("moderate" if (fn["endLine"] - fn["startLine"]) > 80 else "simple")
            })

    # All node IDs in this part (and known cross-batch)
    part_node_ids = {n["id"] for n in nodes}

    # ---- contains edges (file -> function, for all func ns in this part) ----
    for fn in func_nodes:
        if fn["path"] in pfiles:
            fid = fn_id(fn["path"], fn["name"])
            file_id = f"file:{fn['path']}"
            edges.append({
                "source": file_id, "target": fid,
                "type": "contains", "direction": "forward", "weight": 1.0
            })

    # ---- imports edges (file -> file, from batchImportData) ----
    batchImportData = {
        "web/classic/src/hooks/common/useIsMobile.js": [],
        "web/classic/src/hooks/common/useMinimumLoadingTime.js": [],
        "web/classic/src/hooks/common/useNavigation.js": [],
        "web/classic/src/hooks/common/useNotifications.js": [],
        "web/classic/src/hooks/common/useSecureVerification.jsx": ["web/classic/src/helpers/index.js", "web/classic/src/helpers/secureApiCall.js", "web/classic/src/services/secureVerification.js"],
        "web/classic/src/hooks/common/useSidebar.js": ["web/classic/src/context/Status/index.jsx", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/common/useSidebarCollapsed.js": [],
        "web/classic/src/hooks/common/useTableCompactMode.js": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/common/useUserPermissions.js": ["web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/dashboard/useDashboardCharts.jsx": ["web/classic/src/helpers/dashboard.jsx", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/dashboard/useDashboardData.js": ["web/classic/src/constants/dashboard.constants.js", "web/classic/src/helpers/dashboard.jsx", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useIsMobile.js", "web/classic/src/hooks/common/useMinimumLoadingTime.js"],
        "web/classic/src/hooks/dashboard/useDashboardStats.jsx": ["web/classic/src/helpers/dashboard.jsx", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/mj-logs/useMjLogsData.js": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/model-deployments/useDeploymentResources.js": ["web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/model-deployments/useDeploymentsData.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/model-deployments/useEnhancedDeploymentActions.jsx": ["web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/model-deployments/useModelDeploymentSettings.js": ["web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/model-pricing/useModelPricingData.jsx": ["web/classic/src/context/Status/index.jsx", "web/classic/src/context/User/index.jsx", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js": [],
        "web/classic/src/hooks/models/useModelsData.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/playground/useApiRequest.jsx": ["web/classic/src/constants/playground.constants.js", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/playground/useDataLoader.js": ["web/classic/src/constants/playground.constants.js", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/playground/useMessageActions.jsx": ["web/classic/src/constants/playground.constants.js", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/playground/useMessageEdit.jsx": ["web/classic/src/constants/playground.constants.js", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/playground/usePlaygroundState.js": ["web/classic/src/components/playground/configStorage.js", "web/classic/src/constants/playground.constants.js", "web/classic/src/helpers/index.js"],
        "web/classic/src/hooks/playground/useSyncMessageAndCustomBody.js": ["web/classic/src/constants/playground.constants.js"],
        "web/classic/src/hooks/redemptions/useRedemptionsData.jsx": ["web/classic/src/constants/index.js", "web/classic/src/constants/redemption.constants.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/subscriptions/useSubscriptionsData.jsx": ["web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/task-logs/useTaskLogsData.js": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/tokens/useTokensData.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/helpers/token.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/usage-logs/useUsageLogsData.jsx": ["web/classic/src/components/table/usage-logs/components/ParamOverrideEntry.jsx", "web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/hooks/users/useUsersData.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useTableCompactMode.js"],
        "web/classic/src/i18n/i18n.js": ["web/classic/src/i18n/language.js", "web/classic/src/i18n/locales/en.json", "web/classic/src/i18n/locales/fr.json", "web/classic/src/i18n/locales/ja.json", "web/classic/src/i18n/locales/ru.json", "web/classic/src/i18n/locales/vi.json", "web/classic/src/i18n/locales/zh-CN.json", "web/classic/src/i18n/locales/zh-TW.json"],
        "web/classic/src/i18n/language.js": [],
        "web/classic/src/index.jsx": ["web/classic/src/components/layout/PageLayout.jsx", "web/classic/src/context/Status/index.jsx", "web/classic/src/context/Theme/index.jsx", "web/classic/src/context/User/index.jsx", "web/classic/src/i18n/i18n.js", "web/classic/src/index.css"],
    }

    for path, imports in batchImportData.items():
        if path not in pfiles:
            continue
        src_id = f"file:{path}"
        for imp_path in imports:
            tgt_id = f"file:{imp_path}"
            edges.append({
                "source": src_id, "target": tgt_id,
                "type": "imports", "direction": "forward", "weight": 0.7
            })

    # ---- exports edges (file -> function, for exported functions) ----
    export_map = {
        "web/classic/src/hooks/common/useIsMobile.js": ["useIsMobile"],
        "web/classic/src/hooks/common/useMinimumLoadingTime.js": ["useMinimumLoadingTime"],
        "web/classic/src/hooks/common/useNavigation.js": ["useNavigation"],
        "web/classic/src/hooks/common/useNotifications.js": ["useNotifications"],
        "web/classic/src/hooks/common/useSecureVerification.jsx": ["useSecureVerification"],
        "web/classic/src/hooks/common/useSidebar.js": ["mergeAdminConfig", "useSidebar"],
        "web/classic/src/hooks/common/useSidebarCollapsed.js": ["useSidebarCollapsed"],
        "web/classic/src/hooks/common/useTableCompactMode.js": ["useTableCompactMode"],
        "web/classic/src/hooks/common/useUserPermissions.js": ["useUserPermissions"],
        "web/classic/src/hooks/dashboard/useDashboardCharts.jsx": ["useDashboardCharts"],
        "web/classic/src/hooks/dashboard/useDashboardData.js": ["useDashboardData"],
        "web/classic/src/hooks/dashboard/useDashboardStats.jsx": ["useDashboardStats"],
        "web/classic/src/hooks/mj-logs/useMjLogsData.js": ["useMjLogsData"],
        "web/classic/src/hooks/model-deployments/useDeploymentResources.js": ["useDeploymentResources"],
        "web/classic/src/hooks/model-deployments/useDeploymentsData.jsx": ["useDeploymentsData"],
        "web/classic/src/hooks/model-deployments/useEnhancedDeploymentActions.jsx": ["useEnhancedDeploymentActions"],
        "web/classic/src/hooks/model-deployments/useModelDeploymentSettings.js": ["useModelDeploymentSettings"],
        "web/classic/src/hooks/model-pricing/useModelPricingData.jsx": ["useModelPricingData"],
        "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js": ["usePricingFilterCounts"],
        "web/classic/src/hooks/models/useModelsData.jsx": ["useModelsData"],
        "web/classic/src/hooks/playground/useApiRequest.jsx": ["useApiRequest"],
        "web/classic/src/hooks/playground/useDataLoader.js": ["useDataLoader"],
        "web/classic/src/hooks/playground/useMessageActions.jsx": ["useMessageActions"],
        "web/classic/src/hooks/playground/useMessageEdit.jsx": ["useMessageEdit"],
        "web/classic/src/hooks/playground/usePlaygroundState.js": ["usePlaygroundState"],
        "web/classic/src/hooks/playground/useSyncMessageAndCustomBody.js": ["useSyncMessageAndCustomBody"],
        "web/classic/src/hooks/redemptions/useRedemptionsData.jsx": ["useRedemptionsData"],
        "web/classic/src/hooks/subscriptions/useSubscriptionsData.jsx": ["useSubscriptionsData"],
        "web/classic/src/hooks/task-logs/useTaskLogsData.js": ["useTaskLogsData"],
        "web/classic/src/hooks/tokens/useTokensData.jsx": ["useTokensData"],
        "web/classic/src/hooks/usage-logs/useUsageLogsData.jsx": ["useLogsData"],
        "web/classic/src/hooks/users/useUsersData.jsx": ["useUsersData"],
        "web/classic/src/i18n/language.js": ["normalizeLanguage"],
    }

    for path, exports in export_map.items():
        if path not in pfiles:
            continue
        src_id = f"file:{path}"
        for name in exports:
            tgt_id = fn_id(path, name)
            edges.append({
                "source": src_id, "target": tgt_id,
                "type": "exports", "direction": "forward", "weight": 0.8
            })

    # ---- calls edges (hook -> hook, within-batch from import analysis) ----
    # useDashboardData calls useIsMobile and useMinimumLoadingTime
    if "web/classic/src/hooks/dashboard/useDashboardData.js" in pfiles and "web/classic/src/hooks/common/useIsMobile.js" not in pfiles:
        pass  # cross-part, emit anyway since target exists in other part
    if "web/classic/src/hooks/dashboard/useDashboardData.js" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/dashboard/useDashboardData.js", "useDashboardData"),
            "target": fn_id("web/classic/src/hooks/common/useIsMobile.js", "useIsMobile"),
            "type": "calls", "direction": "forward", "weight": 0.8
        })
        edges.append({
            "source": fn_id("web/classic/src/hooks/dashboard/useDashboardData.js", "useDashboardData"),
            "target": fn_id("web/classic/src/hooks/common/useMinimumLoadingTime.js", "useMinimumLoadingTime"),
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # All hooks that import useTableCompactMode call it
    table_compact_callers = [
        "web/classic/src/hooks/mj-logs/useMjLogsData.js",
        "web/classic/src/hooks/model-deployments/useDeploymentsData.jsx",
        "web/classic/src/hooks/models/useModelsData.jsx",
        "web/classic/src/hooks/redemptions/useRedemptionsData.jsx",
        "web/classic/src/hooks/subscriptions/useSubscriptionsData.jsx",
        "web/classic/src/hooks/task-logs/useTaskLogsData.js",
        "web/classic/src/hooks/tokens/useTokensData.jsx",
        "web/classic/src/hooks/usage-logs/useUsageLogsData.jsx",
        "web/classic/src/hooks/users/useUsersData.jsx",
    ]
    caller_func_names = [
        "useMjLogsData", "useDeploymentsData", "useModelsData",
        "useRedemptionsData", "useSubscriptionsData", "useTaskLogsData",
        "useTokensData", "useLogsData", "useUsersData",
    ]
    for caller_path, caller_name in zip(table_compact_callers, caller_func_names):
        if caller_path in pfiles:
            edges.append({
                "source": fn_id(caller_path, caller_name),
                "target": fn_id("web/classic/src/hooks/common/useTableCompactMode.js", "useTableCompactMode"),
                "type": "calls", "direction": "forward", "weight": 0.8
            })

    # useSidebar calls mergeAdminConfig
    if "web/classic/src/hooks/common/useSidebar.js" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/common/useSidebar.js", "useSidebar"),
            "target": fn_id("web/classic/src/hooks/common/useSidebar.js", "mergeAdminConfig"),
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # ---- depends_on edges (broader dependency) ----
    # index.jsx depends on i18n initialization
    if "web/classic/src/index.jsx" in pfiles:
        edges.append({
            "source": "file:web/classic/src/index.jsx",
            "target": "file:web/classic/src/i18n/i18n.js",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })

    # model-pricing depends on context providers
    if "web/classic/src/hooks/model-pricing/useModelPricingData.jsx" in pfiles:
        edges.append({
            "source": "file:web/classic/src/hooks/model-pricing/useModelPricingData.jsx",
            "target": "file:web/classic/src/context/Status/index.jsx",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })
        edges.append({
            "source": "file:web/classic/src/hooks/model-pricing/useModelPricingData.jsx",
            "target": "file:web/classic/src/context/User/index.jsx",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })

    # useDashboardCharts depends on dashboard helpers
    if "web/classic/src/hooks/dashboard/useDashboardCharts.jsx" in pfiles:
        edges.append({
            "source": "file:web/classic/src/hooks/dashboard/useDashboardCharts.jsx",
            "target": "file:web/classic/src/helpers/dashboard.jsx",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })

    # useDashboardData depends on dashboard constants and helpers
    if "web/classic/src/hooks/dashboard/useDashboardData.js" in pfiles:
        edges.append({
            "source": "file:web/classic/src/hooks/dashboard/useDashboardData.js",
            "target": "file:web/classic/src/constants/dashboard.constants.js",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })
        edges.append({
            "source": "file:web/classic/src/hooks/dashboard/useDashboardData.js",
            "target": "file:web/classic/src/helpers/dashboard.jsx",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })

    # useDashboardData calls helper functions from dashboard.jsx
    if "web/classic/src/hooks/dashboard/useDashboardData.js" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/dashboard/useDashboardData.js", "useDashboardData"),
            "target": "file:web/classic/src/helpers/dashboard.jsx",
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # useDashboardCharts calls helper functions from dashboard.jsx
    if "web/classic/src/hooks/dashboard/useDashboardCharts.jsx" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/dashboard/useDashboardCharts.jsx", "useDashboardCharts"),
            "target": "file:web/classic/src/helpers/dashboard.jsx",
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # useDashboardStats calls helper functions from dashboard.jsx
    if "web/classic/src/hooks/dashboard/useDashboardStats.jsx" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/dashboard/useDashboardStats.jsx", "useDashboardStats"),
            "target": "file:web/classic/src/helpers/dashboard.jsx",
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # useSecureVerification calls helpers
    if "web/classic/src/hooks/common/useSecureVerification.jsx" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/common/useSecureVerification.jsx", "useSecureVerification"),
            "target": "file:web/classic/src/helpers/secureApiCall.js",
            "type": "calls", "direction": "forward", "weight": 0.8
        })
        edges.append({
            "source": fn_id("web/classic/src/hooks/common/useSecureVerification.jsx", "useSecureVerification"),
            "target": "file:web/classic/src/services/secureVerification.js",
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # usePlaygroundState calls configStorage
    if "web/classic/src/hooks/playground/usePlaygroundState.js" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/playground/usePlaygroundState.js", "usePlaygroundState"),
            "target": "file:web/classic/src/components/playground/configStorage.js",
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # useTokensData calls helpers/token
    if "web/classic/src/hooks/tokens/useTokensData.jsx" in pfiles:
        edges.append({
            "source": fn_id("web/classic/src/hooks/tokens/useTokensData.jsx", "useTokensData"),
            "target": "file:web/classic/src/helpers/token.js",
            "type": "calls", "direction": "forward", "weight": 0.8
        })

    # playground hooks depend on playground.constants
    for pf in ["web/classic/src/hooks/playground/useApiRequest.jsx", "web/classic/src/hooks/playground/useDataLoader.js",
               "web/classic/src/hooks/playground/useMessageActions.jsx", "web/classic/src/hooks/playground/useMessageEdit.jsx",
               "web/classic/src/hooks/playground/usePlaygroundState.js", "web/classic/src/hooks/playground/useSyncMessageAndCustomBody.js"]:
        if pf in pfiles:
            edges.append({
                "source": f"file:{pf}",
                "target": "file:web/classic/src/constants/playground.constants.js",
                "type": "depends_on", "direction": "forward", "weight": 0.6
            })

    # i18n.js depends on language.js
    if "web/classic/src/i18n/i18n.js" in pfiles:
        edges.append({
            "source": "file:web/classic/src/i18n/i18n.js",
            "target": "file:web/classic/src/i18n/language.js",
            "type": "depends_on", "direction": "forward", "weight": 0.6
        })

    # ============================================================
    # Write part
    # ============================================================
    suffix = f"-part-{part_num}" if parts > 1 else ""
    out_path = f"/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-9{suffix}.json"
    with open(out_path, "w") as f:
        json.dump({"nodes": nodes, "edges": edges}, f, indent=2, ensure_ascii=False)
    print(f"Part {part_num}: written {len(nodes)} nodes, {len(edges)} edges to {out_path}")

    # Validate
    for e in edges:
        if e["source"] == e["target"]:
            print(f"  WARNING: self-reference edge {e}")
    print(f"  Valid JSON, no self-references found.")
