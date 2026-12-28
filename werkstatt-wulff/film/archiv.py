"""Bilder fuer den Rueckblick aus den fertigen Stuecken einer frueheren Folge holen. python3 film/archiv.py folge2 folge1"""
import glob, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
folge, alt = sys.argv[1:]; Z = f'build/archiv/{folge}'; shutil.rmtree(Z, ignore_errors=True); os.makedirs(Z)
E = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import('{os.getcwd()}/film/{folge}.js').then(m=>console.log(JSON.stringify(m.einst.filter(e=>e.archiv!=null).map(e=>[e.n,e.archiv,e.dauer||e.laenge]))))"]))
S = sorted((int(m[1]), int(m[2]), f) for f in (l.split("'")[1] for l in open(f'build/teile/{alt}/schnitt.txt')) if (m := re.search(r'_(\d+)_(\d+)\.mp4$', f)))
def hol(j):
    n, a, d = j; von = round(a * 30); i = 1; bis = von + round(d * 30) + 2
    for x, y, f in S:
        p, q = max(x, von), min(y, bis)
        if q <= p: continue
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'build/teile/{alt}/{f}', '-vf', f"select='between(n,{p - x},{q - x - 1})'", '-fps_mode', 'passthrough', '-start_number', str(i), '-q:v', '2', '-threads', '1', f'{Z}/{n}_%04d.jpg'], check=True); i += q - p
    print(n, a, d, i - 1, 'Bilder', flush=True)
with ThreadPoolExecutor(3) as x: list(x.map(hol, E))
