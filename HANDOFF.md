# Handoff, 2026-12-29

Read this after [CLAUDE.md](CLAUDE.md). It is a snapshot of now, not a diary. The history is in [CHANGELOG.md](CHANGELOG.md).

## Where the work stands

The website is finished and public at https://ernestoilagan.netlify.app: home page, six project pages, resume (page and
PDF) and a "page not found" page. Netlify project `ernestoilagan`, publish folder `site`, no build step. All pages were
checked online on 2026-12-29, on desktop and phone size. This repository is public.

## How to change something

1. Change the words in `tools/home.py`, `tools/cases.py` or `tools/resume.py`.
2. Run `python tools/build.py --pdf`. It must not say that `PORTFOLIO_EMAIL` is missing, or the email disappears from the pages.
3. Run `tools/shots/qa.mjs` at the three widths and `python tools/private_check.py`.
4. Commit and push to `main`.
5. Publish. The repository is not connected to Netlify yet, so a push alone does not change the site. Until it is, publish
   with the Netlify connector from a clean copy that holds only `site/` and `netlify.toml` (`git archive HEAD site netlify.toml`),
   never from this folder, because the uploader takes everything in it. Netlify → project `ernestoilagan` → link the
   repository `extolhim8/portfolio`, branch `main`, makes every push publish by itself.

## Next steps

1. After January 1, 2027: check that "Official release January 1, 2027" for GloryCast is still right (`tools/home.py`, `tools/cases.py`, `tools/resume.py`).
2. The GitHub profile page: create the public repository `extolhim8/extolhim8` from `github-profile/README.md`, after Ernesto's yes.
3. When the church website launches: ask whether it may be named and linked.

## Traps

- Change words in `tools/*.py`, never in `site/*.html`. The build overwrites those.
- Full-page phone captures can show empty panels where pictures are. Scroll like a visitor before believing it.
- Run the three widths of `qa.mjs` at the same time, but no fourth browser next to them: Chrome then times out.
- Tight letter spacing in the PDF makes resume scanners join words. The print style sets it to 0.
- In Git Bash, arguments like `/calendar/` turn into Windows paths. Put `MSYS_NO_PATHCONV=1` in front.
