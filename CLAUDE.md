# CLAUDE.md: Ernesto Ilagan IV's portfolio

Read this first, then [HANDOFF.md](HANDOFF.md). To resume or to save progress, use the **handoff** skill
in `.claude/skills/handoff/SKILL.md`. It is plain text, so other AI tools and people can follow it too.

## What this is

A portfolio website for recruiters. Ernesto is a computer engineer in Quezon City who works in data
conversion, automation and software. The site is plain HTML and one stylesheet, without JavaScript. A small Python script
builds the pages. The website is what recruiters get: https://ernestoilagan.netlify.app (Netlify project `ernestoilagan`,
public since 2026-12-29). The repository keeps the source.

## Commands

```powershell
python tools/build.py          # build all pages into site/
python tools/build.py --pdf    # the same, and print the resume PDF (needs node and Chrome)
node tools/shots/qa.mjs <folder> 1440    # check every page at one width: 1440, 768 or 375
python tools/private_check.py  # look for private words before a commit
```

Run the three widths of `qa.mjs` side by side, because one after another is slow. It checks sideways
scroll, pictures, alt text, headings, contrast on plain colors, links and console errors, and saves a
full-page picture of each page. Look at the pictures too.

Needs Python with Pillow and pypdf, Node 22 and Google Chrome. There is nothing to install with npm.

## Files

| Path | What it is |
|---|---|
| `tools/home.py` | Words of the home page: projects, experience, skills |
| `tools/cases.py` | Words of the project pages (`site/work/`) |
| `tools/resume.py` | Words of the web resume and the 404 page |
| `tools/build.py` | Page frame, picture helpers, menu, footer. `SITE_URL` is set here |
| `site/style.css` | All looks |
| `site/img/` | Pictures as `name-width.webp`, in two or three widths |
| `site/*.html`, `site/work/*.html`, the PDF | **Built files. Change the words in `tools/`, then build** |
| `tools/shots/` | `cdp.mjs` drives Chrome, `qa.mjs` checks, `print.mjs` makes the PDF, `social.mjs` makes the preview picture |
| `tools/private_check.py` | Looks for private words, phone numbers and keys in the files for GitHub |
| `netlify.toml` | Publishes the folder `site`, skips pushes that do not change it, sets security headers |
| `github-profile/README.md` | Text of Ernesto's GitHub profile page. After a change, copy it to the public repository `extolhim8/extolhim8` |
| `notes/` | Private notes, ignored by git |

## Rules

**Privacy**
- Client companies and the church stay unnamed, with no links, logos or recognizable pictures.
- No phone number and no street or district. Employer work is described only as far as the resume does.
- Pictures show sample data only: invented names, and hymns in the public domain. No photos from other websites.
- The email address is not written in any script. `build.py` reads it from the environment variable `PORTFOLIO_EMAIL`, which Ernesto sets. A privacy plugin on the laptop refuses commands and files that contain it. Do not work around that.
- Never open or print passwords, tokens or keys.

**Honest claims**
- Every number needs a source in `notes/research.txt` or `notes/verify.txt`. Say where it was measured, and write "in simulation" when it was.
- Each project shows its real status: in use, in testing, not launched, discontinued.
- Ernesto builds with Claude as coding assistant, and the site says so.

**Writing**: short sentences, sentence case, American spelling, no slogans, no invented quotes or results.

**Design**: mango yellow (`--mango`) for the opening and the contact block, white pages, one panel color per
project, Schibsted Grotesk. Body text 16 to 17 px, touch targets 44 px where possible, visible focus. No icons made of emoji,
no small all-caps labels, no scripts.

**Git**: `origin` is on GitHub, branch `main`. Commit with Ernesto's name and the GitHub noreply address, which are set
for this repository only. The repository is **public** since 2026-12-29: run `tools/private_check.py` and read the changes before every
push. Ernesto allowed on 2026-12-30 that finished and checked work on this portfolio is committed, pushed and published without asking
each time. Ask before any other repository becomes public. A push to `main` that changes `site/` publishes the website by itself. Each release on Netlify uses credits, so collect changes and push them together.

**Every reply that did work** ends with: summary, what I need from you (with detailed steps for each item), what to test, concerns.
Do everything that can be done without Ernesto first.
