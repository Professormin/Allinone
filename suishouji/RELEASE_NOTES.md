## 随手存 Suiji v1.3.0

- 改名：「随手记」改叫「随手存」，窗口标题和提示都换成新名字。
- 已有的记录不受影响：月文件、`随手记_年-月` 素材子文件夹和 `tags: [随手记]` 标签保持原样，新旧记录仍在一起。

Renamed from 随手记 to 随手存. Existing notes and folders are unchanged.

## 随手记 Suiji v1.2.1

- 快捷键后台未运行时，双击仍直接打开记录窗口，并尝试恢复快捷键。
- 后台支持静默恢复启动参数 `--daemon-quiet`。
- Windows 免安装包请完整解压，再双击 `Suiji.exe`，并将旁边的 `_internal` 目录与它放在一起。

Double-click opens the capture window even when the hotkey listener needs to restart.

## 随手记 Suiji v1.2.0

**新增**：图片视频、其他文件可以分开放。在 `config.json` 里加两行（可选）：
- `"media_dir"`：图片、截图、视频存到这里的 `随手记_年-月/` 子文件夹（比如你的素材收件箱，交给别的整理工具）
- `"files_dir"`：PDF、Word 等其他文件存到这里的 `年-月/` 子文件夹

不写就和以前一样，附件都放在 `input/年-月/`。笔记里的链接自动指向文件实际的位置。

**界面换新**：奶油色底、白色输入框、红色「保存」按钮，和兔子下载器 RabbitDL 一套；左上角的兔子会换表情（加了附件会好奇地看，存好了抱星星，出错会哭）。

New in v1.2.0: optional `media_dir` / `files_dir` in config.json to route images/videos and other files to separate folders.

## 随手记 Suiji v1.1.0

**新增**：弹窗右下角加了「📁 改保存位置」按钮，随时能换保存文件夹；窗口底部会显示当前保存在哪里。

**安装 / 升级**：下载下面的 `Suiji.exe`，替换掉旧版本后双击运行。原来的设置和记录都会保留。

- 按 **Ctrl+Alt+J** 在任何软件里弹出输入框
- 文字：直接打字，Enter 保存
- 截图 / 复制的文件：Ctrl+V
- 文件 / 文件夹：直接拖进窗口
- 全部存在你自己的电脑上：每月一个 Markdown 文件，附件放在 `input/年-月/`

> 第一次运行如果出现“Windows 已保护你的电脑”，点“更多信息 → 仍要运行”。这个小工具没有购买代码签名证书，源码全部公开。

New in v1.1.0: a "change folder" button in the popup.
