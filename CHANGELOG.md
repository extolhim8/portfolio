# Changelog

What changed, newest first. Dates are in Philippine time.

## 2026-12-30

### Added
- Section "Websites and web apps" with desktop pictures of the GloryCast planner and PlantCard, and web development in the opening lines, the skills and the resume.
- Links to the public source code of the PTZ camera controller, which may be reused under the MIT License.
- GitHub profile page with an introduction, name, bio and the website address.
- Netlify is linked to this repository: a push to `main` that changes the website publishes it.

### Changed
- The planner note on the GloryCast page follows the new guest mode.

## 2026-12-29

### Added
- The website address, `ernestoilagan.netlify.app`, with canonical links, preview picture and sitemap.
- Download, Process and Track automation as a large card, with the manual work it covers and who led it.
- "I'm open to any role in data, automation or software" in the contact block.
- Email address on the pages and the resume, from `PORTFOLIO_EMAIL`.

### Changed
- GloryCast: used in services, and the worship team plans with it. Official release January 1, 2027.
- LEAP: research leader. Client websites: freelance, 2024 and 2025. General average as on the original resume.
- Newer numbers for the church website, PlantCard and GloryCast, from their own project files.

### Fixed
- Diagrams were cut off by their panels between 701 and 767 px.

## 2026-12-23, part 2

### Added
- Project pages for GloryCast, the church website, PlantCard, the PTZ controller, the Google Sheets systems and the Messenger assistants.
- Two discontinued projects: the insurance assistant on Messenger, and the design for a wholesale ordering assistant.
- The Bontoc website, made for Ernesto's brother, who gave permission.
- Resume as a web page and as a PDF, without phone number and district.
- "Page not found" page, `robots.txt`, Netlify settings with security headers.
- `CLAUDE.md`, `HANDOFF.md`, `README.md`, this changelog, and the handoff skill.
- `tools/private_check.py`, which looks for private words before a commit.
- Draft of a GitHub profile page.

### Changed
- The cards on the home page lead to the project pages, and the whole card can be clicked.
- GloryCast is dated January 2026 – present, made in free time.
- "How I work" names Claude Code as the main coding assistant.
- The email address comes from the setting `PORTFOLIO_EMAIL` and is no longer written in the scripts.
- `qa.mjs` checks every page, and also contrast, headings and links.

- After three separate AI reviews with Claude: the first lines say data conversion and automation, the cards for data work come earlier, and the status of each project is worded more exactly.
- The resume lists the attendance tracker and the insurance assistant, puts skills before projects, and says that the projects were built with AI coding assistants.

### Fixed
- The calendar picture shows sample events.
- Experience was squeezed into a narrow column on tablets, and "Contact" dropped to a second menu line on phones.
- The whole home page is now inside the main landmark for screen readers.
- Resume scanners read the name in the PDF as one word.

## 2026-12-23, part 1

### Added
- Home page with selected work, experience, skills and education.
- Pictures of the projects with sample data.
- Build script and page checks.
