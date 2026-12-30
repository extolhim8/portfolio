# Web resume (site/resume.html) and the "page not found" page. Loaded by build.py.
# The PDF is printed from resume.html by tools/shots/print.mjs. No phone number or district on purpose.
def cv_job(title, place, when, points):
    return f'<div class="cv-job"><h3>{title}</h3><p class="cv-place">{place}</p><p class="cv-when">{when}</p><ul>' + ''.join(f'<li>{p}</li>' for p in points) + '</ul></div>'

experience = [
 ('Data Conversion Specialist', 'Infinit-O', 'Jul 2026 – present', [
  'Convert and migrate healthcare data from legacy applications into an electronic health record system.',
  'Collect, transform, validate and load data (ETL) with SQL Server (SSMS), MySQL and Excel.',
  'Write and maintain Python and PowerShell scripts, and update the XML configuration used for conversions.',
  'Run scripts and solve problems over RDP, SSH and Linux, and receive client data through SFTP.',
  'Work with clients by email and phone, manage cases in Salesforce, and follow HIPAA requirements.']),
 ('Data Engineer, part-time', 'Something Something Digital', 'Aug 2026 – present', [
  'Convert and migrate client data from Google Sheets into the Productive app through API integrations.',
  'Map, transform and load the records with Make.com.']),
 ('Programmer', 'Precision Data Solutions Corp.', 'Apr 2025 – Jul 2026', [
  'Led the people who developed the Download, Process and Track automation with n8n workflows and PHP scripts. It automates work that was done by hand: downloading files from many clients, checking, converting and indexing them, and tracking them until delivery.',
  'Developed and scheduled PHP automation with Linux crontab and Windows Task Scheduler.',
  'Wrote Python tools for text-to-JSON conversion and database lookups.',
  'Supported the move to a web-based system, meant to reduce operating cost.',
  'Gave IT support, solved database, application and Linux problems, and documented scripts and workflows.']),
 ('Web and Software Developer', 'Freelance', 'Nov 2024 – present', [
  'Designed and published two websites with Canva: one for an insurance agency (2024) and one for a construction and engineering company (2025).',
  'Developing a website and admin system for a local church (Next.js, Payload CMS, PostgreSQL), with two-way Google Sheet sync that stores conflicts for an admin to settle. Not launched yet.']),
]
projects_cv = [
 ('GloryCast', 'Personal project', 'Jan 2026 – present', [
  'Free church presentation software for Windows, in C#, .NET and WPF. Used in services at my church, official release January 1, 2027.',
  'A web planner for worship teams and a phone remote, both connected to the desktop app, and NDI output for livestreams.']),
 ('PlantCard: Duel of Roots', 'Personal project', 'Aug 2026 – present', [
  'Two-player card game published on Google Play and the web, with a Node.js server that replays each online match to settle the result.']),
 ('Attendance tracker', 'For a church worship team, in use', 'Aug 2026 – present', [
  'Google Sheets system where one formula unpivots two calendar grids into one clean table, with scheduled backups in Apps Script and a read-only dashboard.']),
 ('Insurance assistant on Messenger', 'For an insurance agency, discontinued', '2025', [
  'Answered product questions from a Google Sheet and sent the right quotation form, with n8n, OpenAI and the Facebook Graph API.']),
 ('PTZ camera controller', 'Personal project, prototype', 'Nov 2026 – present', [
  'Windows controller for USB cameras with reliable stops, and person tracking tested in simulation. Python, PySide6.']),
]
earlier = [
 ('Social Media Manager and Assistant', 'A non-life insurance agency', 'Jan – Apr 2025', [
  'Assisted with client inquiries, quotations and policy creation, and maintained the company website and tracking sheets.']),
 ('Data Entry and Data Analyst', 'Epiphany Scents', 'Jan 2023 – Jan 2024', [
  'Organized and validated data in Google Sheets, analyzed it for business decisions, and improved listings on TikTok Shop and Shopee.']),
 ('Mobile App Developer, intern', 'Unified Internship Program Inc.', 'Sep – Oct 2023', [
  'Built “Chord Transpose: Notes”, a mobile app for musicians, with Python, Kivy and SQLite.']),
 ('Website Admin and Events Committee Head, intern', 'Erovoutika Electronics Robotics', 'Sep – Oct 2022', [
  'Managed the recruitment and onboarding portal, and prepared and ran webinars.']),
]
def group(h, items, note=''): return f'<section><h2>{h}</h2>{note and f"<p class={chr(34)}cv-note{chr(34)}>{note}</p>"}{"".join(cv_job(*i) for i in items)}</section>'

page('resume.html', 'Resume of Ernesto Ilagan IV', 'Resume of Ernesto Ilagan IV, computer engineer: data conversion, automation and software development.', f'''@@NAV@@
<main id="main" class="wrap cv">
<h1>Ernesto Ilagan IV</h1>
<p class="cv-line">Computer engineer working in data conversion, automation and web development. Quezon City, Philippines</p>
<p class="cv-line">{MAIL} <a href="{SITE_URL}">{SITE_URL.split('//')[1]}</a> <a href="https://github.com/extolhim8">github.com/extolhim8</a></p>
<div class="actions"><a class="btn solid" href="Ernesto-Ilagan-IV-Resume.pdf">Download as PDF</a></div>
{group('Experience', experience)}
<section><h2>Skills</h2>
<dl class="cv-skills">
<dt>Data</dt><dd>SQL Server (SSMS), MySQL, PostgreSQL, SQLite, Excel, Google Sheets, data mapping and migration, XML, JSON, pandas and PySpark (coursework)</dd>
<dt>Automation</dt><dd>Python, PowerShell, PHP, n8n, Make.com, Google Apps Script, crontab, Windows Task Scheduler, API integrations</dd>
<dt>Web</dt><dd>HTML, CSS, JavaScript, TypeScript, React, Next.js, Node.js, PHP, Payload CMS, Tailwind CSS, Netlify</dd>
<dt>Software</dt><dd>C#, .NET (WPF, WinForms), Python (PySide6, Kivy), Git</dd>
<dt>Systems</dt><dd>Linux, SSH, RDP, VPN, FTP and SFTP, Salesforce, Confluence</dd>
</dl></section>
{group('Projects', projects_cv, 'Built with AI coding assistants, mostly Claude Code. I set the requirements, test the results and decide what ships.')}
<section><h2>Education and certificates</h2>
<div class="cv-job"><h3>BS Computer Engineering</h3><p class="cv-place">Polytechnic University of the Philippines</p><p class="cv-when">2020 – 2024</p><ul><li>Consistent President’s Lister. General average (GWA) 1.293 on a scale where 1.00 is the highest grade, equivalent to Magna Cum Laude standing</li><li>Research leader of the design project LEAP, a Moodle learning portal on a Raspberry Pi touchscreen device</li></ul></div>
<div class="cv-job"><h3>STEM strand, senior high school</h3><p class="cv-place">Datamex College of Saint Adeline</p><p class="cv-when">2018 – 2020</p><ul><li>Valedictorian, With Highest Honors</li></ul></div>
<ul><li>Civil Service Examination passed, Professional Level</li><li>DataCamp: Python, SQL and Databases, Data Visualization and Statistics, Data Engineering Fundamentals, Excel for Data Analysis</li></ul>
</section>
{group('Earlier experience', earlier)}
</main>''')

page('404.html', 'Page not found, Ernesto Ilagan IV', 'This page does not exist.', '''@@NAV@@
<main id="main" class="wrap case-head">
<h1>This page doesn’t exist</h1>
<p class="lead">The address may have a typo, or the page has moved.</p>
<div class="actions"><a class="btn solid" href="/index.html">Go to the home page</a></div>
</main>''', up='/')
