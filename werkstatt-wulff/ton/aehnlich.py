"""Wie aehnlich klingen die Stimmen? /opt/tts/bin/python ton/aehnlich.py <dateien...>"""
import sys, os, torch, librosa, numpy as np
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2); m = Qwen3TTSModel.from_pretrained('/opt/modelle/base', device_map='cpu', dtype=torch.float32); E = {}
for p in sys.argv[1:]: x, _ = librosa.load(p, sr=24000); e = m.model.extract_speaker_embedding(audio=x, sr=24000).float().flatten().detach().numpy(); E[os.path.basename(p)[:-4]] = e / np.linalg.norm(e)
k = list(E); print(' ' * 13 + ' '.join(q[:4] + q[-1] for q in k))
for a in k: print(f'{a:12}', ' '.join(f'{E[a] @ E[b]:5.2f}' for b in k))
