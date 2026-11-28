"""data/wb/<id>.html -> data/extra.json {id: {src, nat, age, cap}}.
Usage: python3 -I tools/parse.py data/wb data/extra.json"""
import glob, html, json, os, re, sys
from collections import Counter
wb, outp = sys.argv[1:3]
caps = json.load(open(os.path.join(wb, 'captures.json')))
def clean(v):
    v = (v or '').strip()
    return '' if v.upper() in ('', 'NA', 'N/A', 'UNKNOWN', '-') else v
out = {}
for i, (ts, orig) in caps.items():
    s = open(os.path.join(wb, i + '.html'), encoding='utf-8', errors='replace').read()
    rec = {'src': [], 'nat': '', 'age': '', 'cap': ts + '/' + orig}
    a = s.find('News Source Link')
    if a >= 0:
        b = s.find('Additional Data', a)
        txt = html.unescape(re.sub(r'<[^>]+>', ' ', s[a:b if b > 0 else a + 4000]))
        rec['src'] = [u for u in dict.fromkeys(u.rstrip('.,;') for u in re.findall(r'https?://\S+', txt)) if 'google.com/maps' not in u]
    a = s.find('Additional Data')
    if a >= 0:
        b = s.find('Credibility', a)
        lines = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', s[a + 15:b if b > 0 else a + 3000])).split('\n') if l.strip()]
        ex = {}
        for k, l in enumerate(lines):
            if l.endswith(':') and k + 1 < len(lines) and not lines[k + 1].endswith(':'):
                ex[l[:-1].strip()] = lines[k + 1]
        rec['nat'] = clean(ex.get('Nationality of migrant')); rec['age'] = clean(ex.get('Age of migrant'))
    out[i] = rec
json.dump(out, open(outp, 'w'), ensure_ascii=False)
print(len(out), 'pages;', sum(1 for r in out.values() if r['src']), 'with source;',
      sum(1 for r in out.values() if r['nat']), 'nationality;', sum(1 for r in out.values() if r['age']), 'age')
print(Counter(r['nat'] for r in out.values() if r['nat']).most_common(12))
