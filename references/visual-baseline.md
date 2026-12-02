# 视觉基准

原始已确认的视觉基准 PNG 保留在本地 RC1 完整工程 `references/visual-baseline.png`，不包含在此次远端源码提交中。基准规则见 `design-system.md`。可通过 `python scripts/batch_render.py` 重新生成五个标准重构案例；重构的 AI 辅助诊疗案例位于 `examples/aihys/ai-diagnosis/`，不声称与原基准像素完全一致。

## RC3 本地资产管理

`rc1-baseline.sha256` 记录 RC1 完整包中 1 张原始视觉基准与 5 张标准重构案例 PNG 的 SHA-256。原始基准与重构案例属于不同层级，不能互相替代。解压获授权的 RC1 包至仓库外目录，进入解压后的 `soft-ui-illustration/`，运行 `sha256sum -c /path/to/repo/references/rc1-baseline.sha256` 核对资产（macOS 使用 `shasum -a 256 -c`）。再在当前仓库运行 `python scripts/batch_render.py` 和 `python scripts/compare_visual.py /path/to/rc1/examples/aihys examples/aihys`。应固定浏览器与字体环境。不得上传真实患者图片、机构身份信息或未授权截图。源码仓库忽略生成图、原基准图和本地素材；CI 仅生成已脱敏的配置案例产物。
