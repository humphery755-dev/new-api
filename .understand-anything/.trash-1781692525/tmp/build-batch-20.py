#!/usr/bin/env python3
"""Generate batch-20 knowledge graph JSON files."""
import json

BATCH_IDX = 20
BASE = "web/default/src/features"

# ---------- Helper ----------
def fn_id(fpath, fname):
    return f"function:{fpath}:{fname}"

# ---------- Utility nodes / edges ----------
def make_file_node(path, name, summary, tags, complexity, nodetype="file"):
    return {
        "id": f"{nodetype}:{path}",
        "type": nodetype,
        "name": name,
        "filePath": path,
        "summary": summary,
        "tags": tags,
        "complexity": complexity
    }

def make_fn_node(path, fname, lines, summary, tags, complexity):
    return {
        "id": fn_id(path, fname),
        "type": "function",
        "name": fname,
        "filePath": path,
        "lineRange": lines,
        "summary": summary,
        "tags": tags,
        "complexity": complexity
    }

def contains_edge(fp, fname):
    return {"source": f"file:{fp}", "target": fn_id(fp, fname), "type": "contains", "direction": "forward", "weight": 1.0}

def exports_edge(fp, fname):
    return {"source": f"file:{fp}", "target": fn_id(fp, fname), "type": "exports", "direction": "forward", "weight": 0.8}

def import_edge(src, tgt):
    return {"source": f"file:{src}", "target": f"file:{tgt}", "type": "imports", "direction": "forward", "weight": 0.7}

def calls_edge(src_f, target_f):
    # src_f and target_f are like fn_id(path, name)
    return {"source": src_f, "target": target_f, "type": "calls", "direction": "forward", "weight": 0.8}

# ---- IMPORT DATA ----
import_data = {
  "web/default/src/features/channels/components/drawers/sections/channel-api-access-section.tsx": ["web/default/src/components/drawer-layout.ts"],
  "web/default/src/features/channels/components/drawers/sections/channel-basic-section.tsx": ["web/default/src/components/drawer-layout.ts"],
  "web/default/src/features/channels/components/drawers/sections/channel-editor-loading-state.tsx": ["web/default/src/components/ui/skeleton.tsx"],
  "web/default/src/features/channels/components/drawers/sections/channel-models-section.tsx": ["web/default/src/components/drawer-layout.ts"],
  "web/default/src/features/channels/components/drawers/sections/index.ts": [],
  "web/default/src/features/channels/components/model-mapping-editor.tsx": ["web/default/src/components/ui/alert.tsx", "web/default/src/components/ui/button.tsx", "web/default/src/components/ui/input.tsx", "web/default/src/components/ui/tabs.tsx", "web/default/src/components/ui/textarea.tsx", "web/default/src/lib/utils.ts"],
  "web/default/src/features/channels/components/numeric-spinner-input.tsx": ["web/default/src/components/ui/label.tsx", "web/default/src/lib/utils.ts"],
  "web/default/src/features/channels/constants.ts": [],
  "web/default/src/features/channels/hooks/use-channel-mutate-form.ts": ["web/default/src/features/channels/api.ts", "web/default/src/features/channels/constants.ts", "web/default/src/features/channels/lib/index.ts", "web/default/src/features/channels/types.ts"],
  "web/default/src/features/channels/hooks/use-channel-upstream-updates.ts": ["web/default/src/features/channels/lib/upstream-update-utils.ts", "web/default/src/lib/api.ts"],
  "web/default/src/features/channels/index.tsx": ["web/default/src/components/layout/index.ts", "web/default/src/features/channels/components/channels-dialogs.tsx", "web/default/src/features/channels/components/channels-primary-buttons.tsx", "web/default/src/features/channels/components/channels-provider.tsx", "web/default/src/features/channels/components/channels-table.tsx"],
  "web/default/src/features/channels/lib/channel-actions.ts": ["web/default/src/features/channels/api.ts", "web/default/src/features/channels/constants.ts", "web/default/src/features/channels/types.ts", "web/default/src/lib/currency.ts"],
  "web/default/src/features/channels/lib/channel-form-errors.ts": ["web/default/src/features/channels/lib/channel-form.ts"],
  "web/default/src/features/channels/lib/channel-form.ts": ["web/default/src/features/channels/constants.ts", "web/default/src/features/channels/types.ts"],
  "web/default/src/features/channels/lib/channel-type-config.ts": ["web/default/src/features/channels/constants.ts"],
  "web/default/src/features/channels/lib/channel-utils.ts": ["web/default/src/features/channels/constants.ts", "web/default/src/features/channels/types.ts", "web/default/src/lib/currency.ts", "web/default/src/lib/dayjs.ts", "web/default/src/lib/format.ts"],
  "web/default/src/features/channels/lib/index.ts": [],
  "web/default/src/features/channels/lib/multi-key-utils.ts": ["web/default/src/features/channels/constants.ts", "web/default/src/features/channels/types.ts"],
  "web/default/src/features/channels/lib/ollama-utils.ts": ["web/default/src/features/channels/types.ts"],
  "web/default/src/features/channels/lib/status-code-risk-guard.ts": [],
  "web/default/src/features/channels/lib/upstream-update-utils.ts": [],
  "web/default/src/features/channels/types.ts": [],
  "web/default/src/features/chat/hooks/use-active-chat-key.ts": ["web/default/src/features/keys/api.ts", "web/default/src/features/keys/constants.ts", "web/default/src/stores/auth-store.ts"],
  "web/default/src/features/chat/hooks/use-chat-presets.ts": ["web/default/src/features/auth/types.ts", "web/default/src/features/chat/lib/chat-links.ts", "web/default/src/hooks/use-status.ts"],
  "web/default/src/features/chat/lib/chat-links.ts": ["web/default/src/features/keys/constants.ts"],
  "web/default/src/features/chat/lib/send-to-fluent.ts": [],
  "web/default/src/features/dashboard/api.ts": ["web/default/src/features/dashboard/types.ts", "web/default/src/lib/api.ts"],
  "web/default/src/features/dashboard/components/models/consumption-distribution-chart.tsx": ["web/default/src/context/theme-customization-provider.tsx", "web/default/src/context/theme-provider.tsx", "web/default/src/features/dashboard/constants.ts", "web/default/src/features/dashboard/lib/index.ts", "web/default/src/features/dashboard/types.ts", "web/default/src/lib/theme-radius.ts", "web/default/src/lib/time.ts", "web/default/src/lib/vchart.ts"],
  "web/default/src/features/dashboard/components/models/log-stat-cards.tsx": ["web/default/src/components/ui/skeleton.tsx", "web/default/src/features/dashboard/api.ts", "web/default/src/features/dashboard/hooks/use-dashboard-config.tsx", "web/default/src/features/dashboard/lib/index.ts", "web/default/src/features/dashboard/types.ts", "web/default/src/lib/format.ts", "web/default/src/lib/time.ts", "web/default/src/stores/auth-store.ts"],
  "web/default/src/features/dashboard/components/models/model-charts.tsx": ["web/default/src/context/theme-customization-provider.tsx", "web/default/src/context/theme-provider.tsx", "web/default/src/features/dashboard/constants.ts", "web/default/src/features/dashboard/lib/index.ts", "web/default/src/features/dashboard/types.ts", "web/default/src/lib/theme-radius.ts", "web/default/src/lib/time.ts", "web/default/src/lib/vchart.ts"],
  "web/default/src/features/dashboard/components/models/models-chart-preferences.tsx": ["web/default/src/components/dialog.tsx", "web/default/src/components/ui/button.tsx", "web/default/src/components/ui/label.tsx", "web/default/src/components/ui/select.tsx", "web/default/src/features/dashboard/constants.ts", "web/default/src/features/dashboard/types.ts", "web/default/src/lib/time.ts"],
  "web/default/src/features/dashboard/components/models/models-filter-dialog.tsx": ["web/default/src/components/datetime-picker.tsx", "web/default/src/components/dialog.tsx", "web/default/src/components/ui/button.tsx", "web/default/src/components/ui/input.tsx", "web/default/src/components/ui/label.tsx", "web/default/src/components/ui/scroll-area.tsx", "web/default/src/components/ui/select.tsx", "web/default/src/features/dashboard/constants.ts", "web/default/src/features/dashboard/lib/index.ts", "web/default/src/features/dashboard/types.ts", "web/default/src/lib/time.ts", "web/default/src/lib/utils.ts", "web/default/src/stores/auth-store.ts"],
  "web/default/src/features/dashboard/components/models/performance-overview.tsx": ["web/default/src/components/ui/skeleton.tsx", "web/default/src/features/performance-metrics/api.ts", "web/default/src/features/performance-metrics/lib/format.ts", "web/default/src/features/performance-metrics/types.ts", "web/default/src/lib/utils.ts"],
  "web/default/src/features/dashboard/components/overview/announcement-detail-dialog.tsx": ["web/default/src/components/dialog.tsx", "web/default/src/components/ui/markdown.tsx", "web/default/src/components/ui/scroll-area.tsx", "web/default/src/lib/time.ts"],
  "web/default/src/features/dashboard/components/overview/announcements-panel.tsx": ["web/default/src/components/ui/scroll-area.tsx", "web/default/src/features/dashboard/components/overview/announcement-detail-dialog.tsx", "web/default/src/features/dashboard/components/ui/panel-wrapper.tsx", "web/default/src/features/dashboard/hooks/use-status-data.ts", "web/default/src/features/dashboard/lib/index.ts", "web/default/src/features/dashboard/types.ts", "web/default/src/lib/colors.ts", "web/default/src/lib/time.ts", "web/default/src/lib/utils.ts"]
}

# ---- FILE NODES (all 35, sorted alphabetically by path) ----

file_nodes = {}

# --- channels components/drawers/sections ---
fp = "web/default/src/features/channels/components/drawers/sections/channel-api-access-section.tsx"
file_nodes[fp] = make_file_node(fp, "channel-api-access-section.tsx",
    "频道侧边抽屉的 API 访问权限配置区块，渲染 Base URL 和 API Key 输入字段。",
    ["channel-management", "drawer-section", "api-configuration", "react-component"], "simple")

fp = "web/default/src/features/channels/components/drawers/sections/channel-basic-section.tsx"
file_nodes[fp] = make_file_node(fp, "channel-basic-section.tsx",
    "频道侧边抽屉的基本信息区块，包含频道名称和分组等基础字段。",
    ["channel-management", "drawer-section", "basic-info", "react-component"], "simple")

fp = "web/default/src/features/channels/components/drawers/sections/channel-editor-loading-state.tsx"
file_nodes[fp] = make_file_node(fp, "channel-editor-loading-state.tsx",
    "频道编辑器加载状态的骨架屏组件，在频道数据加载时展示占位 UI。",
    ["loading-state", "skeleton", "ux", "react-component"], "simple")

fp = "web/default/src/features/channels/components/drawers/sections/channel-models-section.tsx"
file_nodes[fp] = make_file_node(fp, "channel-models-section.tsx",
    "频道侧边抽屉的模型配置区块，包含模型列表和模型映射等高级设置入口。",
    ["channel-management", "drawer-section", "model-config", "react-component"], "simple")

fp = "web/default/src/features/channels/components/drawers/sections/index.ts"
file_nodes[fp] = make_file_node(fp, "index.ts",
    "频道抽屉区块模块的 barrel 导出文件，聚合导出所有 section 组件及 ChannelMutateDrawer 引用。",
    ["barrel", "exports", "channel-management"], "simple")

# --- channels/components ---
fp = "web/default/src/features/channels/components/model-mapping-editor.tsx"
file_nodes[fp] = make_file_node(fp, "model-mapping-editor.tsx",
    "模型映射编辑器组件，支持表格编辑和 JSON 编辑两种模式，用于配置上游模型到本地模型的映射关系。",
    ["model-mapping", "editor", "json-editor", "table-editor", "react-component"], "complex")

fp = "web/default/src/features/channels/components/numeric-spinner-input.tsx"
file_nodes[fp] = make_file_node(fp, "numeric-spinner-input.tsx",
    "带加减按钮的数字输入组件，支持直接编辑、步进增减和值范围钳制。",
    ["form-input", "numeric", "spinner", "ui-component"], "moderate")

# --- channels ---
fp = "web/default/src/features/channels/constants.ts"
file_nodes[fp] = make_file_node(fp, "constants.ts",
    "频道模块的常量定义文件，包含频道类型、状态、多密钥模式、错误消息、默认值等所有常量配置。",
    ["constants", "configuration", "channel-management", "type-definition"], "complex")

fp = "web/default/src/features/channels/hooks/use-channel-mutate-form.ts"
file_nodes[fp] = make_file_node(fp, "use-channel-mutate-form.ts",
    "频道变更表单提交 hook，封装创建/更新频道的 mutation 逻辑、错误处理和成功回调。",
    ["hook", "form-mutation", "channel-management", "api-integration"], "moderate")

fp = "web/default/src/features/channels/hooks/use-channel-upstream-updates.ts"
file_nodes[fp] = make_file_node(fp, "use-channel-upstream-updates.ts",
    "频道上游模型更新 hook，管理模型变更检测、批量应用和全部检测等上游同步操作。",
    ["hook", "upstream-update", "model-sync", "channel-management"], "complex")

fp = "web/default/src/features/channels/index.tsx"
file_nodes[fp] = make_file_node(fp, "index.tsx",
    "频道管理页面的入口组件，组合频道表格、对话框、操作按钮和 Provider。",
    ["entry-point", "channel-management", "page-component", "react-component"], "simple")

# --- channels/lib ---
fp = "web/default/src/features/channels/lib/channel-actions.ts"
file_nodes[fp] = make_file_node(fp, "channel-actions.ts",
    "频道操作处理函数集合，包含启用/禁用/删除/复制/测试等单个和批量操作，统一处理 toast 通知和缓存失效。",
    ["api-actions", "channel-management", "toast", "cache-invalidation"], "complex")

fp = "web/default/src/features/channels/lib/channel-form-errors.ts"
file_nodes[fp] = make_file_node(fp, "channel-form-errors.ts",
    "频道表单错误处理工具，提供高级设置字段检测和高级设置错误判断函数。",
    ["form-validation", "error-handling", "utility"], "simple")

fp = "web/default/src/features/channels/lib/channel-form.ts"
file_nodes[fp] = make_file_node(fp, "channel-form.ts",
    "频道表单核心逻辑，包含 Zod 校验 schema、数据转换（Channel <-> FormData）、设置序列化和模型/分组格式化。",
    ["form-validation", "data-transformation", "zod-schema", "channel-management"], "complex")

fp = "web/default/src/features/channels/lib/channel-type-config.ts"
file_nodes[fp] = make_file_node(fp, "channel-type-config.ts",
    "频道类型配置映射，为每种 AI 提供商定义 Base URL、Key 格式校验、额外提示和组织/区域需求等元数据。",
    ["type-configuration", "provider-config", "channel-management"], "moderate")

fp = "web/default/src/features/channels/lib/channel-utils.ts"
file_nodes[fp] = make_file_node(fp, "channel-utils.ts",
    "频道工具函数集合，包含格式化（余额、响应时间、时间戳）、解析（模型列表、设置）、校验和按标签聚合等 35 个导出函数。",
    ["utility", "formatting", "parsing", "validation", "channel-management"], "complex")

fp = "web/default/src/features/channels/lib/index.ts"
file_nodes[fp] = make_file_node(fp, "index.ts",
    "频道 lib 模块的 barrel 导出文件，聚合 export 所有 lib 下的工具函数和类型。",
    ["barrel", "exports", "utility"], "simple")

fp = "web/default/src/features/channels/lib/multi-key-utils.ts"
file_nodes[fp] = make_file_node(fp, "multi-key-utils.ts",
    "多密钥管理工具函数，提供多密钥状态配置、确认消息和破坏性操作判断。",
    ["multi-key", "utility", "channel-management"], "moderate")

fp = "web/default/src/features/channels/lib/ollama-utils.ts"
file_nodes[fp] = make_file_node(fp, "ollama-utils.ts",
    "Ollama 频道专用工具函数，包含 Base URL 解析、模型数据规范化（兼容多种 API 响应格式）和字节格式化。",
    ["ollama", "utility", "model-normalization", "provider-specific"], "moderate")

fp = "web/default/src/features/channels/lib/status-code-risk-guard.ts"
file_nodes[fp] = make_file_node(fp, "status-code-risk-guard.ts",
    "状态码映射风险守卫，检测无效的状态码映射条目和不允许重定向的状态码配置。",
    ["validation", "status-code", "risk-detection", "utility"], "moderate")

fp = "web/default/src/features/channels/lib/upstream-update-utils.ts"
file_nodes[fp] = make_file_node(fp, "upstream-update-utils.ts",
    "上游更新工具函数，提供模型列表规范化和上游更新元数据解析功能。",
    ["utility", "upstream-update", "model-parsing"], "simple")

fp = "web/default/src/features/channels/types.ts"
file_nodes[fp] = make_file_node(fp, "types.ts",
    "频道模块的 Zod 类型定义文件，定义 channelInfoSchema 和 channelSchema 等数据结构。",
    ["type-definition", "zod-schema", "data-model", "channel-management"], "complex")

# --- chat hooks ---
fp = "web/default/src/features/chat/hooks/use-active-chat-key.ts"
file_nodes[fp] = make_file_node(fp, "use-active-chat-key.ts",
    "活动聊天 API Key 查询 hook，获取当前用户的活跃 API Key 用于聊天链接配置。",
    ["hook", "api-key", "chat", "react-query"], "moderate")

fp = "web/default/src/features/chat/hooks/use-chat-presets.ts"
file_nodes[fp] = make_file_node(fp, "use-chat-presets.ts",
    "聊天预设 hook，从 status 接口提取服务器地址和聊天配置，生成聊天链接预设列表。",
    ["hook", "chat-presets", "status-integration", "data-extraction"], "moderate")

# --- chat lib ---
fp = "web/default/src/features/chat/lib/chat-links.ts"
file_nodes[fp] = make_file_node(fp, "chat-links.ts",
    "聊天链接处理核心库，包含 Base64 编码、链接类型检测、配置解析、URL 模板替换（OpenWebUI/LibreChat/LobeChat）等。",
    ["chat-links", "url-template", "base64", "utility"], "complex")

fp = "web/default/src/features/chat/lib/send-to-fluent.ts"
file_nodes[fp] = make_file_node(fp, "send-to-fluent.ts",
    "发送到 Fluent Chat 客户端的功能函数，通过 DOM 事件机制将 API Key 传递给 Fluent 容器。",
    ["chat-client", "fluent", "dom-event", "utility"], "simple")

# --- dashboard ---
fp = "web/default/src/features/dashboard/api.ts"
file_nodes[fp] = make_file_node(fp, "api.ts",
    "仪表盘数据 API 层，提供用户配额日期查询、按用户聚合的数据查询和运行状态查询接口。",
    ["api-layer", "dashboard", "data-fetching", "quota"], "moderate")

fp = "web/default/src/features/dashboard/components/models/consumption-distribution-chart.tsx"
file_nodes[fp] = make_file_node(fp, "consumption-distribution-chart.tsx",
    "消耗分布图表组件，使用 VChart 渲染饼图/柱状图展示不同维度的消耗分布，支持主题切换和图表类型切换。",
    ["dashboard", "chart", "vchart", "consumption-distribution", "react-component"], "moderate")

fp = "web/default/src/features/dashboard/components/models/log-stat-cards.tsx"
file_nodes[fp] = make_file_node(fp, "log-stat-cards.tsx",
    "日志统计卡片组件，展示仪表盘的关键指标（RPM/TPM、请求数、成功率等），支持加载/错误状态。",
    ["dashboard", "stat-cards", "metrics", "react-component"], "moderate")

fp = "web/default/src/features/dashboard/components/models/model-charts.tsx"
file_nodes[fp] = make_file_node(fp, "model-charts.tsx",
    "模型分析图表组件，使用 VChart 渲染趋势图展示模型请求量、Token 消耗等时序数据，支持多维度切换。",
    ["dashboard", "chart", "vchart", "model-analytics", "react-component"], "moderate")

fp = "web/default/src/features/dashboard/components/models/models-chart-preferences.tsx"
file_nodes[fp] = make_file_node(fp, "models-chart-preferences.tsx",
    "模型图表偏好设置对话框，允许用户配置时间范围、粒度和图表类型等个性化展示选项。",
    ["dashboard", "preferences", "chart-config", "dialog", "react-component"], "complex")

fp = "web/default/src/features/dashboard/components/models/models-filter-dialog.tsx"
file_nodes[fp] = make_file_node(fp, "models-filter-dialog.tsx",
    "模型数据筛选对话框，提供时间范围、粒度、模型名称和分组等多维度筛选条件。",
    ["dashboard", "filter", "dialog", "date-picker", "react-component"], "complex")

fp = "web/default/src/features/dashboard/components/models/performance-overview.tsx"
file_nodes[fp] = make_file_node(fp, "performance-overview.tsx",
    "性能概览组件，展示各模型的成功率、延迟和吞吐量等性能指标的汇总概览。",
    ["dashboard", "performance", "metrics", "overview", "react-component"], "moderate")

fp = "web/default/src/features/dashboard/components/overview/announcement-detail-dialog.tsx"
file_nodes[fp] = make_file_node(fp, "announcement-detail-dialog.tsx",
    "公告详情对话框组件，以模态框形式展示公告的 Markdown 内容和发布时间。",
    ["dashboard", "announcement", "dialog", "markdown", "react-component"], "simple")

fp = "web/default/src/features/dashboard/components/overview/announcements-panel.tsx"
file_nodes[fp] = make_file_node(fp, "announcements-panel.tsx",
    "公告面板组件，在仪表盘概览页面展示公告列表，支持点击查看详情。",
    ["dashboard", "announcement", "panel", "react-component"], "moderate")

# =====================================================================
# FUNCTION NODES (significant + exported)
# =====================================================================
all_nodes = {}
for k,v in file_nodes.items():
    all_nodes[v["id"]] = v

fn_nodes = {}
FP_BASE = f"{BASE}/channels"

# --- channel-api-access-section ---
fp = f"{FP_BASE}/components/drawers/sections/channel-api-access-section.tsx"
n = make_fn_node(fp, "ChannelApiAccessSection", [31,46], "渲染频道 API 访问配置区块，包含 Base URL 和 API Key 的输入字段及 i18n 标签。", ["drawer-section", "api-config", "react-component"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-basic-section ---
fp = f"{FP_BASE}/components/drawers/sections/channel-basic-section.tsx"
n = make_fn_node(fp, "ChannelBasicSection", [31,44], "渲染频道基本信息区块，包含频道名称和分组选择器等基础字段。", ["drawer-section", "basic-info", "react-component"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-editor-loading-state ---
fp = f"{FP_BASE}/components/drawers/sections/channel-editor-loading-state.tsx"
n = make_fn_node(fp, "ChannelEditorLoadingState", [22,44], "频道编辑器骨架屏加载组件，在数据加载期间展示占位 UI 和加载提示。", ["loading-state", "skeleton", "react-component"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-models-section ---
fp = f"{FP_BASE}/components/drawers/sections/channel-models-section.tsx"
n = make_fn_node(fp, "ChannelModelsSection", [31,44], "渲染频道模型配置区块，包含模型列表展示和模型映射入口。", ["drawer-section", "model-config", "react-component"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- model-mapping-editor ---
fp = f"{FP_BASE}/components/model-mapping-editor.tsx"
n = make_fn_node(fp, "getDuplicateSources", [45,60], "检测模型映射行中重复的源模型标识，返回重复项的 Set。", ["validation", "duplicate-detection", "utility"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "ModelMappingEditor", [62,360], "模型映射编辑器主组件，支持表格编辑和 JSON 编辑双模式，处理行增删改、JSON 解析和模板填充。", ["editor", "model-mapping", "json", "react-component"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- numeric-spinner-input ---
fp = f"{FP_BASE}/components/numeric-spinner-input.tsx"
n = make_fn_node(fp, "NumericSpinnerInput", [35,195], "带加减按钮的数字输入组件，支持直接编辑、步进增减、键盘提交和值范围钳制。", ["form-input", "numeric", "spinner", "react-component"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- use-channel-mutate-form ---
fp = f"{FP_BASE}/hooks/use-channel-mutate-form.ts"
n = make_fn_node(fp, "useChannelMutateForm", [63,106], "频道变更表单提交 hook，封装创建/更新 mutation、表单数据转换、错误消息提取和 toast 通知。", ["hook", "form-mutation", "api-integration", "react-query"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- use-channel-upstream-updates ---
fp = f"{FP_BASE}/hooks/use-channel-upstream-updates.ts"
n = make_fn_node(fp, "useChannelUpstreamUpdates", [47,304], "频道上游模型更新 hook，管理模型变更检测对话框、批量应用/检测异步操作和状态管理。", ["hook", "upstream-update", "model-sync", "react-query"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channels index.tsx ---
fp = f"{FP_BASE}/index.tsx"
n = make_fn_node(fp, "Channels", [26,43], "频道管理页面入口组件，组装 ChannelsProvider、ChannelsTable、ChannelsDialogs 和 ChannelsPrimaryButtons。", ["entry-point", "page-component", "react-component"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-actions.ts (19 exported handlers) ---
fp = f"{FP_BASE}/lib/channel-actions.ts"
handler_fns = [
    ("handleEnableChannel", [62,79], "启用指定频道，更新状态并刷新缓存列表。"),
    ("handleDisableChannel", [84,103], "禁用指定频道，更新状态并刷新缓存列表。"),
    ("handleToggleChannelStatus", [108,119], "根据当前状态切换频道的启用/禁用。"),
    ("handleDeleteChannel", [124,141], "删除指定频道并刷新缓存列表。"),
    ("handleUpdateChannelField", [146,173], "更新频道的单个字段值（如名称、Base URL 等），动态生成成功消息。"),
    ("handleUpdateTagField", [178,207], "更新指定标签下所有频道的单个字段值。"),
    ("handleTestChannel", [212,260], "测试频道的连通性和模型可用性，支持自定义模型参数。"),
    ("handleCopyChannel", [265,283], "复制频道配置创建新频道。"),
    ("handleUpdateChannelBalance", [288,318], "更新频道余额并显示格式化后的余额信息。"),
    ("handleBatchDelete", [327,353], "批量删除选中的频道。"),
    ("handleBatchEnable", [358,396], "并行批量启用频道，使用 Promise.allSettled 统计成功/失败数。"),
    ("handleBatchDisable", [401,441], "并行批量禁用频道，使用 Promise.allSettled 统计成功/失败数。"),
    ("handleBatchSetTag", [446,469], "批量为频道设置标签。"),
    ("handleEnableTagChannels", [478,499], "启用指定标签下的所有频道。"),
    ("handleDisableTagChannels", [504,525], "禁用指定标签下的所有频道。"),
    ("handleDeleteAllDisabled", [534,556], "删除所有已禁用的频道。"),
    ("handleFixAbilities", [561,582], "修复频道的能力配置。"),
    ("handleTestAllChannels", [587,609], "测试所有频道的连通性。"),
    ("handleUpdateAllBalances", [614,636], "更新所有频道的余额。"),
]
for name, lines, summary in handler_fns:
    n = make_fn_node(fp, name, lines, summary, ["api-action", "channel-management", "toast"], "moderate")
    all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-form.ts ---
fp = f"{FP_BASE}/lib/channel-form.ts"
n = make_fn_node(fp, "transformChannelToFormDefaults", [328,447], "将后端 Channel 对象转换为前端表单默认值，处理各种 JSON 字段的解析和默认值填充。", ["data-transformation", "form", "deserialization"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "buildSettingJSON", [452,462], "从表单数据构建 channel setting JSON 字符串。", ["data-transformation", "json", "serialization"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "buildSettingsJSON", [467,571], "从表单数据构建 channel other_settings JSON 字符串，处理多模型/忽略模型列表等复杂字段。", ["data-transformation", "json", "serialization"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "transformFormDataToCreatePayload", [582,629], "将创建表单数据转换为 API 创建请求体，处理 Base URL 规范化、分组格式化和设置序列化。", ["data-transformation", "api-payload", "serialization"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "transformFormDataToUpdatePayload", [634,686], "将更新表单数据转换为 API 更新请求体，仅在值变更时包含字段，处理 key 为空时跳过的情况。", ["data-transformation", "api-payload", "serialization"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "validateJSON", [695,703], "JSON 字符串校验函数，验证输入是否为合法 JSON。", ["validation", "json"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "validateModelMapping", [708,711], "模型映射 JSON 校验函数，组合 validateJSON 进行映射格式验证。", ["validation", "model-mapping"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseModels", [716,722], "将逗号分隔的模型字符串解析为去重数组。", ["parsing", "models"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseGroups", [727,733], "将逗号分隔的分组字符串解析为排序数组。", ["parsing", "groups"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-type-config ---
fp = f"{FP_BASE}/lib/channel-type-config.ts"
n = make_fn_node(fp, "getChannelTypeConfig", [142,150], "根据频道类型获取对应的配置对象（Base URL、Key 格式等）。", ["type-config", "lookup"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "validateKeyFormat", [183,198], "验证 API Key 是否符合指定频道类型的格式要求（正则匹配）。", ["validation", "api-key", "format-check"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- channel-utils.ts (selected significant exported functions) ---
fp = f"{FP_BASE}/lib/channel-utils.ts"
n = make_fn_node(fp, "getChannelTypeIcon", [47,121], "根据频道类型返回对应的图标组件，覆盖 40+ AI 提供商。", ["icon", "provider-mapping", "display"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "formatChannelKey", [169,187], "格式化频道 Key 显示，多密钥时显示首行预览和总数，单密钥时脱敏显示。", ["formatting", "key-display", "security"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseGroupsList", [225,236], "将逗号分隔的分组字符串解析为排序后的去重数组。", ["parsing", "groups"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseChannelSettings", [259,268], "解析频道的 setting JSON 字符串为对象，解析失败返回空对象。", ["parsing", "json", "settings"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseChannelOtherSettings", [273,282], "解析频道的 other_settings JSON 字符串为对象。", ["parsing", "json", "settings"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "formatBalance", [304,311], "格式化频道余额显示，支持货币显示模式切换。", ["formatting", "balance", "currency"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "formatResponseTime", [336,343], "格式化响应时间为可读字符串（ms/s），支持 i18n。", ["formatting", "response-time", "i18n"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "channelNeedsAttention", [459,477], "检测频道是否需要关注（响应时间异常、余额不足、测试失败等）。", ["monitoring", "health-check", "alert"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "getAttentionReason", [482,494], "获取频道需要关注的具体原因列表。", ["monitoring", "health-check", "diagnostics"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "aggregateChannelsByTag", [518,603], "按标签聚合频道列表，生成标签聚合行和子行结构，用于表格分组展示。", ["aggregation", "tag", "data-structure"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "deduplicateKeys", [614,654], "对多密钥字符串进行去重合并，保留原始顺序。", ["deduplication", "keys", "utility"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- multi-key-utils ---
fp = f"{FP_BASE}/lib/multi-key-utils.ts"
n = make_fn_node(fp, "getMultiKeyStatusConfig", [28,35], "获取多密钥状态的配置对象（标签、颜色等）。", ["multi-key", "status", "configuration"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "getMultiKeyConfirmMessage", [40,61], "根据操作类型生成多密钥操作的确认提示消息。", ["multi-key", "confirmation", "messaging"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "isDestructiveAction", [66,75], "判断多密钥操作是否为破坏性操作（删除等）。", ["multi-key", "validation", "guard"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- ollama-utils ---
fp = f"{FP_BASE}/lib/ollama-utils.ts"
n = make_fn_node(fp, "resolveOllamaBaseUrl", [66,93], "解析 Ollama 频道的 Base URL，支持从 channel 对象和 settings JSON 中提取。", ["ollama", "url-resolution", "utility"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "normalizeOllamaModels", [95,150], "规范化 Ollama API 返回的模型列表为统一格式，兼容字符串和对象等多种响应格式。", ["ollama", "model-normalization", "data-transformation"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "formatBytes", [152,161], "将字节数格式化为可读字符串（KB/MB/GB）。", ["formatting", "bytes", "display"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- status-code-risk-guard ---
fp = f"{FP_BASE}/lib/status-code-risk-guard.ts"
n = make_fn_node(fp, "collectInvalidStatusCodeEntries", [40,63], "扫描状态码映射 JSON 字符串，收集格式无效的条目。", ["validation", "status-code", "risk-detection"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "collectDisallowedStatusCodeRedirects", [65,90], "扫描状态码映射 JSON 字符串，收集不允许重定向的状态码配置（如 200/201 等）。", ["validation", "status-code", "risk-detection"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "collectNewDisallowedStatusCodeRedirects", [92,103], "对比原始和当前状态码映射，检测新增的不允许重定向配置。", ["validation", "status-code", "diff-detection"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- upstream-update-utils ---
fp = f"{FP_BASE}/lib/upstream-update-utils.ts"
n = make_fn_node(fp, "normalizeModelList", [19,25], "将模型列表规范化为去重的字符串数组。", ["model-parsing", "normalization"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseUpstreamUpdateMeta", [27,56], "解析频道 settings 中的上游更新元数据（自动更新开关、忽略模型列表、渠道ID）。", ["parsing", "upstream-update", "metadata"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- use-active-chat-key ---
fp = f"{BASE}/chat/hooks/use-active-chat-key.ts"
n = make_fn_node(fp, "fetchActiveChatKey", [24,42], "异步获取当前用户的活跃聊天 API Key，优先匹配指定 key 后查询 token。", ["api-key", "chat", "data-fetching"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "useActiveChatKey", [47,57], "获取活跃聊天 Key 的 React Query hook，追踪匹配的 Key 和 token。", ["hook", "api-key", "chat", "react-query"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- use-chat-presets ---
fp = f"{BASE}/chat/hooks/use-chat-presets.ts"
n = make_fn_node(fp, "useChatPresets", [65,82], "聊天预设 hook，从 status 接口提取服务器地址和聊天配置，计算预设链接列表。", ["hook", "chat-presets", "status-integration"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- chat-links ---
fp = f"{BASE}/chat/lib/chat-links.ts"
n = make_fn_node(fp, "detectChatLinkType", [77,85], "根据 URL 模式检测聊天链接类型（OpenWebUI/LibreChat/LobeChat/Generic）。", ["chat-links", "url-detection", "classification"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "chatLinkRequiresApiKey", [87,94], "判断指定聊天 URL 是否需要 API Key（OpenWebUI/LibreChat/LobeChat 需要）。", ["chat-links", "api-key", "validation"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "parseChatConfig", [96,140], "解析 JSON/CSV 格式的聊天配置字符串为 ChatPreset 数组，支持多种输入格式。", ["chat-links", "parsing", "configuration"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "resolveChatUrl", [152,202], "根据聊天类型将模板 URL 解析为最终可访问的 URL，替换 API Key 和服务器地址占位符。", ["chat-links", "url-template", "token-replacement"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "getFirstActiveKey", [204,209], "从 Key 列表中获取第一个激活状态的 API Key。", ["api-key", "selection", "utility"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- send-to-fluent ---
fp = f"{BASE}/chat/lib/send-to-fluent.ts"
n = make_fn_node(fp, "sendToFluent", [19,42], "通过 DOM 自定义事件将 API Key 和服务器地址发送给 Fluent Chat 客户端。", ["chat-client", "fluent", "dom-event"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- dashboard api ---
fp = f"{BASE}/dashboard/api.ts"
n = make_fn_node(fp, "getUserQuotaDates", [32,47], "查询用户配额日期数据，支持管理员和普通用户两种查询模式。", ["api", "quota", "dashboard", "data-fetching"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "getUserQuotaDataByUsers", [53,62], "按用户聚合查询配额数据。", ["api", "quota", "aggregation", "data-fetching"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

n = make_fn_node(fp, "getUptimeStatus", [65,70], "查询系统运行状态。", ["api", "uptime", "status", "data-fetching"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- consumption-distribution-chart ---
fp = f"{BASE}/dashboard/components/models/consumption-distribution-chart.tsx"
n = make_fn_node(fp, "ConsumptionDistributionChart", [57,176], "消耗分布图表组件，使用 VChart 动态加载渲染饼图/柱状图，支持主题自适应和图表类型切换。", ["chart", "vchart", "consumption", "react-component"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- log-stat-cards ---
fp = f"{BASE}/dashboard/components/models/log-stat-cards.tsx"
n = make_fn_node(fp, "LogStatCards", [41,160], "日志统计卡片组件，异步加载并计算 RPM/TPM/请求数等仪表盘关键指标，支持加载/错误状态。", ["stat-cards", "metrics", "dashboard", "react-component"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- model-charts ---
fp = f"{BASE}/dashboard/components/models/model-charts.tsx"
n = make_fn_node(fp, "ModelCharts", [57,173], "模型分析图表组件，使用 VChart 渲染趋势图，支持请求量/Token 等多维度数据切换和主题自适应。", ["chart", "vchart", "model-analytics", "react-component"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- models-chart-preferences ---
fp = f"{BASE}/dashboard/components/models/models-chart-preferences.tsx"
n = make_fn_node(fp, "ModelsChartPreferences", [51,223], "图表偏好设置对话框，配置时间默认范围、粒度和消费分布/模型分析图表类型偏好。", ["preferences", "chart-config", "dialog", "react-component"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- models-filter-dialog ---
fp = f"{BASE}/dashboard/components/models/models-filter-dialog.tsx"
n = make_fn_node(fp, "ModelsFilter", [72,272], "模型数据多维度筛选对话框，支持时间范围、粒度、模型名称、分组和状态筛选，含快速选择预设。", ["filter", "dialog", "date-picker", "dashboard", "react-component"], "complex")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- performance-overview ---
fp = f"{BASE}/dashboard/components/models/performance-overview.tsx"
n = make_fn_node(fp, "PerformanceOverview", [96,184], "性能概览组件，展示 Top5 模型的成功率、延迟和吞吐量摘要及详细指标。", ["performance", "metrics", "dashboard", "react-component"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- announcement-detail-dialog ---
fp = f"{BASE}/dashboard/components/overview/announcement-detail-dialog.tsx"
n = make_fn_node(fp, "AnnouncementDetailModal", [37,79], "公告详情模态框，以 Markdown 格式渲染公告完整内容并显示发布时间。", ["announcement", "dialog", "markdown", "react-component"], "simple")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# --- announcements-panel ---
fp = f"{BASE}/dashboard/components/overview/announcements-panel.tsx"
n = make_fn_node(fp, "AnnouncementsPanel", [45,117], "公告列表面板组件，展示公告标题、预览和发布时间，支持点击打开详情弹窗。", ["announcement", "panel", "dashboard", "react-component"], "moderate")
all_nodes[n["id"]] = n; fn_nodes[n["id"]] = n

# =====================================================================
# EDGES
# =====================================================================
edges = []

# 1. IMPORT EDGES - 1:1 from batchImportData
for src, tgts in import_data.items():
    for tgt in tgts:
        edges.append(import_edge(src, tgt))

# 2. CONTAINS + EXPORTS edges for all fn_nodes
for fn_k, fn_data in fn_nodes.items():
    edges.append(contains_edge(fn_data["filePath"], fn_data["name"]))
    edges.append(exports_edge(fn_data["filePath"], fn_data["name"]))

# 3. CROSS-BATCH CALLS edges (key internal dependencies)
# handleToggleChannelStatus -> handleDisableChannel/handleEnableChannel
fp_actions = f"{FP_BASE}/lib/channel-actions.ts"
edges.append(calls_edge(fn_id(fp_actions, "handleToggleChannelStatus"), fn_id(fp_actions, "handleEnableChannel")))
edges.append(calls_edge(fn_id(fp_actions, "handleToggleChannelStatus"), fn_id(fp_actions, "handleDisableChannel")))

# channel-form.ts internal calls
fp_form = f"{FP_BASE}/lib/channel-form.ts"
edges.append(calls_edge(fn_id(fp_form, "transformFormDataToCreatePayload"), fn_id(fp_form, "transformChannelToFormDefaults")))
edges.append(calls_edge(fn_id(fp_form, "transformFormDataToUpdatePayload"), fn_id(fp_form, "transformChannelToFormDefaults")))
edges.append(calls_edge(fn_id(fp_form, "validateModelMapping"), fn_id(fp_form, "validateJSON")))

# upstream-update-utils calls
fp_uu = f"{FP_BASE}/lib/upstream-update-utils.ts"
edges.append(calls_edge(fn_id(fp_uu, "parseUpstreamUpdateMeta"), fn_id(fp_uu, "normalizeModelList")))

# use-channel-upstream-updates depends on upstream-update-utils
edges.append(calls_edge(
    fn_id(f"{FP_BASE}/hooks/use-channel-upstream-updates.ts", "useChannelUpstreamUpdates"),
    fn_id(fp_uu, "normalizeModelList")
))
edges.append(calls_edge(
    fn_id(f"{FP_BASE}/hooks/use-channel-upstream-updates.ts", "useChannelUpstreamUpdates"),
    fn_id(fp_uu, "parseUpstreamUpdateMeta")
))

# use-channel-mutate-form depends on channel-form transformations
edges.append(calls_edge(
    fn_id(f"{FP_BASE}/hooks/use-channel-mutate-form.ts", "useChannelMutateForm"),
    fn_id(fp_form, "transformFormDataToCreatePayload")
))
edges.append(calls_edge(
    fn_id(f"{FP_BASE}/hooks/use-channel-mutate-form.ts", "useChannelMutateForm"),
    fn_id(fp_form, "transformFormDataToUpdatePayload")
))

# use-chat-presets depends on chat-links
edges.append(calls_edge(
    fn_id(f"{BASE}/chat/hooks/use-chat-presets.ts", "useChatPresets"),
    fn_id(f"{BASE}/chat/lib/chat-links.ts", "parseChatConfig")
))

# announcements-panel depends on announcement-detail-dialog
edges.append({"source": f"file:{BASE}/dashboard/components/overview/announcements-panel.tsx",
              "target": f"file:{BASE}/dashboard/components/overview/announcement-detail-dialog.tsx",
              "type": "depends_on", "direction": "forward", "weight": 0.6})

# channel-form-error depends on channel-form
edges.append({"source": f"file:{FP_BASE}/lib/channel-form-errors.ts",
              "target": f"file:{FP_BASE}/lib/channel-form.ts",
              "type": "depends_on", "direction": "forward", "weight": 0.6})

# channel-type-config depends on constants
edges.append({"source": f"file:{FP_BASE}/lib/channel-type-config.ts",
              "target": f"file:{FP_BASE}/lib/channel-utils.ts",
              "type": "depends_on", "direction": "forward", "weight": 0.6})

# channels/index depends on its sub-components
for sub in ["channels-dialogs.tsx", "channels-primary-buttons.tsx", "channels-provider.tsx", "channels-table.tsx"]:
    edges.append({"source": f"file:{FP_BASE}/index.tsx",
                  "target": f"file:{FP_BASE}/components/{sub}",
                  "type": "depends_on", "direction": "forward", "weight": 0.6})

# Dashboard chart components depend on dashboard lib/index.ts
d_lib = f"{BASE}/dashboard/lib/index.ts"
for chart_fp in [
    f"{BASE}/dashboard/components/models/consumption-distribution-chart.tsx",
    f"{BASE}/dashboard/components/models/log-stat-cards.tsx",
    f"{BASE}/dashboard/components/models/model-charts.tsx",
    f"{BASE}/dashboard/components/models/models-filter-dialog.tsx",
    f"{BASE}/dashboard/components/overview/announcements-panel.tsx",
]:
    edges.append({"source": f"file:{chart_fp}", "target": f"file:{d_lib}", "type": "depends_on", "direction": "forward", "weight": 0.6})

# log-stat-cards depends on dashboard/api
edges.append({"source": f"file:{BASE}/dashboard/components/models/log-stat-cards.tsx",
              "target": f"file:{BASE}/dashboard/api.ts",
              "type": "depends_on", "direction": "forward", "weight": 0.6})

# =====================================================================
# SPLIT INTO 3 PARTS
# =====================================================================
files_sorted = sorted(file_nodes.keys())

# Group 1: indices 0-11 (12 files)
# Group 2: indices 12-23 (12 files)
# Group 3: indices 24-34 (11 files)
groups = [
    set(files_sorted[0:12]),
    set(files_sorted[12:24]),
    set(files_sorted[24:35]),
]

OUT_DIR = "/home/humphery/workspace/new-api-dev/.understand-anything/intermediate"

for part_idx, group_files in enumerate(groups, 1):
    part_nodes = []
    part_edges = []
    node_ids_in_part = set()

    # Add all file nodes in this group
    for fp in group_files:
        nid = f"file:{fp}"
        if nid in all_nodes:
            part_nodes.append(all_nodes[nid])
            node_ids_in_part.add(nid)

    # Add all function nodes whose filePath is in this group
    for nid, ndata in fn_nodes.items():
        if ndata["filePath"] in group_files:
            part_nodes.append(ndata)
            node_ids_in_part.add(nid)

    # Add edges whose source is in this part
    for edge in edges:
        src = edge["source"]
        # Check if source is a file in this group or a function in this group
        src_file = None
        if src.startswith("file:"):
            src_file = src[5:]
        elif src.startswith("function:"):
            parts = src.split(":", 2)
            if len(parts) >= 3:
                src_file = parts[1]
        if src_file and src_file in group_files:
            part_edges.append(edge)

    print(f"Part {part_idx}: {len(part_nodes)} nodes, {len(part_edges)} edges")

    with open(f"{OUT_DIR}/batch-{BATCH_IDX}-part-{part_idx}.json", "w") as f:
        json.dump({"nodes": part_nodes, "edges": part_edges}, f, ensure_ascii=False, indent=2)

print("Done.")
PYEOF