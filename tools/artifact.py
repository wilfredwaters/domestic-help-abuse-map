"""Inline index.html + data.js + Leaflet CSS into one file for a Claude artifact.

The artifact host blocks external stylesheets and wraps the page in its own
<html>/<head>, so this drops the wrapper and inlines what index.html links.
Usage: python3 -I tools/artifact.py vendor/leaflet.css dist/artifact.html
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_LINK = '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">'
DATA_TAG = '<script src="data.js"></script>'

css, out = sys.argv[1:3]
s = open(os.path.join(ROOT, 'index.html')).read()
s = s[s.index('<title>'):s.rindex('</body>')]
s = s.replace('</head>\n<body>\n', '')
assert CSS_LINK in s and DATA_TAG in s
s = s.replace(CSS_LINK, '<style>' + open(css).read() + '</style>')
s = s.replace(DATA_TAG, '<script>' + open(os.path.join(ROOT, 'data.js')).read() + '</script>')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write(s)
print(out, len(s))
