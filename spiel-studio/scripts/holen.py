"""holen - freie Spielgrafik (Kenney, CC0) paketweise von GitHub holen. Nur Python-Standardbibliothek + git.

    python holen.py liste [suchwort]                 # Pakete mit Bildzahl anzeigen
    python holen.py hole "ui/UI Pack - Sci-fi" ZIEL   # ein Paket (oder Unterordner davon) kopieren
"""
import os
import shutil
import subprocess
import sys
from collections import Counter

REPO, STAND = 'https://github.com/shorepine/kenney.git', '3694c6879e487c108f55677be7dd2ca75b07cc3b'
LAGER = os.path.join(os.path.expanduser('~'), '.cache', 'spiel-studio', 'kenney')


def git(*a):
    subprocess.run(['git', '-C', LAGER, *a], check=True, stdout=subprocess.DEVNULL)


def lager():
    if not os.path.isdir(os.path.join(LAGER, '.git')):
        os.makedirs(LAGER, exist_ok=True)
        git('init', '-q')
        git('remote', 'add', 'origin', REPO)
        git('sparse-checkout', 'set', '--no-cone', '/index.tsv', '/LICENSE.txt')
    git('fetch', '-q', '--depth', '1', '--filter=blob:none', 'origin', STAND)
    git('checkout', '-q', STAND)
    with open(os.path.join(LAGER, 'index.tsv'), encoding='utf-8') as f:
        return [z.split('\t')[0] for z in f][1:]


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in ('liste', 'hole') or (sys.argv[1] == 'hole' and len(sys.argv) != 4):
        sys.exit(__doc__)
    alle = lager()
    if sys.argv[1] == 'liste':
        wort = (sys.argv[2] if len(sys.argv) > 2 else '').lower()
        for k, n in sorted(Counter('/'.join(p.split('/')[:2]) for p in alle).items()):
            if wort in k.lower():
                print(f'{n:5}  {k}')
    else:
        paket, ziel = sys.argv[2].strip('/'), sys.argv[3]
        n = sum(p.startswith(paket + '/') for p in alle)
        if not n:
            sys.exit(f'Nichts gefunden fuer "{paket}". Namen mit "liste" nachsehen.')
        git('sparse-checkout', 'add', f'/{paket}/')
        shutil.copytree(os.path.join(LAGER, paket), os.path.join(ziel, os.path.basename(paket)), dirs_exist_ok=True)
        shutil.copy(os.path.join(LAGER, 'LICENSE.txt'), os.path.join(ziel, 'LIZENZ-Kenney-CC0.txt'))
        print(n, 'Bilder nach', os.path.join(ziel, os.path.basename(paket)))
