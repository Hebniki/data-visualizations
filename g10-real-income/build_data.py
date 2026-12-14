"""Fetch G10 real GDP per capita from the World Bank WDI API and build index.html.

Usage: python3 build_data.py            # fetch fresh data, write data.json + index.html
       python3 build_data.py --offline  # rebuild index.html from existing data.json
"""
import json, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
NAMES = {'BEL': 'Belgium', 'CAN': 'Canada', 'FRA': 'France', 'DEU': 'Germany', 'ITA': 'Italy',
         'JPN': 'Japan', 'NLD': 'Netherlands', 'SWE': 'Sweden', 'CHE': 'Switzerland',
         'GBR': 'United Kingdom', 'USA': 'United States',
         'DNK': 'Denmark', 'ESP': 'Spain'}
INDICATORS = ['NY.GDP.PCAP.KD', 'NY.GDP.PCAP.PP.KD']
URL = 'https://api.worldbank.org/v2/country/{c}/indicator/{i}?format=json&per_page=2000&date=1960:2030'


def fetch():
    out = {'countries': [{'iso': k, 'name': v} for k, v in NAMES.items()], 'series': {}}
    for ind in INDICATORS:
        with urllib.request.urlopen(URL.format(c=';'.join(NAMES), i=ind)) as r:
            meta, rows = json.load(r)
        s = {}
        for row in rows:
            if row['value'] is not None:
                s.setdefault(row['countryiso3code'], {})[int(row['date'])] = round(row['value'], 1)
        out['series'][ind] = {'label': rows[0]['indicator']['value'], 'updated': meta['lastupdated'],
                              'data': {c: [[y, v[y]] for y in sorted(v)] for c, v in s.items()}}
    return out


def main():
    if '--offline' in sys.argv:
        data = json.loads((HERE / 'data.json').read_text())
    else:
        data = fetch()
        (HERE / 'data.json').write_text(json.dumps(data, separators=(',', ':')))
    tpl = (HERE / 'template.html').read_text()
    html = tpl.replace('/*DATA*/null/*END*/', json.dumps(data, separators=(',', ':')))
    (HERE / 'index.html').write_text(html)
    print('wrote index.html')


if __name__ == '__main__':
    main()
