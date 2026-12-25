# Pigeon Agents 简体中文汉化补丁 v1.1.0

《Pigeon Agents》（鸽子特工）的简体中文文件级汉化补丁。直接改写游戏 `game/pigeon.exe` 内嵌的界面字符串，不是截图翻译，也不是外部覆盖层。

本版本基于上游 [aokamudedao/PigeonAgents-zh](https://github.com/aokamudedao/PigeonAgents-zh) v1.0.0 扩充，适用于当前 **Pigeon Engine 1.015** 的 Steam 版本。

## 当前规模

- **853 条词条**
- **生效 844 条**
- **实际替换 1957 处**
- 另有 `post_code_patch.py` 处理运行时拼装的界面标签

## 覆盖内容

- 主菜单、快速局、取消、进入对局提示
- 设置六页：游戏、声音、图像、操作、举报、鸣谢
- 鼠标键名与鼠标操作：左键、右键、中键、侧键4、侧键5、滚轮、滚轮缩放
- 操作页动作：瞄准、射击、换弹、换肩、撒面包屑、掷武器、比分、聊天、背包等
- 运行时构造的标签：`Scroll wheel`（滚轮）、`Keyboard layout`（键盘布局）、`Key or mouse`（键鼠）、`Gamepad`（手柄）、`Your name`（昵称）、`What you wear`（你的装扮）、`How you look`（你的外观）、`Quality`（品质）、`borderless`（无边框）、`Map default`（随图）、`Coming soon`（待推出）等
- 更衣室、大厅、房间列表、暂停菜单、回放基础按钮
- 对局内 HUD：回合、计时、血量、弹药、备弹、比分、武器名（左轮实测双位置生效）、伤害/背包/回合状态提示
- 造图器标签、快捷键提示、规则与武器调参说明、物件搜索标签
- 武器显示名：左轮、狙击、火箭、霰弹、手雷、机枪、炸药、撬棍、雨伞、法棍、公文包、鞭炮、双管猎枪、狙击步枪、标记、吹箭等

## 使用方法

### 环境要求

- Windows 10 / 11
- Python 3.10 及以上（`python` 命令可用）
- `capstone`（重定位短标签时需要）

先安装依赖：

```powershell
python -m pip install capstone
```

### 一键安装

1. 关闭游戏。
2. 解压本补丁压缩包。
3. 双击 `应用补丁.bat`。
4. 按提示输入游戏的 `game` 目录路径，例如：

```text
E:\Game\Steam\steamapps\common\Pigeon Agents\game
```

5. 启动游戏（Steam 直接启动即可）。

首次安装会自动备份原版：

```text
game\pigeon.exe.orig_zh_bak
```

后续重复安装会从该备份重新计算，不会在旧译文上叠加。

### 命令行安装

```powershell
python patch.py --game-dir "E:\Game\Steam\steamapps\common\Pigeon Agents\game"
python post_code_patch.py "E:\Game\Steam\steamapps\common\Pigeon Agents\game"
```

### 还原原版

双击 `还原.bat`，或执行：

```powershell
python patch.py --restore --game-dir "E:\Game\Steam\steamapps\common\Pigeon Agents\game"
```

这会用 `pigeon.exe.orig_zh_bak` 恢复原始 `pigeon.exe`。

## 重要说明

- 必须**先关闭游戏**再安装或还原，否则 `pigeon.exe` 被占用会导致写入失败。
- 仅适配与本次逆向一致的 **Pigeon Engine 1.015** 版本；游戏更新后偏移可能失效，请先还原再等待补丁更新。
- `Space`、`Enter`、`Left Ctrl` 等按键标识**不能当普通文本翻译**，否则会破坏按键识别。本版本已特意保留这些键名，并实测空格键日志正常触发“跳/翻滚/飞”。
- 游戏更新或 Steam 校验文件后，可能需要重新运行补丁。

## 仍为英文的部分

- 联网资讯：`What's New`、问候语、日期、在线公告（属于服务器/网络内容，不处理）
- 少量运行时大写标签：`QUICKPLAY`、`THE ROOF`、`Enter sends`、`Start anyway (1 in)` 等模板文本
- 手柄按钮缩写与图标：`RT / RB / L3 / R3 / View` 等
- 其余武器的运行时大写 HUD 名称尚未逐项实机核对（左轮已确认双位置生效）
- 引擎日志、报错与 UI 自动化标识符保持英文

## 文件说明

| 文件 | 说明 |
|---|---|
| `patch.py` | 主补丁：字符串池替换、短标签重定位、字体替换、备份/还原 |
| `post_code_patch.py` | 第二阶段：修补运行时拼装标签与武器显示名列表 |
| `check.py` | 译文长度自查 |
| `refs_idx.json` | 代码 `lea` 引用索引（短标签重定位用） |
| `tr/*.tsv` | 译文表，按界面分类；新增译文可继续往这里加 |
| `应用补丁.bat` | 一键安装（依次运行两个 Python 脚本） |
| `还原.bat` | 一键恢复原版备份 |
| `词条报告.txt` | 最近一次词条命中报告 |
| `补丁说明.md` | 原理与维护说明 |
| `CHANGELOG.md` | 版本更新记录 |
| `NOTICE.md` | 上游来源与致谢 |

## 如何继续扩充

往 `tr/*.tsv` 增加 `英文<TAB>中文` 行（源文件用 UTF-8 保存），运行：

```powershell
python check.py
python patch.py --dry-run --report 词条报告.txt --game-dir "<game目录>"
```

确认无问题后重新运行 `应用补丁.bat` 即可。

注意：不要翻译 `Space`、`Enter`、`Left Ctrl`、`Tab` 等会被输入系统当作键名的裸字符串。

## 致谢

- 上游项目：[aokamudedao/PigeonAgents-zh](https://github.com/aokamudedao/PigeonAgents-zh)
- 上游版本：v1.0.0

详见 `NOTICE.md`。
