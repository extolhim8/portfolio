---
name: handoff
description: Project memory for the portfolio website. Use at the START of every session ("continue", "resume", "where were we", "what's next", a new chat, or after the conversation was compacted) to load the current state from the files, and at the END of every piece of work ("save", "wrap up", "handoff", "commit", "push", or when the context is getting long) to write the state back, so another session, another AI or a person can continue without the old conversation. Also holds the report format that every reply must end with.
---

# Handoff

The files in this repository are the only memory that survives. Anyone must be able to continue
from them without the old conversation.

| File | Holds | Update when |
|---|---|---|
| `HANDOFF.md` | Where the work stands now, next steps, what waits on Ernesto | Every save |
| `CHANGELOG.md` | What changed, by date, newest first | Every save that changed files |
| `CLAUDE.md` | Rules, file map, commands | When a rule, command or file changes |
| `README.md` | Short introduction for visitors on GitHub | When the project itself changes |
| `notes/` | Private notes, **ignored by git** | When something private must be kept |

## A. Start of a session

1. Read `HANDOFF.md`, then `CLAUDE.md`, then the top of `CHANGELOG.md`. If `notes/PRIVATE.md`
   exists, read it too.
2. Compare with reality: `git status --short`, `git log --oneline -10`, `git status -sb`.
   Uncommitted files are work that the last session did not finish. Look at them first.
3. If the files and the code disagree, the code is right. Correct the files.
4. Tell Ernesto in a few lines where things stand and what comes next, then start.

## B. End of a piece of work

1. **Check.** Run the build and the page check from `CLAUDE.md`. Look at the pictures it makes.
2. **`HANDOFF.md`**: rewrite it as a snapshot of now, about one screen long:
   - Where the work stopped
   - Done and verified, with how it was verified
   - Done but not verified, with how to check it
   - Next steps, in order, with file names
   - Waiting on Ernesto
   - Traps that would cost the next session time
3. **`CHANGELOG.md`**: add lines under today's date (Added, Changed, Fixed, Removed).
4. **`CLAUDE.md`**: only if a rule, command or file changed.
5. **Privacy check** before every commit. Read `git diff --cached --name-only` and search the staged
   text for the names listed in `notes/PRIVATE.md`. Nothing from `notes/` may be staged.
6. **Commit** with a clear message, **push** to `origin`. A push that changes `site/` publishes the website by itself. Ernesto allowed this on 2026-12-30 for
   finished and checked work on this portfolio. Never force-push.
7. The repository and the website are public since 2026-12-29. Before any other repository becomes public, check its
   whole history for keys, personal data and private notes, and publish a cleaned copy with a new history if needed. Making anything else public (a profile page,
   another repository) needs Ernesto's yes for that step.

If the context is nearly full, write at least "Where the work stopped", the half-done files and
"Next steps". Short notes are better than none.

## C. How every reply ends

Ernesto asked for this on 2026-12-23, and on 2026-12-29 for detailed instructions every time. Every reply that did work ends with:

1. **Summary**: what was done, and what was skipped or failed.
2. **What I need from you**: everything that is still needed, with detailed steps for each item (where to
   click, what to type, what should appear). Do what you can do yourself first. Say "nothing" if so.
3. **What to test**: exact steps, and what should happen.
4. **Concerns**: risks, doubts, privacy, costs.

Write plainly, with short sentences and links to the files. Never ask for a password, token or key
in the chat.

## Rules for writing it down

- Say clearly what was not checked. A handoff that claims too much is worse than none.
- Name files and functions, not only features.
- Write full dates (2026-12-23), never "yesterday".
- Write down what was tried and given up, and why.
- No secrets, client names, phone numbers or personal details of other people in any file that git
  tracks. They go in `notes/`, or nowhere.
