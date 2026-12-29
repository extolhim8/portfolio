# Looks for private words in every file that git tracks or is about to track. Run before each commit:
#   python tools/private_check.py
# The words are in notes/private-words.txt, which is only on Ernesto's laptop.
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
listed = os.path.join(ROOT, 'notes', 'private-words.txt')
if not os.path.exists(listed): sys.exit('notes/private-words.txt is missing, so nothing was checked')
words = [w.strip().lower() for w in open(listed, encoding='utf-8') if w.strip()]
patterns = {
    'phone number': r'(?<!\d)(?:\+?63|0)9\d{9}(?!\d)',
    'token or key': r'EAA[A-Za-z0-9]{30,}|AIza[\w-]{30,}|gh[pousr]_\w{30,}|sk-[\w-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY',
    'Google file link': r'docs\.google\.com|script\.google\.com|drive\.google\.com',
}
files = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
found, read = [], 0
for f in filter(None, files):
    p = os.path.join(ROOT, f)
    if not os.path.exists(p) or f == 'tools/private_check.py': continue
    if f.startswith('notes/'): found.append(f'{f}: the notes folder must not be tracked')
    if f.endswith('.pdf'):
        from pypdf import PdfReader
        text = '\n'.join(x.extract_text() for x in PdfReader(p).pages)
    elif f.endswith(('.webp', '.png', '.jpg')): continue
    else: text = open(p, encoding='utf-8').read()
    read += 1
    low = text.lower()
    found += [f'{f}: "{w}"' for w in words if w in low]
    found += [f'{f}: {name}' for name, pat in patterns.items() if re.search(pat, text)]
print('\n'.join(found) if found else f'nothing private found in {read} files (pictures must be checked by eye)')
sys.exit(1 if found else 0)
