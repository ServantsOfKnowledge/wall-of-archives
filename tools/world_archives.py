"""Build data/world-archives.json: every archive on Wikidata that has coordinates.

    python3 tools/world_archives.py [out]

Archives are items that are an instance of "archive" (Q166118) or any of its subclasses. Wikidata is CC0.
Runs weekly in GitHub Actions (.github/workflows/world-archives.yml); the sandbox this was written in
could not reach Wikidata, so the first run there is the first real test.
"""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date

# Closed, or no longer a place you can visit, though Wikidata does not say so yet (Om, 2026-12-10). Same list in all four walls.
CLOSED = {'Q7433553',    # Science Gallery Dublin, closed 2022
          'Q124618436'}  # Science Gallery Atlanta, now pop-ups only, no gallery

UA = {'User-Agent': 'wall-of-archives-data/1.0 (open data project)', 'Accept': 'application/sparql-results+json'}
KINDS = [('film', r'film|cinema|moving image|audiovisual'), ('sound', r'sound|music|audio|radio'), ('national', r'national|state|provincial|regional|municipal|city|county|government|public record'),
         ('religious', r'church|diocesan|parish|religious|monastic|ecclesiastical'), ('science', r'scien|universit|academic|research'), ('art', r'art|photo|architect'),
         ('community', r'community|memory|oral|labou?r|women|lgbt|queer|family|business|company|corporate'), ('digital', r'digital|web|online')]


def sparql(query, tries=6):
    for attempt in range(tries):
        try:
            body = urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': query}).encode(), UA), timeout=120).read()
            return json.loads(body)['results']['bindings']
        except Exception as error:  # 429s and timeouts: back off
            print('retry', error, file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise SystemExit('Wikidata did not answer')


def qid(uri):
    return uri.rsplit('/', 1)[1]


def kind_of(label):
    for kind, pattern in KINDS:
        if re.search(pattern, label or '', re.I):
            return kind
    return 'archive'


def main(out):
    classes = {qid(b['c']['value']): b.get('cLabel', {}).get('value', '') for b in sparql(
        'SELECT ?c ?cLabel WHERE { ?c wdt:P279* wd:Q166118 . SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }')}
    seen = {}
    for c, label in classes.items():
        rows = sparql(f'''SELECT ?a ?aLabel ?coord ?countryLabel WHERE {{ ?a wdt:P31 wd:{c} ; wdt:P625 ?coord .
          FILTER NOT EXISTS {{ ?a wdt:P576|wdt:P3999 [] }} OPTIONAL {{ ?a wdt:P17 ?country }}
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,mul,fr,es,de,it,pt,ru,ja,zh,hi". }} }}''')
        for b in rows:
            point = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', b['coord']['value'])
            key = qid(b['a']['value'])
            name = b.get('aLabel', {}).get('value', key)
            if not point or key in seen or key in CLOSED or re.fullmatch(r'Q\d+', name):
                continue
            seen[key] = [name, round(float(point[2]), 4), round(float(point[1]), 4), b.get('countryLabel', {}).get('value', ''), key, kind_of(label)]
        time.sleep(0.3)
    assert len(seen) > 1000, f'only {len(seen)} archives: refusing to overwrite'
    json.dump({'source': 'Wikidata (CC0)', 'retrieved': date.today().isoformat(), 'count': len(seen), 'fields': ['name', 'lat', 'lon', 'country', 'wikidata', 'kind'],
               'archives': sorted(seen.values())}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(seen), 'archives from', len(classes), 'classes')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'data/world-archives.json')
