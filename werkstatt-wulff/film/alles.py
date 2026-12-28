"""Folge rendern: je Einstellung ein Stueck, mehrere gleichzeitig, schon fertige werden uebersprungen.
   python3 film/alles.py folge1 <anzahl_gleichzeitig> [einstellungen...]      (vorher: FOLGE=folge1 node film/stills.cjs build/st 270 plan)"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
folge, n, *nur = sys.argv[1:]; P = json.load(open(f'build/plan_{folge}.json')); D = f'build/teile/{folge}'; os.makedirs(D, exist_ok=True); J = []; liste = []
for e in P['einst']:
    a, b = round(e[1] * 30 + .499), round(e[2] * 30 + .499); T = [a + (b - a) * i // max(1, round((b - a) / 110)) for i in range(max(1, round((b - a) / 110)) + 1)]
    for i, (x, y) in enumerate(zip(T, T[1:])):
        z = f'{D}/{e[0]}_{i}_{x}_{y}.mp4'; liste.append(z)
        if y > x and not os.path.exists(z) and (not nur or e[0] in nur): J.append((x, y, z))
open(f'{D}/liste.txt', 'w').write(''.join(f"file '{os.path.basename(z)}'\n" for z in liste)); print(len(J), 'Stuecke,', sum(j[1] - j[0] for j in J), 'Bilder', flush=True)
def los(j):
    if os.path.exists(f'{D}/halt'): return
    for _ in range(4):
        r = subprocess.run(['node', 'film/render.cjs', str(j[0]), str(j[1]), j[2], '1080', '14'], capture_output=True, text=True, env={**os.environ, 'FOLGE': folge})
        if os.path.exists(j[2]): print('ok', os.path.basename(j[2]), open(j[2] + '.stand').read() if os.path.exists(j[2] + '.stand') else '', flush=True); return
    print('FEHLER', j, r.stdout[-300:], r.stderr[-300:], flush=True)
with ThreadPoolExecutor(int(n)) as x: list(x.map(los, J))
print('fertig')
