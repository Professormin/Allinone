# 表情包工作室

用自己的角色参考图做成套表情。内置 Unicode Emoji v18.0 第 1–218 条，包括情绪、爱心、手势和手臂动作。

1. 双击 `index.html`，选参考图、范围、风格和花字，复制生成指令。
2. 在支持图片生成的 Codex 会话里附上同一张参考图，粘贴指令。安装 Skill 后，Codex 可按编号生成、续跑和补缺。
3. 文件输出到指定目录。同一目录的 512 × 512 透明 PNG 可以用打包脚本验收。

浏览器页面在本地预览参考图并生成指令，实际绘图由支持图像生成的 Codex 环境执行。页面可离线使用。

## 安装和示例

- 将本目录复制到 Codex Skills 目录的 `emoji-sticker-studio` 子目录，重启或刷新 Skills。
- 手动打包需 Python 3.10+。运行 `python -m pip install -r requirements.txt`，再运行 `python package.py ./output --start 1 --end 4`。
- 示例可直接选 1–4，描述填「白底色圆团子机器人，蓝色眼睛，短机械臂」，花字填「英文，动作明显时才加」。也可以附自己有权使用的头像。
- 自定义文件名时，将编号到文件主名的映射保存为 JSON，如 `{"1":"Smile","2":"Smile With Big Eyes"}`，打包加上 `--names names.json`。

代码按 MIT 许可发布。Unicode 编号和名称来自 [Unicode Emoji Charts v18.0](https://www.unicode.org/emoji/charts/full-emoji-list.html)，相关数据归属见 [Unicode 数据许可](https://www.unicode.org/license.txt)。包内不含任何第三方表情插画或私人参考图。

[社交平台导入和分享](PLATFORM.md)
