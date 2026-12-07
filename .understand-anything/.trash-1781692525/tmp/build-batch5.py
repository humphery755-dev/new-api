import json

# Read extraction results
with open("/home/humphery/workspace/new-api-dev/.understand-anything/tmp/ua-file-extract-results-5.json") as f:
    data = json.load(f)

results = data["results"]

# Build structured data per file
files_info = {}
for r in results:
    path = r["path"]
    funcs = r.get("functions", [])
    exports = r.get("exports", [])
    metrics = r.get("metrics", {})
    
    # Determine significant functions (10+ lines or exported)
    sig_funcs = []
    exported_names = {e["name"] for e in exports}
    for fn in funcs:
        line_count = fn["endLine"] - fn["startLine"] + 1
        if line_count >= 10 or fn["name"] in exported_names:
            sig_funcs.append(fn)
    
    files_info[path] = {
        "language": r["language"],
        "totalLines": r["totalLines"],
        "nonEmptyLines": r["nonEmptyLines"],
        "significantFunctions": sig_funcs,
        "exports": exports,
        "metrics": metrics,
        "callGraph": r.get("callGraph", [])
    }

# Batch import data from dispatch
batchImportData = {
    "web/classic/src/components/table/model-deployments/modals/ViewLogsModal.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-pricing/filter/PricingDisplaySettings.jsx": ["web/classic/src/components/common/ui/SelectableButtonGroup.jsx"],
    "web/classic/src/components/table/model-pricing/filter/PricingEndpointTypes.jsx": ["web/classic/src/components/common/ui/SelectableButtonGroup.jsx"],
    "web/classic/src/components/table/model-pricing/filter/PricingGroups.jsx": ["web/classic/src/components/common/ui/SelectableButtonGroup.jsx"],
    "web/classic/src/components/table/model-pricing/filter/PricingQuotaTypes.jsx": ["web/classic/src/components/common/ui/SelectableButtonGroup.jsx"],
    "web/classic/src/components/table/model-pricing/filter/PricingTags.jsx": ["web/classic/src/components/common/ui/SelectableButtonGroup.jsx"],
    "web/classic/src/components/table/model-pricing/filter/PricingVendors.jsx": ["web/classic/src/components/common/ui/SelectableButtonGroup.jsx", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-pricing/layout/PricingPage.jsx": ["web/classic/src/components/table/model-pricing/layout/content/PricingContent.jsx", "web/classic/src/components/table/model-pricing/layout/PricingSidebar.jsx", "web/classic/src/components/table/model-pricing/modal/ModelDetailSideSheet.jsx", "web/classic/src/hooks/common/useIsMobile.js", "web/classic/src/hooks/model-pricing/useModelPricingData.jsx"],
    "web/classic/src/components/table/model-pricing/layout/PricingSidebar.jsx": ["web/classic/src/components/table/model-pricing/filter/PricingEndpointTypes.jsx", "web/classic/src/components/table/model-pricing/filter/PricingGroups.jsx", "web/classic/src/components/table/model-pricing/filter/PricingQuotaTypes.jsx", "web/classic/src/components/table/model-pricing/filter/PricingTags.jsx", "web/classic/src/components/table/model-pricing/filter/PricingVendors.jsx", "web/classic/src/helpers/utils.jsx", "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js"],
    "web/classic/src/components/table/model-pricing/layout/content/PricingContent.jsx": ["web/classic/src/components/table/model-pricing/layout/content/PricingView.jsx", "web/classic/src/components/table/model-pricing/layout/header/PricingTopSection.jsx"],
    "web/classic/src/components/table/model-pricing/layout/content/PricingView.jsx": ["web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx", "web/classic/src/components/table/model-pricing/view/table/PricingTable.jsx"],
    "web/classic/src/components/table/model-pricing/layout/header/PricingTopSection.jsx": ["web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroWithSkeleton.jsx", "web/classic/src/components/table/model-pricing/layout/header/SearchActions.jsx", "web/classic/src/components/table/model-pricing/modal/PricingFilterModal.jsx"],
    "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntro.jsx": ["web/classic/src/components/table/model-pricing/layout/header/SearchActions.jsx", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroSkeleton.jsx": [],
    "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroWithSkeleton.jsx": ["web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntro.jsx", "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroSkeleton.jsx", "web/classic/src/hooks/common/useMinimumLoadingTime.js"],
    "web/classic/src/components/table/model-pricing/layout/header/SearchActions.jsx": [],
    "web/classic/src/components/table/model-pricing/modal/ModelDetailSideSheet.jsx": ["web/classic/src/components/table/model-pricing/modal/components/DynamicPricingBreakdown.jsx", "web/classic/src/components/table/model-pricing/modal/components/ModelBasicInfo.jsx", "web/classic/src/components/table/model-pricing/modal/components/ModelEndpoints.jsx", "web/classic/src/components/table/model-pricing/modal/components/ModelHeader.jsx", "web/classic/src/components/table/model-pricing/modal/components/ModelPricingTable.jsx", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/model-pricing/modal/PricingFilterModal.jsx": ["web/classic/src/components/table/model-pricing/modal/components/FilterModalContent.jsx", "web/classic/src/components/table/model-pricing/modal/components/FilterModalFooter.jsx", "web/classic/src/helpers/utils.jsx"],
    "web/classic/src/components/table/model-pricing/modal/components/DynamicPricingBreakdown.jsx": ["web/classic/src/constants/index.js", "web/classic/src/helpers/index.js", "web/classic/src/pages/Setting/Ratio/components/requestRuleExpr.js"],
    "web/classic/src/components/table/model-pricing/modal/components/FilterModalContent.jsx": ["web/classic/src/components/table/model-pricing/filter/PricingDisplaySettings.jsx", "web/classic/src/components/table/model-pricing/filter/PricingEndpointTypes.jsx", "web/classic/src/components/table/model-pricing/filter/PricingGroups.jsx", "web/classic/src/components/table/model-pricing/filter/PricingQuotaTypes.jsx", "web/classic/src/components/table/model-pricing/filter/PricingTags.jsx", "web/classic/src/components/table/model-pricing/filter/PricingVendors.jsx", "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js"],
    "web/classic/src/components/table/model-pricing/modal/components/FilterModalFooter.jsx": [],
    "web/classic/src/components/table/model-pricing/modal/components/ModelBasicInfo.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-pricing/modal/components/ModelEndpoints.jsx": [],
    "web/classic/src/components/table/model-pricing/modal/components/ModelHeader.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-pricing/modal/components/ModelPricingTable.jsx": ["web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/model-pricing/view/card/PricingCardSkeleton.jsx": [],
    "web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx": ["web/classic/src/components/common/ui/RenderUtils.jsx", "web/classic/src/components/table/model-pricing/view/card/PricingCardSkeleton.jsx", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useIsMobile.js", "web/classic/src/hooks/common/useMinimumLoadingTime.js"],
    "web/classic/src/components/table/model-pricing/view/table/PricingTable.jsx": ["web/classic/src/components/table/model-pricing/view/table/PricingTableColumns.jsx"],
    "web/classic/src/components/table/model-pricing/view/table/PricingTableColumns.jsx": ["web/classic/src/components/common/ui/RenderUtils.jsx", "web/classic/src/helpers/index.js", "web/classic/src/hooks/common/useIsMobile.js"],
    "web/classic/src/components/table/models/ModelsActions.jsx": ["web/classic/src/components/common/ui/CompactModeToggle.jsx", "web/classic/src/components/table/models/components/SelectionNotification.jsx", "web/classic/src/components/table/models/modals/EditPrefillGroupModal.jsx", "web/classic/src/components/table/models/modals/MissingModelsModal.jsx", "web/classic/src/components/table/models/modals/PrefillGroupManagement.jsx", "web/classic/src/components/table/models/modals/SyncWizardModal.jsx", "web/classic/src/components/table/models/modals/UpstreamConflictModal.jsx", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/models/ModelsColumnDefs.jsx": ["web/classic/src/components/common/ui/RenderUtils.jsx", "web/classic/src/helpers/index.js"],
    "web/classic/src/components/table/models/ModelsDescription.jsx": ["web/classic/src/components/common/ui/CompactModeToggle.jsx"],
    "web/classic/src/components/table/models/ModelsFilters.jsx": [],
    "web/classic/src/components/table/models/ModelsTable.jsx": ["web/classic/src/components/common/ui/CardTable.jsx", "web/classic/src/components/table/models/ModelsColumnDefs.jsx"],
    "web/classic/src/components/table/models/ModelsTabs.jsx": ["web/classic/src/helpers/index.js"],
}

# File categorizations for summaries, tags, complexity
def get_file_summary(path, info):
    name = path.split("/")[-1].replace(".jsx", "")
    lines = info["nonEmptyLines"]
    lang = info["language"]
    
    summaries = {
        "ViewLogsModal": "模型部署日志查看弹窗组件，支持容器选择、实时日志拉取（轮询）、日志搜索过滤、日志下载和复制功能，提供容器状态展示和详情面板。",
        "PricingDisplaySettings": "定价显示设置过滤器组件，控制计费方式（按次/按量）、是否显示倍率、视图模式（卡片/表格）和 Token 单位等展示选项。",
        "PricingEndpointTypes": "定价端点类型过滤器组件，从所有模型中提取支持的端点类型并以可选择的按钮组展示，支持全部/按类型筛选并显示匹配数量。",
        "PricingGroups": "定价分组过滤器组件，按模型的价格分组（usableGroup）筛选，展示每个分组的模型数量。",
        "PricingQuotaTypes": "定价配额类型过滤器组件，支持按量计费（pay-per-token）和按次计费（pay-per-call）的切换筛选，显示各类型的模型数量。",
        "PricingTags": "定价标签过滤器组件，从模型 tags 字段中解析所有标签并以可选择按钮组展示，支持多选和数量统计。",
        "PricingVendors": "定价供应商过滤器组件，提取所有模型的供应商列表，展示供应商图标（LobeHub 图标集），支持搜索和数量统计。",
        "PricingPage": "模型定价页面主布局组件，整合侧边栏、内容区和模型详情侧边抽屉，支持移动端自适应布局。",
        "PricingSidebar": "定价页面侧边栏组件，整合所有定价过滤器（供应商、端点类型、分组、配额类型、标签）并提供重置筛选按钮。",
        "PricingContent": "定价内容区容器组件，组合顶部搜索/厂商介绍区（PricingTopSection）和定价视图区（PricingView）。",
        "PricingView": "定价视图切换组件，根据视图模式（卡片/表格）条件渲染 PricingCardView 或 PricingTable。",
        "PricingTopSection": "定价页面顶部区域组件，整合厂商介绍区域（带骨架屏）、搜索操作栏和筛选弹窗。",
        "PricingVendorIntro": "厂商介绍组件，展示供应商信息：头像（支持 LobeHub 图标或首字母回退）、模型总数、最低/最高价格区间，含未知厂商处理逻辑和加载完成回调。",
        "PricingVendorIntroSkeleton": "厂商介绍组件的骨架屏占位组件，为信息卡片区域提供加载时的动画占位效果，模拟真实内容布局。",
        "PricingVendorIntroWithSkeleton": "厂商介绍包装组件，在数据加载期间显示骨架屏（PricingVendorIntroSkeleton），加载完成后切换为实际内容组件（PricingVendorIntro），使用 useMinimumLoadingTime 确保最小加载时长。",
        "SearchActions": "搜索操作栏组件，提供模型搜索输入框（带防抖）、供应商筛选下拉和模型详情打开触发功能，显示模型总数信息。",
        "ModelDetailSideSheet": "模型详情侧边抽屉面板组件，整合模型头部信息、基本信息、端点列表和定价表，支持移动端全屏和桌面端侧边栏显示。",
        "PricingFilterModal": "定价筛选弹窗组件，以模态框形式呈现所有筛选器内容（FilterModalContent）和底部操作按钮（FilterModalFooter），支持重置筛选。",
        "DynamicPricingBreakdown": "动态定价分解详情组件，解析模型的计费表达式（支持分层定价和请求规则条件），展示价格分层明细、条件触发规则和 Token 换算提示，支持从 constants 读取计费变量标签。",
        "FilterModalContent": "筛选弹窗内容组件，在模态框中整合所有定价过滤器：显示设置、端点类型、分组、配额类型、标签、供应商，利用 usePricingFilterCounts 获取各过滤器计数。",
        "FilterModalFooter": "筛选弹窗底部按钮组件，提供取消和重置筛选两个操作按钮。",
        "ModelBasicInfo": "模型基本信息展示组件，显示模型描述、标签（支持字符串转彩色标签）、创建时间等基本信息。",
        "ModelEndpoints": "模型端点列表展示组件，渲染模型支持的 API 端点路径（支持代占位符替换），未设置时显示默认端点。",
        "ModelHeader": "模型详情头部组件，展示模型名称、图标（LobeHub 图标或首字母回退）、复制名称按钮和供应商信息。",
        "ModelPricingTable": "模型定价表格组件，按价格分组展示模型的定价详情，包含动态价格计算（calculateModelPrice）、分组启用判断和价格列配置，支持自动分组链展示。",
        "PricingCardSkeleton": "定价卡片骨架屏组件，在数据加载时展示模拟卡片布局的占位动画，模拟真实卡片的内容结构（头像、标题、标签、价格行）。",
        "PricingCardView": "定价卡片视图组件，以卡片形式展示模型定价，支持行选择、模型图标展示、标签渲染、动态价格汇总、分页、移动端适配和骨架屏加载状态。",
        "PricingTable": "定价表格视图组件，使用 Ant Design Table 展示模型定价数据，支持排序、筛选、行点击打开详情、分页和自适应列配置。",
        "PricingTableColumns": "定价表格列配置模块，定义表格的列结构，包含模型名称、配额类型、标签、端点、供应商、倍率等列的渲染逻辑，支持缓存价格计算结果。",
        "ModelsActions": "模型管理操作栏组件，提供批量操作（同步上游、删除、复制名称、添加到预填组、显示缺失模型）和单个模型操作（编辑、管理）按钮，管理多个模态框状态。",
        "ModelsColumnDefs": "模型表格列定义模块，定义模型管理表格的所有列结构（图标、名称、描述、供应商、分组、标签、端点、配额类型、绑定渠道、时间戳、操作），包含各列的渲染帮助函数。",
        "ModelsDescription": "模型页面描述横幅组件，展示模型管理页面的标题和说明文字，包含紧凑模式切换按钮。",
        "ModelsFilters": "模型筛选搜索表单组件，提供模型名称关键字搜索和标签筛选功能，搜索条件变化时自动触发查询。",
        "ModelsTable": "模型数据表格组件，使用卡片样式表格展示模型列表数据，利用 getModelsColumns 生成列定义，支持刷新和行选择。",
        "ModelsTabs": "模型供应商标签页切换组件，按供应商以标签页形式组织模型列表，支持编辑/删除供应商、添加新供应商，切换标签时重新加载对应数据。",
    }
    return summaries.get(name, f"{name} 组件，共 {lines} 行有效代码。")

def get_file_tags(path, name, info):
    tags = ["react-component", "frontend", "classic-ui"]
    
    if "filter" in path:
        tags.append("filter")
    if "modal" in path:
        tags.append("modal")
    if "layout" in path:
        tags.append("layout")
    if "Pricing" in name:
        tags.append("pricing")
    if "Model" in name and "model-pricing" not in path and "model-deployments" not in path:
        tags.append("model-management")
    if "model-deployments" in path:
        tags.append("deployment")
    if "Skeleton" in name:
        tags.append("skeleton")
        tags.append("loading-state")
    if "View" in name:
        tags.append("data-display")
    if "Table" in name:
        tags.append("table")
    if "Card" in name:
        tags.append("card")
    if "Sidebar" in name:
        tags.append("sidebar")
    if "Filter" in name or "filter" in path:
        if "filter" not in tags:
            tags.append("filter")
    if "Search" in name:
        tags.append("search")
    if "Columns" in name or "ColumnDefs" in name:
        tags.append("column-definition")
    if "Actions" in name:
        tags.append("actions")
    if "Tabs" in name:
        tags.append("tabs")
    if "Detail" in name:
        tags.append("detail-panel")
    if "Breakdown" in name:
        tags.append("dynamic-pricing")
    if "Intro" in name:
        tags.append("vendor-info")
    if "Logs" in name:
        tags.append("logging")
    
    return tags[:5] if len(tags) > 5 else tags

def get_complexity(nonEmptyLines):
    if nonEmptyLines < 50:
        return "simple"
    elif nonEmptyLines < 200:
        return "moderate"
    else:
        return "complex"

def get_function_summary(file_path, fn_name, start_line, end_line):
    line_count = end_line - start_line + 1
    summaries = {
        "ViewLogsModal": f"模型部署日志查看弹窗组件的主函数，管理容器列表、日志轮询拉取、搜索过滤、下载和复制等全部状态与交互逻辑（{line_count} 行）。",
        "PricingDisplaySettings": f"定价显示设置过滤组件，控制计费方式、倍率显示、视图模式和 Token 单位的切换（{line_count} 行）。",
        "PricingEndpointTypes": f"定价端点类型过滤组件，从模型数据中提取并展示所有支持的端点类型选项（{line_count} 行）。",
        "PricingGroups": f"定价分组过滤组件，按模型价格分组筛选并显示各组的模型数量（{line_count} 行）。",
        "PricingQuotaTypes": f"定价配额类型过滤组件，提供按量计费和按次计费两种类型的切换筛选（{line_count} 行）。",
        "PricingTags": f"定价标签过滤组件，解析模型标签并以可选择按钮组展示，支持多选和计数（{line_count} 行）。",
        "PricingVendors": f"定价供应商过滤组件，提取所有供应商列表、图标和数量统计（{line_count} 行）。",
        "PricingPage": f"模型定价页面主布局组件，整合侧边栏、内容区和详情面板（{line_count} 行）。",
        "PricingSidebar": f"定价页面侧边栏组件，整合所有定价过滤器并提供重置功能（{line_count} 行）。",
        "PricingContent": f"定价内容区容器组件，组合顶部区和视图区（{line_count} 行）。",
        "createAvatarContent": f"创建供应商头像内容的辅助函数，优先使用 LobeHub 图标，回退到背景色+首字母（{line_count} 行）。",
        "renderVendorAvatar": f"渲染供应商头像的辅助函数，包装头像创建逻辑（{line_count} 行）。",
        "ModelDetailSideSheet": f"模型详情侧边抽屉面板组件，整合头部、基本信息、端点和定价表（{line_count} 行）。",
        "PricingFilterModal": f"定价筛选弹窗组件，以模态框形式展示所有筛选器（{line_count} 行）。",
        "formatConditionSummary": f"格式化计费条件摘要为可读字符串的辅助函数（{line_count} 行）。",
        "describeCondition": f"描述单个计费条件为可读文本的辅助函数（{line_count} 行）。",
        "DynamicPricingBreakdown": f"动态定价分解详情组件，解析计费表达式、展示价格分层和请求规则条件（{line_count} 行）。",
        "FilterModalContent": f"筛选弹窗内容组件，整合所有定价过滤器在模态框中（{line_count} 行）。",
        "FilterModalFooter": f"筛选弹窗底部按钮组件，提供取消和重置操作（{line_count} 行）。",
        "ModelBasicInfo": f"模型基本信息展示组件，显示描述、标签和创建时间（{line_count} 行）。",
        "ModelEndpoints": f"模型端点列表展示组件，渲染支持的 API 端点路径（{line_count} 行）。",
        "ModelHeader": f"模型详情头部组件，展示模型名称、图标和供应商信息（{line_count} 行）。",
        "ModelPricingTable": f"模型定价表格组件，按分组展示定价详情和动态价格计算（{line_count} 行）。",
        "PricingCardSkeleton": f"定价卡片骨架屏组件，在加载时展示模拟卡片布局的占位动画（{line_count} 行）。",
        "PricingCardView": f"定价卡片视图组件，以卡片形式展示模型定价、支持行选择和分页（{line_count} 行）。",
        "PricingTable": f"定价表格视图组件，使用 Ant Design Table 展示模型定价数据（{line_count} 行）。",
        "renderQuotaType": f"渲染配额类型标签的辅助函数，将类型值映射为可读文本（{line_count} 行）。",
        "renderVendor": f"渲染供应商名称和图标的辅助函数（{line_count} 行）。",
        "renderTags": f"渲染标签列表的辅助函数，解析逗号分隔的标签字符串为彩色标签（{line_count} 行）。",
        "renderSupportedEndpoints": f"渲染支持端点列表的辅助函数，将端点文本映射为彩色标签（{line_count} 行）。",
        "getPricingTableColumns": f"定价表格列定义工厂函数，生成包含模型名、配额类型、标签、端点等列的完整表格列配置（{line_count} 行）。",
        "ModelsActions": f"模型管理操作栏组件，提供批量同步、删除、复制、预填组管理等操作按钮（{line_count} 行）。",
        "renderVendorTag": f"渲染供应商标签的辅助函数，根据供应商ID显示图标和名称（{line_count} 行）。",
        "renderGroups": f"渲染模型分组列表的辅助函数，以彩色标签展示分组信息（{line_count} 行）。",
        "renderEndpoints": f"渲染模型端点列表的辅助函数，解析 JSON 或数组格式的端点数据为彩色标签（{line_count} 行）。",
        "renderQuotaTypes": f"渲染配额类型列表的辅助函数，将类型数组映射为可读文本标签（{line_count} 行）。",
        "renderBoundChannels": f"渲染绑定渠道列表的辅助函数，以彩色标签展示渠道信息（{line_count} 行）。",
        "renderOperations": f"渲染操作按钮的辅助函数，生成编辑、启用/禁用、删除等操作链接（{line_count} 行）。",
        "renderNameRule": f"渲染名称规则的辅助函数，展示模型的名称匹配规则和匹配到的模型列表（{line_count} 行）。",
        "getModelsColumns": f"模型表格列定义工厂函数，生成完整的模型管理表格列配置（{line_count} 行）。",
        "ModelsDescription": f"模型页面描述横幅组件，展示标题和说明文字（{line_count} 行）。",
        "ModelsFilters": f"模型筛选搜索表单组件，提供名称关键字和标签筛选功能（{line_count} 行）。",
        "ModelsTable": f"模型数据表格组件，使用卡片样式展示模型列表（{line_count} 行）。",
        "ModelsTabs": f"模型供应商标签页组件，按供应商以标签页形式组织模型列表（{line_count} 行）。",
    }
    return summaries.get(fn_name, f"辅助渲染函数，共 {line_count} 行。")

def get_function_tags(file_path, fn_name):
    tags = ["react-component", "frontend"]
    if fn_name in ["getPricingTableColumns", "getModelsColumns"]:
        tags = ["column-definition", "factory-function", "frontend"]
    elif fn_name in ["createAvatarContent", "renderVendorAvatar", "getVendorDisplayName", "createDefaultAvatar", "getAvatarBackgroundColor", "getAvatarText", "createSkeletonRect"]:
        tags = ["utility", "render-helper", "frontend"]
    elif fn_name in ["formatConditionSummary", "describeCondition", "describeGroup", "formatTokenHint"]:
        tags = ["utility", "formatting", "billing"]
    elif fn_name in ["renderQuotaType", "renderVendor", "renderTags", "renderSupportedEndpoints", "renderEndpoints", "renderQuotaTypes", "renderBoundChannels", "renderOperations", "renderNameRule", "renderGroups", "renderVendorTag"]:
        tags = ["render-helper", "column-renderer", "frontend"]
    elif fn_name in ["DynamicPricingBreakdown"]:
        tags = ["dynamic-pricing", "billing", "detail-panel"]
    else:
        tags = ["react-component", "frontend", "ui"]
    return tags[:5]

# Build all nodes and edges
all_nodes = []
all_edges = []

# Sort files alphabetically
sorted_paths = sorted(files_info.keys())

for path in sorted_paths:
    info = files_info[path]
    name = path.split("/")[-1].replace(".jsx", "")
    fn_name_safe = name  # used for analysis
    
    # Determine node type (all code files → file)
    node_type = "file"
    
    # Complexity
    complexity = get_complexity(info["nonEmptyLines"])
    
    # Summary
    summary = get_file_summary(path, info)
    
    # Tags
    tags = get_file_tags(path, fn_name_safe, info)
    
    # Create file node
    file_node = {
        "id": f"file:{path}",
        "type": node_type,
        "name": f"{name}.jsx",
        "filePath": path,
        "summary": summary,
        "tags": tags,
        "complexity": complexity
    }
    all_nodes.append(file_node)
    
    # Create contains edge and function nodes for each significant function
    for fn in info["significantFunctions"]:
        fn_id = f"function:{path}:{fn['name']}"
        fn_node = {
            "id": fn_id,
            "type": "function",
            "name": fn["name"],
            "filePath": path,
            "lineRange": [fn["startLine"], fn["endLine"]],
            "summary": get_function_summary(path, fn["name"], fn["startLine"], fn["endLine"]),
            "tags": get_function_tags(path, fn["name"]),
            "complexity": "simple" if (fn["endLine"] - fn["startLine"]) < 30 else "moderate"
        }
        all_nodes.append(fn_node)
        
        # contains edge
        all_edges.append({
            "source": f"file:{path}",
            "target": fn_id,
            "type": "contains",
            "direction": "forward",
            "weight": 1.0
        })
    
    # exports edges
    for exp in info["exports"]:
        exported_name = exp["name"]
        # Check if this function exists in our nodes
        for fn in info["significantFunctions"]:
            if fn["name"] == exported_name:
                all_edges.append({
                    "source": f"file:{path}",
                    "target": f"function:{path}:{fn['name']}",
                    "type": "exports",
                    "direction": "forward",
                    "weight": 0.8
                })
                break
    
    # imports edges
    if path in batchImportData:
        for import_path in batchImportData[path]:
            all_edges.append({
                "source": f"file:{path}",
                "target": f"file:{import_path}",
                "type": "imports",
                "direction": "forward",
                "weight": 0.7
            })

# Now add depends_on edges for component composition within the batch
# These are relationships where a parent component renders a child component
# The imports already cover the file-level relationships

# Add cross-batch calls based on neighborMap + callGraph
# For functions that match neighborMap symbols

def add_call_edge(caller_path, caller_fn, callee_path, callee_fn):
    caller_id = f"function:{caller_path}:{caller_fn}"
    callee_id = f"function:{callee_path}:{callee_fn}"
    if any(n["id"] == caller_id for n in all_nodes):
        all_edges.append({
            "source": caller_id,
            "target": callee_id,
            "type": "calls",
            "direction": "forward",
            "weight": 0.8
        })

# PricingSidebar calls resetPricingFilters from utils.jsx
add_call_edge(
    "web/classic/src/components/table/model-pricing/layout/PricingSidebar.jsx",
    "PricingSidebar",
    "web/classic/src/helpers/utils.jsx",
    "resetPricingFilters"
)

# PricingSidebar calls usePricingFilterCounts
add_call_edge(
    "web/classic/src/components/table/model-pricing/layout/PricingSidebar.jsx",
    "PricingSidebar",
    "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js",
    "usePricingFilterCounts"
)

# PricingFilterModal calls resetPricingFilters
add_call_edge(
    "web/classic/src/components/table/model-pricing/modal/PricingFilterModal.jsx",
    "PricingFilterModal",
    "web/classic/src/helpers/utils.jsx",
    "resetPricingFilters"
)

# DynamicPricingBreakdown calls splitBillingExprAndRequestRules from requestRuleExpr
add_call_edge(
    "web/classic/src/components/table/model-pricing/modal/components/DynamicPricingBreakdown.jsx",
    "DynamicPricingBreakdown",
    "web/classic/src/pages/Setting/Ratio/components/requestRuleExpr.js",
    "splitBillingExprAndRequestRules"
)

# DynamicPricingBreakdown calls tryParseRequestRuleExpr from requestRuleExpr
add_call_edge(
    "web/classic/src/components/table/model-pricing/modal/components/DynamicPricingBreakdown.jsx",
    "DynamicPricingBreakdown",
    "web/classic/src/pages/Setting/Ratio/components/requestRuleExpr.js",
    "tryParseRequestRuleExpr"
)

# PricingCardView calls renderLimitedItems from RenderUtils
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx",
    "PricingCardView",
    "web/classic/src/components/common/ui/RenderUtils.jsx",
    "renderLimitedItems"
)

# PricingCardView calls renderDescription from RenderUtils
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx",
    "PricingCardView",
    "web/classic/src/components/common/ui/RenderUtils.jsx",
    "renderDescription"
)

# PricingCardView calls useIsMobile
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx",
    "PricingCardView",
    "web/classic/src/hooks/common/useIsMobile.js",
    "useIsMobile"
)

# PricingCardView calls useMinimumLoadingTime
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx",
    "PricingCardView",
    "web/classic/src/hooks/common/useMinimumLoadingTime.js",
    "useMinimumLoadingTime"
)

# PricingTableColumns calls renderLimitedItems
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/table/PricingTableColumns.jsx",
    "getPricingTableColumns",
    "web/classic/src/components/common/ui/RenderUtils.jsx",
    "renderLimitedItems"
)

# PricingTableColumns calls renderDescription
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/table/PricingTableColumns.jsx",
    "getPricingTableColumns",
    "web/classic/src/components/common/ui/RenderUtils.jsx",
    "renderDescription"
)

# PricingTableColumns calls useIsMobile
add_call_edge(
    "web/classic/src/components/table/model-pricing/view/table/PricingTableColumns.jsx",
    "getPricingTableColumns",
    "web/classic/src/hooks/common/useIsMobile.js",
    "useIsMobile"
)

# ModelsColumnDefs calls renderLimitedItems
add_call_edge(
    "web/classic/src/components/table/models/ModelsColumnDefs.jsx",
    "getModelsColumns",
    "web/classic/src/components/common/ui/RenderUtils.jsx",
    "renderLimitedItems"
)

# ModelsColumnDefs calls renderDescription
add_call_edge(
    "web/classic/src/components/table/models/ModelsColumnDefs.jsx",
    "getModelsColumns",
    "web/classic/src/components/common/ui/RenderUtils.jsx",
    "renderDescription"
)

# PricingPage calls useIsMobile
add_call_edge(
    "web/classic/src/components/table/model-pricing/layout/PricingPage.jsx",
    "PricingPage",
    "web/classic/src/hooks/common/useIsMobile.js",
    "useIsMobile"
)

# PricingPage calls useModelPricingData
add_call_edge(
    "web/classic/src/components/table/model-pricing/layout/PricingPage.jsx",
    "PricingPage",
    "web/classic/src/hooks/model-pricing/useModelPricingData.jsx",
    "useModelPricingData"
)

# ModelDetailSideSheet calls useIsMobile
add_call_edge(
    "web/classic/src/components/table/model-pricing/modal/ModelDetailSideSheet.jsx",
    "ModelDetailSideSheet",
    "web/classic/src/hooks/common/useIsMobile.js",
    "useIsMobile"
)

# PricingVendorIntroWithSkeleton calls useMinimumLoadingTime
add_call_edge(
    "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroWithSkeleton.jsx",
    "PricingVendorIntroWithSkeleton",
    "web/classic/src/hooks/common/useMinimumLoadingTime.js",
    "useMinimumLoadingTime"
)

# FilterModalContent calls usePricingFilterCounts
add_call_edge(
    "web/classic/src/components/table/model-pricing/modal/components/FilterModalContent.jsx",
    "FilterModalContent",
    "web/classic/src/hooks/model-pricing/usePricingFilterCounts.js",
    "usePricingFilterCounts"
)

# ViewLogsModal calls timestamp2string
add_call_edge(
    "web/classic/src/components/table/model-deployments/modals/ViewLogsModal.jsx",
    "ViewLogsModal",
    "web/classic/src/helpers/index.js",
    "timestamp2string"
)

# DynamicPricingBreakdown calls describeCondition from same file
# skip - internal

# depends_on edges for component composition within batch
def add_depends_edge(source_path, target_path):
    all_edges.append({
        "source": f"file:{source_path}",
        "target": f"file:{target_path}",
        "type": "depends_on",
        "direction": "forward",
        "weight": 0.6
    })

# PricingPage renders its children
add_depends_edge("web/classic/src/components/table/model-pricing/layout/PricingPage.jsx", "web/classic/src/components/table/model-pricing/layout/content/PricingContent.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/PricingPage.jsx", "web/classic/src/components/table/model-pricing/layout/PricingSidebar.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/PricingPage.jsx", "web/classic/src/components/table/model-pricing/modal/ModelDetailSideSheet.jsx")

# PricingContent renders children
add_depends_edge("web/classic/src/components/table/model-pricing/layout/content/PricingContent.jsx", "web/classic/src/components/table/model-pricing/layout/content/PricingView.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/content/PricingContent.jsx", "web/classic/src/components/table/model-pricing/layout/header/PricingTopSection.jsx")

# PricingView renders card/table views
add_depends_edge("web/classic/src/components/table/model-pricing/layout/content/PricingView.jsx", "web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/content/PricingView.jsx", "web/classic/src/components/table/model-pricing/view/table/PricingTable.jsx")

# PricingTopSection renders children
add_depends_edge("web/classic/src/components/table/model-pricing/layout/header/PricingTopSection.jsx", "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroWithSkeleton.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/header/PricingTopSection.jsx", "web/classic/src/components/table/model-pricing/layout/header/SearchActions.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/header/PricingTopSection.jsx", "web/classic/src/components/table/model-pricing/modal/PricingFilterModal.jsx")

# PricingVendorIntroWithSkeleton renders intro + skeleton
add_depends_edge("web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroWithSkeleton.jsx", "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntro.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroWithSkeleton.jsx", "web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntroSkeleton.jsx")

# PricingVendorIntro renders SearchActions
add_depends_edge("web/classic/src/components/table/model-pricing/layout/header/PricingVendorIntro.jsx", "web/classic/src/components/table/model-pricing/layout/header/SearchActions.jsx")

# PricingSidebar renders filter children
for f_name in ["PricingEndpointTypes", "PricingGroups", "PricingQuotaTypes", "PricingTags", "PricingVendors"]:
    add_depends_edge("web/classic/src/components/table/model-pricing/layout/PricingSidebar.jsx", f"web/classic/src/components/table/model-pricing/filter/{f_name}.jsx")

# ModelDetailSideSheet renders detail children
for detail_name in ["DynamicPricingBreakdown", "ModelBasicInfo", "ModelEndpoints", "ModelHeader", "ModelPricingTable"]:
    add_depends_edge("web/classic/src/components/table/model-pricing/modal/ModelDetailSideSheet.jsx", f"web/classic/src/components/table/model-pricing/modal/components/{detail_name}.jsx")

# PricingFilterModal renders modal children
add_depends_edge("web/classic/src/components/table/model-pricing/modal/PricingFilterModal.jsx", "web/classic/src/components/table/model-pricing/modal/components/FilterModalContent.jsx")
add_depends_edge("web/classic/src/components/table/model-pricing/modal/PricingFilterModal.jsx", "web/classic/src/components/table/model-pricing/modal/components/FilterModalFooter.jsx")

# FilterModalContent renders filter children
for f_name in ["PricingDisplaySettings", "PricingEndpointTypes", "PricingGroups", "PricingQuotaTypes", "PricingTags", "PricingVendors"]:
    add_depends_edge("web/classic/src/components/table/model-pricing/modal/components/FilterModalContent.jsx", f"web/classic/src/components/table/model-pricing/filter/{f_name}.jsx")

# PricingCardView depends on PricingCardSkeleton (for loading state)
add_depends_edge("web/classic/src/components/table/model-pricing/view/card/PricingCardView.jsx", "web/classic/src/components/table/model-pricing/view/card/PricingCardSkeleton.jsx")

# PricingTable depends on PricingTableColumns
add_depends_edge("web/classic/src/components/table/model-pricing/view/table/PricingTable.jsx", "web/classic/src/components/table/model-pricing/view/table/PricingTableColumns.jsx")

# ModelsTable depends on ModelsColumnDefs
add_depends_edge("web/classic/src/components/table/models/ModelsTable.jsx", "web/classic/src/components/table/models/ModelsColumnDefs.jsx")

# Verify edges point to valid nodes
node_ids = {n["id"] for n in all_nodes}
valid_edges = []
invalid_edges = []
for e in all_edges:
    if e["source"] not in node_ids and not e["source"].startswith("file:") and not e["source"].startswith("function:"):
        invalid_edges.append(e)
    elif e["target"] not in node_ids and not e["target"].startswith("file:") and not e["target"].startswith("function:"):
        invalid_edges.append(e)
    else:
        valid_edges.append(e)

if invalid_edges:
    print(f"WARNING: {len(invalid_edges)} invalid edges found")
    for e in invalid_edges:
        print(f"  {e['source']} -> {e['target']}")

all_edges = valid_edges

print(f"Total nodes: {len(all_nodes)}")
print(f"Total edges: {len(all_edges)}")

# Split into 2 parts
parts = 2
files_per_part = (len(sorted_paths) + parts - 1) // parts

for part_idx in range(parts):
    start = part_idx * files_per_part
    end = min((part_idx + 1) * files_per_part, len(sorted_paths))
    part_files = set(sorted_paths[start:end])
    
    part_nodes = [n for n in all_nodes if n.get("filePath", "") in part_files or any(
        n["id"].startswith(f"function:{f}:") or n["id"].startswith(f"class:{f}:")
        for f in part_files
    )]
    
    part_node_ids = {n["id"] for n in part_nodes}
    part_edges = [e for e in all_edges if e["source"] in part_node_ids]
    
    part_output = {
        "nodes": part_nodes,
        "edges": part_edges
    }
    
    out_path = f"/home/humphery/workspace/new-api-dev/.understand-anything/intermediate/batch-5-part-{part_idx + 1}.json"
    with open(out_path, "w") as f:
        json.dump(part_output, f, ensure_ascii=False, indent=2)
    
    print(f"Part {part_idx + 1}: {len(part_nodes)} nodes, {len(part_edges)} edges → {out_path}")

