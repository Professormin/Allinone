# Title Remix — write titles from proven viral patterns

v0.2.1 supports long titles, editing, selection and approval. Five-title checks apply to fresh remixes only.

Titles that are pure guesswork? Titles that describe a click instead of the payoff? **Title Remix** ships with a **pattern library** distilled from the top-performing videos of many creators across YouTube, Bilibili, Douyin and Xiaohongshu, tagged by reach tier and use case — and updated as more creators are studied.

Ask your AI "write a title for this video" and it will:
1. Split the title into a **tool layer** (what it does for people) and a **viewpoint layer** (your take or system);
2. Build a word bank from your content;
3. Remix proven patterns, break the results into hook / core / number / promise parts, and recombine them;
4. Filter out hype and clickbait, and hand you 5 ready-to-use titles with the best platform for each.

## Install
Paste this to any AI that supports skills (Claude, Codex, Cursor, Gemini CLI…):
```text
Please install the "title-remix" skill: https://github.com/Professormin/allinone/tree/main/title-remix
```
Or upload [`zip/title-remix-v0.3.1.zip`](../zip/) in Claude (web/desktop). AIs without skill support: paste `SKILL.md` and `references/patterns.md` into the chat.

## Notes
- No software required; works fully offline. When online it fetches the newest `references/patterns.md` from this folder.
- The library holds skeletons and reach tiers only — no original titles are copied.
- Chinese version: [`shengchan-biaoti/`](../shengchan-biaoti/)
- MIT licensed.

## v0.2.0
Try “Remix five titles from my export and transcript, showing each transformation.” Optional Python 3.9+ standard library check with synthetic examples. Key real sources by canonical video ID.

`python check.py example.json`

## v0.3.0
Try “Write English YouTube titles from my transcript and English references. Preserve the approved Chinese title.” Optional Python 3.9+ scans a Markdown folder. Verify language manually.

    python english_sources.py "folder"
    python check.py example.en.json

## v0.3.1
Pattern library v3: 28 more creators studied, 36 new skeletons (T31–T44, V17–V38).
