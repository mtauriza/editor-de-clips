"""Narración con Piper (voz femenina es_MX, licencia Apache 2.0). Uso: voz.py EPISODIO MODELO.onnx"""
import sys,os,re,numpy as np,soundfile as sf
from piper import PiperVoice,SynthesisConfig
def cargar(p,vel=1.02):
    m=PiperVoice.load(p);cf=SynthesisConfig(length_scale=vel,noise_scale=.55,noise_w_scale=.7);sr=m.config.sample_rate
    def decir(x):
        o=[]
        for ph in m.phonemize(x):
            # espeak nuevo agrega glides (ʲ ʷ) que esta voz no conoce y pronuncia como «l»
            q="".join(ph).replace("ʲ","").replace("ʷ","").replace("aɣux","aɣɣux").replace("aɣˈam","aɣɣˈam").replace("ʝˈeɣ","ʝˈeɡ");q=re.sub(r"([ɾlrs])ɣ",r"\1ɣɣ",q)
            a=m.phoneme_ids_to_audio(m.phonemes_to_ids(list(q)),cf);a=np.asarray(a[0] if isinstance(a,tuple) else a,"f").ravel()
            z=np.where(np.abs(a)>.012)[0]
            if len(z)==0:continue
            a=a[max(0,z[0]-1600):z[-1]+1300].copy();n=180;f=np.linspace(0,1,n,dtype="f");a[:n]*=f;a[-n:]*=f[::-1]
            if o:o.append(np.zeros(int(.26*sr),"f"))
            o.append(a)
        return np.concatenate(o),sr
    return decir
if __name__=="__main__":
    EP=sys.argv[1];sys.path.insert(0,EP);import guion as G;ESCENAS=G.ESCENAS
    d=cargar(sys.argv[2],getattr(G,"VEL",1.02));os.makedirs(EP+"/build/voz",exist_ok=True)
    for e in ESCENAS:
        for i,x in enumerate(e[3]):a,sr=d(x);sf.write(f"{EP}/build/voz/{e[0]}_{i}.wav",a,sr)
