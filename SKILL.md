---
name: soft-ui-feature-illustration
description: 从真实产品截图构建 Soft UI V2.0 静态功能插画，使用共享组件库、HTML CSS SVG 和 Chromium 进行可验证渲染。用于轻盈式 UI 功能插画、Ai好医生功能介绍，不用于 Product Motion V8 动效。
---
# Soft UI Feature Illustration V2.0

1. 阅读用户真实截图、主题、`references/design-system.md`，观察本地完整包中的 `references/visual-baseline.png`，远端源码见 `references/visual-baseline.md`。提取唯一核心功能与证据；删除患者及机构等身份信息，不推断不可读或未展示信息。
2. 创建 `illustration.json` 与 `source-map.json`。映射每一条可读内容及操作关系到原始事实。AI合理用药只展示合规审查；库存案例只展示截图所见库存及推荐采购。不得擅自扩展功能、诊疗结论或数据。组件能力与产品能力分开。
3. 使用 `components/registry.js` 及 `components/components.css`，以 `design-system/tokens.json` 为视觉参数唯一来源。匹配 `templates/` 构图，默认 1200×900、浅蓝/蓝紫渐变，白卡片、低密度、单焦点；仅经证实的操作关系可以用箭头。业务内容可抽象、节选，不增加事实。图片只接受必要的已授权本地素材；禁止以 ImageGen 生成文字或 UI。
4. 使用 `python scripts/build.py config.json output.html` 校验并生成独立 HTML；使用 `python scripts/render.py output.html output.png --report qa.json` 真正进行 Chromium 渲染。标准 2×，按需 `--scale 4`。若无法渲染，明确说明，不伪称成品已输出。
5. 查看生成的 PNG，依据 `references/qa.md` 检查文字、位置、遮挡、来源映射和视觉一致性；修复后重新渲染。自动化检查不是语义审查。
6. 交付独立 HTML、实际 PNG、JSON 和事实映射；注明简化内容、素材及限制。对已确认 V2.0 的用户不再反复询问技术路线。不要使用 AI 生图替代该流程。

## RC3 组件库与验收同步

按 `references/components.md` 选择注册组件；Studio 支持有界撤销/重做及容器子组件编辑排序。生成/替换内容后必须重做来源映射和人工复核。使用 `references/rc1-baseline.sha256` 校验获授权的本地基准资产；执行 `scripts/compare_visual.py` 检查已确认案例有无渲染偏移。不要将用户上传的截图、患者图片、未授权素材或含敏感信息的配置提交 GitHub。RC3 保留 V2.0 视觉规范；工程迭代不意味着新视觉版本。CI 验收与人工检查都通过才可宣布正式发布。

本目录是可独立导入的 Skill 源码项目；不自动注册到任何宿主。
