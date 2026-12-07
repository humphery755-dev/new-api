#!/usr/bin/env python3
"""Generate batch-4.json from extraction results + semantic analysis."""
import json

# Load extraction results
with open('/home/humphery/workspace/new-api-dev/.understand-anything/tmp/ua-file-extract-results-4.json') as f:
    ext = json.load(f)

# batchImportData from dispatch input
batchImportData = {
    "web/classic/src/components/table/channels/ChannelsTabs.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/channels/index.jsx": ["web/classic/src/components/common/ui/CardPro.jsx", "web/classic/src/components/table/channels/ChannelsActions.jsx", "web/classic/src/components/table/channels/ChannelsFilters.jsx", "web/classic/src/components/table/channels/ChannelsTable.jsx", "web/classic/src/components/table/channels/ChannelsTabs.jsx", "web/classic/src/components/table/channels/modals/BatchTagModal.jsx", "web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx", "web/classic/src/components/table/channels/modals/ColumnSelectorModal.jsx", "web/classic/src/components/table/channels/modals/EditChannelModal.jsx", "web/classic/src/components/table/channels/modals/EditTagModal.jsx", "web/classic/src/components/table/channels/modals/ModelTestModal.jsx", "web/classic/src/components/table/channels/modals/MultiKeyManageModal.jsx", "web/classic/src/helpers/utils.jsx", "web/classic/src/hooks/channels/useChannelsData.jsx", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/channels/modals/BatchTagModal.jsx": [],
    "web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx": ["web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/channels/modals/CodexUsageModal.jsx": ["web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/channels/modals/ColumnSelectorModal.jsx": ["web/classic/src/components/table/channels/ChannelsColumnDefs.jsx"],
    "web/classic/src/components/table/channels/modals/EditChannelModal.jsx": ["web/classic/src/components/common/modals/SecureVerificationModal.jsx", "web/classic/src/components/common/ui/ChannelKeyDisplay.jsx", "web/classic/src/components/common/ui/JSONEditor.jsx", "web/classic/src/components/table/channels/modals/ModelSelectModal.jsx", "web/classic/src/components/table/channels/modals/OllamaModelModal.jsx", "web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "web/classic/src/components/table/channels/modals/SingleModelSelectModal.jsx", "web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js", "web/classic/src/components/table/channels/modals/StatusCodeRiskGuardModal.jsx", "web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/helpers/token.js", "web/classic/src/hooks/common/useIsMobile.js", "web/classic/src/hooks/common/useSecureVerification.jsx", "web/classic/src/services/secureVerification.js"],
    "web/classic/src/components/table/channels/modals/EditTagModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/channels/modals/ModelSelectModal.jsx": ["web/classic/src/helpers/render.jsx", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/channels/modals/ModelTestModal.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/channels/modals/MultiKeyManageModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/channels/modals/OllamaModelModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx": ["web/classic/src/constants/channel-affinity-template.constants.js", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/channels/modals/SingleModelSelectModal.jsx": ["web/classic/src/helpers/render.jsx", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/channels/modals/StatusCodeRiskGuardModal.jsx": ["web/classic/src/components/common/modals/RiskAcknowledgementModal.jsx", "web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js"],
    "web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js": [],
    "web/classic/src/components/table/mj-logs/MjLogsActions.jsx": ["web/classic/src/components/common/ui/CompactModeToggle.jsx", "web/classic/src/hooks/common/useMinimumLoadingTime.js"],
    "web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx": [],
    "web/classic/src/components/table/mj-logs/MjLogsFilters.jsx": ["web/classic/src/constants/console.constants.js"],
    "web/classic/src/components/table/mj-logs/MjLogsTable.jsx": ["web/classic/src/components/common/ui/CardTable.jsx", "web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx"],
    "web/classic/src/components/table/mj-logs/index.jsx": ["web/classic/src/components/common/ui/CardPro.jsx", "web/classic/src/components/table/mj-logs/MjLogsActions.jsx", "web/classic/src/components/table/mj-logs/MjLogsFilters.jsx", "web/classic/src/components/table/mj-logs/MjLogsTable.jsx", "web/classic/src/components/table/mj-logs/modals/ColumnSelectorModal.jsx", "web/classic/src/components/table/mj-logs/modals/ContentModal.jsx", "web/classic/src/helpers/utils.jsx", "web/classic/src/hooks/common/useIsMobile.js", "web/classic/src/hooks/mj-logs/useMjLogsData.js"],
    "web/classic/src/components/table/mj-logs/modals/ColumnSelectorModal.jsx": ["web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx"],
    "web/classic/src/components/table/mj-logs/modals/ContentModal.jsx": [],
    "web/classic/src/components/table/model-deployments/DeploymentsActions.jsx": ["web/classic/src/components/common/ui/CompactModeToggle.jsx"],
    "web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-deployments/DeploymentsFilters.jsx": [],
    "web/classic/src/components/table/model-deployments/DeploymentsTable.jsx": ["web/classic/src/components/common/ui/CardTable.jsx", "web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "web/classic/src/components/table/model-deployments/modals/ConfirmationDialog.jsx", "web/classic/src/components/table/model-deployments/modals/ExtendDurationModal.jsx", "web/classic/src/components/table/model-deployments/modals/UpdateConfigModal.jsx", "web/classic/src/components/table/model-deployments/modals/ViewDetailsModal.jsx", "web/classic/src/components/table/model-deployments/modals/ViewLogsModal.jsx"],
    "web/classic/src/components/table/model-deployments/index.jsx": ["web/classic/src/components/common/ui/CardPro.jsx", "web/classic/src/components/table/model-deployments/DeploymentsActions.jsx", "web/classic/src/components/table/model-deployments/DeploymentsFilters.jsx", "web/classic/src/components/table/model-deployments/DeploymentsTable.jsx", "web/classic/src/components/table/model-deployments/modals/ColumnSelectorModal.jsx", "web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx", "web/classic/src/components/table/model-deployments/modals/EditDeploymentModal.jsx", "web/classic/src/helpers/utils.jsx", "web/classic/src/hooks/common/useIsMobile.js", "web/classic/src/hooks/model-deployments/useDeploymentsData.jsx"],
    "web/classic/src/components/table/model-deployments/modals/ColumnSelectorModal.jsx": [],
    "web/classic/src/components/table/model-deployments/modals/ConfirmationDialog.jsx": [],
    "web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-deployments/modals/EditDeploymentModal.jsx": ["web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/model-deployments/modals/ExtendDurationModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-deployments/modals/UpdateConfigModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-deployments/modals/ViewDetailsModal.jsx": ["web/classic/src/helpers/index.js"],
}

def complexity(lines, func_count):
    if lines < 50: return 'simple'
    if lines < 200: return 'moderate'
    return 'complex'

nodes = []
edges = []

# File metadata with semantic summaries
file_meta = {
    "web/classic/src/components/table/channels/ChannelsTabs.jsx": {
        "summary": "渠道管理页面的类型切换标签组件，根据可用的渠道类型动态渲染标签页，支持类型筛选和分页重置。",
        "tags": ["channel-management", "tabs", "filtering", "ui-component"],
    },
    "web/classic/src/components/table/channels/index.jsx": {
        "summary": "渠道管理页面的主入口组件，组合渠道表格、筛选器、操作栏和所有弹窗模态框，提供完整的渠道 CRUD 管理界面。",
        "tags": ["channel-management", "entry-point", "table-page", "crud"],
    },
    "web/classic/src/components/table/channels/modals/BatchTagModal.jsx": {
        "summary": "批量设置渠道标签的模态框组件，支持对选中渠道进行统一的标签赋值操作。",
        "tags": ["channel-management", "modal", "batch-operation", "tagging"],
    },
    "web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx": {
        "summary": "渠道上游模型更新模态框，提供双面板界面用于选择要从渠道中添加或移除的模型，支持关键字搜索和部分提交确认。",
        "tags": ["channel-management", "modal", "model-management", "upstream-update"],
    },
    "web/classic/src/components/table/channels/modals/CodexUsageModal.jsx": {
        "summary": "Codex 渠道用量统计模态框，展示账户信息、速率限制窗口、用量进度条等详细的 Codex API 使用情况，支持移动端自适应布局。",
        "tags": ["channel-management", "modal", "codex", "usage-statistics", "rate-limit"],
    },
    "web/classic/src/components/table/channels/modals/ColumnSelectorModal.jsx": {
        "summary": "渠道表格列选择器模态框，允许用户自定义显示或隐藏表格列，配置持久化到本地存储。",
        "tags": ["channel-management", "modal", "column-selector", "table-config"],
    },
    "web/classic/src/components/table/channels/modals/EditChannelModal.jsx": {
        "summary": "渠道编辑主模态框（近 4000 行业务最复杂的组件），涵盖渠道基本信息配置、模型映射管理、密钥管理、参数覆写、状态码风控、计费设置等完整渠道配置功能。",
        "tags": ["channel-management", "modal", "configuration", "complex-component", "crud"],
    },
    "web/classic/src/components/table/channels/modals/EditTagModal.jsx": {
        "summary": "编辑渠道标签的模态框组件，提供标签的增删改功能，支持标签的颜色、名称等属性编辑。",
        "tags": ["channel-management", "modal", "tag-management", "crud"],
    },
    "web/classic/src/components/table/channels/modals/ModelSelectModal.jsx": {
        "summary": "模型选择模态框，展示可用模型列表供用户选择，支持搜索、分页和按渠道类型筛选模型。",
        "tags": ["channel-management", "modal", "model-selection", "search"],
    },
    "web/classic/src/components/table/channels/modals/ModelTestModal.jsx": {
        "summary": "模型测试模态框，允许用户在编辑渠道时对所选模型发起测试请求，实时验证模型可用性和响应。",
        "tags": ["channel-management", "modal", "model-testing", "validation"],
    },
    "web/classic/src/components/table/channels/modals/MultiKeyManageModal.jsx": {
        "summary": "多渠道密钥管理模态框，支持为单个渠道配置多组 API 密钥，提供密钥的轮询、优先级设置和负载均衡管理。",
        "tags": ["channel-management", "modal", "key-management", "multi-key"],
    },
    "web/classic/src/components/table/channels/modals/OllamaModelModal.jsx": {
        "summary": "Ollama 模型获取模态框，从 Ollama 服务端拉取可用模型列表，支持自定义 Base URL、模型解析和 JSON 格式化导入。",
        "tags": ["channel-management", "modal", "ollama", "model-fetching"],
    },
    "web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx": {
        "summary": "参数覆写编辑器模态框（3500+ 行业务最复杂的编辑器组件），提供可视化规则编辑器，支持路径匹配、请求头透传、响应错误替换、对象修剪、同步目标等操作的条件化配置。",
        "tags": ["channel-management", "modal", "parameter-override", "rule-editor", "complex-component"],
    },
    "web/classic/src/components/table/channels/modals/SingleModelSelectModal.jsx": {
        "summary": "单选模型模态框，简化版的模型选择器，用于仅需选择单个模型的场景，支持搜索和分页。",
        "tags": ["channel-management", "modal", "model-selection", "single-select"],
    },
    "web/classic/src/components/table/channels/modals/StatusCodeRiskGuardModal.jsx": {
        "summary": "状态码风控确认模态框的入口组件，包装 RiskAcknowledgementModal 并集成 statusCodeRiskGuard 校验逻辑，在启用高危状态码重定向规则前进行风险确认。",
        "tags": ["channel-management", "modal", "risk-guard", "status-code"],
    },
    "web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js": {
        "summary": "状态码风控校验工具模块，提供高危状态码重定向规则的解析、校验和风险检测函数，导出常量配置和多个校验函数供 StatusCodeRiskGuardModal 使用。",
        "tags": ["channel-management", "utility", "validation", "risk-detection", "status-code"],
    },
    "web/classic/src/components/table/mj-logs/MjLogsActions.jsx": {
        "summary": "Midjourney 日志页面的操作栏组件，提供刷新、紧凑模式切换等操作按钮。",
        "tags": ["mj-logs", "actions", "toolbar", "ui-component"],
    },
    "web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx": {
        "summary": "Midjourney 日志表格的列定义模块，导出 getMjLogsColumns 函数，定义类型、状态码、时间戳、耗时等列的渲染逻辑。",
        "tags": ["mj-logs", "column-definitions", "table-config", "rendering"],
    },
    "web/classic/src/components/table/mj-logs/MjLogsFilters.jsx": {
        "summary": "Midjourney 日志页面的筛选器组件，提供日期范围、状态等筛选条件。",
        "tags": ["mj-logs", "filters", "date-range", "ui-component"],
    },
    "web/classic/src/components/table/mj-logs/MjLogsTable.jsx": {
        "summary": "Midjourney 日志表格组件，渲染任务日志数据，支持紧凑模式和列自定义显示。",
        "tags": ["mj-logs", "table", "data-display", "ui-component"],
    },
    "web/classic/src/components/table/mj-logs/index.jsx": {
        "summary": "Midjourney 日志页面的主入口组件，组合日志表格、筛选器、操作栏和弹窗，提供完整的日志查看界面。",
        "tags": ["mj-logs", "entry-point", "table-page", "log-viewer"],
    },
    "web/classic/src/components/table/mj-logs/modals/ColumnSelectorModal.jsx": {
        "summary": "Midjourney 日志表格的列选择器模态框，允许自定义显示列配置。",
        "tags": ["mj-logs", "modal", "column-selector", "table-config"],
    },
    "web/classic/src/components/table/mj-logs/modals/ContentModal.jsx": {
        "summary": "Midjourney 日志内容详情模态框，展示单条日志记录的完整内容信息。",
        "tags": ["mj-logs", "modal", "content-viewer", "detail"],
    },
    "web/classic/src/components/table/model-deployments/DeploymentsActions.jsx": {
        "summary": "模型部署页面的操作栏组件，提供创建部署、刷新等操作入口。",
        "tags": ["model-deployments", "actions", "toolbar", "ui-component"],
    },
    "web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx": {
        "summary": "模型部署表格的列定义模块，导出 getDeploymentsColumns 函数，定义状态、资源配置、实例数、剩余时间等列的渲染逻辑。",
        "tags": ["model-deployments", "column-definitions", "table-config", "rendering"],
    },
    "web/classic/src/components/table/model-deployments/DeploymentsFilters.jsx": {
        "summary": "模型部署页面的筛选器组件，提供按状态、名称等条件筛选部署记录。",
        "tags": ["model-deployments", "filters", "ui-component"],
    },
    "web/classic/src/components/table/model-deployments/DeploymentsTable.jsx": {
        "summary": "模型部署表格组件，渲染部署记录列表，集成操作按钮（查看详情、编辑、延期、更新配置等）和确认对话框。",
        "tags": ["model-deployments", "table", "data-display", "ui-component"],
    },
    "web/classic/src/components/table/model-deployments/index.jsx": {
        "summary": "模型部署页面的主入口组件，组合部署表格、筛选器、操作栏和所有弹窗，提供完整的部署管理界面。",
        "tags": ["model-deployments", "entry-point", "table-page", "deployment-management"],
    },
    "web/classic/src/components/table/model-deployments/modals/ColumnSelectorModal.jsx": {
        "summary": "模型部署表格的列选择器模态框，允许用户自定义表格列的显示和隐藏。",
        "tags": ["model-deployments", "modal", "column-selector", "table-config"],
    },
    "web/classic/src/components/table/model-deployments/modals/ConfirmationDialog.jsx": {
        "summary": "通用确认对话框组件，用于部署相关操作（如停止、重启）的危险操作二次确认。",
        "tags": ["model-deployments", "modal", "confirmation", "dialog"],
    },
    "web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx": {
        "summary": "创建模型部署模态框（1500+ 行），提供完整的部署配置表单，包括容器镜像、资源配置、环境变量、端口映射、健康检查、自动扩缩容等 Kubernetes 部署参数。",
        "tags": ["model-deployments", "modal", "create", "deployment-config", "complex-component"],
    },
    "web/classic/src/components/table/model-deployments/modals/EditDeploymentModal.jsx": {
        "summary": "编辑模型部署模态框，允许修改已有部署的基本信息（名称、描述等）。",
        "tags": ["model-deployments", "modal", "edit", "deployment-management"],
    },
    "web/classic/src/components/table/model-deployments/modals/ExtendDurationModal.jsx": {
        "summary": "延长部署时长模态框，允许用户为模型部署延长运行时间，支持按小时/天设置延长期限。",
        "tags": ["model-deployments", "modal", "duration-extension", "time-management"],
    },
    "web/classic/src/components/table/model-deployments/modals/UpdateConfigModal.jsx": {
        "summary": "更新部署配置模态框，提供环境变量、资源限制等运行时配置的热更新功能。",
        "tags": ["model-deployments", "modal", "config-update", "runtime-config"],
    },
    "web/classic/src/components/table/model-deployments/modals/ViewDetailsModal.jsx": {
        "summary": "查看部署详情模态框，展示部署的完整配置信息、运行状态、资源使用情况和事件日志。",
        "tags": ["model-deployments", "modal", "detail-view", "monitoring"],
    },
}

# Build file nodes
for r in ext['results']:
    path = r['path']
    meta = file_meta.get(path, {})
    node = {
        "id": f"file:{path}",
        "type": "file",
        "name": path.split('/')[-1],
        "filePath": path,
        "summary": meta.get("summary", f"React component file: {path.split('/')[-1]}"),
        "tags": meta.get("tags", ["react-component", "ui"]),
        "complexity": complexity(r['totalLines'], r['metrics']['functionCount']),
    }
    nodes.append(node)

# --- Function nodes ---

# Helper to add function node + contains edge
def add_func(path, name, start, end, summary, tags, complexity_override=None):
    sz = end - start + 1
    if complexity_override:
        comp = complexity_override
    elif sz < 30:
        comp = 'simple'
    elif sz < 200:
        comp = 'moderate'
    else:
        comp = 'complex'
    nodes.append({
        "id": f"function:{path}:{name}",
        "type": "function",
        "name": name,
        "filePath": path,
        "lineRange": [start, end],
        "summary": summary,
        "tags": tags,
        "complexity": comp,
    })
    edges.append({
        "source": f"file:{path}",
        "target": f"function:{path}:{name}",
        "type": "contains",
        "direction": "forward",
        "weight": 1.0,
    })

# ChannelsTabs.jsx
add_func("web/classic/src/components/table/channels/ChannelsTabs.jsx", "ChannelsTabs", 25, 95,
    "渠道类型切换标签组件，根据可用渠道类型动态渲染标签页，处理标签切换时分页重置和渠道数据重新加载。",
    ["channel-management", "tabs", "filtering", "ui-component"])

# channels/index.jsx
add_func("web/classic/src/components/table/channels/index.jsx", "ChannelsPage", 39, 114,
    "渠道管理页面主组件，集成渠道表格、筛选器、操作栏及所有弹窗，协调各子组件间的状态管理和数据流。",
    ["channel-management", "entry-point", "table-page", "state-management"])

# BatchTagModal.jsx
add_func("web/classic/src/components/table/channels/modals/BatchTagModal.jsx", "BatchTagModal", 23, 61,
    "批量标签设置模态框，对选中的多个渠道统一设置标签值。",
    ["channel-management", "modal", "batch-operation", "tagging"])

# ChannelUpstreamUpdateModal.jsx
add_func("web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx", "filterByKeyword", 44, 54,
    "根据关键字过滤模型列表的工具函数，支持大小写不敏感的模糊匹配。",
    ["utility", "filtering", "keyword-search"])
add_func("web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx", "ChannelUpstreamUpdateModal", 56, 311,
    "渠道上游模型更新模态框，双面板 UI 支持添加/移除模型，含关键字搜索、全选切换和部分提交确认机制。",
    ["channel-management", "modal", "model-management", "upstream-update"])

# CodexUsageModal.jsx
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "resolveRateLimitWindows", 66, 111,
    "解析和聚合 Codex API 速率限制窗口数据，按窗口持续时间进行分类。",
    ["codex", "rate-limit", "data-processing"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "formatDurationSeconds", 113, 124,
    "将秒数格式化为可读的时长字符串（天/时/分/秒）。",
    ["utility", "formatting", "time"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "getCodexUsageModalLayout", 144, 173,
    "根据视口宽度自适应确定 Codex 用量模态框的布局尺寸（居中或全屏）。",
    ["codex", "layout", "responsive"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "formatAccountTypeLabel", 175, 192,
    "将账户类型枚举值格式化为中文显示标签。",
    ["utility", "formatting", "localization"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "getAccountTypeTagColor", 194, 210,
    "根据账户类型返回对应的标签颜色，用于视觉区分不同账户等级。",
    ["utility", "styling", "color-mapping"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "resolveUsageStatusTag", 212, 221,
    "根据用量百分比解析对应的状态标签（正常/警告/超限）。",
    ["codex", "usage-status", "tag"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "AccountInfoValue", 223, 249,
    "账户信息展示子组件，统一渲染账户详情的键值对。",
    ["codex", "ui-component", "account-info"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "RateLimitWindowCard", 251, 300,
    "速率限制窗口卡片子组件，展示单个时间窗口内的请求限制、已用和剩余额度及进度条。",
    ["codex", "ui-component", "rate-limit", "progress"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "RateLimitWindowGrid", 302, 319,
    "速率限制窗口网格布局子组件，响应式排列多个 RateLimitWindowCard。",
    ["codex", "ui-component", "grid-layout", "responsive"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "RateLimitGroupSection", 321, 369,
    "速率限制分组区域子组件，按窗口类型分组展示速率限制信息。",
    ["codex", "ui-component", "rate-limit", "grouping"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "CodexUsageView", 371, 559,
    "Codex 用量详情视图组件，聚合展示账户信息、速率限制窗口和用量统计。",
    ["codex", "ui-component", "usage-view", "dashboard"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "CodexUsageLoader", 561, 645,
    "Codex 用量加载器组件，管理数据加载状态（加载中/成功/失败），获取数据后渲染 CodexUsageView。",
    ["codex", "ui-component", "loader", "data-fetching"])
add_func("web/classic/src/components/table/channels/modals/CodexUsageModal.jsx", "openCodexUsageModal", 647, 673,
    "导出函数，以编程方式打开 Codex 用量模态框，接收渠道数据和回调参数。",
    ["codex", "modal", "exported-function", "api"])

# ColumnSelectorModal.jsx (channels)
add_func("web/classic/src/components/table/channels/modals/ColumnSelectorModal.jsx", "ColumnSelectorModal", 24, 126,
    "渠道表格列选择器，允许用户勾选/取消表格列，配置持久化到本地存储。",
    ["channel-management", "modal", "column-selector", "table-config"])

# EditChannelModal.jsx
add_func("web/classic/src/components/table/channels/modals/EditChannelModal.jsx", "type2secretPrompt", 136, 160,
    "根据渠道类型生成对应的密钥输入提示文案，引导用户正确填写 API 密钥。",
    ["channel-management", "utility", "key-prompt", "localization"])
add_func("web/classic/src/components/table/channels/modals/EditChannelModal.jsx", "EditChannelModal", 162, 3925,
    "渠道编辑核心模态框（项目中最复杂的单文件组件之一），涵盖渠道基本信息、模型映射、多密钥管理、参数覆写、状态码风控、计费模型等完整的渠道配置功能。",
    ["channel-management", "modal", "configuration", "complex-component", "crud"])

# EditTagModal.jsx
add_func("web/classic/src/components/table/channels/modals/EditTagModal.jsx", "EditTagModal", 59, 752,
    "渠道标签编辑模态框，支持标签的增删改操作，包括名称、颜色、描述等属性的完整编辑功能。",
    ["channel-management", "modal", "tag-management", "crud"])

# ModelSelectModal.jsx
add_func("web/classic/src/components/table/channels/modals/ModelSelectModal.jsx", "ModelSelectModal", 41, 466,
    "模型选择模态框，展示可用模型列表，支持关键字搜索、渠道类型筛选和分页加载。",
    ["channel-management", "modal", "model-selection", "search", "pagination"])

# ModelTestModal.jsx
add_func("web/classic/src/components/table/channels/modals/ModelTestModal.jsx", "ModelTestModal", 37, 394,
    "模型测试模态框，发起测试请求验证模型可用性，实时展示请求/响应和耗时统计。",
    ["channel-management", "modal", "model-testing", "validation", "debugging"])

# MultiKeyManageModal.jsx
add_func("web/classic/src/components/table/channels/modals/MultiKeyManageModal.jsx", "MultiKeyManageModal", 53, 740,
    "多渠道密钥管理模态框，支持为单个渠道配置多组 API 密钥，提供密钥轮询策略和优先级设置。",
    ["channel-management", "modal", "key-management", "multi-key", "load-balancing"])

# OllamaModelModal.jsx
add_func("web/classic/src/components/table/channels/modals/OllamaModelModal.jsx", "parseMaybeJSON", 58, 69,
    "尝试将字符串解析为 JSON 对象，用于处理 Ollama 接口返回的混合格式数据。",
    ["utility", "json-parsing", "ollama"])
add_func("web/classic/src/components/table/channels/modals/OllamaModelModal.jsx", "resolveOllamaBaseUrl", 71, 99,
    "解析和规范化 Ollama 服务的 Base URL，处理各种输入格式并去除尾部斜杠。",
    ["utility", "url-resolution", "ollama"])
add_func("web/classic/src/components/table/channels/modals/OllamaModelModal.jsx", "normalizeModels", 101, 160,
    "将 Ollama 接口返回的原始模型数据标准化为统一的模型名称列表，去重并排序。",
    ["utility", "data-normalization", "ollama", "model-list"])
add_func("web/classic/src/components/table/channels/modals/OllamaModelModal.jsx", "OllamaModelModal", 162, 776,
    "Ollama 模型获取模态框，从指定 Ollama 服务端拉取可用模型列表，支持自定义 Base URL 和 JSON 格式化展示。",
    ["channel-management", "modal", "ollama", "model-fetching"])

# ParamOverrideEditorModal.jsx
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "getModeValueLabel", 216, 231,
    "根据操作模式返回对应的值输入标签文案（如替换内容、修剪键列表等）。",
    ["parameter-override", "utility", "label", "localization"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "getModeValuePlaceholder", 244, 271,
    "根据操作模式返回对应的输入框占位提示文本。",
    ["parameter-override", "utility", "placeholder", "localization"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "parsePassHeaderNames", 517, 542,
    "解析透传请求头名称配置，支持逗号分隔和数组两种输入格式。",
    ["parameter-override", "parsing", "header-passthrough"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "parseReturnErrorDraft", 544, 589,
    "解析响应错误替换的草稿数据，将 UI 编辑器的中间状态转换为标准化的错误替换规则。",
    ["parameter-override", "parsing", "error-replacement"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "buildReturnErrorValueText", 591, 613,
    "将响应错误替换规则序列化为可读的文本描述，用于摘要展示。",
    ["parameter-override", "serialization", "text-display"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "parsePruneObjectsDraft", 624, 714,
    "解析对象修剪的草稿数据，将前端编辑器的修剪规则转换为后端可用的标准化配置。",
    ["parameter-override", "parsing", "object-pruning"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "buildPruneObjectsValueText", 716, 761,
    "将对象修剪规则序列化为可读摘要文本。",
    ["parameter-override", "serialization", "text-display"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "parseSyncTargetSpec", 763, 774,
    "解析同步目标配置，验证路径格式的合法性。",
    ["parameter-override", "parsing", "sync-target"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "normalizeOperation", 794, 807,
    "标准化单条操作规则的数据结构，补全缺失字段并设置默认值。",
    ["parameter-override", "data-normalization", "operation"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "reorderOperations", 811, 841,
    "重新排序操作规则列表，移动指定规则到新位置，用于拖拽排序功能。",
    ["parameter-override", "reordering", "drag-and-drop"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "getOperationSummary", 843, 855,
    "生成单条操作规则的简短摘要文本，用于规则列表中的预览展示。",
    ["parameter-override", "summary", "text-display"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "parseInitialState", 866, 932,
    "解析后端保存的参数覆写规则 JSON，将其转换为编辑器可用的初始状态（含草稿和校验状态）。",
    ["parameter-override", "parsing", "state-initialization"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "isOperationBlank", 934, 952,
    "检查单条操作规则是否为空（所有关键字段均未填写），用于过滤无效规则。",
    ["parameter-override", "validation", "blank-check"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "buildConditionPayload", 954, 965,
    "构建条件规则的数据载荷，将编辑器状态序列化为 API 请求格式。",
    ["parameter-override", "serialization", "api-payload"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "validateOperations", 967, 1066,
    "校验所有操作规则的完整性和合法性，返回错误列表供 UI 展示。",
    ["parameter-override", "validation", "error-checking"])
add_func("web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx", "ParamOverrideEditorModal", 1068, 3509,
    "参数覆写编辑器核心模态框（项目中最复杂的编辑器组件），提供可视化规则编辑器，支持路径匹配、请求头透传、响应错误替换、对象修剪、同步目标等多种操作的条件化配置，含拖拽排序和实时校验。",
    ["parameter-override", "modal", "rule-editor", "complex-component", "visual-editor"])

# SingleModelSelectModal.jsx
add_func("web/classic/src/components/table/channels/modals/SingleModelSelectModal.jsx", "SingleModelSelectModal", 38, 193,
    "单选模型模态框，简化的模型选择器，适用于仅需选择单个模型的场景。",
    ["channel-management", "modal", "model-selection", "single-select"])

# statusCodeRiskGuard.js (ALL functions exported, ALL significant)
add_func("web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js", "parseStatusCodeKey", 21, 30,
    "解析和校验状态码键值，确保格式为有效的 3 位 HTTP 状态码。",
    ["validation", "status-code", "parsing", "risk-guard"])
add_func("web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js", "parseStatusCodeMappingTarget", 32, 45,
    "解析状态码映射目标值，支持数字和字符串格式，验证范围为 100-599。",
    ["validation", "status-code", "parsing", "risk-guard"])
add_func("web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js", "collectInvalidStatusCodeEntries", 47, 76,
    "收集状态码映射中的无效条目（非法状态码或非法目标），返回错误列表。",
    ["validation", "status-code", "error-collection", "risk-guard"])
add_func("web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js", "collectDisallowedStatusCodeRedirects", 78, 114,
    "检测状态码映射中不允许的重定向规则（如 504/524 重定向到非 5xx 状态码），返回风险条目。",
    ["validation", "status-code", "redirect-detection", "risk-guard"])
add_func("web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js", "collectNewDisallowedStatusCodeRedirects", 116, 132,
    "比较新旧状态码映射，检测新增的不允许重定向规则。",
    ["validation", "status-code", "diff-detection", "risk-guard"])

# MjLogsActions.jsx
add_func("web/classic/src/components/table/mj-logs/MjLogsActions.jsx", "MjLogsActions", 28, 67,
    "Midjourney 日志操作栏组件，提供刷新按钮和紧凑模式切换。",
    ["mj-logs", "actions", "toolbar", "ui-component"])

# MjLogsColumnDefs.jsx
add_func("web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx", "renderType", 69, 194,
    "渲染 Midjourney 任务类型列，将类型码映射为中文标签并附加颜色标识。",
    ["mj-logs", "column-renderer", "type-mapping", "localization"])
add_func("web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx", "renderCode", 196, 233,
    "渲染 Midjourney 状态码列，将状态码映射为对应的中文状态描述和颜色。",
    ["mj-logs", "column-renderer", "status-code", "localization"])
add_func("web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx", "renderStatus", 235, 288,
    "渲染 Midjourney 任务执行状态列，支持进度条和多种状态标签。",
    ["mj-logs", "column-renderer", "status-display", "progress"])
add_func("web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx", "renderTimestamp", 290, 300,
    "渲染时间戳列，将 Unix 时间戳格式化为可读的日期时间字符串。",
    ["mj-logs", "column-renderer", "timestamp", "formatting"])
add_func("web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx", "renderDuration", 302, 316,
    "渲染任务耗时列，将毫秒数格式化为可读的时长字符串。",
    ["mj-logs", "column-renderer", "duration", "formatting"])
add_func("web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx", "getMjLogsColumns", 318, 511,
    "导出函数，构建 Midjourney 日志表格的完整列定义数组，组合各列的渲染器、筛选器和排序配置。",
    ["mj-logs", "column-definitions", "exported-function", "table-config"])

# MjLogsFilters.jsx
add_func("web/classic/src/components/table/mj-logs/MjLogsFilters.jsx", "MjLogsFilters", 26, 128,
    "Midjourney 日志筛选器组件，提供日期范围预设、类型、状态等多条件筛选。",
    ["mj-logs", "filters", "date-range", "ui-component"])

# MjLogsTable.jsx
add_func("web/classic/src/components/table/mj-logs/MjLogsTable.jsx", "MjLogsTable", 29, 106,
    "Midjourney 日志数据表格组件，集成列定义和紧凑模式，支持内容点击查看详情。",
    ["mj-logs", "table", "data-display", "ui-component"])

# mj-logs/index.jsx
add_func("web/classic/src/components/table/mj-logs/index.jsx", "MjLogsPage", 32, 63,
    "Midjourney 日志页面主组件，组合表格、筛选器和所有弹窗，管理页面级状态和数据流。",
    ["mj-logs", "entry-point", "table-page", "log-viewer"])

# mj-logs ColumnSelectorModal
add_func("web/classic/src/components/table/mj-logs/modals/ColumnSelectorModal.jsx", "ColumnSelectorModal", 24, 107,
    "Midjourney 日志表格列选择器，允许用户自定义显示/隐藏列。",
    ["mj-logs", "modal", "column-selector", "table-config"])

# ContentModal.jsx
add_func("web/classic/src/components/table/mj-logs/modals/ContentModal.jsx", "ContentModal", 23, 53,
    "Midjourney 日志内容详情模态框，展示单条日志的完整 JSON 内容。",
    ["mj-logs", "modal", "content-viewer", "detail"])

# DeploymentsActions.jsx
add_func("web/classic/src/components/table/model-deployments/DeploymentsActions.jsx", "DeploymentsActions", 24, 107,
    "模型部署操作栏组件，提供创建部署入口和紧凑模式切换。",
    ["model-deployments", "actions", "toolbar", "ui-component"])

# DeploymentsColumnDefs.jsx
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "parsePercentValue", 107, 117,
    "解析百分比字符串或数值，提取数值部分用于进度计算。",
    ["model-deployments", "utility", "parsing", "percentage"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "formatRemainingMinutes", 124, 145,
    "将剩余分钟数格式化为可读的时长字符串（天/时/分），用于部署到期倒计时显示。",
    ["model-deployments", "utility", "formatting", "time", "countdown"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "getRemainingTheme", 147, 177,
    "根据剩余时间和部署状态返回对应的视觉主题色（正常/警告/危险/已过期）。",
    ["model-deployments", "utility", "theme", "status-indicator"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "renderStatus", 179, 197,
    "渲染部署状态列，将状态码映射为带颜色的状态标签。",
    ["model-deployments", "column-renderer", "status-display", "tag"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "ContainerNameCell", 200, 226,
    "渲染容器名称列，解析容器镜像 URL 提取镜像名和标签，支持点击复制。",
    ["model-deployments", "column-renderer", "container-info", "image-parsing"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "renderResourceConfig", 229, 256,
    "渲染资源配置列，格式化展示 CPU/内存/GPU 的请求和限制值。",
    ["model-deployments", "column-renderer", "resource-config", "formatting"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "renderInstanceCount", 259, 269,
    "渲染实例数列，展示当前运行实例与总实例的比例。",
    ["model-deployments", "column-renderer", "instance-count"])
add_func("web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx", "getDeploymentsColumns", 272, 702,
    "导出函数，构建模型部署表格的完整列定义数组，组合状态、容器、资源、实例、剩余时间等列。",
    ["model-deployments", "column-definitions", "exported-function", "table-config"])

# DeploymentsFilters.jsx
add_func("web/classic/src/components/table/model-deployments/DeploymentsFilters.jsx", "DeploymentsFilters", 24, 128,
    "模型部署筛选器组件，提供按状态、名称等条件筛选部署记录。",
    ["model-deployments", "filters", "ui-component"])

# DeploymentsTable.jsx
add_func("web/classic/src/components/table/model-deployments/DeploymentsTable.jsx", "DeploymentsTable", 36, 245,
    "模型部署数据表格组件，集成列定义、紧凑模式，每行提供查看详情、编辑、延期、更新配置等操作入口。",
    ["model-deployments", "table", "data-display", "action-buttons"])

# model-deployments/index.jsx
add_func("web/classic/src/components/table/model-deployments/index.jsx", "DeploymentsPage", 32, 150,
    "模型部署管理页面主组件，组合表格、筛选器、操作栏和所有弹窗，管理部署的完整生命周期。",
    ["model-deployments", "entry-point", "table-page", "deployment-management"])

# ColumnSelectorModal (deployments)
add_func("web/classic/src/components/table/model-deployments/modals/ColumnSelectorModal.jsx", "ColumnSelectorModal", 23, 125,
    "模型部署表格列选择器，允许用户自定义列的显示和隐藏。",
    ["model-deployments", "modal", "column-selector", "table-config"])

# ConfirmationDialog.jsx
add_func("web/classic/src/components/table/model-deployments/modals/ConfirmationDialog.jsx", "ConfirmationDialog", 25, 97,
    "通用确认对话框，用于部署停止、重启等危险操作的二次确认，支持自定义标题和确认文案。",
    ["model-deployments", "modal", "confirmation", "dialog"])

# CreateDeploymentModal.jsx
add_func("web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx", "generateRandomKey", 57, 68,
    "生成随机密钥字符串，用于部署的环境变量或访问令牌。",
    ["model-deployments", "utility", "random-key", "security"])
add_func("web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx", "CreateDeploymentModal", 70, 1509,
    "创建模型部署核心模态框，提供完整的 K8s 部署配置表单，包括容器镜像、资源限制、环境变量、端口映射、健康检查、扩缩容等全面参数配置。",
    ["model-deployments", "modal", "create", "deployment-config", "complex-component"])

# EditDeploymentModal.jsx
add_func("web/classic/src/components/table/model-deployments/modals/EditDeploymentModal.jsx", "EditDeploymentModal", 44, 239,
    "编辑模型部署模态框，允许修改部署名称和描述等基本信息。",
    ["model-deployments", "modal", "edit", "deployment-management"])

# ExtendDurationModal.jsx
add_func("web/classic/src/components/table/model-deployments/modals/ExtendDurationModal.jsx", "ExtendDurationModal", 44, 540,
    "延长部署时长模态框，支持按小时或天数延长运行时间，含费用预览和确认流程。",
    ["model-deployments", "modal", "duration-extension", "time-management"])

# UpdateConfigModal.jsx
add_func("web/classic/src/components/table/model-deployments/modals/UpdateConfigModal.jsx", "UpdateConfigModal", 51, 495,
    "更新部署配置模态框，支持环境变量、资源限制等运行时配置的热更新，含 JSON 编辑器。",
    ["model-deployments", "modal", "config-update", "runtime-config", "json-editor"])

# ViewDetailsModal.jsx
add_func("web/classic/src/components/table/model-deployments/modals/ViewDetailsModal.jsx", "ViewDetailsModal", 55, 599,
    "查看部署详情模态框，以标签页形式展示部署的配置详情、运行状态、事件日志和 YAML 导出。",
    ["model-deployments", "modal", "detail-view", "monitoring", "yaml-export"])

# --- EDGES ---

# 1. imports edges (from batchImportData)
import_count = 0
for file_path, imports in batchImportData.items():
    for imp in imports:
        edges.append({
            "source": f"file:{file_path}",
            "target": f"file:{imp}",
            "type": "imports",
            "direction": "forward",
            "weight": 0.7,
        })
        import_count += 1

print(f"Import edges created: {import_count}")

# 2. exports edges
exports_map = {
    "web/classic/src/components/table/channels/modals/CodexUsageModal.jsx": ["openCodexUsageModal"],
    "web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js": [
        "STATUS_CODE_RISK_I18N_KEYS", "STATUS_CODE_RISK_CHECKLIST_KEYS",
        "collectInvalidStatusCodeEntries", "collectDisallowedStatusCodeRedirects",
        "collectNewDisallowedStatusCodeRedirects"
    ],
    "web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx": ["getMjLogsColumns"],
    "web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx": ["getDeploymentsColumns"],
}
for file_path, exports in exports_map.items():
    for exp in exports:
        edges.append({
            "source": f"file:{file_path}",
            "target": f"function:{file_path}:{exp}",
            "type": "exports",
            "direction": "forward",
            "weight": 0.8,
        })

# 3. calls edges - cross-file calls inferred from callGraph + imports
# ChannelsPage calls hooks/utils functions from imported modules
edges.append({
    "source": "function:web/classic/src/components/table/channels/index.jsx:ChannelsPage",
    "target": "function:web/classic/src/hooks/channels/useChannelsData.jsx:useChannelsData",
    "type": "calls", "direction": "forward", "weight": 0.8,
})
edges.append({
    "source": "function:web/classic/src/components/table/channels/index.jsx:ChannelsPage",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})
edges.append({
    "source": "function:web/classic/src/components/table/channels/index.jsx:ChannelsPage",
    "target": "function:web/classic/src/helpers/utils.jsx:createCardProPagination",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# MjLogsPage calls hooks
edges.append({
    "source": "function:web/classic/src/components/table/mj-logs/index.jsx:MjLogsPage",
    "target": "function:web/classic/src/hooks/mj-logs/useMjLogsData.js:useMjLogsData",
    "type": "calls", "direction": "forward", "weight": 0.8,
})
edges.append({
    "source": "function:web/classic/src/components/table/mj-logs/index.jsx:MjLogsPage",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# DeploymentsPage calls hooks
edges.append({
    "source": "function:web/classic/src/components/table/model-deployments/index.jsx:DeploymentsPage",
    "target": "function:web/classic/src/hooks/model-deployments/useDeploymentsData.jsx:useDeploymentsData",
    "type": "calls", "direction": "forward", "weight": 0.8,
})
edges.append({
    "source": "function:web/classic/src/components/table/model-deployments/index.jsx:DeploymentsPage",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# ChannelUpstreamUpdateModal calls useIsMobile
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx:ChannelUpstreamUpdateModal",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# EditChannelModal uses secureVerification service
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/EditChannelModal.jsx:EditChannelModal",
    "target": "function:web/classic/src/hooks/common/useSecureVerification.jsx:useSecureVerification",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# SingleModelSelectModal calls useIsMobile
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/SingleModelSelectModal.jsx:SingleModelSelectModal",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# CodexUsageModal calls useIsMobile
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:CodexUsageView",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# EditDeploymentModal calls useIsMobile
edges.append({
    "source": "function:web/classic/src/components/table/model-deployments/modals/EditDeploymentModal.jsx:EditDeploymentModal",
    "target": "function:web/classic/src/hooks/common/useIsMobile.js:useIsMobile",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# MjLogsActions calls useMinimumLoadingTime
edges.append({
    "source": "function:web/classic/src/components/table/mj-logs/MjLogsActions.jsx:MjLogsActions",
    "target": "function:web/classic/src/hooks/common/useMinimumLoadingTime.js:useMinimumLoadingTime",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# 4. depends_on edges - for intra-batch component dependencies
# channels/index.jsx depends on its sub-components
for sub in ['ChannelsTabs', 'BatchTagModal', 'ChannelUpstreamUpdateModal', 'ColumnSelectorModal',
            'EditChannelModal', 'EditTagModal', 'ModelTestModal', 'MultiKeyManageModal']:
    edges.append({
        "source": "file:web/classic/src/components/table/channels/index.jsx",
        "target": "file:web/classic/src/components/table/channels/modals/{}.jsx".format(sub),
        "type": "depends_on", "direction": "forward", "weight": 0.6,
    })
# Also channels/index depends on ChannelsTabs (sibling)
edges.append({
    "source": "file:web/classic/src/components/table/channels/index.jsx",
    "target": "file:web/classic/src/components/table/channels/ChannelsTabs.jsx",
    "type": "depends_on", "direction": "forward", "weight": 0.6,
})

# EditChannelModal depends on its sub-modals
for sub in ['ModelSelectModal', 'OllamaModelModal', 'ParamOverrideEditorModal',
            'SingleModelSelectModal', 'statusCodeRiskGuard', 'StatusCodeRiskGuardModal']:
    edges.append({
        "source": "file:web/classic/src/components/table/channels/modals/EditChannelModal.jsx",
        "target": "file:web/classic/src/components/table/channels/modals/{}.jsx".format(sub),
        "type": "depends_on", "direction": "forward", "weight": 0.6,
    })

# StatusCodeRiskGuardModal depends on statusCodeRiskGuard
edges.append({
    "source": "file:web/classic/src/components/table/channels/modals/StatusCodeRiskGuardModal.jsx",
    "target": "file:web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js",
    "type": "depends_on", "direction": "forward", "weight": 0.6,
})

# mj-logs/index depends on its sub-components
for sub in ['MjLogsActions', 'MjLogsFilters', 'MjLogsTable', 'ColumnSelectorModal', 'ContentModal']:
    if sub in ['ColumnSelectorModal', 'ContentModal']:
        edges.append({
            "source": "file:web/classic/src/components/table/mj-logs/index.jsx",
            "target": "file:web/classic/src/components/table/mj-logs/modals/{}.jsx".format(sub),
            "type": "depends_on", "direction": "forward", "weight": 0.6,
        })
    else:
        edges.append({
            "source": "file:web/classic/src/components/table/mj-logs/index.jsx",
            "target": "file:web/classic/src/components/table/mj-logs/{}.jsx".format(sub),
            "type": "depends_on", "direction": "forward", "weight": 0.6,
        })

# MjLogsTable depends on MjLogsColumnDefs
edges.append({
    "source": "file:web/classic/src/components/table/mj-logs/MjLogsTable.jsx",
    "target": "file:web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx",
    "type": "depends_on", "direction": "forward", "weight": 0.6,
})

# mj-logs ColumnSelectorModal depends on MjLogsColumnDefs
edges.append({
    "source": "file:web/classic/src/components/table/mj-logs/modals/ColumnSelectorModal.jsx",
    "target": "file:web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx",
    "type": "depends_on", "direction": "forward", "weight": 0.6,
})

# channels ColumnSelectorModal depends on ChannelsColumnDefs
edges.append({
    "source": "file:web/classic/src/components/table/channels/modals/ColumnSelectorModal.jsx",
    "target": "file:web/classic/src/components/table/channels/ChannelsColumnDefs.jsx",
    "type": "depends_on", "direction": "forward", "weight": 0.6,
})

# model-deployments/index depends on its sub-components
for sub in ['DeploymentsActions', 'DeploymentsFilters', 'DeploymentsTable',
            'ColumnSelectorModal', 'CreateDeploymentModal', 'EditDeploymentModal']:
    if sub in ['ColumnSelectorModal', 'CreateDeploymentModal', 'EditDeploymentModal']:
        edges.append({
            "source": "file:web/classic/src/components/table/model-deployments/index.jsx",
            "target": "file:web/classic/src/components/table/model-deployments/modals/{}.jsx".format(sub),
            "type": "depends_on", "direction": "forward", "weight": 0.6,
        })
    else:
        edges.append({
            "source": "file:web/classic/src/components/table/model-deployments/index.jsx",
            "target": "file:web/classic/src/components/table/model-deployments/{}.jsx".format(sub),
            "type": "depends_on", "direction": "forward", "weight": 0.6,
        })

# DeploymentsTable depends on its sub-modals and column defs
for sub in ['ConfirmationDialog', 'ExtendDurationModal', 'UpdateConfigModal', 'ViewDetailsModal']:
    edges.append({
        "source": "file:web/classic/src/components/table/model-deployments/DeploymentsTable.jsx",
        "target": "file:web/classic/src/components/table/model-deployments/modals/{}.jsx".format(sub),
        "type": "depends_on", "direction": "forward", "weight": 0.6,
    })
edges.append({
    "source": "file:web/classic/src/components/table/model-deployments/DeploymentsTable.jsx",
    "target": "file:web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx",
    "type": "depends_on", "direction": "forward", "weight": 0.6,
})

# CreateDeploymentModal uses generateRandomKey
edges.append({
    "source": "function:web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx:CreateDeploymentModal",
    "target": "function:web/classic/src/components/table/model-deployments/modals/CreateDeploymentModal.jsx:generateRandomKey",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# EditChannelModal calls type2secretPrompt
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/EditChannelModal.jsx:EditChannelModal",
    "target": "function:web/classic/src/components/table/channels/modals/EditChannelModal.jsx:type2secretPrompt",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# ChannelUpstreamUpdateModal calls filterByKeyword
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx:ChannelUpstreamUpdateModal",
    "target": "function:web/classic/src/components/table/channels/modals/ChannelUpstreamUpdateModal.jsx:filterByKeyword",
    "type": "calls", "direction": "forward", "weight": 0.8,
})

# OllamaModelModal calls its helpers
for helper in ['parseMaybeJSON', 'resolveOllamaBaseUrl', 'normalizeModels']:
    edges.append({
        "source": "function:web/classic/src/components/table/channels/modals/OllamaModelModal.jsx:OllamaModelModal",
        "target": f"function:web/classic/src/components/table/channels/modals/OllamaModelModal.jsx:{helper}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# ParamOverrideEditorModal calls its helpers (key ones)
param_helpers = ['getModeValueLabel', 'getModeValuePlaceholder', 'parsePassHeaderNames',
                 'parseReturnErrorDraft', 'buildReturnErrorValueText', 'parsePruneObjectsDraft',
                 'buildPruneObjectsValueText', 'parseSyncTargetSpec', 'normalizeOperation',
                 'reorderOperations', 'getOperationSummary', 'parseInitialState',
                 'isOperationBlank', 'buildConditionPayload', 'validateOperations']
for helper in param_helpers:
    edges.append({
        "source": "function:web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx:ParamOverrideEditorModal",
        "target": f"function:web/classic/src/components/table/channels/modals/ParamOverrideEditorModal.jsx:{helper}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# CodexUsageModal internal calls
codex_helpers = ['resolveRateLimitWindows', 'formatDurationSeconds', 'getCodexUsageModalLayout',
                 'formatAccountTypeLabel', 'getAccountTypeTagColor', 'resolveUsageStatusTag']
for helper in codex_helpers:
    edges.append({
        "source": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:CodexUsageView",
        "target": f"function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:{helper}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# CodexUsageLoader calls openCodexUsageModal? No, openCodexUsageModal is the entry - it renders CodexUsageLoader
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:openCodexUsageModal",
    "target": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:CodexUsageLoader",
    "type": "calls", "direction": "forward", "weight": 0.8,
})
edges.append({
    "source": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:CodexUsageLoader",
    "target": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:CodexUsageView",
    "type": "calls", "direction": "forward", "weight": 0.8,
})
# CodexUsageView renders sub-components
for sub in ['AccountInfoValue', 'RateLimitWindowCard', 'RateLimitWindowGrid', 'RateLimitGroupSection']:
    edges.append({
        "source": "function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:CodexUsageView",
        "target": f"function:web/classic/src/components/table/channels/modals/CodexUsageModal.jsx:{sub}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# DeploymentsColumnDefs helpers called by getDeploymentsColumns
deploy_col_helpers = ['parsePercentValue', 'formatRemainingMinutes', 'getRemainingTheme',
                      'renderStatus', 'ContainerNameCell', 'renderResourceConfig', 'renderInstanceCount']
for helper in deploy_col_helpers:
    edges.append({
        "source": "function:web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx:getDeploymentsColumns",
        "target": f"function:web/classic/src/components/table/model-deployments/DeploymentsColumnDefs.jsx:{helper}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# MjLogsColumnDefs helpers called by getMjLogsColumns
mj_col_helpers = ['renderType', 'renderCode', 'renderStatus', 'renderTimestamp', 'renderDuration']
for helper in mj_col_helpers:
    edges.append({
        "source": "function:web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx:getMjLogsColumns",
        "target": f"function:web/classic/src/components/table/mj-logs/MjLogsColumnDefs.jsx:{helper}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# StatusCodeRiskGuardModal calls statusCodeRiskGuard functions
for func in ['collectInvalidStatusCodeEntries', 'collectDisallowedStatusCodeRedirects', 'collectNewDisallowedStatusCodeRedirects']:
    edges.append({
        "source": "file:web/classic/src/components/table/channels/modals/StatusCodeRiskGuardModal.jsx",
        "target": f"function:web/classic/src/components/table/channels/modals/statusCodeRiskGuard.js:{func}",
        "type": "calls", "direction": "forward", "weight": 0.8,
    })

# Write output
output = {"nodes": nodes, "edges": edges}

with open('/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-4.json', 'w') as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print(f"Total nodes: {len(nodes)}")
print(f"Total edges: {len(edges)}")
print(f"Import edges (from batchImportData): {import_count}")

# Verify import edge count matches sum of batchImportData lengths
expected_imports = sum(len(v) for v in batchImportData.values())
print(f"Expected import edges: {expected_imports}")
assert import_count == expected_imports, f"MISMATCH: {import_count} != {expected_imports}"
print("Import edge count VERIFIED!")
