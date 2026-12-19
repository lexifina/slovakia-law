"""Prints an act, or one provision of it, as it stood on a given day, from this repository's history.

    python tools/ku_dnu.py 2010-01-01 ustava 7             # čl. 7 of the Constitution on 1 January 2010
    python tools/ku_dnu.py 2020-01-01 ustava               # the whole Constitution on 1 January 2020
    python tools/ku_dnu.py 2018-01-01 volebny-zakon 4      # § 4 of Act 180/2014 on 1 January 2018
    python tools/ku_dnu.py 2018-01-01 volebny-zakon poznamky

Each commit carries the day its change took effect in an `In-force:` trailer (git cannot store dates before 1970, so
the trailer, not the commit date, is the source of truth). The text in force on a day is the last commit on or before
it. Changes published but not yet in force would be on the branch "buduce"; a date after today reads from there.
A commit whose In-force a later correction commit fixes (Kind: correction, Supersedes: <that commit>) is read on the
correction's In-force day. Standard library only.

The election act (180/2014 Z. z.) moved from volebny-zakon/ to zz/2014/180/ on 2026-12-17, by way of
zz/2014/volebny-zakon/ (MOVED below): it is named by any of the three, and commits before the move are read at the
old folder. Other acts are named by their folder, as before.
"""
import datetime as dt
import re
import subprocess
import sys


def git(*args: str) -> str:
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8', check=True).stdout


def order(path: str, folder: str = '') -> tuple:
    """The order of the act's files: opening, articles or sections by number, articles of the act, closing words,
    annexes, footnotes."""
    name = (path[len(folder) + 1:] if folder else path.split('/', 1)[1])[:-3]
    if name == 'uvod':
        return (0, 0, '', '')
    m = re.fullmatch(r'(cl|par)-(\d+)([a-z]*)(.*)', name)
    if m:
        return (1, int(m.group(2)), f'{len(m.group(3)):02d}{m.group(3)}', m.group(4))
    m = re.fullmatch(r'clanok-(\d+)([a-z]*)(.*)', name)
    if m:
        return (2, int(m.group(1)), f'{len(m.group(2)):02d}{m.group(2)}', m.group(3))
    if name == 'zaver':
        return (3, 0, '', '')
    m = re.fullmatch(r'prilohy/priloha-(\d+)([a-z]*)', name)
    if m:
        return (4, int(m.group(1)), m.group(2), '')
    if name.startswith('prilohy/'):
        return (4, 999, name, '')
    return (5, 0, name, '')


def source_order(commit: str, act: str) -> list[str]:
    """The files of an act appended as its current version, in the order the source gives them (data/poradie.json);
    empty for the acts traced version by version, which keep order(). The map is written by the documentation commit
    after the acts, so it is read at the commit and, failing that, at HEAD (an act held as its current version has one
    order)."""
    import json
    for ref in (commit, 'HEAD'):
        try:
            found = json.loads(git('show', f'{ref}:data/poradie.json')).get(act)
        except subprocess.CalledProcessError:
            found = None
        if found:
            return found
    return []


def file_for(act: str, key: str) -> str:
    """'7' -> cl-007.md in the Constitution, par-007.md in an act; anything else is a file name."""
    m = re.fullmatch(r'(\d+)([a-z]*)', key)
    if m:
        return f'{"cl" if act == "ustava" else "par"}-{int(m.group(1)):03d}{m.group(2)}.md'
    return key if key.endswith('.md') else f'{key}.md'


# {act id (its folder before 2026-12-17): every folder it has had since, the folder now first}
MOVED = {'volebny-zakon': ['zz/2014/180', 'zz/2014/volebny-zakon']}


def folders(act: str) -> tuple[str, list[str]]:
    """(the act's id, every folder it has had: its folder now first, then its old ones)."""
    act = act.strip('/')
    act = next((k for k, v in MOVED.items() if act in v), act)
    return act, ([*MOVED[act], act] if act in MOVED else [act])


def folder_at(commit: str, dirs: list[str]) -> str:
    """The folder the act has in that commit."""
    return next((d for d in dirs if git('ls-tree', '--name-only', commit, d).strip()), dirs[0])


_REDATED: dict = {}


def redated(branch: str) -> dict[str, str]:
    """{commit: in-force day} from the correction commits on branch (Kind: correction) that name the commit in a
    Supersedes trailer: its own In-force was wrong, and the correction's In-force is the day its text took effect. The
    commit keeps its place in the history; the newest correction wins."""
    key = branch
    if key not in _REDATED:
        fmt = '%(trailers:key=Supersedes,valueonly,separator=%x1f)%x1e%(trailers:key=In-force,valueonly,separator=)%x1d'
        out: dict[str, str] = {}
        for rec in git('log', '--no-merges', '--grep=^Kind: *correction', f'--format={fmt}', branch).split('\x1d'):
            sup, _, day = rec.strip('\n').partition('\x1e')
            for h in sup.split('\x1f'):
                if h.strip() and day.strip():
                    out.setdefault(h.strip(), day.strip())
        _REDATED[key] = out
    return _REDATED[key]


def commit_on(day: str, dirs: list[str]) -> str:
    branch = 'buduce' if day > dt.date.today().isoformat() and git('branch', '--list', 'buduce').strip() else 'main'
    out = git('log', '--format=%H%x09%(trailers:key=In-force,valueonly,separator=)', branch, '--', *dirs)
    fix = redated(branch)
    for line in out.splitlines():
        h, _, d = line.partition('\t')
        d = fix.get(h, d.strip())
        if d and d <= day:
            return h
    return ''


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    day, (act, dirs) = sys.argv[1], folders(sys.argv[2])
    dt.date.fromisoformat(day)
    commit = commit_on(day, dirs)
    if not commit:
        sys.exit(f'{act} is not in the record on {day}.')
    folder = folder_at(commit, dirs)
    if len(sys.argv) > 3:
        name = file_for(act, sys.argv[3])
        try:
            sys.stdout.write(git('show', f'{commit}:{folder}/{name}'))
        except subprocess.CalledProcessError:
            sys.exit(f'{folder}/{name} was not in the text on {day}.')
        return
    files = [f for f in git('ls-tree', '-r', '--name-only', commit, f'{folder}/').split('\n')
             if f.endswith('.md') and not f.endswith('/README.md')]
    rank = {f: i for i, f in enumerate(source_order(commit, act))}
    for f in sorted(files, key=lambda f: (0, rank[f], ()) if f in rank else (1, 0, order(f, folder))):
        sys.stdout.write(git('show', f'{commit}:{f}') + '\n')


if __name__ == '__main__':
    main()
