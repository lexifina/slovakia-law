"""Record in constitution/ustava/notes.json the UN human-rights treaties Slovakia ratified before 1 July 2001.

    python tools/constitution/ratified_list.py [ohchr.html]

Article 154c(1) of the Constitution gives precedence over laws to the human-rights treaties that the Slovak
Republic ratified and promulgated before constitutional act 90/2001 Z. z. took effect (1 July 2001), without naming
them. This reads the OHCHR treaty body database ratification status for Slovakia and writes the UN core treaties and
protocols with a ratification, accession or succession date before 2001-07-01 under "ratified_instruments"
(regional instruments are not covered by that database). Commit with Kind: documentation.
"""
import datetime, html, json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OHCHR = 'https://tbinternet.ohchr.org/_layouts/15/TreatyBodyExternal/Treaty.aspx?CountryID=158&Lang=EN'
CUTOFF = datetime.date(2001, 7, 1)


def main():
    if len(sys.argv) > 1:
        s = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
    else:
        req = urllib.request.Request(OHCHR, headers={'User-Agent': 'Mozilla/5.0'})
        s = urllib.request.urlopen(req, timeout=90).read().decode('utf-8', 'replace')
    out = []
    for row in re.findall(r'<tr[^>]*>(.*?)</tr>', s, re.S):
        c = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
             for x in re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)]
        if len(c) >= 7 and c[0] == 'Slovakia' and ', Art' not in c[4]:
            m = re.match(r'(\d\d \w{3} \d{4})(?: \((\w)\))?', c[6] or '')
            if not m:
                continue
            day = datetime.datetime.strptime(m.group(1), '%d %b %Y').date()
            if day >= CUTOFF:
                continue
            out.append({'instrument': c[3], 'abbreviation': c[4], 'signature': c[5], 'ratification': day.isoformat(),
                        'mode': {'a': 'accession', 'd': 'succession'}.get(m.group(2), 'ratification'),
                        'source': OHCHR})
    f = ROOT / 'constitution/ustava/notes.json'
    d = json.loads(f.read_text(encoding='utf-8'))
    d['ratified_instruments'] = out
    d['notes'] = [n for n in d['notes'] if n.get('provision') != 'čl. 154c'] + [{
        'provision': 'čl. 154c', 'note': 'Article 154c names no treaty; the UN human-rights treaties with a '
        'ratification, accession or succession recorded before 1 July 2001 are listed under ratified_instruments '
        '(OHCHR treaty body database). Council of Europe and other regional instruments are not listed.',
        'source': OHCHR}]
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    for o in out:
        print(o['abbreviation'], o['ratification'], o['mode'])


if __name__ == '__main__':
    main()
