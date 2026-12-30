# Handoff, 2026-12-30

Read this after [CLAUDE.md](CLAUDE.md). It is a snapshot of now, not a diary. The history is in [CHANGELOG.md](CHANGELOG.md).

## Where the work stands

The website is finished and public at https://ernestoilagan.netlify.app: home page, six project pages, resume (page and
PDF) and a "page not found" page. Netlify project `ernestoilagan`, publish folder `site`, no build step. All pages were
checked online on 2026-12-30. A push publishes by itself, checked the same day: about 16 seconds. This repository is public.

## How to change something

1. Change the words in `tools/home.py`, `tools/cases.py` or `tools/resume.py`.
2. Run `python tools/build.py --pdf`. It must not say that `PORTFOLIO_EMAIL` is missing, or the email disappears from the pages.
3. Run `tools/shots/qa.mjs` at the three widths and `python tools/private_check.py`.
4. Commit and push to `main`. Netlify is linked to this repository since 2026-12-30 and publishes the push by itself, usually within a
   minute. A push that changes nothing in `site/` or `netlify.toml` is skipped, to save credits.
5. Open the changed page online and check it.

If a push does not publish: look at Netlify → project `ernestoilagan` → Activity. The Netlify connector can still publish a clean copy
that holds only `site/` and `netlify.toml` (`git archive HEAD site netlify.toml`), never this folder, because the uploader takes everything in it.

## Next steps

1. After January 1, 2027: check that "Official release January 1, 2027" for GloryCast is still right (`tools/home.py`, `tools/cases.py`, `tools/resume.py`).
2. When the church website launches: ask whether it may be named and linked.

## Other public places

- GitHub profile page: `extolhim8/extolhim8`, public since 2026-12-30. Its text is `github-profile/README.md`. Name, bio, city and website are set on the profile.
- `extolhim8/ptz-camera-controller`: a cleaned copy with its own history, MIT License. When the private project changes, copy the
  code over by hand and leave the working notes out.
- Ask before any other repository becomes public.

## Traps

- Change words in `tools/*.py`, never in `site/*.html`. The build overwrites those.
- Full-page phone captures can show empty panels where pictures are. Scroll like a visitor before believing it.
- Run the three widths of `qa.mjs` at the same time, but no fourth browser next to them: Chrome then times out.
- Tight letter spacing in the PDF makes resume scanners join words. The print style sets it to 0.
- In Git Bash, arguments like `/calendar/` turn into Windows paths. Put `MSYS_NO_PATHCONV=1` in front.
