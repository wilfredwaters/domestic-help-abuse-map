"""Find an Internet Archive capture for each news source link.

A nearest-date Wayback link 404s when the article was never archived
(report 153), so the page shows "archived" only for a real capture.
Output: data/src_caps.json {url: "<timestamp>/<original>" or ""}.
Usage: python3 -I tools/archive_links.py data/extra.json data/src_caps.json
"""
import json, os, sys, time, urllib.parse, urllib.request

CDX = 'https://web.archive.org/cdx/search/cdx?output=json&fl=timestamp,original&filter=statuscode:200&limit=1&url='
PAUSE = 0.6  # seconds between requests


def lookup(u):
    for t in range(3):
        try:
            rows = json.load(urllib.request.urlopen(CDX + urllib.parse.quote(u, safe=''), timeout=60))
            return rows[1][0] + '/' + rows[1][1] if len(rows) > 1 else ''
        except Exception:
            time.sleep(4 * (t + 1))
    return None  # lookup failed; retried on the next run


src, out = sys.argv[1:3]
urls = sorted({u for r in json.load(open(src)).values() for u in r['src']})
caps = json.load(open(out)) if os.path.exists(out) else {}
for u in urls:
    if u in caps:
        continue
    c = lookup(u)
    if c is not None:
        caps[u] = c
        json.dump(caps, open(out, 'w'), indent=0)
    time.sleep(PAUSE)
print(len(urls), 'links;', sum(1 for v in caps.values() if v), 'archived;',
      sum(1 for v in caps.values() if not v), 'never archived;', len(urls) - len(caps), 'lookups failed', flush=True)
