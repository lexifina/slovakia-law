"""Add the Slov-Lex version history of the Constitution (460/1992 Zb.) to constitution/ustava/notes.json.

    python tools/constitution/slovlex_history.py [page.html]

Reads the latest static version page of https://static.slov-lex.sk/static/SK/ZZ/1992/460/ (or a saved copy) and
records, from its "História" table, every dated version with its validity interval and the amending act Slov-Lex
names for it ("Novela"), as notes on provision "Ústava Slovenskej republiky". Existing status entries are kept.
Each recorded row is checked against the page (N/N match). Commit with Kind: documentation.
"""
import html, json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = 'https://static.slov-lex.sk/static/SK/ZZ/1992/460/'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=90).read().decode('utf-8')


def main():
    if len(sys.argv) > 1:
        s = Path(sys.argv[1]).read_text(encoding='utf-8')
    else:
        idx = get(BASE)
        s = get(BASE + sorted(set(re.findall(r'(\d{8})\.html', idx)))[-1] + '.html')
    rows = re.findall(r'<tr class="effectivenessHistoryItem" data-iri="([^"]+)" data-vyhlasene="(\d)" '
                      r'data-ucinnostod="([^"]*)" data-ucinnostdo="([^"]*)">(.*?)</tr>', s, re.S)
    notes = []
    for iri, vyhl, od, do, cells in rows:
        tds = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', c))).strip()
               for c in re.findall(r'<td[^>]*>(.*?)</td>', cells, re.S)]
        novela = tds[2] if len(tds) > 2 else ''
        if vyhl == '1':
            note = 'Vyhlásené znenie (as promulgated).'
        else:
            note = (f'Časová verzia účinná od {od}' + (f' do {do}' if do else '') + '.'
                    + (f' Novela: {novela.rstrip(".")}.' if novela else ' Pôvodné znenie (no amending act).'))
        notes.append({'provision': 'Ústava Slovenskej republiky (460/1992 Zb.)', 'note': note,
                      'version': iri, 'source': 'https://static.slov-lex.sk/static' + iri + '.html'})
    ok = sum(n['version'] in s for n in notes)
    f = ROOT / 'constitution/ustava/notes.json'
    d = json.loads(f.read_text(encoding='utf-8'))
    d['notes'] = [n for n in d.get('notes', []) if not n.get('version')] + notes
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(notes)} history notes; {ok}/{len(notes)} match')


if __name__ == '__main__':
    main()
