"""SNR constitutional acts 50/1990, 79/1990 and 7/1992 Zb. from Slov-Lex static pages, one dated version each.

    python tools/constitution/snr_acts.py OUTDIR [HTMLDIR]

For each version page https://static.slov-lex.sk/static/SK/ZZ/<year>/<no>/<yyyymmdd>.html (read from HTMLDIR as
<year>-<no>-<yyyymmdd>.html if given) writes OUTDIR/zb/<year>/<no>/: uvod.md (title block), one file per article
(cl-<n>.md) or section (par-<n>.md), poznamky.md (footnotes), and prints the version's validity and a
N/N match check (every written block found in the page text, whitespace-normalised).
"""
import html, re, sys, urllib.request
from pathlib import Path

VERSIONS = {('1990', '50'): ['19900301'], ('1990', '79'): ['19900316', '19900608'], ('1992', '7'): ['19920116']}
BLOCK = re.compile(r'(?i)</?(div|p|h[1-6]|br|tr|li|table)\b[^>]*>')


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def text(fragment):
    t = BLOCK.sub('\n', re.sub(r'\s+', ' ', fragment))
    t = re.sub(r'<[^>]+>', '', t)
    lines = [norm(html.unescape(x)) for x in t.split('\n')]
    out = []
    for x in lines:
        if not x:
            continue
        if out and re.fullmatch(r'\(\d+\w?\)|[a-z]\)|\d+\.', out[-1]):
            out[-1] += ' ' + x
        else:
            out.append(x)
    return out


def convert(s):
    validity = re.search(r'<h4>(Časová verzia predpisu[^<]*)</h4>', s).group(1)
    start = s.index('<div class="predpis Skupina')
    end = min(x for x in (s.find('<div class="accordion-section"', start), s.find('<div id="iri"', start),
                          s.find('<div id="footer"', start), len(s)) if x > 0)
    body = s[start:end]
    parts = re.split(r'(?=<div class="(?:ustavnyclanok|paragraf|clanok|priloha) Skupina)', body)
    files = {'uvod.md': text(parts[0])}
    for p in parts[1:]:
        lines = text(p)
        if not lines:
            continue
        head = lines[0]
        m = re.match(r'(Čl\.|§|Príloha)\s*(?:č\.\s*)?(\S+)', head)
        num = m.group(2).rstrip('.')
        name = {'Čl.': 'cl-', '§': 'par-', 'Príloha': 'priloha-'}[m.group(1)] + num.lower()
        if re.search(r'<img[^>]+src="data:', p):
            lines = lines + ['[Obrázok v zdroji / image in the source: ' + m.group(0) + ']']
        files[name + '.md'] = lines
    return validity, files


def main():
    out = Path(sys.argv[1]); src = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    for (y, n), vs in VERSIONS.items():
        for v in vs:
            f = src / f'{y}-{n}-{v}.html' if src else None
            if f and f.exists():
                s = f.read_text(encoding='utf-8')
            else:
                req = urllib.request.Request(f'https://static.slov-lex.sk/static/SK/ZZ/{y}/{n}/{v}.html',
                                             headers={'User-Agent': 'Mozilla/5.0'})
                s = urllib.request.urlopen(req, timeout=60).read().decode('utf-8')
            validity, files = convert(s)
            d = out / v / 'zb' / y / n
            d.mkdir(parents=True, exist_ok=True)
            page = norm(' '.join(text(s)))
            ok = 0
            for name, lines in files.items():
                body = '# ' + lines[0] + '\n\n' + '\n\n'.join(lines[1:]) + '\n' if name != 'uvod.md' else '\n\n'.join(lines) + '\n'
                (d / name).write_text(body, encoding='utf-8', newline='\n')
                ok += all(norm(l) in page for l in lines if not l.startswith('[Obrázok'))
            print(f'{n}/{y} {v}: {validity}; {len(files)} files, {ok}/{len(files)} match')


if __name__ == '__main__':
    main()
