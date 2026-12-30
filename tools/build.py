# Builds every page of the site.
#   python tools/build.py         pages only
#   python tools/build.py --pdf   pages, and the resume PDF (needs node and Chrome)
# The words live in home.py, cases.py and resume.py. Looks live in site/style.css.
import html, os, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'site').replace(os.sep, '/') + '/'
EMAIL = os.environ.get('PORTFOLIO_EMAIL', '').strip()   # set by Ernesto on the laptop, never written in this repository's scripts
SITE_URL = 'https://ernestoilagan.netlify.app'   # the live address, without a slash at the end. Used for canonical links, the preview picture and the sitemap
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
os.makedirs(OUT + 'work', exist_ok=True)
PAGES = []

FONT = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400..800&display=swap">'''

def sizes_of(name):
    return sorted(int(f.rsplit('-', 1)[1][:-5]) for f in os.listdir(OUT + 'img') if f.endswith('.webp') and f.rsplit('-', 1)[0] == name)

def img(name, alt, sizes, up='', cls='', eager=False):
    ws = sizes_of(name); assert ws, f'no picture called {name}'
    big = ws[-1]
    with Image.open(f'{OUT}img/{name}-{big}.webp') as im: w, h = im.size
    srcset = ', '.join(f'{up}img/{name}-{x}.webp {x}w' for x in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{up}img/{name}-{ws[min(1, len(ws) - 1)]}.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}" {load}>'

def phone(name, alt, sizes, up='', eager=False):
    return f'<div class="phone">{img(name, alt, sizes, up, eager=eager)}</div>'

def flow(steps, big=False, label='How the insurance assistant handled a message'):
    li = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in steps)
    return f'<ol class="flow{" big" if big else ""}" role="list" aria-label="{label}">{li}</ol>'

STEPS = [('Customer', '“How much is car insurance?”'), ('n8n workflow', 'Reads the customer’s message'), ('Google Sheet', 'Gives the product and its facts'), ('Reply', 'Answers, and links the right quote form')]

DPT = [('Download', 'Fetches the client files that staff used to download by hand'), ('Process', 'Checks, converts and indexes them, ready for data entry'), ('Track', 'Follows data entry, checking and updates until the work goes back to the client')]

def page(path, title, desc, body, up='', home=False):
    left = '<span style="font-weight:600">Computer engineer, Quezon City</span>' if home else f'<a href="{up}index.html">Ernesto Ilagan IV</a>'
    b = '' if home else f'{up}index.html'
    on_cv = path == 'resume.html'
    here_cv = ' aria-current="page"' if on_cv else ''
    cv = ('Ernesto-Ilagan-IV-Resume.pdf', 'Download resume as PDF') if on_cv else (f'{up}resume.html', 'Resume')
    nav = f'''<header class="wrap top">
{left}
<nav aria-label="Main">
<a href="{b}#work">Work</a><a href="{b}#experience">Experience</a><a href="{b}#skills">Skills</a><a href="{up}resume.html"{here_cv}>Resume</a><a href="#contact">Contact</a>
</nav>
</header>'''
    t, d = html.escape(title, quote=True), html.escape(desc, quote=True)
    live = ''
    if SITE_URL and path != '404.html':
        here = f'{SITE_URL}/{"" if path == "index.html" else path}'
        live = f'''<link rel="canonical" href="{here}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{SITE_URL}/social.png">
<meta name="twitter:card" content="summary_large_image">
'''
        PAGES.append(here)
    mail = MAIL.replace('<a ', '<a class="mail" ') or '<p class="mail">My contact details are being added.</p>'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="{'#ffbe3d' if home else '#ffffff'}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
{live}<link rel="icon" href="{up}icon.svg" type="image/svg+xml">
{FONT}
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{body.replace('@@NAV@@', nav)}
<footer class="contact" id="contact">
<div class="wrap">
<h2>Get in touch</h2>
<p class="open">I’m open to any role in data, automation, web or software.</p>
{mail}
<div class="actions">
<a class="btn solid" href="{cv[0]}">{cv[1]}</a>
<a class="btn" href="https://github.com/extolhim8">GitHub</a>
</div>
</div>
</footer>
<div class="wrap foot"><span>Ernesto Ilagan IV</span><span>Quezon City, Philippines</span></div>
</body>
</html>
'''
    with open(OUT + path, 'w', encoding='utf-8', newline='\n') as f: f.write(doc)
    print(path, len(doc) // 1024, 'KB')

for part in ('home.py', 'cases.py', 'resume.py'):
    with open(os.path.join(HERE, part), encoding='utf-8') as f: exec(compile(f.read(), part, 'exec'))

robots = 'User-agent: *\nAllow: /\n'
if SITE_URL:
    robots += f'Sitemap: {SITE_URL}/sitemap.xml\n'
    with open(OUT + 'sitemap.xml', 'w', encoding='utf-8', newline='\n') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{p}</loc></url>\n' for p in PAGES) + '</urlset>\n')
with open(OUT + 'robots.txt', 'w', newline='\n') as f: f.write(robots)

if '--pdf' in sys.argv: subprocess.run(['node', os.path.join(HERE, 'shots', 'print.mjs')], check=True)
if not EMAIL: print('\nNOTE: PORTFOLIO_EMAIL is not set, so the pages show no email address. See HANDOFF.md.')
