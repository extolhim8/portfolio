# Portfolio of Ernesto Ilagan IV

**See the website: [ernestoilagan.netlify.app](https://ernestoilagan.netlify.app)**

This is the source of my portfolio website. I’m a computer engineer in Quezon City, Philippines. I work in data
conversion, automation and web development.

| Project | What it is | Status |
|---|---|---|
| GloryCast | Free church presentation software, with a [web planner](https://glorycast.netlify.app) and a phone remote. C#, .NET, WPF | Used in services at my church |
| Download, Process and Track automation | Work project I led: client files from download to delivery. n8n, PHP | Built at work, 2025–2026 |
| Church website | Public site and admin panel, with two-way Google Sheet sync. TypeScript, Next.js, PostgreSQL | In review by the church |
| PlantCard | Two-player card game for [Android](https://play.google.com/store/apps/details?id=ph.plantcard.twa) and the browser. JavaScript, Node.js | Released |
| [PTZ camera controller](https://github.com/extolhim8/ptz-camera-controller) | Windows panel for USB pan-tilt-zoom cameras, with person tracking in simulation. Python | Prototype in testing |
| Attendance tracker and annual planner | Google Sheets systems with Apps Script | Tracker in use |
| Messenger assistants | One built with n8n and OpenAI, one designed | Discontinued |
| [The Bontoc](https://the-bontoc.netlify.app) | Website built from a Word document by a Python script | Live |

The [project pages](https://ernestoilagan.netlify.app/#work) tell what each one does, the problems I solved and where it stands.

## How this site is made

Plain HTML and one stylesheet, without JavaScript. A small Python script builds the pages, and a Node script checks
every page in Chrome at three screen widths.

```powershell
python tools/build.py
```

GitHub shows the code of a page, not the page itself, so use the website link above to see the result. I built it with Claude Code as coding assistant.
[CLAUDE.md](CLAUDE.md) has the rules and commands, and [CHANGELOG.md](CHANGELOG.md) has the history.

The text and pictures are mine or used with permission. Please don’t reuse them.
