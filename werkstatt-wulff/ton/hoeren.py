"""Stimmen vergleichen: Tonhoehe, Helligkeit, Tempo, Verstaendlichkeit. /opt/tts/bin/python ton/hoeren.py <dateien...>"""
import sys, re, difflib, os, numpy as np, librosa
from faster_whisper import WhisperModel
sys.path.insert(0, 'ton'); from stimmen import S
W = WhisperModel('/opt/modelle/whisper', device='cpu', compute_type='int8', cpu_threads=2); n = lambda t: re.sub(r'[^\wäöüß ]', '', t.lower())
for p in sys.argv[1:]:
    k = os.path.basename(p).split('_')[0]; x, sr = librosa.load(p, sr=16000); f = librosa.yin(x, fmin=55, fmax=400, sr=sr, frame_length=2048); e = librosa.feature.rms(y=x, frame_length=2048)[0]; m = min(len(f), len(e)); g = f[:m][e[:m] > e.max() * .15]
    s, i = W.transcribe(x, language='de', beam_size=3); t = ' '.join(q.text.strip() for q in s); _, i2 = W.transcribe(x, beam_size=1); z = librosa.feature.spectral_centroid(y=x, sr=sr)[0]
    print(f"{os.path.basename(p):18} F0 {np.median(g):4.0f} ({np.percentile(g, 10):.0f}-{np.percentile(g, 90):.0f}) hell {np.median(z[:m][e[:m] > e.max() * .15]):5.0f} Zeichen/s {len(S[k][1]) / (len(x) / sr):4.1f} gleich {difflib.SequenceMatcher(None, n(S[k][1]), n(t)).ratio():.3f} de {i2.language}/{i2.language_probability:.2f}", '' if n(S[k][1]) == n(t) else '| ' + t, flush=True)
