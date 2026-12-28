"""Vorschau aus den schon fertigen Stuecken mit passendem Ton. python3 film/vorschau.py folge1 ziel.mp4"""
import sys, os, subprocess, numpy as np, soundfile as sf
f, ziel = sys.argv[1:]; D = f'build/teile/{f}'; L = [l.split("'")[1] for l in open(f'{D}/liste.txt')]; x, sr = sf.read(f'build/ton/{f}.wav'); ton = []; ok = []
for z in L:
    if not os.path.exists(f'{D}/{z}'): continue
    a, b = [int(q) for q in z[:-4].split('_')[-2:]]; y = x[a * sr // 30:b * sr // 30].copy(); n = 200; y[:n] *= np.linspace(0, 1, n)[:, None]; y[-n:] *= np.linspace(1, 0, n)[:, None]; ton.append(y); ok.append(z)
open(f'{D}/vorschau.txt', 'w').write(''.join(f"file '{z}'\n" for z in ok)); sf.write('build/ton/vorschau.wav', np.concatenate(ton), sr)
subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {D}/vorschau.txt -i build/ton/vorschau.wav -af "acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=1.6,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000" -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {ziel}', shell=True, check=True); print(len(ok), 'Stuecke', ok)
