# Domestic Help Abuse Map

Animated map of 412 reported cases of abuse of migrant domestic workers
in the Gulf and Lebanon, 1999–2014, from the Domestic Help Abuse
crowdmap compiled by Jomo Tariku (export of 2 June 2014). Point at a report
for details in the side panel; click to keep it, with its news sources, a
shareable link (`#r<report number>`) and every other report from the same
place. "Take the tour" walks through each control (`tour.js`, shared by
every GIS for Equity app; steps in `tour-steps.js`).

Live: https://wilfredwaters.github.io/domestic-help-abuse-map/

Content warning: the reports describe murder, suicide, rape and torture.

## Build

Static page; `data.js` is generated. Inputs go in `data/` (git-ignored).

    node tools/borders.js vendor data/borders.geojson   # vendor: world-atlas, topojson-client
    python3 -I tools/scrape.py data/wb data/*.csv        # Internet Archive report pages
    python3 -I tools/parse.py data/wb data/extra.json   # sources, nationality, age
    python3 -I tools/archive_links.py data/extra.json data/src_caps.json
    python3 -I tools/build.py                           # -> data.js

`tools/artifact.py` inlines everything into one file for a Claude
artifact copy.

## Sources

- Reports: Domestic Help Abuse crowdmap (domestichelpabuse.crowdmap.com),
  CSV export of 2 June 2014. Source links, nationality and age come from
  the report pages as archived by the Internet Archive; the export left
  them out.
- Borders: Natural Earth 1:50m via world-atlas.
- Population shares: as used in the 2014 Kuwait Mapping Meetup map.

These are newsworthy cases, not a census of abuse.
