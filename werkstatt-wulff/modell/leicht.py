"""Leichtes Zweitnetz fuer Schatten und Totalen: gleiche Punkte, weniger Dreiecke. python3 modell/leicht.py [namen...]"""
import json, sys, os, numpy as np, fast_simplification as fs
from scipy.spatial import cKDTree
for n in sys.argv[1:] or 'lars eitel gino finn jona sebastian erhan kuzey kuehl'.split():
    I = json.load(open(f'build/{n}.json')); buf = open(f'build/{n}.bin', 'rb').read(); g0 = I.get('groesse0', len(buf)); buf = buf[:g0]; I['groesse0'] = g0; neu = b'\0' * (-g0 % 4); a = b = 0
    for t in I['teile']:
        P = np.frombuffer(buf, np.float32, t['nv'] * 3, t['pos']).reshape(-1, 3); F = np.frombuffer(buf, np.uint32, t['ni'], t['idx']).reshape(-1, 3); a += len(F)
        if len(F) > 3000: Q, G = fs.simplify(P, F.astype(np.int32), .68, agg=4); G = cKDTree(P).query(Q)[1][G]
        else: G = F
        G = G[(G[:, 0] != G[:, 1]) & (G[:, 1] != G[:, 2]) & (G[:, 0] != G[:, 2])].astype(np.uint32); b += len(G); t['idx2'] = g0 + len(neu); t['ni2'] = G.size; neu += G.tobytes()
    open(f'build/{n}.bin', 'wb').write(buf + neu); json.dump(I, open(f'build/{n}.json', 'w')); print(n, a, '->', b)
