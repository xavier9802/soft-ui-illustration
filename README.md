# Soft UI Feature Illustration V2.0.0

代码驱动的静态产品功能插画系统。通用底层 + AI医疗SaaS案例，不使用 AI 生图代替 UI 或文字排版。默认 1200×900，2× 输出 2400×1800；保留独立 HTML、PNG、配置与来源映射。

## 本地使用

环境：Python 3.10+、Node.js 18+、Chromium、中文字体（系统安装思源黑体或 Noto Sans CJK SC）。不打包字体、不需要数据库。

```bash
python -m venv .venv
# macOS / Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/serve.py
```

打开 http://127.0.0.1:8765/studio/ 。仅监听回环地址，勿暴露到公网。Linux 若缺少 Chromium 系统依赖，可使用 `python -m playwright install --with-deps chromium`。若已有系统 Chromium，渲染脚本会优先使用它。

## Studio

左侧分类和搜索 44 个组件；点击添加，画布拖拽移动、右下角缩放（8px 网格吸附，Alt 自由移动）；右侧修改坐标、层级、对齐、复制、删除及 JSON 属性。支持本地 PNG/JPEG/WebP 素材；不允许远程 URL 或任意 HTML。可加载 4 个构图模板和 5 个 Ai好医生案例；显式保存到 LocalStorage（清除浏览器数据会丢失，建议导出 JSON）。HTML、JSON 和 PNG 导出使用相同组件渲染器。PNG 需要启动本地服务，支持 1×、2×、4×。RC2 提供已有属性的递归可视化编辑，包括文本、数字、状态、勾选、已有表格单元格及列表增删；保留高级 JSON。暂非完整电子表格或所见即所得编辑器。

## 命令行

```bash
python scripts/validate.py examples/aihys/ai-diagnosis/illustration.json
python scripts/build.py examples/aihys/ai-diagnosis/illustration.json output/diagnosis.html
python scripts/render.py output/diagnosis.html output/diagnosis.png --report output/qa.json
python scripts/batch_render.py
python tests/test_offline_studio.py
python tests/test_studio.py
```

`--scale 4` 输出 4800×3600。`scripts/tokens.py` 从 tokens.json 生成 tokens.css；修改规范后重新生成，不在业务组件中自建色板。`components/registry.js` 是组件注册与共享渲染器，`components/components.css` 为组件样式。`studio/catalog.js` 为案例配置快照，使用 `python scripts/catalog.py` 同步。`schemas/` 提供外层结构校验；组件复杂属性及事实真实性需复核。

## 安全与事实边界

只使用经确认的产品截图中的字段、状态、按钮与操作关系。案例为抽象重构；药品及医学数据不是诊疗推荐。AI合理用药仅指合规审查；库存案例仅展示库存预警、推荐采购。没有证据时不补充医学结论、自动回填、自动采购等。舌照替换为明确标记的素材占位，真实舌照和原始产品截图不进入工程；其余四个脱敏后的原插画在本地完整包单独保留。使用本项目之前核实商业素材使用权限；不得将医疗数据或患者图片提交至公共仓库。原始案例不等于开放授权。未设置开源许可证，暂作私有资产维护。

## 验收状态

见 `tests/QA.md`。自动化检查包括配置、画布尺寸、已标记区域溢出、浏览器错误；人工检查文字与关键组件遮挡、功能事实及视觉一致性不可省略。本地环境曾限制浏览器访问 HTTP 服务；CI 执行完整 HTTP 端到端测试，正式 Release 以主分支全部测试通过为门禁。远端为私有仓库，RC1 首次提交包含可复现源码及脱敏案例配置。PNG、原图和视觉基准 PNG 保留在原 RC1 完整包中，不随此次源码提交；使用 batch_render.py 重新生成标准案例。CI 结果见仓库 Actions 与正式 Release。

## RC2 布局和视觉复核

运行 `python tests/test_render_api.py` 验证真实本地 HTTP API 的 1×、2×、4× PNG 输出及错误处理。`render-qa.json` 将报告图层超出画布的问题和图层交叠警告。图层交叠可能是有意设计，仍需人工检查文字是否被遮挡。使用 `python scripts/compare_visual.py /path/to/rc1/examples/aihys examples/aihys` 对比本地授权的 RC1 基准图与重新生成的案例；默认要求逐像素相同，可使用 `--max-changed` 设置容差（0–1）。字体、浏览器与系统环境需要一致。原基准图仍留在本地包，仓库不含真实患者素材。

## RC3 工作台与资产验收

顶部撤销/重做保存最多 50 个文档快照（单栈约 24M 字符预算，至少保留一步），拖拽和缩放结束后记录。非输入框内支持 Ctrl/⌘+Z 与 Ctrl/⌘+Shift+Z、Ctrl/⌘+Y；文本输入框保留浏览器原生撤销。容器支持选择子组件类型并增删排序。历史仅保存在当前会话，保存/导出 JSON 仍是长期保存方式。新增默认内容是占位，须按真实截图修改。基准资产校验详见 `references/visual-baseline.md`。CI 固定 Ubuntu 24.04；最终 E2E 结果以实际 Actions 为准。
