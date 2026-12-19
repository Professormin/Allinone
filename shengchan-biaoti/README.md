# 生产标题 shengchan-biaoti：用爆款句式模板库起标题

v0.2.1 支持长标题、用户原句润色、单选和定稿。五条校验仅用于新一轮重组。

起标题总是自由发挥、没有依据？或者写成操作说明，开口太小？这个技能自带一份**爆款句式模板库**：从大量爆款账号的标题里蒸馏出可复用的句式骨架，标注了数据量级和适用场景，并持续更新。

装上后说「给这期起标题」，AI 会：
1. 把标题分成**工具层**（东西能干什么）和**观点层**（你的看法和体系）；
2. 从你的内容里列词库；
3. 套模板库里的句式单条仿写，再拆成钩子 / 主体 / 数字 / 承诺部件重新组合；
4. 筛掉夸张、营销号的，交给你 5 个可直接用的标题，并标明适合哪个平台。

## 安装
```text
请帮我安装「生产标题」技能：https://github.com/Professormin/allinone/tree/main/shengchan-biaoti
```
或在 Claude 网页 / 桌面版上传 [`zip/shengchan-biaoti-v0.3.1.zip`](../zip/)。

## 说明
- 不需要任何软件，任何 AI 都能跑；不支持技能的 AI 把 `SKILL.md` 和 `references/patterns.md` 贴进对话即可。
- 模板库只收句式骨架，不收录原标题。
- 能联网时会自动读取本目录最新的 `references/patterns.md`。
- 英文版：[`title-remix/`](../title-remix/)

## v0.2.0
示例：为这份稿件从本地标题库跨来源重组五条标题，附原句和改写对照。可选 Python 3.9+ 标准库检查合成示例。真实来源使用规范化视频 ID 作键。

`python check.py example.json`

## v0.3.0
示例：用我的英文原题库为这份中文稿写 YouTube 英文标题，列来源，保留中文定稿。Python 3.9+ 可选。脚本初筛 Markdown 目录，输出需复核语言。

    python english_sources.py "folder"
    python check.py example.en.json

## v0.3.1
模板库更新到 v3：新增 28 个对标账号，新增 36 个句式（T31–T44、V17–V38）。
