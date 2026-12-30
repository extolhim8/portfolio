# Project pages, written to site/work/. Loaded by build.py after home.py.
# Each page: title, one-sentence lead, facts, main picture, sections, link to the next page.
U = '../'
W = '(max-width: 1240px) 92vw, 1130px'
P = '(max-width: 700px) 42vw, 280px'

def case(path, title, lead, desc, facts, show, sections, nxt, actions='', note=''):
    f = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in facts)
    act = f'<div class="actions">{actions}</div>' if actions else ''
    body = f'''@@NAV@@
<main id="main">
<div class="wrap case-head">
<h1>{title}</h1>
<p class="lead">{lead}</p>
{act}{note and f'<p class="cap">{note}</p>'}
<dl class="facts">{f}</dl>
</div>
<div class="wrap">
{show}
{chr(10).join(sections)}
<nav class="next" aria-label="More projects"><a href="../index.html#work">All projects</a><a href="{nxt[0]}">Next: {nxt[1]}</a></nav>
</div>
</main>'''
    page('work/' + path, f'{title}, by Ernesto Ilagan IV', desc, body, up=U)

def sec(h, b): return f'<section class="prose"><h2>{h}</h2><div class="body">{b}</div></section>'
def fig(inner, cap, color, first=False, big=None):
    more = f' <a class="full" href="{U}img/{big[0]}-{sizes_of(big[0])[-1]}.webp">Open the large picture of {big[1]}</a>' if big else ''
    return f'<figure{"" if first else " class=" + chr(34) + "gap" + chr(34)}><div class="show {color}">{inner}</div><figcaption class="cap">{cap}{more}</figcaption></figure>'
def btn(t, u, solid=False): return f'<a class="btn{" solid" if solid else ""}" href="{u}">{t}</a>'

case('glorycast.html', 'GloryCast',
 'Free Windows software that runs a church’s big screen, with a planner for the worship team and a phone remote.',
 'GloryCast: free church presentation software in C# and WPF, with a web planner and a phone remote.',
 [('Status', 'Used in services at my church. Official release January 1, 2027'), ('When', 'January 2026 – present, in my free time'), ('My part', 'Idea, design, development and testing, with Claude as coding assistant'), ('Built with', 'C#, .NET 10, WPF, Windows Forms, LibVLC, WebView2, ASP.NET Core, NDI')],
 fig(img('glorycast-song', 'GloryCast with a schedule on the left, the words of Amazing Grace in the middle and a preview of the big screen on the right', W, U, cls='shot', eager=True), 'The operator’s window. The songs in these pictures are old hymns in the public domain.', 'c-navy', True, ('glorycast-song', 'the GloryCast window')),
 [sec('The problem', '<p>A church service is live, and the person at the desk is usually a volunteer. They have to find the next song, fix a typo or look up a verse, and none of that should appear in front of the room. The singers’ monitor and the livestream need different pictures from the same computer.</p>'),
  sec('What it does', '''<ul>
<li>Shows lyrics, Bible passages in English and Tagalog, pictures, video, cameras, PowerPoint and web pages.</li>
<li>Gives singers their own stage monitor, and gives the livestream its own output, through NDI (video over the network) or a browser source in OBS (streaming software).</li>
<li>Has an emergency hold screen, on-screen alerts and one button that recovers the outputs.</li>
<li>Imports song libraries from EasyWorship, OpenLP, FreeShow, Holyrics and OpenLyrics, among others.</li>
<li>Updates itself, and checks a digital signature before it installs anything.</li>
<li>Includes more than 120 built-in help articles.</li></ul>'''),
  fig(f'<div class="phones">{phone("planner-lineup", "The planner listing three hymns for Sunday", P, U)}{phone("planner-song", "One song in the band view, with key, capo and song parts", P, U)}{phone("remote-lyrics", "The phone remote, with a button for each verse and chorus", P, U)}</div>', 'The planner for vocals and for the band, and the phone remote. The service shown is made up.', 'c-lilac'),
  sec('The planner and the remote', '''<p>Our worship team agrees on songs, keys and chords before Sunday, and does it in the planner from their phones. It is one web page that changes with the person’s role: vocals, music director, band, tech or congregation. The finished plan opens on the church computer.</p>
<p>Each church’s plans are stored in its own Google Drive, not in a database I run. The remote is served by the church computer itself, so it works over the church Wi-Fi after a phone is paired.</p>'''),
  sec('Problems I had to solve', '''<h3>Typing must not reach the room</h3><p>While the operator edits, the audience screens keep a separate copy of what is live. The copy is replaced only when the operator goes live again.</p>
<h3>A keyboard freeze that spread to other programs</h3><p>With a file dialog open, typing became slow in every program on the computer. The cause was GloryCast’s own system-wide keyboard hook, which waited on a busy thread. The fix takes the hook out while a file dialog is open.</p>
<h3>Slow slide changes</h3><p>Moving to the next live slide took 265 ms on my test computer. After I measured each step and removed repeated work, it took 32 ms.</p>
<h3>Two people editing one plan</h3><p>When two devices change the same plan, the planner can keep both sets of changes and merge them item by item. A test applies 300 random pairs of edits and checks that added songs are kept and none is doubled.</p>'''),
  sec('How it is tested', '<p>GloryCast has its own test programs. One compares every line break in the preview with the real output, and another drives the actual window. The run of the 16 automatic test programs on December 29, 2026, recorded more than 19,000 checks with no failures. Each check is one small comparison. The tests that need the real window run separately.</p>'),
  sec('Where it stands', '<p>It runs services at my own church, and the worship team plans with it. The planner is open to anyone. Early versions are already on GitHub, and the official release date is January 1, 2027. The source code is private.</p>')],
 ('church-website.html', 'Church website that syncs with a spreadsheet'),
 btn('Open the planner', 'https://glorycast.netlify.app', True) + btn('Releases on GitHub', 'https://github.com/extolhim8/glorycast-releases/releases'),
 'The planner first asks who you are. Choose “Look around as a guest” to see an example church with old hymns.')

case('church-website.html', 'Church website that syncs with a spreadsheet',
 'A public website for a local church, with an admin panel, member accounts and a two-way link to the office’s Google Sheet.',
 'A church website with an admin panel, member accounts and two-way Google Sheet sync, in Next.js, Payload CMS and PostgreSQL.',
 [('Status', 'Online for the church’s review, not launched yet'), ('When', 'October 2026 – present'), ('My part', 'Planning, design, development and testing, with Claude as coding assistant'), ('Built with', 'TypeScript, Next.js, React, Payload CMS, PostgreSQL, Tailwind CSS, Netlify')],
 fig(img('church-calendar', 'The church calendar for December 2026 with sample events, and colored filters for each group', W, U, cls='shot', eager=True), 'The public calendar, shown with sample events. Visitors can filter it by group and by kind of activity.', 'c-sky', True, ('church-calendar', 'the calendar')),
 [sec('The problem', '<p>The church had social media pages but no website. Service times and announcements were spread over many posts, while the office kept its member list in a spreadsheet it knows well.</p>'),
  sec('What I built', '''<ul>
<li>Public pages for schedules, calendar, ministries, live services, sermons and visits.</li>
<li>An admin panel with drafts, a “see what changed” step before publishing, version history and an audit log.</li>
<li>Accounts with levels from member to super admin, checked on the server.</li>
<li>Sign-up lists with waiting lists, and chapel booking that warns about clashes.</li>
<li>A “live now” notice that follows the church’s Facebook stream, with a manual switch as backup.</li></ul>'''),
  sec('Syncing with the office’s spreadsheet', '''<p>The office can keep working in its Google Sheet while members and admins edit on the website. For every shared field, the system remembers the last value it saw in the sheet, so it can tell who changed what.</p>
<table class="rule"><thead><tr><th scope="col">Since the last sync</th><th scope="col">What happens</th></tr></thead><tbody>
<tr><td>Only the sheet changed</td><td>The website takes the new value</td></tr>
<tr><td>Only the website changed</td><td>The sheet takes the new value</td></tr>
<tr><td>Both changed</td><td>Both values are kept, and an admin chooses</td></tr></tbody></table>'''),
  sec('Other design decisions', '''<h3>Prayer requests are encrypted before they are saved</h3><p>Prayer and counseling requests are encrypted before they reach the database, and the key is kept somewhere else. The database and its backups hold the encrypted text.</p>
<h3>Fast pages that keep member content apart</h3><p>Public pages are served as stored copies, which cut server requests from about 20 to 2 per page in my own measurement. Signed-in members get a separate version that is never stored.</p>
<h3>Invitations that work only once</h3><p>An invitation is claimed in a single database update, so two people using the same link at the same moment cannot both get in.</p>'''),
  sec('Where it stands', '<p>The project has 361 automated tests and nine written architecture decisions. The site is online for the church to review, and hidden from search engines until the official launch. The nightly encrypted backup has run since December 24, 2026, and its restore is covered by a test. I keep the church unnamed here until it launches.</p>')],
 ('plantcard.html', 'PlantCard: Duel of Roots'))

case('plantcard.html', 'PlantCard: Duel of Roots',
 'A free two-player card game for Android and the browser. Both players choose a card in secret, and the cards flip together.',
 'PlantCard: a free two-player card game on Google Play and the web, with a Node.js server that uses no npm packages.',
 [('Status', 'On Google Play and playable in the browser'), ('When', 'August 2026 – present'), ('My part', 'Game design, development, balancing and release, with Claude as coding assistant'), ('Built with', 'JavaScript, HTML, CSS, a Node.js server with no npm packages')],
 fig(f'<div class="phones">{phone("plantcard-duel", "A match between a rose and a juniper, with 38 damage being dealt", P, U, True)}{phone("plantcard-storm", "A thunderstorm in play, with four cards to choose from", P, U, True)}{phone("plantcard-deck", "The deck builder, with counters and attack cards", P, U, True)}</div>', 'A duel, the weather and the deck builder. Player names are made up.', 'c-leaf', True),
 [sec('The game', '<p>Two plants fight over twenty days. There are 35 plant species and 120 cards. People can play on one phone, on the same Wi-Fi or over the internet, and the interface is in English, with machine translations into four more languages. There is also practice against a bot, a deck builder, ranked play and a daily puzzle.</p>'),
  sec('Keeping two phones in step', '<p>Each phone runs the same match from the same random seed, so only the chosen cards travel over the network. That works only if both phones always reach the same result. A check plays 3,000 matches twice and compares the end states. In the run on December 23, 2026, none of them differed.</p>'),
  sec('Making online play fair', '''<h3>Secret choices stay secret</h3><p>At first, a locked card went straight to the other phone, where someone with browser tools could read it. Now the server holds the first card, says only that a card exists, and releases both together.</p>
<h3>The server settles the result</h3><p>The server does not take a phone’s word for who won. It replays the recorded moves through the same game engine and awards ratings from that.</p>
<h3>A bug report that led to the real cause</h3><p>A player lost ranking points although nobody had quit. One plant could skip a day number, so the server judged a finished match as unfinished. In simulated matches with that plant it happened 300 times out of 300. The server now takes the day from the engine, and a test covers it.</p>'''),
  sec('Balancing with simulation', '<p>Scripts play every plant against the others and report win rates before I change a rule. Over three rounds, the gap between the strongest and weakest plant went from 43 to about 8 percentage points in simulation. No plant is more than 5 points from even.</p>'),
  sec('Where it stands', '<p>The game has been on Google Play since November 2026. It is free to play there and in the browser, and the browser version has a small shop with optional extras. The source code is private.</p>')],
 ('ptz-controller.html', 'PTZ camera controller'),
 btn('Google Play', 'https://play.google.com/store/apps/details?id=ph.plantcard.twa', True) + btn('Play in the browser', 'https://plantcard-b3zo.onrender.com'),
 'The browser version runs on free hosting and may need up to a minute to start.')

case('ptz-controller.html', 'PTZ camera controller',
 'A small Windows panel that moves a USB pan-tilt-zoom camera smoothly and stops it reliably. Following one chosen person works in the simulator so far.',
 'A Windows controller for USB pan-tilt-zoom cameras with reliable stops, and person tracking tested in simulation. Python and PySide6.',
 [('Status', 'Working prototype, still in testing'), ('When', 'November 2026 – present'), ('My part', 'Requirements, hands-on camera tests and development, with Claude as coding assistant'), ('Built with', 'Python, PySide6, DirectShow, ONNX Runtime with YOLOX, OpenCV, OBS WebSocket')],
 fig(f'<div class="mixed">{img("ptz-window", "The simulator view: three drawn people with boxes around them, and number 2 marked as being followed", W, U, cls="shot", eager=True)}{img("ptz-panel", "The control panel, with a joystick, zoom, focus, tracking, presets and a Stop button", "(max-width: 700px) 240px, 330px", U, cls="shot narrow", eager=True)}</div>', 'The built-in simulator, which draws people so tracking can be tested without a camera, and the control panel.', 'c-slate', True, ('ptz-window', 'the simulator')),
 [sec('The problem', '<p>The camera sits at the front of the room and the tech booth is at the back, out of reach of the infrared remote. The control app we had could start a movement but not stop it, so the camera ran until it hit its limit. OBS (streaming software) and Zoom also needed the camera’s picture at the same time.</p>'),
  sec('What I found by measuring', '''<h3>Why it never stopped</h3><p>Tests on the real camera showed that one movement setting makes it ignore the stop command. The app avoids that setting, sends every stop twice and gives each move a time limit, so a watchdog ends it if the app stalls.</p>
<h3>Diagonals on a camera without diagonals</h3><p>Pan and tilt share one control. Switching quickly between the two start commands keeps both motors running, and the video showed movement in both directions in 98 to 100% of frames.</p>
<h3>Smoother zoom</h3><p>Below a certain zoom level, the lens ignores new targets while it is moving. When zoom was held, the picture stood still in 20 to 33% of video frames. Queuing short steps removed those pauses.</p>
<h3>Sharing the camera</h3><p>The app sends commands without opening the camera’s video. For tracking it reads the picture from OBS, so OBS and Zoom can keep using the camera.</p>'''),
  sec('Following one person', '<p>The app finds people in the picture, compares clothing colors and stays with the one you chose. If that person is lost, the camera holds still instead of jumping to somebody else. Because the picture arrives late, it also predicts where the camera already is. In simulation this took 2 motor starts instead of the 43 my earlier version needed.</p>'),
  sec('Where it stands', '<p>Manual control has been measured on the real camera. Tracking works in the simulator, and still has to be proven on a real person in a real room. There are 105 automated tests, all passing on December 30, 2026. <a href="https://github.com/extolhim8/ptz-camera-controller">The source code is on GitHub</a>, free to reuse under the MIT License.</p>')],
 ('google-sheets.html', 'Attendance tracker and annual planner'),
 btn('Source code on GitHub', 'https://github.com/extolhim8/ptz-camera-controller', True))

case('google-sheets.html', 'Attendance tracker and annual planner',
 'Two Google Sheets systems for church teams. People type into simple tabs, and formulas and scripts do the rest.',
 'Google Sheets and Apps Script systems for attendance and annual planning, with backups and a read-only dashboard.',
 [('Status', 'Attendance tracker in use. Planner being prepared for 2027'), ('When', 'August 2026 – present'), ('My part', 'Data model, formulas, scripts and dashboard, with Claude as coding assistant'), ('Built with', 'Google Sheets formulas, Google Apps Script, HTML, CSS, JavaScript')],
 fig(img('attendance-dashboard', 'The attendance dashboard: totals, a comparison of two events, a monthly bar chart and one row per session', W, U, cls='shot', eager=True), 'The members’ dashboard, shown with invented names and numbers.', 'c-rose', True, ('attendance-dashboard', 'the dashboard')),
 [sec('The problem', '<p>A worship team records attendance for two monthly events. Members join and leave during the year, dates get canceled, and some absences have a reason. A wide calendar grid is the easiest thing to fill in, and one of the hardest things to analyze.</p>'),
  sec('Attendance tracker', '''<h3>One formula unpivots two calendars into one table</h3><p>People type into a 12-month grid. A single formula turns both grids into one row per member per session, and applies the rules for canceled dates and mid-year changes. The reports read that table, so the rules live in one place.</p>
<h3>Safe for several editors</h3><p>Adding or renaming a member updates both attendance tabs. A lock stops two editors from colliding, and duplicates bring up a warning.</p>
<h3>Backups on the first and third Friday</h3><p>Apps Script has no such schedule, so a weekly trigger checks the date and the last run. It keeps the newest 20 copies and reports success or failure by email.</p>
<h3>A dashboard that can only read</h3><p>The members’ dashboard is a separate project that asks only for read access, so its code cannot change the attendance data.</p>'''),
  sec('Annual planner', '''<p>This rebuilds an existing church plan for eight groups. Each group has its own tab for its activities, and one formula merges them into a master list, a month calendar, a dashboard and a budget view. It also compares every event with the others:</p>
<table class="rule"><thead><tr><th scope="col">Warning</th><th scope="col">When it appears</th></tr></thead><tbody>
<tr><td>Venue conflict</td><td>Same venue, and the times overlap</td></tr>
<tr><td>Possible venue conflict</td><td>Same venue, but a time is missing</td></tr>
<tr><td>Time overlap</td><td>Same time, at different venues</td></tr></tbody></table>'''),
  sec('Where it stands', '<p>The attendance tracker’s scheduled backups have run since November 2026, and the 2026 records were archived when the sheet rolled over to 2027. The annual planner is being prepared for 2027.</p>')],
 ('messenger-assistants.html', 'Messenger assistants: one built, one designed'))

case('messenger-assistants.html', 'Messenger assistants: one built, one designed',
 'Two assistants for businesses that answer the same questions in chat every day. One worked on Facebook Messenger, and one stopped at the design.',
 'Two Facebook Messenger assistants: one built with n8n and OpenAI, one designed for wholesale orders. Both discontinued.',
 [('Status', 'Both discontinued'), ('When', '2025 and 2026'), ('My part', 'Workflow, prompts and integration for the first. System design and proposal for the second, with Claude'), ('Built with', 'n8n, OpenAI, Google Sheets, Facebook Graph API, Jotform')],
 f'<figure><div class="show c-mint">{flow(STEPS, True)}</div><figcaption class="cap">How the insurance assistant handled a message.</figcaption></figure>',
 [sec('Insurance inquiry assistant', '''<p>A small non-life insurance agency kept getting the same questions on Messenger. I built an assistant in n8n that answered them, sent the right quotation form and handed over to a person when needed.</p>
<h3>Answers looked up, not guessed</h3><p>The model fetched product facts from a Google Sheet instead of relying on what it remembered. Changing an answer meant editing a cell.</p>
<h3>From chat to lead</h3><p>The assistant added the customer’s chat ID to the form link, so a submitted form could be matched to the conversation.</p>
<h3>How it ended</h3><p>It was working when the agency stopped the project, because other work had priority.</p>'''),
  sec('Wholesale ordering assistant', '''<p>For a frozen-meat distributor I designed an assistant that takes orders by chat, with 16 workflow specifications, a data model, test cases and a client proposal. It was discontinued before the build started.</p>
<h3>The AI reads, ordinary code decides</h3><p>In the design, the AI only turns a customer’s message or photo into structured data. It never calculates a price or a total. Code checks every amount against the price list, and staff confirm each order.</p>
<h3>Made for how people chat</h3><p>People send several short messages in a row. The design waits a few seconds, locks the chat, and answers everything once.</p>'''),
  sec('What I would do differently', '<p>The first assistant did not keep a separate memory for each customer, and it did not filter repeated deliveries of the same message. The second design does both on paper, and answers Facebook at once while the work continues in the background. I would check those points first in any chat automation now.</p>')],
 ('glorycast.html', 'GloryCast'))
