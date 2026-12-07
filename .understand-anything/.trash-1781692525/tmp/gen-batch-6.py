#!/usr/bin/env python3
"""Generate batch-6 graph output in two parts."""
import json

with open("/home/humphery/workspace/new-api-dev/.understand-anything/tmp/dispatch-input-5.json") as f:
    dispatch = json.load(f)

batchImportData = dispatch["batchImportData"]
batchFiles = dispatch["batchFiles"]

# === ALL NODES ===
nodes = []
edges = []

# Helper to add file node
def file_node(path, name, ftype, summary, tags, complexity, notes=None):
    n = {
        "id": f"{ftype}:{path}",
        "type": ftype,
        "name": name,
        "filePath": path,
        "summary": summary,
        "tags": tags,
        "complexity": complexity
    }
    if notes:
        n["languageNotes"] = notes
    return n

# Helper to add function node
def func_node(path, name, start, end, summary, tags, complexity):
    return {
        "id": f"function:{path}:{name}",
        "type": "function",
        "name": name,
        "filePath": path,
        "lineRange": [start, end],
        "summary": summary,
        "tags": tags,
        "complexity": complexity
    }

def edge(src, tgt, etype, weight):
    return {
        "source": src,
        "target": tgt,
        "type": etype,
        "direction": "forward",
        "weight": weight
    }

BASE = "web/classic/src/components/table"

# ============================================================
# 1. SelectionNotification.jsx
# ============================================================
p = f"{BASE}/models/components/SelectionNotification.jsx"
nodes.append(file_node(p, "SelectionNotification.jsx", "file",
    "模型选择通知组件，在用户选中或取消选中模型时显示操作提示信息，支持带有时效性的通知。",
    ["notification", "component", "model-management", "ui-feedback"],
    "moderate"))
nodes.append(func_node(p, "SelectionNotification", 31, 98,
    "React 组件，监听模型选中状态变化并显示通知，包含自动关闭逻辑。",
    ["react-component", "notification", "selection-tracking"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:SelectionNotification", "contains", 1.0))

# 2. models/index.jsx
p = f"{BASE}/models/index.jsx"
nodes.append(file_node(p, "index.jsx", "file",
    "模型管理页面入口组件，组装模型表格、筛选器、操作按钮和多个编辑弹窗，提供完整的模型管理界面。",
    ["entry-point", "page", "model-management", "table"],
    "complex"))
nodes.append(func_node(p, "ModelsPage", 37, 208,
    "模型管理主页面组件，集成模型数据加载、供应商编辑弹窗、选项卡切换和分页功能。",
    ["react-component", "page", "model-management"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:ModelsPage", "contains", 1.0))

# 3. EditModelModal.jsx
p = f"{BASE}/models/modals/EditModelModal.jsx"
nodes.append(file_node(p, "EditModelModal.jsx", "file",
    "模型编辑弹窗组件，提供完整的模型配置表单，包括供应商选择、标签管理、端点配置、名称规则和定价设置。",
    ["modal", "model-editing", "form", "configuration"],
    "complex",
    "大型表单组件，包含多层级配置项：供应商绑定、预填充分组、名称规则、标签归一化、端点模型映射和动态定价。"))
nodes.append(func_node(p, "EditModelModal", 62, 552,
    "模型编辑/创建弹窗，支持模型的所有属性配置，包括标签、端点、名称规则和定价。",
    ["react-component", "modal", "form", "model-configuration"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:EditModelModal", "contains", 1.0))

# 4. EditPrefillGroupModal.jsx
p = f"{BASE}/models/modals/EditPrefillGroupModal.jsx"
nodes.append(file_node(p, "EditPrefillGroupModal.jsx", "file",
    "预填充分组编辑弹窗，用于管理模型配置中的标签分组和端点分组数据。",
    ["modal", "prefill-group", "configuration", "form"],
    "complex"))
nodes.append(func_node(p, "EditPrefillGroupModal", 53, 273,
    "预填充分组编辑/创建弹窗，支持标签类型和端点类型两种分组模式的增删改。",
    ["react-component", "modal", "form", "prefill-group"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:EditPrefillGroupModal", "contains", 1.0))

# 5. EditVendorModal.jsx
p = f"{BASE}/models/modals/EditVendorModal.jsx"
nodes.append(file_node(p, "EditVendorModal.jsx", "file",
    "供应商编辑弹窗，用于创建或修改AI供应商的基本信息和配置。",
    ["modal", "vendor", "configuration", "form"],
    "moderate"))
nodes.append(func_node(p, "EditVendorModal", 28, 184,
    "供应商编辑/创建弹窗组件，包含供应商名称、类型和配置信息的表单管理。",
    ["react-component", "modal", "form", "vendor-management"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:EditVendorModal", "contains", 1.0))

# 6. MissingModelsModal.jsx
p = f"{BASE}/models/modals/MissingModelsModal.jsx"
nodes.append(file_node(p, "MissingModelsModal.jsx", "file",
    "缺失模型弹窗，展示上游供应商有但本地未配置的模型列表，支持搜索和分页，并引导用户快速配置。",
    ["modal", "model-sync", "discovery", "search"],
    "moderate"))
nodes.append(func_node(p, "MissingModelsModal", 39, 196,
    "缺失模型浏览弹窗，从API获取缺失模型列表，支持关键词搜索、分页和引导配置操作。",
    ["react-component", "modal", "model-sync", "search"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:MissingModelsModal", "contains", 1.0))

# 7. PrefillGroupManagement.jsx
p = f"{BASE}/models/modals/PrefillGroupManagement.jsx"
nodes.append(file_node(p, "PrefillGroupManagement.jsx", "file",
    "预填充分组管理弹窗，以表格形式展示所有预填充分组，支持编辑和删除操作。",
    ["modal", "prefill-group", "management", "table"],
    "complex"))
nodes.append(func_node(p, "PrefillGroupManagement", 55, 306,
    "预填充分组管理组件，加载并展示所有分组，支持标签和端点分组的编辑、删除和新增。",
    ["react-component", "modal", "management", "prefill-group"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:PrefillGroupManagement", "contains", 1.0))

# 8. SyncWizardModal.jsx
p = f"{BASE}/models/modals/SyncWizardModal.jsx"
nodes.append(file_node(p, "SyncWizardModal.jsx", "file",
    "同步向导弹窗，引导用户通过多步骤流程将上游供应商的模型同步到本地配置。",
    ["modal", "wizard", "model-sync", "guided-flow"],
    "moderate"))
nodes.append(func_node(p, "SyncWizardModal", 24, 133,
    "多步骤同步向导组件，引导用户选择同步方式和参数，完成模型从上游供应商的导入。",
    ["react-component", "modal", "wizard", "model-sync"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:SyncWizardModal", "contains", 1.0))

# 9. UpstreamConflictModal.jsx
p = f"{BASE}/models/modals/UpstreamConflictModal.jsx"
nodes.append(file_node(p, "UpstreamConflictModal.jsx", "file",
    "上游冲突解决弹窗，当同步模型时存在字段冲突，提供逐字段选择合并方案的交互界面。",
    ["modal", "conflict-resolution", "model-sync", "data-merge"],
    "complex"))
nodes.append(func_node(p, "UpstreamConflictModal", 48, 322,
    "上游同步冲突解决组件，展示冲突模型列表和字段差异，支持逐字段选择保留哪个版本的数据。",
    ["react-component", "modal", "conflict-resolution", "data-merge"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:UpstreamConflictModal", "contains", 1.0))

# 10. RedemptionsActions.jsx
p = f"{BASE}/redemptions/RedemptionsActions.jsx"
nodes.append(file_node(p, "RedemptionsActions.jsx", "file",
    "兑换码操作按钮组件，提供新增兑换码的按钮入口。",
    ["actions", "button", "redemption-management"],
    "simple"))
nodes.append(func_node(p, "RedemptionsActions", 23, 69,
    "兑换码操作栏组件，包含新增兑换码按钮，触发编辑弹窗。",
    ["react-component", "actions", "button"],
    "simple"))
edges.append(edge(f"file:{p}", f"function:{p}:RedemptionsActions", "contains", 1.0))

# 11. RedemptionsColumnDefs.jsx
p = f"{BASE}/redemptions/RedemptionsColumnDefs.jsx"
nodes.append(file_node(p, "RedemptionsColumnDefs.jsx", "file",
    "兑换码表格列定义文件，导出列配置和辅助渲染函数，包括状态显示、时间戳格式化、配额渲染和操作菜单。",
    ["column-definitions", "table", "redemption-management", "render-helpers"],
    "complex"))
nodes.append(func_node(p, "renderStatus", 51, 74,
    "渲染兑换码状态列，根据状态值和是否过期显示对应的标签样式。",
    ["render-helper", "status-display", "tag"],
    "moderate"))
nodes.append(func_node(p, "getRedemptionsColumns", 79, 222,
    "构建兑换码表格的完整列定义数组，包含所有列的配置、渲染函数和操作菜单。",
    ["column-definitions", "table-config", "exported"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:renderStatus", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:getRedemptionsColumns", "contains", 1.0))

# 12. RedemptionsDescription.jsx
p = f"{BASE}/redemptions/RedemptionsDescription.jsx"
nodes.append(file_node(p, "RedemptionsDescription.jsx", "file",
    "兑换码页面描述组件，显示兑换码功能的说明文字和紧凑模式切换。",
    ["description", "compact-mode", "redemption-management"],
    "simple"))

# 13. RedemptionsFilters.jsx
p = f"{BASE}/redemptions/RedemptionsFilters.jsx"
nodes.append(file_node(p, "RedemptionsFilters.jsx", "file",
    "兑换码筛选器组件，提供按兑换码名称和状态进行搜索过滤的表单。",
    ["filters", "search", "redemption-management", "form"],
    "simple"))
nodes.append(func_node(p, "RedemptionsFilters", 24, 91,
    "兑换码筛选表单组件，支持按名称模糊搜索和按状态筛选，包含重置功能。",
    ["react-component", "filters", "search-form"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:RedemptionsFilters", "contains", 1.0))

# 14. RedemptionsTable.jsx
p = f"{BASE}/redemptions/RedemptionsTable.jsx"
nodes.append(file_node(p, "RedemptionsTable.jsx", "file",
    "兑换码数据表格组件，使用CardTable容器展示兑换码列表，集成列定义和删除弹窗功能。",
    ["table", "redemption-management", "data-display"],
    "moderate"))
nodes.append(func_node(p, "RedemptionsTable", 30, 142,
    "兑换码表格组件，管理列显示、分页和删除确认弹窗的触发。",
    ["react-component", "table", "data-display"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:RedemptionsTable", "contains", 1.0))

# 15. redemptions/index.jsx
p = f"{BASE}/redemptions/index.jsx"
nodes.append(file_node(p, "index.jsx", "file",
    "兑换码管理页面入口组件，组装操作按钮、筛选器、表格和编辑弹窗，提供完整的兑换码管理界面。",
    ["entry-point", "page", "redemption-management", "table"],
    "moderate"))
nodes.append(func_node(p, "RedemptionsPage", 31, 120,
    "兑换码管理主页面，集成数据加载、筛选、分页和编辑弹窗的容器组件。",
    ["react-component", "page", "redemption-management"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:RedemptionsPage", "contains", 1.0))

# 16. DeleteRedemptionModal.jsx
p = f"{BASE}/redemptions/modals/DeleteRedemptionModal.jsx"
nodes.append(file_node(p, "DeleteRedemptionModal.jsx", "file",
    "兑换码删除确认弹窗，在用户确认后调用API删除指定兑换码。",
    ["modal", "delete", "redemption-management", "confirmation"],
    "simple"))
nodes.append(func_node(p, "DeleteRedemptionModal", 24, 56,
    "删除兑换码确认弹窗，提供二次确认机制后执行删除操作。",
    ["react-component", "modal", "delete", "confirmation"],
    "simple"))
edges.append(edge(f"file:{p}", f"function:{p}:DeleteRedemptionModal", "contains", 1.0))

# 17. EditRedemptionModal.jsx
p = f"{BASE}/redemptions/modals/EditRedemptionModal.jsx"
nodes.append(file_node(p, "EditRedemptionModal.jsx", "file",
    "兑换码编辑弹窗，提供完整的兑换码创建和编辑表单，包括配额设置、过期时间、IP限制和密钥导出功能。",
    ["modal", "redemption-editing", "form", "quota-management"],
    "complex"))
nodes.append(func_node(p, "EditRedemptionModal", 59, 390,
    "兑换码编辑/创建弹窗，管理兑换码的全部属性，支持配额单位转换、过期时间设置和批量导出。",
    ["react-component", "modal", "form", "quota-management"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:EditRedemptionModal", "contains", 1.0))

# 18. SubscriptionsActions.jsx
p = f"{BASE}/subscriptions/SubscriptionsActions.jsx"
nodes.append(file_node(p, "SubscriptionsActions.jsx", "file",
    "订阅计划操作按钮组件，提供新增订阅计划的按钮入口。",
    ["actions", "button", "subscription-management"],
    "simple"))

# 19. SubscriptionsColumnDefs.jsx
p = f"{BASE}/subscriptions/SubscriptionsColumnDefs.jsx"
nodes.append(file_node(p, "SubscriptionsColumnDefs.jsx", "file",
    "订阅计划表格列定义文件，包含计划标题、价格、时长、启用状态、支付配置和操作菜单的渲染函数。",
    ["column-definitions", "table", "subscription-management", "render-helpers"],
    "complex"))
nodes.append(func_node(p, "formatDuration", 37, 50,
    "格式化订阅计划时长，将数值和单位转换为可读的中文描述。",
    ["render-helper", "formatting", "duration"],
    "simple"))
nodes.append(func_node(p, "formatResetPeriod", 52, 65,
    "格式化配额重置周期，将天/月/年数值转换为友好的中文描述。",
    ["render-helper", "formatting", "reset-period"],
    "simple"))
nodes.append(func_node(p, "renderPlanTitle", 67, 126,
    "渲染订阅计划标题列，展示计划名称、价格、时长和重置周期的组合信息。",
    ["render-helper", "plan-display", "composite"],
    "moderate"))
nodes.append(func_node(p, "renderEnabled", 149, 169,
    "渲染订阅计划启用状态列，显示启用/禁用的开关组件。",
    ["render-helper", "toggle", "status-display"],
    "moderate"))
nodes.append(func_node(p, "renderPaymentConfig", 205, 229,
    "渲染支付配置列，根据是否启用电子支付显示不同的支付方式标签。",
    ["render-helper", "payment-config", "tag"],
    "moderate"))
nodes.append(func_node(p, "renderOperations", 231, 290,
    "渲染订阅计划操作列，提供编辑、启停切换和操作菜单按钮。",
    ["render-helper", "operations", "action-menu"],
    "moderate"))
nodes.append(func_node(p, "getSubscriptionsColumns", 292, 375,
    "构建订阅计划表格的完整列定义数组，组装所有列的渲染函数和配置。",
    ["column-definitions", "table-config", "exported"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:formatDuration", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:formatResetPeriod", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderPlanTitle", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderEnabled", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderPaymentConfig", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderOperations", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:getSubscriptionsColumns", "contains", 1.0))

# 20. SubscriptionsDescription.jsx
p = f"{BASE}/subscriptions/SubscriptionsDescription.jsx"
nodes.append(file_node(p, "SubscriptionsDescription.jsx", "file",
    "订阅计划页面描述组件，显示订阅功能的说明文字和紧凑模式切换。",
    ["description", "compact-mode", "subscription-management"],
    "simple"))

# 21. SubscriptionsTable.jsx
p = f"{BASE}/subscriptions/SubscriptionsTable.jsx"
nodes.append(file_node(p, "SubscriptionsTable.jsx", "file",
    "订阅计划数据表格组件，使用CardTable展示订阅计划列表，根据上下文控制列的显示。",
    ["table", "subscription-management", "data-display"],
    "moderate"))
nodes.append(func_node(p, "SubscriptionsTable", 29, 86,
    "订阅计划表格组件，管理列可见性和列表数据显示。",
    ["react-component", "table", "data-display"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:SubscriptionsTable", "contains", 1.0))

# 22. subscriptions/index.jsx
p = f"{BASE}/subscriptions/index.jsx"
nodes.append(file_node(p, "index.jsx", "file",
    "订阅计划管理页面入口组件，组装操作按钮、描述、表格和编辑弹窗，支持合规性状态检查。",
    ["entry-point", "page", "subscription-management", "table"],
    "moderate"))
nodes.append(func_node(p, "SubscriptionsPage", 33, 137,
    "订阅计划管理主页面，集成数据加载、合规性检查、编辑弹窗和分页的容器组件。",
    ["react-component", "page", "subscription-management"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:SubscriptionsPage", "contains", 1.0))

# 23. AddEditSubscriptionModal.jsx
p = f"{BASE}/subscriptions/modals/AddEditSubscriptionModal.jsx"
nodes.append(file_node(p, "AddEditSubscriptionModal.jsx", "file",
    "订阅计划编辑弹窗，提供完整的订阅计划创建和编辑表单，包括分组、配额、价格、时长、重置周期和支付配置。",
    ["modal", "subscription-editing", "form", "configuration"],
    "complex",
    "大型表单组件，涵盖订阅计划的完整配置项：分组选择、配额设置、价格单位、时长模式、重置周期和支付方式。"))
nodes.append(func_node(p, "AddEditSubscriptionModal", 67, 551,
    "订阅计划编辑/创建弹窗，管理计划的所有属性，包括分组、配额分配、价格配置和生命周期参数。",
    ["react-component", "modal", "form", "subscription-configuration"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:AddEditSubscriptionModal", "contains", 1.0))

# 24. TaskLogsActions.jsx
p = f"{BASE}/task-logs/TaskLogsActions.jsx"
nodes.append(file_node(p, "TaskLogsActions.jsx", "file",
    "任务日志操作按钮组件，提供紧凑模式切换按钮。",
    ["actions", "compact-mode", "task-logs"],
    "simple"))

# 25. TaskLogsColumnDefs.jsx
p = f"{BASE}/task-logs/TaskLogsColumnDefs.jsx"
nodes.append(file_node(p, "TaskLogsColumnDefs.jsx", "file",
    "任务日志表格列定义文件，包含时间戳、时长、类型、平台、状态等列的渲染函数和完整列配置。",
    ["column-definitions", "table", "task-logs", "render-helpers"],
    "complex"))
nodes.append(func_node(p, "renderTimestamp", 67, 78,
    "渲染时间戳列，将秒级时间戳转换为格式化的日期时间字符串。",
    ["render-helper", "timestamp", "formatting"],
    "simple"))
nodes.append(func_node(p, "renderDuration", 80, 91,
    "渲染任务执行时长列，计算提交时间和完成时间之间的差值。",
    ["render-helper", "duration", "calculation"],
    "simple"))
nodes.append(func_node(p, "renderType", 93, 144,
    "渲染任务类型列，根据任务类型返回对应的中文标签和颜色。",
    ["render-helper", "type-display", "tag"],
    "moderate"))
nodes.append(func_node(p, "renderPlatform", 146, 171,
    "渲染平台列，根据渠道值匹配对应的平台名称进行显示。",
    ["render-helper", "platform-display", "channel"],
    "moderate"))
nodes.append(func_node(p, "renderStatus", 173, 234,
    "渲染任务状态列，根据任务类型和状态值返回对应的中文状态标签。",
    ["render-helper", "status-display", "tag"],
    "moderate"))
nodes.append(func_node(p, "getTaskLogsColumns", 236, 450,
    "构建任务日志表格的完整列定义数组，包括所有列渲染、多媒体预览、条件操作菜单和自定义宽度。",
    ["column-definitions", "table-config", "exported"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:renderTimestamp", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderDuration", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderType", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderPlatform", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderStatus", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:getTaskLogsColumns", "contains", 1.0))

# 26. TaskLogsFilters.jsx
p = f"{BASE}/task-logs/TaskLogsFilters.jsx"
nodes.append(file_node(p, "TaskLogsFilters.jsx", "file",
    "任务日志筛选器组件，提供按日期范围、任务ID和模型名称进行搜索过滤的表单。",
    ["filters", "search", "task-logs", "date-range"],
    "moderate"))
nodes.append(func_node(p, "TaskLogsFilters", 26, 129,
    "任务日志筛选表单组件，支持日期范围预设、任务ID精确搜索和模型名称模糊搜索。",
    ["react-component", "filters", "search-form", "date-range"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:TaskLogsFilters", "contains", 1.0))

# 27. TaskLogsTable.jsx
p = f"{BASE}/task-logs/TaskLogsTable.jsx"
nodes.append(file_node(p, "TaskLogsTable.jsx", "file",
    "任务日志数据表格组件，使用CardTable展示任务日志列表，支持自定义列可见性管理。",
    ["table", "task-logs", "data-display", "column-visibility"],
    "moderate"))
nodes.append(func_node(p, "TaskLogsTable", 29, 110,
    "任务日志表格组件，管理列定义、可见列过滤和数据显示。",
    ["react-component", "table", "data-display"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:TaskLogsTable", "contains", 1.0))

# 28. task-logs/index.jsx
p = f"{BASE}/task-logs/index.jsx"
nodes.append(file_node(p, "index.jsx", "file",
    "任务日志页面入口组件，组装操作按钮、筛选器、表格和多个弹窗（音频预览、列选择、内容查看）。",
    ["entry-point", "page", "task-logs", "table"],
    "moderate"))
nodes.append(func_node(p, "TaskLogsPage", 33, 76,
    "任务日志主页面，集成数据加载、筛选、弹窗管理和分页的容器组件。",
    ["react-component", "page", "task-logs"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:TaskLogsPage", "contains", 1.0))

# 29. AudioPreviewModal.jsx
p = f"{BASE}/task-logs/modals/AudioPreviewModal.jsx"
nodes.append(file_node(p, "AudioPreviewModal.jsx", "file",
    "音频预览弹窗，展示任务日志中的音频片段列表，每个片段支持播放、复制链接和新窗口打开。",
    ["modal", "audio-preview", "media", "task-logs"],
    "moderate"))
nodes.append(func_node(p, "AudioClipCard", 34, 147,
    "音频片段卡片组件，管理单个音频的播放状态、错误处理和操作按钮（复制/新窗口打开）。",
    ["react-component", "audio-player", "media-control"],
    "moderate"))
nodes.append(func_node(p, "AudioPreviewModal", 149, 179,
    "音频预览弹窗容器，展示所有音频片段的列表并管理弹窗开关。",
    ["react-component", "modal", "audio-list"],
    "simple"))
edges.append(edge(f"file:{p}", f"function:{p}:AudioClipCard", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:AudioPreviewModal", "contains", 1.0))

# 30. ColumnSelectorModal.jsx
p = f"{BASE}/task-logs/modals/ColumnSelectorModal.jsx"
nodes.append(file_node(p, "ColumnSelectorModal.jsx", "file",
    "列选择器弹窗，允许用户自定义任务日志表格中哪些列可见，支持全选/取消全选和单列切换。",
    ["modal", "column-selector", "customization", "task-logs"],
    "simple"))
nodes.append(func_node(p, "ColumnSelectorModal", 24, 101,
    "列可见性选择弹窗，提供列的全选/取消全选和单列切换功能。",
    ["react-component", "modal", "column-visibility"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:ColumnSelectorModal", "contains", 1.0))

# 31. ContentModal.jsx
p = f"{BASE}/task-logs/modals/ContentModal.jsx"
nodes.append(file_node(p, "ContentModal.jsx", "file",
    "内容查看弹窗，用于展示任务日志中的图片和视频内容，支持复制URL和新窗口打开。",
    ["modal", "content-viewer", "media", "task-logs"],
    "moderate"))
nodes.append(func_node(p, "ContentModal", 27, 177,
    "多媒体内容查看弹窗，支持图片和视频的展示、复制链接和在新窗口中打开。",
    ["react-component", "modal", "media-viewer"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:ContentModal", "contains", 1.0))

# 32. TokensActions.jsx
p = f"{BASE}/tokens/TokensActions.jsx"
nodes.append(file_node(p, "TokensActions.jsx", "file",
    "令牌操作按钮组件，提供新增令牌、批量复制和批量删除的按钮入口。",
    ["actions", "button", "token-management", "batch-operations"],
    "moderate"))
nodes.append(func_node(p, "TokensActions", 26, 114,
    "令牌操作栏组件，包含新增、批量复制和批量删除令牌的操作按钮，管理选中令牌的批量操作弹窗。",
    ["react-component", "actions", "batch-operations"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:TokensActions", "contains", 1.0))

# 33. TokensColumnDefs.jsx
p = f"{BASE}/tokens/TokensColumnDefs.jsx"
nodes.append(file_node(p, "TokensColumnDefs.jsx", "file",
    "令牌表格列定义文件，包含状态、分组、密钥、模型限制、IP限制、配额用量和操作菜单的渲染函数。",
    ["column-definitions", "table", "token-management", "render-helpers"],
    "complex"))
nodes.append(func_node(p, "renderStatus", 64, 88,
    "渲染令牌状态列，根据状态值显示对应的标签（启用/禁用/已过期等）。",
    ["render-helper", "status-display", "tag"],
    "moderate"))
nodes.append(func_node(p, "renderGroupColumn", 91, 118,
    "渲染令牌分组列，显示令牌所属用户组信息，支持默认组标记。",
    ["render-helper", "group-display", "tag"],
    "moderate"))
nodes.append(func_node(p, "renderTokenKey", 121, 194,
    "渲染令牌密钥列，支持显示/隐藏切换、复制密钥和复制连接字符串功能。",
    ["render-helper", "key-display", "copy", "security"],
    "moderate"))
nodes.append(func_node(p, "renderModelLimits", 197, 255,
    "渲染模型限制列，解析令牌的模型访问限制并分类展示已匹配和未匹配的模型。",
    ["render-helper", "model-limits", "categorization"],
    "moderate"))
nodes.append(func_node(p, "renderAllowIps", 258, 295,
    "渲染IP白名单列，解析并展示允许访问的IP地址列表，支持超过阈值的折叠显示。",
    ["render-helper", "ip-display", "security"],
    "moderate"))
nodes.append(func_node(p, "renderQuotaUsage", 298, 349,
    "渲染配额用量列，展示令牌的配额使用进度条，包含已用/总量/剩余和百分比信息。",
    ["render-helper", "quota-display", "progress-bar"],
    "moderate"))
nodes.append(func_node(p, "renderOperations", 352, 467,
    "渲染令牌操作列，提供聊天链接、启停管理、编辑和删除等操作按钮。",
    ["render-helper", "operations", "action-menu"],
    "complex"))
nodes.append(func_node(p, "getTokensColumns", 469, 574,
    "构建令牌表格的完整列定义数组，组装所有列的渲染函数、排序和筛选配置。",
    ["column-definitions", "table-config", "exported"],
    "complex"))
edges.append(edge(f"file:{p}", f"function:{p}:renderStatus", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderGroupColumn", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderTokenKey", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderModelLimits", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderAllowIps", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderQuotaUsage", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:renderOperations", "contains", 1.0))
edges.append(edge(f"file:{p}", f"function:{p}:getTokensColumns", "contains", 1.0))

# 34. TokensDescription.jsx
p = f"{BASE}/tokens/TokensDescription.jsx"
nodes.append(file_node(p, "TokensDescription.jsx", "file",
    "令牌页面描述组件，显示令牌功能的说明文字和紧凑模式切换。",
    ["description", "compact-mode", "token-management"],
    "simple"))

# 35. TokensFilters.jsx
p = f"{BASE}/tokens/TokensFilters.jsx"
nodes.append(file_node(p, "TokensFilters.jsx", "file",
    "令牌筛选器组件，提供按令牌名称和密钥进行搜索过滤的表单。",
    ["filters", "search", "token-management", "form"],
    "simple"))
nodes.append(func_node(p, "TokensFilters", 24, 104,
    "令牌筛选表单组件，支持按名称模糊搜索和按密钥精确搜索，包含重置功能。",
    ["react-component", "filters", "search-form"],
    "moderate"))
edges.append(edge(f"file:{p}", f"function:{p}:TokensFilters", "contains", 1.0))

# ============================================================
# IMPORT EDGES - one per entry in batchImportData
# ============================================================
for file_path, imports in batchImportData.items():
    for target in imports:
        edges.append(edge(f"file:{file_path}", f"file:{target}", "imports", 0.7))

# ============================================================
# CROSS-REFERENCE EDGES (within this batch)
# ============================================================

# models/index.jsx imports modals
edges.append(edge(
    f"file:{BASE}/models/index.jsx",
    f"function:{BASE}/models/modals/EditModelModal.jsx:EditModelModal",
    "calls", 0.8))

# PrefillGroupManagement imports EditPrefillGroupModal
edges.append(edge(
    f"file:{BASE}/models/modals/PrefillGroupManagement.jsx",
    f"function:{BASE}/models/modals/EditPrefillGroupModal.jsx:EditPrefillGroupModal",
    "depends_on", 0.6))

# RedemptionsTable imports DeleteRedemptionModal
edges.append(edge(
    f"file:{BASE}/redemptions/RedemptionsTable.jsx",
    f"function:{BASE}/redemptions/modals/DeleteRedemptionModal.jsx:DeleteRedemptionModal",
    "depends_on", 0.6))

# redemptions/index.jsx imports EditRedemptionModal
edges.append(edge(
    f"file:{BASE}/redemptions/index.jsx",
    f"function:{BASE}/redemptions/modals/EditRedemptionModal.jsx:EditRedemptionModal",
    "calls", 0.8))

# subscriptions/index.jsx imports AddEditSubscriptionModal
edges.append(edge(
    f"file:{BASE}/subscriptions/index.jsx",
    f"function:{BASE}/subscriptions/modals/AddEditSubscriptionModal.jsx:AddEditSubscriptionModal",
    "calls", 0.8))

# task-logs/index.jsx imports modals
edges.append(edge(
    f"file:{BASE}/task-logs/index.jsx",
    f"function:{BASE}/task-logs/modals/AudioPreviewModal.jsx:AudioPreviewModal",
    "calls", 0.8))
edges.append(edge(
    f"file:{BASE}/task-logs/index.jsx",
    f"function:{BASE}/task-logs/modals/ColumnSelectorModal.jsx:ColumnSelectorModal",
    "calls", 0.8))
edges.append(edge(
    f"file:{BASE}/task-logs/index.jsx",
    f"function:{BASE}/task-logs/modals/ContentModal.jsx:ContentModal",
    "calls", 0.8))

# TokensActions imports copy and delete modals (same batch, but those modals are in batch 7)
# Just note the relationship

# ============================================================
# SPLIT INTO 2 PARTS
# ============================================================

# Sort files alphabetically for deterministic splitting
all_paths = sorted(set(
    [n["filePath"] for n in nodes if "filePath" in n]
))

N = len(all_paths)
parts = 2
chunk_size = (N + parts - 1) // parts

part_files = []
for i in range(parts):
    start = i * chunk_size
    end = min(start + chunk_size, N)
    part_files.append(set(all_paths[start:end]))

print(f"Total files: {N}, chunk_size: {chunk_size}")
for i, pf in enumerate(part_files):
    print(f"Part {i+1}: {len(pf)} files")

# Partition nodes
for i in range(parts):
    part_nodes = []
    for n in nodes:
        fp = n.get("filePath")
        if fp is None:
            # Non-file nodes (shouldn't happen in this batch)
            part_nodes.append(n)
        elif fp in part_files[i]:
            part_nodes.append(n)

    # Partition edges: source's filePath must be in this part
    part_edges = []
    node_ids = set(n["id"] for n in part_nodes)
    for e in edges:
        src = e["source"]
        # Extract filePath from source
        if src.startswith("file:"):
            src_fp = src[5:]
        elif src.startswith("function:"):
            # function:<path>:<name>
            parts_src = src.split(":", 2)
            src_fp = parts_src[1] if len(parts_src) > 1 else ""
        else:
            src_fp = ""
        if src_fp in part_files[i]:
            part_edges.append(e)

    output = {"nodes": part_nodes, "edges": part_edges}
    out_path = f"/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-6-part-{i+1}.json"
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"Part {i+1}: {len(part_nodes)} nodes, {len(part_edges)} edges -> {out_path}")

# Verify total edges match expected
total_edge_count = sum(len(json.load(open(f"/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-6-part-{i+1}.json"))["edges"]) for i in range(parts))
total_node_count = sum(len(json.load(open(f"/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-6-part-{i+1}.json"))["nodes"]) for i in range(parts))
import_edge_count = sum(1 for e in edges if e["type"] == "imports")
print(f"\nTotal across all parts: {total_node_count} nodes, {total_edge_count} edges")
print(f"Import edges: {import_edge_count} (expected 89)")
