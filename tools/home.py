# Home page. Loaded by build.py.
A_SONG = 'GloryCast on Windows: a song schedule on the left, the words of Amazing Grace being edited in the middle, and a preview of the big screen on the right'
work = f'''
<div class="work">

<article class="piece w12 split">
<div class="panel c-lilac"><div class="pair three">{phone('planner-lineup', 'The planner on a phone, listing three hymns for a Sunday service', '210px')}{phone('planner-live', 'The band view, with chords above the words of Holy, Holy, Holy', '210px')}{phone('remote-screen', 'The phone remote, with Blackout, Clear words and alert buttons', '210px')}</div></div>
<div class="text">
<h3>GloryCast, its planner and phone remote</h3>
<p>Windows software for a church’s big screen: lyrics, Bible passages, video, cameras and slides. While the operator edits, the screen stays frozen on what is live, so a half-typed line never shows.</p>
<p>The worship team plans songs and chords on their phones, and a phone can run the screen over the church Wi-Fi.</p>
<p class="meta"><strong>Used in services at my church. Official release January 1, 2027.</strong> In development since January 2026, in my free time. C#, .NET 10, WPF, NDI, JavaScript, Google Apps Script</p>
<a class="go main" href="work/glorycast.html">How GloryCast works</a><a class="go" href="https://glorycast.netlify.app">Open the planner</a>
</div>
</article>

<article class="piece w12 split">
<div class="panel c-sand">{flow(DPT, label='The three parts of the automation')}</div>
<div class="text">
<h3>Download, Process and Track automation</h3>
<p>At Precision Data Solutions, staff downloaded client files by hand in FileZilla, for many clients and subprojects. The files then had to be checked, converted and indexed before data entry could start, and followed until the finished work went back to the client.</p>
<p>I led the people who developed the automation for this work.</p>
<p class="meta"><strong>At work, 2025–2026.</strong> n8n, PHP. Described without client names</p>
</div>
</article>

<article class="piece w7">
<div class="panel c-sky">{img('church-calendar', 'A monthly church calendar with sample events and filters by group and by kind of activity', '(max-width: 700px) 105vw, 780px', cls='bleed')}</div>
<div class="text">
<h3>Church website that syncs with a spreadsheet</h3>
<p>A public site with its own admin panel, member accounts, bookings and calendar. Member records are built to sync both ways with the office’s Google Sheet. If both sides changed the same detail, an admin chooses which to keep.</p>
<p class="meta"><strong>Online for the church’s review, not launched yet.</strong> TypeScript, Next.js, Payload CMS, PostgreSQL</p>
<a class="go main" href="work/church-website.html">How the website works</a>
</div>
</article>

<article class="piece w5">
<div class="panel c-rose">{img('attendance-dashboard', 'An attendance dashboard with totals and a monthly bar chart, filled with invented data', '(max-width: 700px) 105vw, 560px', cls='bleed')}</div>
<div class="text">
<h3>Attendance tracker and annual planner</h3>
<p>Two Google Sheets systems for church teams. Formulas turn easy-to-fill calendars into clean tables, scripts handle backups and the yearly rollover, and members get a read-only dashboard.</p>
<p class="meta"><strong>Tracker in use, planner being prepared for 2027.</strong> Google Sheets, Apps Script. Data shown is invented</p>
<a class="go main" href="work/google-sheets.html">How the sheets work</a>
</div>
</article>

<article class="piece w5">
<div class="panel c-mint">{flow(STEPS)}</div>
<div class="text">
<h3>Messenger assistants: one built, one designed</h3>
<p>An insurance assistant that looked answers up in a Google Sheet and sent the right quotation form, and a full design for taking wholesale orders by chat.</p>
<p class="meta"><strong>Both discontinued.</strong> The insurance assistant worked on Messenger until the agency changed its priorities. The ordering assistant was designed but not built. n8n, OpenAI, Graph API</p>
<a class="go main" href="work/messenger-assistants.html">What I built and designed</a>
</div>
</article>

<article class="piece w7">
<div class="panel c-leaf">{img('plantcard-banner', 'PlantCard, Duel of Roots: a potted rose facing a potted violet on a wooden table', '(max-width: 700px) 160vw, 940px', cls='fill center')}</div>
<div class="text">
<h3>PlantCard: Duel of Roots</h3>
<p>A free two-player card game for Android and the browser. Both players choose in secret, the cards flip together, and the server replays online matches to settle the result.</p>
<p class="meta"><strong>On Google Play and the web.</strong> JavaScript, and a Node.js server with no npm packages</p>
<a class="go main" href="work/plantcard.html">How PlantCard works</a><a class="go" href="https://play.google.com/store/apps/details?id=ph.plantcard.twa">Google Play</a>
</div>
</article>

<article class="piece w7">
<div class="panel c-slate">{img('ptz-window', 'The simulator of the camera controller: three drawn people, with number 2 marked as being followed', '(max-width: 700px) 105vw, 780px', cls='bleed')}</div>
<div class="text">
<h3>PTZ camera controller</h3>
<p>A small Windows panel that moves a USB pan-tilt-zoom camera smoothly and stops it reliably. Following one chosen person works in the simulator so far.</p>
<p class="meta"><strong>Working prototype, still in testing.</strong> Python, PySide6, ONNX Runtime, OpenCV</p>
<a class="go main" href="work/ptz-controller.html">How the controller works</a><a class="go" href="https://github.com/extolhim8/ptz-camera-controller">Source code</a>
</div>
</article>

<article class="piece w5">
<div class="panel c-moss">{img('bontoc-page', 'The Bontoc website: its title over layered green mountain shapes', '(max-width: 700px) 150vw, 860px', cls='fill')}</div>
<div class="text">
<h3>The Bontoc: from a Word document to a website</h3>
<p>A Python script reads a Word document and rebuilds a whole website from it with one command. My brother researched and wrote the content, about the Bontoc people of Mountain Province. I built the site.</p>
<p class="meta"><strong>Live on the web.</strong> Python, HTML, CSS</p>
<a class="go main" href="https://the-bontoc.netlify.app">Open The Bontoc</a>
</div>
</article>

</div>'''

small = [
 ('LEAP learning portal', 'College design project where I was the research leader of a team of four: a customized Moodle site on a Raspberry Pi touchscreen device, tried by 100 students and teachers.', 'Finished, 2024. Moodle, SCSS, Raspberry Pi'),
 ('Data science salaries', 'Cleaned and explored a public salary dataset in pandas, then repeated the work in PySpark.', 'College coursework, 2023. Python, pandas, PySpark'),
 ('Chord Transpose: Notes', 'A mobile app that keeps lyrics and chords together and changes the key with a slider.', 'Internship project, 2023. Python, Kivy, SQLite'),
]
websites = [
 ('Church website and admin system', 'Public pages, member accounts, bookings, an admin panel and a database, with 361 automated tests. <a href="work/church-website.html">How the website works</a>', 'In review by the church. Next.js, React, TypeScript, PostgreSQL'),
 ('This portfolio', 'Light pages without JavaScript, checked at three screen sizes and for keyboard use. <a href="https://github.com/extolhim8/portfolio">Source code on GitHub</a>', 'HTML, CSS, Python'),
 ('Two business websites', 'Designed and published as a freelancer, for an insurance agency in 2024 and a construction and engineering company in 2025.', 'Live client sites, kept private. Canva, Jotform'),
]
def row_list(items): return '\n'.join(f'<div class="row"><h3>{a}</h3><p>{b}</p><p class="side">{c}</p></div>' for a, b, c in items)
web = f'''
<div class="work">
<article class="piece w6">
<div class="panel c-lilac">{img('planner-desktop', 'The GloryCast planner on a computer, with a menu on the left and three hymns in the running order', '(max-width: 700px) 105vw, 660px', cls='bleed')}</div>
<div class="text">
<h3>GloryCast planner</h3>
<p>A web app for worship teams that installs on a phone, works without internet and changes with the person’s role. Anyone can look around as a guest.</p>
<p class="meta"><strong>Live on the web.</strong> JavaScript, HTML, CSS, Google Apps Script</p>
<a class="go main" href="https://glorycast.netlify.app">Open the planner</a>
</div>
</article>
<article class="piece w6">
<div class="panel c-mint">{img('plantcard-web', 'The start page of PlantCard in a browser, with buttons to learn, play online or practice', '(max-width: 700px) 105vw, 660px', cls='bleed')}</div>
<div class="text">
<h3>PlantCard in the browser</h3>
<p>The whole game as a web app, with sign-in, online matches, ranks and five languages, on a server I wrote for it.</p>
<p class="meta"><strong>Live on the web.</strong> JavaScript, HTML, CSS, Node.js. The first load can take up to a minute</p>
<a class="go main" href="https://plantcard-b3zo.onrender.com">Play in the browser</a>
</div>
</article>
</div>'''
rows = '\n'.join(f'<div class="row"><h3>{a}</h3><p>{b}</p><p class="side">{c}</p></div>' for a, b, c in small)

jobs = [
 ('Data Conversion Specialist', 'Infinit-O', 'Jul 2026 – present', ['Convert and migrate healthcare practice data from legacy applications into an electronic health record system.', 'Prepare, check and correct data with SQL Server, MySQL, Excel, and Python and PowerShell scripts.', 'Work with clients by email and phone, track cases in Salesforce, and follow HIPAA requirements.']),
 ('Data Engineer, part-time', 'Something Something Digital', 'Aug 2026 – present', ['Move data from Google Sheets into the Productive app through API integrations.', 'Build the mapping, transformation and loading steps in Make.com.']),
 ('Programmer', 'Precision Data Solutions Corp.', 'Apr 2025 – Jul 2026', ['Led the people who developed the Download, Process and Track automation, from fetching client files to sending the finished work back.', 'Scheduled and maintained PHP automation with crontab and Windows Task Scheduler.', 'Supported the move to a web-based system, meant to reduce operating cost.', 'Wrote Python tools for text-to-JSON conversion and database lookups, and handled IT support.']),
 ('Web and Software Developer, freelance', 'Independent', 'Nov 2024 – present', ['Designed and published websites for two small businesses.', 'Developing a website and admin system for a local church, not launched yet.']),
 ('Social Media Manager and Assistant', 'A non-life insurance agency', 'Jan – Apr 2025', ['Assisted with client inquiries, quotations and policy creation.', 'Maintained the company website and its Google Sheets.']),
 ('Data Entry and Data Analyst', 'Epiphany Scents', 'Jan 2023 – Jan 2024', ['Organized, checked and analyzed data in Google Sheets, and improved product listings on TikTok Shop and Shopee.']),
 ('Internships', 'Unified Internship Program (2023); Erovoutika (2022)', 'Sep – Oct 2023<br>Sep – Oct 2022', ['Mobile app developer with Python and Kivy in 2023. Website administrator and events committee head in 2022.']),
]
def job(t, c, d, li):
    ul = '<ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul>' if li else ''
    return f'<div class="row"><p class="side">{d}</p><div><h3>{t}</h3><p class="quiet">{c}</p>{ul}</div></div>'

home = f'''
<div class="bar">
@@NAV@@
</div>
<main id="main">
<div class="hero">
<div class="wrap hero-grid">
<div>
<h1>Ernesto Ilagan IV</h1>
<p class="lead">I’m a computer engineer working in data conversion, automation and web development. I move data between systems, automate the steps around it, and build websites and software from the first plan to the live version.</p>
<p class="now">I convert healthcare data at Infinit-O. Outside work I built GloryCast, presentation software for church services.</p>
<div class="actions"><a class="btn solid" href="#work">See the work</a><a class="btn" href="resume.html">Resume</a></div>
</div>
<figure class="stage">
<div class="window">{img('glorycast-song', A_SONG, '(max-width: 960px) 110vw, 900px', eager=True)}</div>
{phone('remote-lyrics', 'The GloryCast phone remote, showing the same song', '(max-width: 960px) 23vw, 180px', eager=True)}
<figcaption>GloryCast, and the phone that controls it</figcaption>
</figure>
</div>
</div>

<div class="wrap glance">
<dl class="facts">
<div><dt>Now</dt><dd>Data Conversion Specialist at Infinit-O, and part-time Data Engineer</dd></div>
<div><dt>Data and automation</dt><dd>SQL Server, MySQL, Python, PowerShell, n8n, Make.com, Google Sheets</dd></div>
<div><dt>Web and software</dt><dd>TypeScript, JavaScript, Next.js, React, HTML and CSS, PHP, C# and .NET</dd></div>
<div><dt>Education</dt><dd>BS Computer Engineering, Polytechnic University of the Philippines, 2024</dd></div>
</dl>
</div>

<section class="wrap block" id="work">
<div class="intro"><h2>Selected work</h2>
<p>You can read the code of the PTZ camera controller and of this website on GitHub. I’m glad to walk through my other projects on a call.</p></div>
{work}
</section>

<section class="wrap block" id="websites">
<div class="intro"><h2>Websites and web apps</h2>
<p>I build for the web, from simple pages to full systems with accounts, an admin panel and a database.</p></div>
{web}
<div class="rows" style="margin-top:48px">
{row_list(websites)}
</div>
</section>

<section class="wrap block">
<h2>Earlier projects</h2>
<div class="rows" style="margin-top:28px">
{rows}
</div>
</section>

<section class="wrap block jobs" id="experience">
<h2>Experience</h2>
<div class="rows" style="margin-top:28px">
{chr(10).join(job(*j) for j in jobs)}
</div>
</section>

<section class="wrap block" id="skills">
<div class="two">
<div>
<h2 style="margin-bottom:26px">Skills</h2>
<dl class="skills">
<dt>Data</dt><dd>SQL Server (SSMS), MySQL, PostgreSQL, SQLite, Excel, Google Sheets, data mapping and migration, XML and JSON</dd>
<dt>Automation</dt><dd>Python, PowerShell, PHP, n8n, Make.com, Google Apps Script, crontab, Windows Task Scheduler, API integrations</dd>
<dt>Web</dt><dd>HTML, CSS, JavaScript, TypeScript, React, Next.js, Node.js, PHP, Payload CMS, Tailwind CSS, Netlify, Render, pages that work on phones and with a keyboard</dd>
<dt>Software</dt><dd>C# and .NET (WPF, WinForms), Python (PySide6, Kivy), Git</dd>
<dt>Systems and support</dt><dd>Linux, SSH, RDP, VPN, FTP and SFTP, Salesforce cases, Confluence, client email and phone support</dd>
</dl>
<h3 style="margin-top:44px">How I work</h3>
<p style="margin-top:8px;max-width:62ch">I write down requirements and decisions, measure before I change things, and test on the real equipment. I build with AI coding assistants, mostly Claude Code: I set the requirements and the rules, test the result and decide what ships.</p>
</div>
<div>
<h2 style="margin-bottom:26px">Education</h2>
<ul class="plain">
<li><strong>BS Computer Engineering</strong>Polytechnic University of the Philippines, 2020–2024. Consistent President’s Lister. General average (GWA) 1.293 on a scale where 1.00 is the highest grade, equivalent to Magna Cum Laude standing</li>
<li><strong>STEM strand, senior high school</strong>Datamex College of Saint Adeline, 2018–2020. Valedictorian, With Highest Honors</li>
<li><strong>Civil Service Examination</strong>Passed, Professional Level</li>
<li><strong>DataCamp certificates</strong>Python, SQL and Databases, Data Visualization and Statistics, Data Engineering Fundamentals, Excel for Data Analysis</li>
</ul>
</div>
</div>
</section>
</main>
'''
page('index.html', 'Ernesto Ilagan IV, data, automation and web development', 'Computer engineer in Quezon City working in data conversion, automation and web development. Maker of GloryCast, PlantCard and other tools.', home, home=True)
