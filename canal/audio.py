"""Voz + música ambiental original (sintetizada, sin derechos de terceros) + subtítulos. Uso: audio.py EPISODIO"""
import sys,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
EP=sys.argv[1];B=EP+"/build";sys.path.insert(0,EP)
from guion import ESCENAS
T=json.load(open(B+"/tiempos.json"));SR=48000;D=T[-1]["t0"]+T[-1]["dur"];N=int(D*SR);r=np.random.default_rng(1)
voz=np.zeros(N,"f4");srt=[];hms=lambda x:"%02d:%02d:%02d,%03d"%(x//3600,x//60%60,x%60,x*1000%1000)
def partir(s,mx=84):
    o=[""]
    for w in s.split():
        if len(o[-1])+len(w)+1>mx:o.append("")
        o[-1]=(o[-1]+" "+w).strip()
    if len(o)>1 and len(o[-1])<25:
        a=(o[-2]+" "+o[-1]).split();k=len(a)//2;o[-2:]=[" ".join(a[:k])," ".join(a[k:])]
    return o
for s,e in zip(T,ESCENAS):
    for n,x in enumerate(e[3]):
        a,sr=sf.read(f"{B}/voz/{s['id']}_{n}.wav",dtype="float32");a=resample_poly(a,SR,sr);i=int((s["t0"]+s["ini"][n])*SR);voz[i:i+len(a)]+=a[:N-i]
        P=partir(x);t=s["t0"]+s["ini"][n];d=s["fin"][n]-s["ini"][n];L=sum(map(len,P))
        for p in P:
            u=d*len(p)/L;q=p
            if len(p)>42:
                k=min((j for j,c in enumerate(p) if c==" "),key=lambda j:abs(j-len(p)/2));q=p[:k]+"\n"+p[k+1:]
            srt.append(f"{len(srt)+1}\n{hms(t)} --> {hms(t+u)}\n{q}\n");t+=u
open(EP+"/subtitulos_es.srt","w").write("\n".join(srt))
sf.write(B+"/voz_seca.wav",voz,SR)
subprocess.run(["ffmpeg","-y","-v","error","-i",B+"/voz_seca.wav","-af","highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=3:attack=8:release=140:makeup=4dB","-ar","48000","-c:a","pcm_f32le",B+"/voz_ok.wav"],check=True)
voz,_=sf.read(B+"/voz_ok.wav",dtype="float32");voz=np.pad(voz,(0,max(0,N-len(voz))))[:N];voz/=np.abs(voz).max()/.8
# música: acordes largos, cada escena con su carácter
f=lambda m:440*2**((m-69)/12);AC=[(45,57,60,64,71),(41,53,57,60,67),(48,55,60,64,74),(43,55,59,62,69),(38,53,57,60,64),(41,53,60,64,69)]
mus=np.zeros((N,2),"f4");C=9.0;k=0;t0=0.
while t0<D:
    n=int((C+5)*SR);i=int(t0*SR);t=np.arange(n)/SR;env=np.clip(t/4,0,1)**1.5*np.clip((C+5-t)/5,0,1)**1.5;P=np.zeros((n,2))
    for j,m in enumerate(AC[k%len(AC)]):
        for c in(0,1):
            for de in(-.07,.05):
                w=2*np.pi*f(m+de*(1+.6*c))*t+r.random()*6;x=sum(np.sin(h*w)/h**(1.9+.25*np.sin(.3*t+j)) for h in(1,2,3,4));P[:,c]+=x*(.30 if j==0 else .15)*(1+.25*np.sin(2*np.pi*(.07+.02*j)*t+c*2))
    P*=env[:,None];e=min(N,i+n);mus[i:e]+=P[:e-i]
    for q in range(6):  # campanas lejanas
        if r.random()<.62:
            s=i+int((q*1.5+.02*r.random())*SR);m=r.choice(AC[k%6][2:])+12;L=int(3*SR);u=np.arange(L)/SR
            if s+L<N:
                g=np.sin(2*np.pi*f(m)*u+.6*np.sin(2*np.pi*2*f(m)*u)*np.exp(-u*5))*np.exp(-u*1.7)*np.minimum(1,u*120)*.085;p=r.random();mus[s:s+L,0]+=g*(1-p);mus[s:s+L,1]+=g*p
    t0+=C;k+=1
for s in T[1:]:  # soplido en cada transición
    L=int(2.4*SR);u=np.arange(L)/SR;w=sosfilt(butter(2,[180,1400],"band",fs=SR,output="sos"),r.normal(size=L))*np.exp(-((u-1.2)/.42)**2)*.35;i=int((s["t0"]-1.2)*SR);mus[i:i+L]+=np.stack([w*(1-u/2.4),w*u/2.4],1)
L=int(3.2*SR);u=np.arange(L)/SR
for c in(0,1):
    ir=r.normal(size=L)*np.exp(-u*2.1);ir=sosfilt(butter(1,3800,fs=SR,output="sos"),ir);ir/=np.sqrt((ir**2).sum());mus[:,c]=.6*mus[:,c]+.55*fftconvolve(mus[:,c],ir)[:N]
mus/=np.sqrt((mus**2).mean())
e=np.sqrt(fftconvolve(voz**2,np.hanning(int(.5*SR))/(.25*SR),"same").clip(0));du=1/(1+(e/.05)**1.2*1.1);tt=np.arange(N)/SR
mus*=(.052*du*np.clip(tt/2.5,0,1)*np.clip((D-tt)/5,0,1))[:,None]
sf.write(B+"/mezcla.wav",mus+voz[:,None],SR,subtype="FLOAT")
F="loudnorm=I=-14:TP=-1.5:LRA=11"
j=subprocess.run(["ffmpeg","-i",B+"/mezcla.wav","-af",F+":print_format=json","-f","null","-"],capture_output=True,text=True).stderr;j=json.loads(j[j.rindex("{"):])
F+=f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}"
subprocess.run(["ffmpeg","-y","-v","error","-i",B+"/mezcla.wav","-af",F,"-ar","48000","-c:a","pcm_s16le",B+"/audio.wav"],check=True)
v=20*np.log10(np.sqrt((voz[np.abs(voz)>.01]**2).mean()));q=voz[int(5*SR):int(7*SR)]
print("ok",round(D,1),"s; voz RMS",round(v,1),"dB; música bajo voz",round(20*np.log10(np.sqrt((mus[e>.05]**2).mean())),1),"dB; en pausas",round(20*np.log10(np.sqrt((mus[e<.01]**2).mean())),1),"dB")
