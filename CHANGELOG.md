# 更新记录

## v1.1.0（2026-12-25）

基于上游 v1.0.0 扩充：

- 补充鼠标操作说明：右键/左键/中键/侧键4/侧键5、滚轮、射击、换弹、比分、聊天、背包等
- 补充第二阶段运行时标签汉化（`Scroll wheel`、`Keyboard layout`、`Esc cancels, Backspace clears`、`Key or mouse`、`Gamepad`、`Your name`、`What you wear`、`How you look`、`Quality`、`borderless`、`Map default`、`Coming soon`、D-pad 等）
- 补充对局内 HUD、大厅、暂停、键位提示、状态提示与武器显示名汉化
- 修复初版 HUD 词条误改键位名导致空格无法起飞的问题：撤回 `Space/Enter/Left Ctrl` 等按键字符串翻译，实测 `Code(Space) down -> 跳/翻滚/飞 on`
- `应用补丁.bat` 自动依次执行 `patch.py` 与 `post_code_patch.py`
- 移除开发机上硬编码路径，`post_code_patch.py` 默认使用脚本目录下的 `game` 或命令行参数

### 初版问题修复记录

- 问题：按空格不能起飞
- 原因：`tr/110_ingame_hints.tsv` 把 `Space` 等按键标识当界面文本翻译
- 修复：移除该词条表并重建补丁，保留安全的界面文本汉化

## 上游 v1.0.0

- 729 条词条，728 条生效，1402 处替换
- 设置六页、按键绑定、更衣室、大厅、回放、造图器标签、武器规则调参说明等基础汉化
- 字体替换为系统 `simhei.ttf`
