"""Alinea audio y texto palabra por palabra con el modelo de fonemas. palabras(ruta,texto)->[(palabra,ini,fin,conf)]"""
import os,json,torch,torchaudio,soundfile as sf,re
from transformers import Wav2Vec2ForCTC
MOD=os.environ.get('MODELOS','/tmp/claude-0/s/588589112513/scratchpad/models');_m=None
def fonemas(ws):
    from phonemizer.backend import EspeakBackend
    import espeakng_loader as L
    from phonemizer.backend.espeak.wrapper import EspeakWrapper as E
    E.set_library(L.get_library_path());E.set_data_path(L.get_data_path())
    from phonemizer.separator import Separator
    b=EspeakBackend('es-419',with_stress=False);return [x.split() for x in b.phonemize(ws,separator=Separator(phone=' ',word='',syllable=''),strip=True)]
def palabras_carga():
    global _m
    if _m is None:_m=Wav2Vec2ForCTC.from_pretrained(MOD+'/fon').eval()
    return _m
def palabras(ruta,texto):
    global _m
    V=json.load(open(MOD+'/fon/vocab.json'))
    if _m is None:_m=Wav2Vec2ForCTC.from_pretrained(MOD+'/fon').eval()
    a,sr=sf.read(ruta,dtype='float32');a=torch.tensor(a);n=len(a)/sr;x=torchaudio.functional.resample(a,sr,16000);x=(x-x.mean())/x.std()
    with torch.no_grad():P=_m(x[None]).logits.log_softmax(-1)
    W=texto.split();F=fonemas([re.sub(r'[^\w]','',w) for w in W]);y=[];k=[]
    for i,f in enumerate(F):
        for g in f:
            g=g if g in V else g[0]
            if g in V:y.append(V[g]);k.append(i)
    al,sc=torchaudio.functional.forced_align(P,torch.tensor([y]),blank=0);sp=torchaudio.functional.merge_tokens(al[0],sc[0].exp(),blank=0);h=n/P.shape[1];o=[]
    for i,w in enumerate(W):
        z=[s for s,j in zip(sp,k) if j==i];e=o[-1][2] if o else 0
        o.append((w,z[0].start*h,z[-1].end*h,sum(s.score for s in z)/len(z)) if z else (w,e,e+.02,0))
    return o
