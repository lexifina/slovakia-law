"""Records in constitution/ustava/notes.json the provisions of the Constitution that lost effect under the
Constitutional Court's ruling PL. ÚS 21/2014 of 30 January 2019 (published as No. 40/2019 Z. z.), adds one line about
it to constitution/ustava/README.md, and optionally commits.

    python -X utf8 tools/constitution/status_pl_us_21_2014.py [--commit]

The ruling is already in the repository (zz/2019/40/text.md, from Slov-Lex, in force 2019-02-23). Its operative
points 1 and 2 and the sentence "Dňom vyhlásenia tohto nálezu v Zbierke zákonov Slovenskej republiky strácajú účinnosť"
with its first two indents are quoted from that file (the script fails if they are not found). Status: Art. 147(1) last
sentence and Art. 154d(1) to (3) (point 1) and Art. 141a(9), the words "plniaceho úlohy ochrany utajovaných
skutočností" (point 2), each "annulled" (lost effect) on 2019-02-23, the day the ruling was published.
--commit: one commit, Kind: documentation, author the Constitutional Court, dated noon on 2019-02-23; committer
Lexifina, dated now.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = 'https://www.slov-lex.sk/ezbierky/pravne-predpisy/SK/ZZ/2019/40/'
LINE = ('Stav: notes.json uvádza ustanovenia, ktoré stratili účinnosť nálezom Ústavného súdu PL. ÚS 21/2014 '
        '(č. 40/2019 Z. z., 23. 2. 2019).')


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    t = subprocess.run(['git', '-C', str(ROOT), 'show', 'HEAD:zz/2019/40/text.md'], capture_output=True,
                       check=True).stdout.decode('utf-8')
    lines = [l.strip() for l in t.split('\n')]
    p1 = next(l for l in lines if l.startswith('1. Ustanovenia čl. 147 ods. 1 poslednej vety a čl. 154d'))
    p2 = next(l for l in lines if l.startswith('2. Ustanovenie čl. 141a ods. 9'))
    k = lines.index('Dňom vyhlásenia tohto nálezu v Zbierke zákonov Slovenskej republiky strácajú účinnosť')
    indents = [l for l in lines[k + 1:k + 8] if l.startswith('- ')][:2]
    if not ('čl. 147 ods. 1 poslednej vety a čl. 154d ods. 1 až 3' in indents[0] and 'čl. 141a ods. 9' in indents[1]):
        sys.exit('lost-effect sentence not as expected')
    by = 'nález Ústavného súdu Slovenskej republiky sp. zn. PL. ÚS 21/2014 z 30. januára 2019 (č. 40/2019 Z. z.)'
    status = [{'provision': p, 'state': 'annulled', 'by': by, 'date': '2019-02-23', 'source': SRC} for p in
              ['čl. 147 ods. 1 posledná veta', 'čl. 154d ods. 1', 'čl. 154d ods. 2', 'čl. 154d ods. 3',
               'čl. 141a ods. 9, slová „plniaceho úlohy ochrany utajovaných skutočností“']]
    notes = [{'provision': 'čl. 147, čl. 154d', 'note': p1, 'source': SRC},
             {'provision': 'čl. 141a', 'note': p2, 'source': SRC},
             {'provision': 'čl. 141a, čl. 147, čl. 154d',
              'note': lines[k] + ' ' + ' '.join(re.sub(r'^- ', '', i) for i in indents), 'source': SRC}]
    d = ROOT / 'constitution' / 'ustava'
    (d / 'notes.json').write_text(json.dumps({'status': status, 'notes': notes}, ensure_ascii=False, indent=2) + '\n',
                                  encoding='utf-8', newline='\n')
    readme = subprocess.run(['git', '-C', str(ROOT), 'show', 'HEAD:constitution/ustava/README.md'], capture_output=True,
                            check=True).stdout.decode('utf-8')
    if LINE not in readme:
        readme = readme.rstrip('\n') + '\n\n' + LINE + '\n'
    (d / 'README.md').write_text(readme, encoding='utf-8', newline='\n')
    print(f'{len(status)} status entries, {len(notes)} notes')
    if a.commit:
        env = dict(os.environ, GIT_AUTHOR_NAME='Ústavný súd Slovenskej republiky',
                   GIT_AUTHOR_EMAIL='pl-us-21-2014@ustavnysud.sk.invalid', GIT_AUTHOR_DATE='2019-02-23T12:00:00+0100',
                   GIT_COMMITTER_NAME='Lexifina', GIT_COMMITTER_EMAIL='slovakia-law@lexifina.com')
        env.pop('GIT_COMMITTER_DATE', None)
        msg = ('constitution/ustava/notes.json: nález PL. ÚS 21/2014\n\n'
               'Ustanovenia čl. 147 ods. 1 poslednej vety, čl. 154d ods. 1 až 3 a časť čl. 141a ods. 9 stratili\n'
               'účinnosť dňom vyhlásenia nálezu PL. ÚS 21/2014 v Zbierke zákonov (č. 40/2019 Z. z.).\n\n'
               'In-force: 2019-02-23\n'
               f'Source: {SRC}\n'
               'Kind: documentation\n')
        subprocess.run(['git', '-C', str(ROOT), 'add', '--sparse', '--', 'constitution/ustava/notes.json',
                        'constitution/ustava/README.md', 'tools/constitution/status_pl_us_21_2014.py'], check=True, env=env)
        subprocess.run(['git', '-C', str(ROOT), '-c', 'user.name=Lexifina', '-c', 'user.email=slovakia-law@lexifina.com',
                        'commit', '-q', '-F', '-'], input=msg.encode('utf-8'), check=True, env=env)
    return 0


if __name__ == '__main__':
    sys.exit(main())
