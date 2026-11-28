"""Archived crowdmap report pages (Internet Archive) -> data/wb/<id>.html + data/wb/captures.json.

The CSV export left out each report's news source link, worker nationality
and age; the report pages have them. For each report, tries its 200
captures newest first and keeps the first that holds the report body
(some 200 captures are error pages). captures.json records the capture
used, so the page can link to that exact snapshot.
Usage: python3 -I tools/scrape.py data/wb "data/<export>.csv"
"""
import csv, json, os, re, sys, time, urllib.request
out, export = sys.argv[1:3]

# Only reports in the export; the archive also holds later ones.
WANT = {r['#'] for r in csv.DictReader(open(export, encoding='utf-8', errors='replace'))}
os.makedirs(out, exist_ok=True)
cpath = os.path.join(out, 'captures.json')
caps = json.load(open(cpath)) if os.path.exists(cpath) else {}

def get(u, timeout=60):
    for t in range(3):
        try:
            return urllib.request.urlopen(u, timeout=timeout).read()
        except Exception:
            time.sleep(4 * (t + 1))
    return None

cdx = json.loads(get('https://web.archive.org/cdx/search/cdx?url=domestichelpabuse.crowdmap.com/reports/view/*'
                     '&output=json&fl=original,timestamp&filter=statuscode:200&limit=20000', 180))[1:]
byid = {}
for orig, ts in cdx:
    m = re.search(r'/reports/view/(\d+)/?$', orig)
    if m and m.group(1) in WANT: byid.setdefault(m.group(1), []).append((ts, orig))
print(len(byid), 'reports with 200 captures', flush=True)

bad = []
for i in sorted(byid, key=int, reverse=True):
    p = os.path.join(out, i + '.html')
    if i in caps and os.path.exists(p): continue
    for ts, orig in sorted(byid[i], reverse=True):
        b = get(f'https://web.archive.org/web/{ts}id_/{orig}')
        time.sleep(0.7)
        if b and b'Description' in b and b'report' in b and len(b) > 5000:
            open(p, 'wb').write(b); caps[i] = [ts, orig]
            json.dump(caps, open(cpath, 'w'))
            break
    else:
        bad.append(i)
print('done;', len(caps), 'saved; no usable capture:', len(bad), bad, flush=True)
