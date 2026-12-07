import { readFileSync, writeFileSync } from 'fs';

const inputPath = '/home/humphery/workspace/new-api-dev/.understand-anything/tmp/ua-file-analyzer-input-17.json';
const resultsPath = '/home/humphery/workspace/new-api-dev/.understand-anything/tmp/ua-file-extract-results-17.json';
const outputDir = '/home/humphery/workspace/new-api-dev/.understand-anything/intermediate';

const input = JSON.parse(readFileSync(inputPath, 'utf8'));
const results = JSON.parse(readFileSync(resultsPath, 'utf8'));

const batchImportData = input.batchImportData;

// File metadata — semantic info for each file
const fileMeta = {
  "web/default/src/components/ui/empty.tsx": {
    summary: "空状态展示组件，提供 Empty、EmptyHeader、EmptyMedia、EmptyTitle、EmptyDescription、EmptyContent 等子组件，用于在列表或表格无数据时显示占位内容。",
    tags: ["ui-component", "empty-state", "compound-component", "placeholder"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/field.tsx": {
    summary: "表单字段布局组件集，提供 FieldSet、FieldLegend、FieldGroup、Field、FieldLabel、FieldError 等子组件，用于构建结构化表单的字段分组和验证错误展示。",
    tags: ["ui-component", "form-layout", "fieldset", "validation", "compound-component"],
    complexity: "complex"
  },
  "web/default/src/components/ui/form.tsx": {
    summary: "表单容器与验证关联组件，封装 react-hook-form 的 FormProvider 并添加自动聚焦首个错误字段的 FormValidationFocus 功能，提供 FormItem、FormLabel、FormControl、FormMessage 等子组件。",
    tags: ["ui-component", "form", "validation", "react-hook-form", "compound-component"],
    complexity: "complex"
  },
  "web/default/src/components/ui/hover-card.tsx": {
    summary: "悬浮卡片组件，提供 HoverCard、HoverCardTrigger、HoverCardContent 子组件，基于 Base UI HoverCard 封装，用于鼠标悬停时弹出上下文信息。",
    tags: ["ui-component", "hover-card", "popup", "tooltip"],
    complexity: "simple"
  },
  "web/default/src/components/ui/input-group.tsx": {
    summary: "输入框组合组件，提供 InputGroup、InputGroupAddon、InputGroupButton、InputGroupText、InputGroupInput、InputGroupTextarea 子组件，用于构建带前缀/后缀装饰的输入框组。",
    tags: ["ui-component", "input-group", "form-input", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/input-otp.tsx": {
    summary: "一次性密码（OTP）输入组件，提供 InputOTP、InputOTPGroup、InputOTPSlot、InputOTPSeparator 子组件，基于 input-otp 库封装，用于验证码输入场景。",
    tags: ["ui-component", "otp-input", "verification", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/input.tsx": {
    summary: "基础输入框组件 Input，在原生 input 元素上添加统一的样式类和主题支持。",
    tags: ["ui-component", "input", "form-control", "atomic-component"],
    complexity: "simple"
  },
  "web/default/src/components/ui/item.tsx": {
    summary: "列表项复合组件，提供 Item、ItemGroup、ItemMedia、ItemContent、ItemTitle、ItemDescription、ItemActions、ItemHeader、ItemFooter 等子组件，用于构建结构化列表内容。",
    tags: ["ui-component", "list-item", "compound-component", "layout"],
    complexity: "complex"
  },
  "web/default/src/components/ui/kbd.tsx": {
    summary: "键盘快捷键展示组件，提供 Kbd 和 KbdGroup 子组件，用于在 UI 中渲染键盘按键提示（如 Ctrl+C）。",
    tags: ["ui-component", "kbd", "keyboard-shortcut", "accessibility"],
    complexity: "simple"
  },
  "web/default/src/components/ui/label.tsx": {
    summary: "表单标签组件 Label，在原生 label 元素上添加统一的样式类，支持 peer 禁用状态的变体样式。",
    tags: ["ui-component", "label", "form-control", "atomic-component"],
    complexity: "simple"
  },
  "web/default/src/components/ui/markdown.tsx": {
    summary: "Markdown 渲染组件，将 Markdown 格式的 children 内容渲染为 HTML 并应用 prose 排版样式。",
    tags: ["ui-component", "markdown", "content-rendering", "prose"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/menubar.tsx": {
    summary: "菜单栏组件，提供 Menubar、MenubarMenu、MenubarTrigger、MenubarContent、MenubarItem、MenubarCheckboxItem、MenubarRadioItem、MenubarSub 等 16 个子组件，基于 DropdownMenu 的 Menu 基元构建完整的应用菜单系统。",
    tags: ["ui-component", "menubar", "menu", "dropdown", "compound-component", "navigation"],
    complexity: "complex"
  },
  "web/default/src/components/ui/native-select.tsx": {
    summary: "原生选择框组件，提供 NativeSelect、NativeSelectOption、NativeSelectOptGroup 子组件，在原生 select 元素上应用统一样式。",
    tags: ["ui-component", "select", "native-select", "form-control"],
    complexity: "simple"
  },
  "web/default/src/components/ui/navigation-menu.tsx": {
    summary: "导航菜单组件，提供 NavigationMenu、NavigationMenuList、NavigationMenuItem、NavigationMenuTrigger、NavigationMenuContent、NavigationMenuLink 等子组件，基于 Base UI NavigationMenu 封装。",
    tags: ["ui-component", "navigation", "menu", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/pagination.tsx": {
    summary: "分页组件，提供 Pagination、PaginationContent、PaginationLink、PaginationPrevious、PaginationNext、PaginationEllipsis 等子组件，用于数据表格的分页导航。",
    tags: ["ui-component", "pagination", "navigation", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/popover.tsx": {
    summary: "弹出面板组件，提供 Popover、PopoverTrigger、PopoverContent、PopoverHeader、PopoverTitle、PopoverDescription 子组件，基于 Base UI Popover 封装，用于点击触发的内容浮层。",
    tags: ["ui-component", "popover", "popup", "floating", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/progress.tsx": {
    summary: "进度条组件，提供 Progress、ProgressTrack、ProgressIndicator、ProgressLabel、ProgressValue 子组件，基于 Base UI Progress 封装，用于展示任务或操作完成进度。",
    tags: ["ui-component", "progress", "indicator", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/radio-group.tsx": {
    summary: "单选按钮组组件，提供 RadioGroup 和 RadioGroupItem 子组件，基于 Base UI RadioGroup 封装。",
    tags: ["ui-component", "radio-group", "form-control", "selection"],
    complexity: "simple"
  },
  "web/default/src/components/ui/resizable.tsx": {
    summary: "可调整大小的面板布局组件，提供 ResizablePanelGroup、ResizablePanel、ResizableHandle 子组件，基于 react-resizable-panels 封装。",
    tags: ["ui-component", "resizable", "layout", "panel"],
    complexity: "simple"
  },
  "web/default/src/components/ui/scroll-area.tsx": {
    summary: "滚动区域组件，提供 ScrollArea 和 ScrollBar 子组件，基于 Base UI ScrollArea 封装，用于自定义滚动条样式。",
    tags: ["ui-component", "scroll-area", "scrollbar", "layout"],
    complexity: "simple"
  },
  "web/default/src/components/ui/select.tsx": {
    summary: "下拉选择组件，提供 Select、SelectTrigger、SelectContent、SelectItem、SelectGroup、SelectLabel、SelectSeparator 等子组件，基于 Base UI Select 封装，支持响应式原生选择回退。",
    tags: ["ui-component", "select", "dropdown", "form-control", "compound-component"],
    complexity: "complex"
  },
  "web/default/src/components/ui/separator.tsx": {
    summary: "分隔线组件 Separator，支持水平和垂直方向，基于 Base UI Separator 封装。",
    tags: ["ui-component", "separator", "divider", "layout"],
    complexity: "simple"
  },
  "web/default/src/components/ui/sheet.tsx": {
    summary: "侧边滑出面板组件，提供 Sheet、SheetTrigger、SheetClose、SheetContent、SheetHeader、SheetFooter、SheetTitle、SheetDescription 等子组件，基于 Base UI Dialog 封装。",
    tags: ["ui-component", "sheet", "drawer", "slide-panel", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/sidebar.tsx": {
    summary: "侧边栏组件系统，提供 24 个子组件（SidebarProvider、Sidebar、SidebarTrigger、SidebarMenu、SidebarMenuButton 等），包含完整的 Context 状态管理、响应式折叠、键盘快捷键支持和 Skeleton 加载态。是整个应用侧边栏的基础设施。",
    tags: ["ui-component", "sidebar", "navigation", "layout", "compound-component", "context-provider"],
    complexity: "complex"
  },
  "web/default/src/components/ui/skeleton.tsx": {
    summary: "骨架屏组件 Skeleton，用于内容加载时的占位动画效果。",
    tags: ["ui-component", "skeleton", "loading", "placeholder"],
    complexity: "simple"
  },
  "web/default/src/components/ui/slider.tsx": {
    summary: "滑块选择器组件 Slider，基于 Base UI Slider 封装，支持范围选择和自定义刻度渲染。",
    tags: ["ui-component", "slider", "range-input", "form-control"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/sonner.tsx": {
    summary: "Toast 通知容器 Toaster，集成 sonner 库并适配应用主题（亮色/暗色模式），统一管理全局通知消息。",
    tags: ["ui-component", "toast", "notification", "sonner", "theme-aware"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/spinner.tsx": {
    summary: "加载旋转动画组件 Spinner，使用 SVG 实现圆形旋转指示器，支持自定义描边宽度。",
    tags: ["ui-component", "spinner", "loading", "indicator"],
    complexity: "simple"
  },
  "web/default/src/components/ui/switch.tsx": {
    summary: "开关切换组件 Switch，基于 Base UI Switch 封装，支持两种尺寸变体。",
    tags: ["ui-component", "switch", "toggle", "form-control"],
    complexity: "simple"
  },
  "web/default/src/components/ui/table.tsx": {
    summary: "表格组件，提供 Table、TableHeader、TableBody、TableFooter、TableRow、TableHead、TableCell、TableCaption 子组件，基于 HTML table 元素添加统一样式。",
    tags: ["ui-component", "table", "data-display", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/tabs.tsx": {
    summary: "标签页组件，提供 Tabs、TabsList、TabsTrigger、TabsContent 子组件，基于 Base UI Tabs 封装，支持水平/垂直方向和变体样式。",
    tags: ["ui-component", "tabs", "navigation", "compound-component"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/textarea.tsx": {
    summary: "多行文本输入框组件 Textarea，在原生 textarea 元素上添加统一的样式类。",
    tags: ["ui-component", "textarea", "form-control", "atomic-component"],
    complexity: "simple"
  },
  "web/default/src/components/ui/titled-card.tsx": {
    summary: "带标题的卡片组件 TitledCard，组合 Card 组件实现带图标、标题、描述和操作按钮的卡片布局，用于系统设置页面的分区展示。",
    tags: ["ui-component", "card", "settings-layout", "titled-section"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/toggle-group.tsx": {
    summary: "切换按钮组组件，提供 ToggleGroup 和 ToggleGroupItem 子组件，基于 Base UI ToggleGroup 封装，支持单选/多选模式。",
    tags: ["ui-component", "toggle-group", "selection", "toolbar"],
    complexity: "moderate"
  },
  "web/default/src/components/ui/toggle.tsx": {
    summary: "切换按钮组件 Toggle，基于 Base UI Toggle 封装，使用 cva 变体支持多种样式变体（default、outline）和尺寸。",
    tags: ["ui-component", "toggle", "button", "selection"],
    complexity: "simple"
  }
};

// Threshold for function nodes: exported AND (lineRange > 10 OR has significant logic)
function shouldCreateFunctionNode(func, isExported, isComplex) {
  if (!isExported) return false;
  const lines = func.endLine - func.startLine + 1;
  if (lines <= 3) return false; // skip trivial passthrough wrappers
  return true;
}

// Build all nodes and edges
let allNodes = [];
let allEdges = [];

// Map file -> array of its exported function names
const fileExports = {};

for (const r of results.results) {
  const path = r.path;
  const meta = fileMeta[path] || { summary: `React UI 组件: ${path.split('/').pop()}`, tags: ["ui-component"], complexity: "simple" };
  
  // File node
  allNodes.push({
    id: `file:${path}`,
    type: "file",
    name: path.split('/').pop(),
    filePath: path,
    summary: meta.summary,
    tags: meta.tags,
    complexity: meta.complexity || "simple"
  });

  // Determine exported names
  const exportedNames = new Set((r.exports || []).map(e => e.name));
  fileExports[path] = exportedNames;

  // Function nodes
  for (const func of (r.functions || [])) {
    if (shouldCreateFunctionNode(func, exportedNames.has(func.name), r.nonEmptyLines > 100)) {
      const lines = func.endLine - func.startLine + 1;
      let funcSummary = '';
      let funcTags = [];
      
      // Generate function-level summary
      if (func.name === 'SidebarProvider') {
        funcSummary = '侧边栏 Context Provider，管理侧边栏的打开/关闭状态、移动端响应式切换、键盘快捷键（Ctrl+B）绑定，并通过 React Context 向下传递状态。';
        funcTags = ["context-provider", "state-management", "responsive", "keyboard-shortcut"];
      } else if (func.name === 'Sidebar') {
        funcSummary = '侧边栏容器组件，根据 collapsible 模式（offcanvas/icon/none）和 variant 样式渲染不同布局的侧边栏。';
        funcTags = ["container", "layout", "collapsible"];
      } else if (func.name === 'SidebarMenuButton') {
        funcSummary = '侧边栏菜单按钮，支持 Tooltip 提示、活跃状态高亮、自定义 render 函数和变体样式。';
        funcTags = ["menu-button", "tooltip", "navigation"];
      } else if (func.name === 'FormValidationFocus') {
        funcSummary = '表单验证焦点管理 Hook，在表单提交失败时自动定位并滚动到第一个错误字段，支持自定义选择器范围。';
        funcTags = ["form-validation", "focus-management", "accessibility"];
      } else if (func.name === 'Form') {
        funcSummary = '表单容器组件，生成唯一 formId 并通过 FormProvider 提供表单上下文，内嵌 FormValidationFocus 实现自动错误聚焦。';
        funcTags = ["form-provider", "context", "validation"];
      } else if (func.name === 'FormControl') {
        funcSummary = '表单控件包装器，自动注入 aria 属性（aria-invalid、aria-describedby）并克隆子元素以传递验证状态。';
        funcTags = ["form-control", "accessibility", "aria"];
      } else if (func.name === 'FormMessage') {
        funcSummary = '表单错误消息组件，显示验证错误并支持 i18n 翻译，通过 FormMessageContext 获取表单域错误信息。';
        funcTags = ["form-message", "validation", "i18n", "error-display"];
      } else if (func.name === 'useFormField') {
        funcSummary = '表单字段上下文 Hook，通过 React Context 获取当前表单域 ID、验证状态和错误信息。';
        funcTags = ["custom-hook", "form-context", "validation"];
      } else if (func.name === 'FieldError') {
        funcSummary = '字段错误展示组件，接收错误数组并去重后渲染每条错误消息，支持自定义样式。';
        funcTags = ["field-error", "validation", "error-display"];
      } else if (func.name === 'FieldSeparator') {
        funcSummary = '字段分隔器组件，在表单字段间插入分隔符和 OR 文字，用于多字段互斥/并列关系展示。';
        funcTags = ["field-separator", "layout", "form"];
      } else if (func.name === 'InputGroupAddon') {
        funcSummary = '输入框组附加元素，点击时自动聚焦关联的 input 元素，支持 inline-start/inline-end 对齐。';
        funcTags = ["input-addon", "focus-management", "compound-input"];
      } else if (func.name === 'InputOTP') {
        funcSummary = 'OTP 输入容器，管理 OTP 输入的状态和分组布局，支持自定义容器样式。';
        funcTags = ["otp-input", "verification", "container"];
      } else if (func.name === 'InputOTPSlot') {
        funcSummary = 'OTP 单个字符槽位，通过 Context 获取激活状态和字符值，支持激活指示器和光标闪烁效果。';
        funcTags = ["otp-slot", "character-input", "context-aware"];
      } else if (func.name === 'SelectContent') {
        funcSummary = '下拉选择内容面板，通过 useMediaQuery 检测移动端，在小屏幕上回退到原生 select 以避免弹出层体验问题。';
        funcTags = ["select-content", "responsive", "mobile-fallback"];
      } else if (func.name === 'SelectTrigger') {
        funcSummary = '下拉选择触发器，展示当前选中值并响应点击/键盘打开下拉面板，支持多种尺寸变体。';
        funcTags = ["select-trigger", "form-control", "dropdown"];
      } else if (func.name === 'MenubarContent') {
        funcSummary = '菜单栏下拉内容面板，基于 DropdownMenuContent 封装，配置了 menubar 特定的对齐和偏移参数。';
        funcTags = ["menubar-content", "dropdown", "positioning"];
      } else if (func.name === 'Markdown') {
        funcSummary = 'Markdown 渲染组件，使用 dangerouslySetInnerHTML 将 Markdown 文本解析为 HTML 并应用 prose 排版样式类。';
        funcTags = ["markdown", "content-rendering", "html"];
      } else if (func.name === 'Toaster') {
        funcSummary = '全局 Toast 通知容器，根据应用当前主题（亮色/暗色）动态设置 sonner Toast 的样式主题，确保通知与 UI 风格一致。';
        funcTags = ["toast", "notification", "theme-aware", "sonner"];
      } else if (func.name === 'Slider') {
        funcSummary = '滑块选择器组件，支持受控/非受控模式和自定义刻度标记渲染，基于 Base UI Slider 构建。';
        funcTags = ["slider", "range-input", "controlled-component"];
      } else if (func.name === 'TitledCard') {
        funcSummary = '带标题卡片组件，渲染带图标、标题、描述和操作区域的 Card 布局，用于系统设置页面的分组展示。';
        funcTags = ["card", "settings-layout", "titled-card"];
      } else if (func.name === 'SheetContent') {
        funcSummary = '侧边面板内容容器，支持四种滑出方向（top/bottom/left/right）和可选的关闭按钮。';
        funcTags = ["sheet-content", "drawer", "slide-panel"];
      } else if (func.name === 'EmptyMedia') {
        funcSummary = '空状态媒体图标显示组件，支持多种变体样式以适配不同的空状态场景。';
        funcTags = ["empty-state", "icon", "placeholder"];
      } else if (func.name === 'NavigationMenuPositioner') {
        funcSummary = '导航菜单定位器，管理下拉菜单的弹出位置（side/align），提供离开延迟关闭逻辑避免鼠标误触。';
        funcTags = ["navigation-menu", "positioning", "popup"];
      } else if (func.name === 'Item') {
        funcSummary = '基础列表项组件，支持 render 函数自定义渲染、多种变体和尺寸，通过 mergeProps 合并渲染属性。';
        funcTags = ["list-item", "render-prop", "compound-component"];
      } else if (func.name === 'PaginationLink') {
        funcSummary = '分页链接按钮，支持活跃状态样式和图标尺寸变体，用于分页栏中的页码按钮。';
        funcTags = ["pagination", "page-link", "button"];
      } else if (func.name === 'PopoverContent') {
        funcSummary = '弹出层内容面板，支持全面的碰撞检测参数（collisionPadding、collisionBoundary、collisionAvoidance）以智能定位。';
        funcTags = ["popover-content", "floating", "collision-detection"];
      } else if (func.name === 'Progress') {
        funcSummary = '进度条容器，将 value 通过 React Context 向下传递，供 ProgressIndicator 等子组件消费。';
        funcTags = ["progress", "context-provider", "indicator"];
      } else if (func.name === 'ResizablePanelGroup') {
        funcSummary = '可调整大小的面板组容器，封装 react-resizable-panels 的 PanelGroup，添加边框和圆角样式。';
        funcTags = ["resizable", "layout", "panel-group"];
      } else if (func.name === 'ToggleGroupItem') {
        funcSummary = '切换按钮组中的单个按钮项，通过 Context 获取组配置并应用到 Toggle 组件上。';
        funcTags = ["toggle-group", "button", "context-aware"];
      } else if (func.name === 'SidebarMenuSkeleton') {
        funcSummary = '侧边栏菜单骨架屏，展示菜单项的加载占位效果，支持可选图标占位。';
        funcTags = ["skeleton", "sidebar", "loading-state"];
      } else if (func.name === 'SidebarProvider') { // duplicate
        funcSummary = '侧边栏 Context Provider，管理状态和键盘快捷键。';
        funcTags = ["context-provider", "sidebar"];
      } else {
        // Generic wrapper description
        funcSummary = `${func.name} UI 子组件，基于 Base UI 对应原语封装，添加统一样式类和变体支持。`;
        if (func.name.includes('Trigger') || func.name.includes('Button') || func.name.includes('Link')) {
          funcTags = ["ui-component", "trigger", "interactive"];
        } else if (func.name.includes('Content') || func.name.includes('Panel') || func.name.includes('Body')) {
          funcTags = ["ui-component", "content", "container"];
        } else if (func.name.includes('Header') || func.name.includes('Footer') || func.name.includes('Title') || func.name.includes('Description') || func.name.includes('Label') || func.name.includes('Caption')) {
          funcTags = ["ui-component", "typography", "layout"];
        } else if (func.name.includes('Separator') || func.name.includes('Divider')) {
          funcTags = ["ui-component", "separator", "layout"];
        } else if (func.name.includes('Item') || func.name.includes('Option') || func.name.includes('Slot')) {
          funcTags = ["ui-component", "item", "selection"];
        } else {
          funcTags = ["ui-component", "wrapper"];
        }
      }

      allNodes.push({
        id: `function:${path}:${func.name}`,
        type: "function",
        name: func.name,
        filePath: path,
        lineRange: [func.startLine, func.endLine],
        summary: funcSummary,
        tags: funcTags,
        complexity: lines > 20 ? "moderate" : "simple"
      });

      // contains edge
      allEdges.push({
        source: `file:${path}`,
        target: `function:${path}:${func.name}`,
        type: "contains",
        direction: "forward",
        weight: 1.0
      });
    }
  }

  // exports edges for exported functions that have nodes
  for (const exp of (r.exports || [])) {
    const funcNodeId = `function:${path}:${exp.name}`;
    if (allNodes.some(n => n.id === funcNodeId)) {
      allEdges.push({
        source: `file:${path}`,
        target: funcNodeId,
        type: "exports",
        direction: "forward",
        weight: 0.8
      });
    }
  }

  // Import edges from batchImportData
  const imports = batchImportData[path] || [];
  for (const importPath of imports) {
    allEdges.push({
      source: `file:${path}`,
      target: `file:${importPath}`,
      type: "imports",
      direction: "forward",
      weight: 0.7
    });
  }
}

const nodeCount = allNodes.length;
const edgeCount = allEdges.length;

console.log(`Total nodes: ${nodeCount}, Total edges: ${edgeCount}`);

// Verify import edge count
let importEdgeCount = 0;
for (const e of allEdges) {
  if (e.type === 'imports') importEdgeCount++;
}
let expectedImportCount = 0;
for (const [k, v] of Object.entries(batchImportData)) {
  expectedImportCount += v.length;
}
console.log(`Import edges: ${importEdgeCount}, Expected: ${expectedImportCount}`);

// Split determination
if (nodeCount <= 60 && edgeCount <= 120) {
  // Single file
  const output = { nodes: allNodes, edges: allEdges };
  writeFileSync(`${outputDir}/batch-17.json`, JSON.stringify(output, null, 2), 'utf8');
  console.log('Written single file: batch-17.json');
} else {
  const parts = Math.ceil(Math.max(nodeCount / 60, edgeCount / 120));
  console.log(`Splitting into ${parts} parts`);

  // Sort files alphabetically
  const sortedPaths = [...new Set(allNodes.filter(n => n.filePath).map(n => n.filePath))].sort();

  const chunkSize = Math.ceil(sortedPaths.length / parts);
  const chunks = [];
  for (let i = 0; i < sortedPaths.length; i += chunkSize) {
    chunks.push(sortedPaths.slice(i, i + chunkSize));
  }

  for (let k = 0; k < chunks.length; k++) {
    const chunkPaths = new Set(chunks[k]);
    const partNodes = allNodes.filter(n => !n.filePath || chunkPaths.has(n.filePath));
    const nodeIds = new Set(partNodes.map(n => n.id));
    // Edges whose source is in this part (target can be anywhere)
    const partEdges = allEdges.filter(e => nodeIds.has(e.source));

    const output = { nodes: partNodes, edges: partEdges };
    const fname = parts === 1 ? 'batch-17.json' : `batch-17-part-${k + 1}.json`;
    writeFileSync(`${outputDir}/${fname}`, JSON.stringify(output, null, 2), 'utf8');
    console.log(`Written ${fname}: ${partNodes.length} nodes, ${partEdges.length} edges`);
  }
}

