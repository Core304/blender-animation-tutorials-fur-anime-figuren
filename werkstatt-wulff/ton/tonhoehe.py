import glob,os,json,subprocess,numpy as np,librosa,sys
sys.path.insert(0,'ton'); f='folge1'; Z=json.loads(subprocess.check_output(['node','--input-type=module','-e',f"import('{os.getcwd()}/film/{f}.js').then(m=>console.log(JSON.stringify(m.zeilen)))"]))
def f0(p):
    x,sr=librosa.load(p,sr=16000); g=librosa.yin(x,fmin=55,fmax=400,sr=sr,frame_length=2048); e=librosa.feature.rms(y=x,frame_length=2048)[0]; m=min(len(g),len(e)); return np.percentile(g[:m][e[:m]>e.max()*.2],[15,50,85]).round().astype(int)
for w in dict.fromkeys(z['wer'] for z in Z):
    print(w,'Vorlage',f0(f'ton/stimmen/{w}.flac'),'|',' '.join(f"{os.path.basename(p)[:-4]}:{f0(p)[1]}" for z in Z if z['wer']==w for p in sorted(glob.glob(f"build/ton/{f}/{z['id']}_*.wav"))))
