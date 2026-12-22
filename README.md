# Allinone

English · [中文](README.zh-CN.md)

**Free AI skills and small Windows tools by Iris, for video creators, teachers and anyone who keeps notes with AI.** Each folder is one tool with its own guide.

<table>
<tr>
<td width="33%" align="center"><a href="title-remix/"><img src="docs/overview/titles.svg" width="100%" alt="Write 5 video titles"></a><br><a href="title-remix/"><strong>Write 5 video titles</strong></a></td>
<td width="33%" align="center"><a href="geek-empire/"><img src="docs/overview/notes.svg" width="100%" alt="Turn chats into notes"></a><br><a href="geek-empire/"><strong>Turn chats into notes</strong></a></td>
<td width="33%" align="center"><a href="safe-duplicate-cleaner/"><img src="docs/overview/files.svg" width="100%" alt="Find duplicate files"></a><br><a href="safe-duplicate-cleaner/"><strong>Find duplicate files</strong></a></td>
</tr>
</table>

[Product photo prompt gallery](https://professormin.github.io/Allinone/product-photo-studio/) · [Try the rabbit sticker library](https://professormin.github.io/Allinone/emoji-sticker-studio/) · [Try the video material inbox](https://professormin.github.io/Allinone/video-material-inbox/) · [All downloads](zip/)

The skills use the common Agent Skills format (`SKILL.md` plus scripts), so Claude, Codex, Cursor, Gemini CLI and similar tools can install them. For an AI without skill support, such as ChatGPT, paste the body of `SKILL.md` into its custom instructions. Scripts use the Python standard library only.

Most tools are written for Chinese speakers. The ones marked EN below have an English guide.

| Folder | Type | What it does |
| --- | --- | --- |
| [`suishouji/`](suishouji/) (EN) | Windows tool | Suiji quick capture: press Ctrl+Alt+J in any app to drop a note, screenshot or file into a local folder, with a timestamp, saved as Markdown |
| [`safe-duplicate-cleaner/`](safe-duplicate-cleaner/) (EN) | Desktop tool | Safe duplicate cleaner: keeps complete project folders together, moves duplicate copies to quarantine instead of deleting them, previews by default |
| [`title-remix/`](title-remix/) (EN) | AI skill | Title Remix: writes 5 video titles from a bundled library of proven viral title patterns |
| [`geek-empire/`](geek-empire/) (EN) | AI skill | Geek Empire: turns AI chats into numbered, categorized knowledge cards with an index |
| [`emoji-sticker-studio/`](emoji-sticker-studio/) | Web tool + AI skill | Browse 218 rabbit stickers, build image prompts by number, save a Markdown record with reference images |
| [`web-gallery-grabber/`](web-gallery-grabber/) | Desktop tool + AI skill | Saves every full-size image on a web page, named after its caption, with a download list |
| [`video-material-inbox/`](video-material-inbox/) | AI skill | Files screenshots, files and links by topic so you can find them when you edit a video |
| [`remotion-story-studio/`](remotion-story-studio/) | AI skill | Makes motion-comic videos in Remotion from a story and character reference images, with editable neon text |
| [`beike/`](beike/) | AI skill | Lesson prep: turns learning goals, a textbook or old slides into illustrated slides plus a page-by-page teacher guide |
| [`suiwen/`](suiwen/) | AI skill | One pinned chat for one-off questions; say "存档" to save a topic as a knowledge card on your computer |
| [`yijuhua-guidang/`](yijuhua-guidang/) | AI skill | Send one line and it is saved to your local notes; replies with the file path only |
| [`prompt/`](prompt/) | AI skill | Say "prompt" and it picks 3–4 prompts from your prompt library that fit the current chat, with the blanks filled in |
| [`shengchan-biaoti/`](shengchan-biaoti/) | AI skill | Chinese edition of Title Remix |
| [`codex-proxy-fix/`](codex-proxy-fix/) | Windows tool | Double-click fix for Codex losing its connection when a network accelerator changes its proxy port |

## Install a skill

Send this line to your AI, with the folder link of the skill you want:

```text
Please install the "title-remix" skill: https://github.com/Professormin/allinone/tree/main/title-remix
```

In Claude (web or desktop) you can also upload the matching zip from [`zip/`](zip/). Most zips have a sha256 file next to them.

## Windows tools

- Suiji: download the Windows zip from the [Suiji v1.3.0 release](https://github.com/Professormin/Allinone/releases/tag/suishouji-v1.3.0), unzip it and run `Suiji.exe`.
- Codex proxy fix: `fix_codex_proxy.exe` is on the [codex-proxy-fix releases](https://github.com/Professormin/allinone/releases?q=codex-proxy-fix).

The tools are not code-signed, so Windows may show "Windows protected your PC" on first run. Click More info, then Run anyway, or run the Python source instead.

## License

[MIT](LICENSE). Folders that came with their own LICENSE keep it.

If a tool helps you, a star on this repo lets you follow updates.
