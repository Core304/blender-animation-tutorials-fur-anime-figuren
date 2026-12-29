"""Zeilen einer Folge sprechen. /opt/tts/bin/python ton/sprich.py folge1 <erster_take> <anzahl> [zeilen-ids...]"""
import json, subprocess, sys, os, torch, soundfile as sf
sys.path.insert(0, 'ton'); from stimmen import S
folge, von, n, *nur = sys.argv[1:]; Z = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', f"import('{os.getcwd()}/film/{folge}.js').then(m=>console.log(JSON.stringify(m.zeilen)))"]))
AUS = {'Muruck': 'Muruck', 'siebenundneunzig': 'siebenundneunzig'}
Z = [z for z in Z if not z.get('laut')]   # Ruelpser kommen aus ton/ruelps.py
if nur: Z = [z for z in Z if z['id'] in nur]
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4); m = Qwen3TTSModel.from_pretrained('/opt/modelle/base', device_map='cpu', dtype=torch.float32); os.makedirs(f'build/ton/{folge}', exist_ok=True)
P = {}
for z in Z:
    if z['wer'] not in P: P[z['wer']] = m.create_voice_clone_prompt(ref_audio=f"ton/stimmen/{z['wer']}.flac", ref_text=S[z['wer']][1])[0]
Z.sort(key=lambda z: len(z['text']))
for t in range(int(von), int(von) + int(n)):
    offen = [z for z in Z if not os.path.exists(f"build/ton/{folge}/{z['id']}_{t}.wav")]
    while offen:
        g = [offen.pop(0)]
        while offen and len(g) < 3 and (len(g) + 1) * len(offen[0]['text']) <= 210: g.append(offen.pop(0))   # lange Saetze in kleinen Gruppen (Speicher)
        torch.manual_seed(1000 * t + len(offen)); w, sr = m.generate_voice_clone(text=[z['text'] for z in g], language=['German'] * len(g), voice_clone_prompt=[P[z['wer']] for z in g], max_new_tokens=40 + 2 * max(len(z['text']) for z in g))
        for z, x in zip(g, w): sf.write(f"build/ton/{folge}/{z['id']}_{t}.wav", x, sr); print(z['id'], t, round(len(x) / sr, 2), flush=True)
