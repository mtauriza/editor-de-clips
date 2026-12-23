"""Narración con la voz del canal (Qwen3-TTS clonando voz_nueva/referencia.wav, una voz creada por descripción).
Uso: narrar.py EPISODIO [EPISODIO…]   (entorno con qwen-tts, praat-parselmouth, sherpa-onnx; modelos en $MODELOS)
Graba varias tomas por bloque, las transcribe, mide acento y melodía, elige la mejor, recorta pausas y guarda
build/voz/ESC_n.wav y build/voz/palabras_ESC.json (tiempos reales de cada palabra). Se puede interrumpir y retomar."""
import sys,os,re,json,time,difflib,importlib.util,numpy as np,soundfile as sf,torch,torchaudio,parselmouth,sherpa_onnx as so
from parselmouth.praat import call
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A+"/voz_nueva");import alin
from qwen_tts import Qwen3TTSModel
TOMAS=int(os.environ.get("TOMAS",2));LOTE=int(os.environ.get("LOTE",32));K=1.38;MP=.15;torch.set_num_threads(4)
REF="Imagina que estás flotando en el espacio, solo, en completo silencio. Frente a ti hay un círculo perfectamente negro, rodeado por un anillo de fuego. No es un planeta. No es una estrella apagada. ¡Es un agujero negro! Y estás cayendo hacia él. ¿Qué verías? ¿Qué sentirías? ¿Dolería? Hoy vamos a hacer ese viaje, paso a paso, y sin una sola fórmula. Y te adelanto algo: lo más extraño no es lo que le pasa a tu cuerpo... Es lo que le pasa al tiempo."
m=p=wh=None
def cargar():
    global m,p
    m=Qwen3TTSModel.from_pretrained(alin.MOD+"/qwen_b17",device_map="cpu",dtype=torch.bfloat16,attn_implementation="sdpa");p=m.create_voice_clone_prompt(ref_audio=A+"/voz_nueva/referencia.wav",ref_text=REF)
    d=m.model.speech_tokenizer.decode;N=p[0].ref_code.shape[0]
    def dec(L):  # solo 2 s de referencia como contexto: la mitad de tiempo
        o=[]
        for x in L:
            c=x["audio_codes"][N-25:];y,fs=d([{"audio_codes":c}]);o.append(np.concatenate([np.zeros((N-25)*(len(y[0])//len(c)),"f4"),y[0]]))
        return o,fs
    m.model.speech_tokenizer.decode=dec
n_=lambda s:re.findall(r"\w+",s.lower())
def oir(a,sr):
    global wh
    if wh is None:
        w=alin.MOD+"/d_w/sherpa-onnx-whisper-small/small-";wh=so.OfflineRecognizer.from_whisper(encoder=w+"encoder.int8.onnx",decoder=w+"decoder.int8.onnx",tokens=w+"tokens.txt",language="es",num_threads=4)
    s=wh.create_stream()
    try:s.set_option("max_tokens_per_second","14")
    except Exception:pass
    s.accept_waveform(sr,a);wh.decode_stream(s);return s.result.text
ING=None
def ingles(P):
    global ING
    V=json.load(open(alin.MOD+"/fon/vocab.json"))
    if ING is None:ING=[i for k,i in V.items() if any(z in k for z in("ɹ","ɚ","ɜ","ɪ","ʊ","ə","ɐ","æ","ʌ","ɑ","v","h")) or k in("eɪ","oʊ","aɪ","aʊ","iː","uː","tʰ","kʰ","pʰ")]
    y=P.argmax(-1);k=(y>3)&(torch.cat([torch.tensor([-1]),y[:-1]])!=y);return 100*P[k][:,ING].sum(1).mean().item()
def melodia_st(a,sr):
    f=parselmouth.Sound(a.astype("f8"),sr).to_pitch(.01,75,350).selected_array["frequency"];f=f[f>0];s=12*np.log2(f/np.median(f));return np.percentile(s,90)-np.percentile(s,10),np.median(f)
def realzar(a,sr):
    s=parselmouth.Sound(a.astype("f8"),sr);M=call(s,"To Manipulation",.01,75,350);t_=call(M,"Extract pitch tier");n=call(t_,"Get number of points");t=[call(t_,"Get time from index",i+1) for i in range(n)];v=np.array([call(t_,"Get value at index",i+1) for i in range(n)]);md=np.median(v);k=min(K,max(1.,9.6/max(1,melodia_st(a,sr)[0])));call(t_,"Remove points between",0,s.duration)
    for x,f in zip(t,v):call(t_,"Add point",x,float(np.clip(125*(md/125)**.5*(f/md)**k,75,330)))
    call([M,t_],"Replace pitch tier");return call(M,"Get resynthesis (overlap-add)").values[0].astype("f4")
def apretar(a,sr):
    h=int(.01*sr);e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);s=e<.010;o=[];i=0;k=int(MP*sr/2);g=np.linspace(0,1,240,dtype="f4")
    while i<len(e):
        j=i
        while j<len(e) and s[j]==s[i]:j+=1
        x=a[i*h:j*h]
        if s[i] and (j-i)*.01>MP:l=x[:k].copy();r=x[-k:].copy();l[-240:]*=g[::-1];r[:240]*=g;x=np.concatenate([l,r])
        o.append(x);i=j
    return np.concatenate(o)
def fonetizar(G,s):
    for a,b in getattr(G,"DECIR",{}).items():s=re.sub(r"\b%s\b"%re.escape(a),b,s)
    return s
def bloques(G):
    o=[]
    for e in G.ESCENAS:
        i=0
        while i<len(e[3]):
            j=i+1;c=len(e[3][i].split())
            while j<len(e[3]) and c+len(e[3][j].split())<=40:c+=len(e[3][j].split());j+=1
            o.append((e[0],i,j,[fonetizar(G,x) for x in e[3][i:j]]));i=j
    return o
def nota(a,sr,tx):
    q=difflib.SequenceMatcher(None,n_(tx),n_(oir(a,sr))).ratio();x=torchaudio.functional.resample(torch.tensor(a),sr,16000);x=(x-x.mean())/x.std()
    if alin._m is None:alin.palabras_carga()
    with torch.no_grad():P=alin._m(x[None]).logits[0].softmax(-1)
    g=ingles(P);s,f=melodia_st(a,sr);return 10*min(q,.97)+.22*min(s,9)-.35*max(0,g-1.8)-.06*max(0,f-150),q,g,s
def episodio(EP):
    EP=EP.rstrip("/");D=EP+"/build/voz";os.makedirs(D,exist_ok=True);z=importlib.util.spec_from_file_location("g",EP+"/guion.py");G=importlib.util.module_from_spec(z);z.loader.exec_module(G);t0=time.time()
    try:H=json.load(open(D+"/hecho.json"))
    except Exception:H={}
    B=[b for b in bloques(G) if H.get(f"{b[0]}_{b[1]}")!=b[3]];best={};pend=[(i,k) for i in range(len(B)) for k in range(TOMAS)]
    for vuelta in range(3):
        pend.sort(key=lambda z:len(" ".join(B[z[0]][3])))
        for u in range(0,len(pend),LOTE):
            L=pend[u:u+LOTE];TT=[" ".join(B[i][3]) for i,_ in L];torch.manual_seed(1000*vuelta+u+len(B))
            if m is None:cargar()
            w,sr=m.generate_voice_clone(text=TT,language=["Spanish"]*len(TT),voice_clone_prompt=p*len(TT),max_new_tokens=int(max(len(t.split()) for t in TT)*7+30),temperature=1.0,top_p=.95)
            for (i,_),a,tx in zip(L,w,TT):
                a=a.astype("f4")
                try:N=nota(a,sr,tx)
                except Exception as x:print("  toma descartada",repr(x)[:80]);continue
                if i not in best or N[0]>best[i][0][0]:best[i]=(N,a,sr)
            print(f"{EP} vuelta {vuelta} {u+len(L)}/{len(pend)} {time.time()-t0:.0f}s",flush=True)
        pend=[(i,k) for i in range(len(B)) if i not in best or best[i][0][1]<.9 or best[i][0][2]>4 for k in range(TOMAS)]
        if not pend:break
    for i,(esc,a0,a1,X) in enumerate(B):
        N,a,sr=best[i];a=realzar(a,sr);a*=.09/np.sqrt((a[abs(a)>.01]**2).mean());tmp=D+"/_z.wav";sf.write(tmp,a,sr);w=alin.palabras(tmp," ".join(X));R=D+f"/palabras_{esc}.json"
        try:W=json.load(open(R))
        except Exception:W=[]
        L=next(e[3] for e in G.ESCENAS if e[0]==esc);W=(W+[None]*len(L))[:len(L)]
        for n,x in zip(range(a0,a1),X):
            c=len(x.split());q=w[:c];w=w[c:];f0=max(0,q[0][1]-.06);f1=q[-1][2]+.16
            if w:f1=min(f1,(q[-1][2]+w[0][1])/2+.02)
            y=apretar(a[int(f0*sr):int(f1*sr)],sr).copy();y[:180]*=np.linspace(0,1,180);y[-540:]*=np.linspace(1,0,540);r=f"{D}/{esc}_{n}.wav";sf.write(r,y,sr);W[n]=[[g,round(v,3),round(z_,3)] for g,(_,v,z_,_c) in zip(L[n].split(),alin.palabras(r,x))]
        json.dump(W,open(R,"w"),ensure_ascii=False);H[f"{esc}_{a0}"]=X;json.dump(H,open(D+"/hecho.json","w"),ensure_ascii=False)
        if N[1]<.93 or N[2]>3:print(f"  revisar {esc}_{a0}: texto {N[1]:.2f} inglés {N[2]:.1f} melodía {N[3]:.1f} «{oir(a,sr)[:150]}»",flush=True)
    if B:print(f"NARRADO {EP} {time.time()-t0:.0f}s texto {np.mean([b[0][1] for b in best.values()]):.3f} inglés {np.mean([b[0][2] for b in best.values()]):.1f} melodía {np.mean([b[0][3] for b in best.values()]):.1f}",flush=True)
    else:print("NARRADO",EP,"(ya estaba)",flush=True)
if __name__=="__main__":
    for e in sys.argv[1:]:episodio(e)
