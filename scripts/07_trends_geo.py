"""(Adapted from an earlier session script; unchanged logic.) Google Trends interest by region (UF) and by city for a keyword over a fixed window.

Uses the same explore -> widget token flow as the DJ `bun run trends` CLI, but reads the
GEO_MAP widget (comparedgeo), which that CLI does not expose. Values are 0-100, relative to
the region with the highest search share of the term; low-volume regions return 0.
Usage: uv run --with curl_cffi python -I scripts/trends_geo.py "<keyword>" "<YYYY-MM-DD YYYY-MM-DD>" <REGION|CITY> <out.json>
"""
import json
import sys
import time
import urllib.parse

from curl_cffi import requests

kw, tf, resolution, out = sys.argv[1:5]
s = requests.Session(impersonate='chrome')
s.get('https://trends.google.com/trends/explore?geo=BR&hl=pt-BR')
req = {'comparisonItem': [{'keyword': kw, 'time': tf, 'geo': 'BR'}], 'category': 0, 'property': ''}
for attempt in range(5):
    r = s.get('https://trends.google.com/trends/api/explore',
              params={'hl': 'pt-BR', 'tz': '180', 'req': json.dumps(req)})
    if r.status_code == 200:
        break
    time.sleep(10 * (attempt + 1))
r.raise_for_status()
widgets = json.loads(r.text[r.text.index('{'):])['widgets']
geo = next(w for w in widgets if w['id'] == 'GEO_MAP')
wreq = geo['request']
wreq['resolution'] = resolution
for attempt in range(5):
    g = s.get('https://trends.google.com/trends/api/widgetdata/comparedgeo',
              params={'hl': 'pt-BR', 'tz': '180', 'req': json.dumps(wreq), 'token': geo['token']})
    if g.status_code == 200:
        break
    time.sleep(10 * (attempt + 1))
g.raise_for_status()
data = json.loads(g.text[g.text.index('{'):])
rows = [{'geoCode': d.get('geoCode'), 'geoName': d.get('geoName'), 'value': d['value'][0],
         'hasData': d.get('hasData', [None])[0], 'coordinates': d.get('coordinates')}
        for d in data['default']['geoMapData']]
json.dump({'keyword': kw, 'timeframe': tf, 'resolution': resolution, 'rows': rows,
           'fetched': time.strftime('%Y-%m-%d %H:%M:%S')}, open(out, 'w'), ensure_ascii=False, indent=1)
print(kw, resolution, len(rows), 'rows;', sum(1 for x in rows if x['value'] > 0), 'nonzero')
