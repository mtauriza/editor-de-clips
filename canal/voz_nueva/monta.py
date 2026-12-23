import sys,re,json,numpy as np,soundfile as sf,parselmouth
from parselmouth.praat import call
sys.path.insert(0,'.');import alin
D=sys.argv[1]+'/build/voz/';K=1.38
B=open('t/bloques.txt').read().split('\n');TK=['51','52','51','51'];MP=.15;F=[];W=[]
def melodia(a,sr):
    s=parselmouth.Sound(a.astype('f8'),sr);m=call(s,"To Manipulation",.01,75,350);p=call(m,"Extract pitch tier");n=call(p,"Get number of points");t=[call(p,"Get time from index",i+1) for i in range(n)];v=np.array([call(p,"Get value at index",i+1) for i in range(n)]);md=np.median(v);call(p,"Remove points between",0,s.duration)
    for x,f in zip(t,v):call(p,"Add point",x,float(np.clip(md*(f/md)**K,75,330)))
    call([m,p],"Replace pitch tier");return call(m,"Get resynthesis (overlap-add)").values[0].astype('f4')
def aprieta(a,sr,mx):
    h=int(.01*sr);e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);s=e<.010;o=[];i=0;c=0;out=a[:0]
    while i<len(e):
        j=i
        while j<len(e) and s[j]==s[i]:j+=1
        x=a[i*h:j*h]
        if s[i] and j-i>mx*100:
            k=int(mx*sr/2);l=x[:k];r=x[-k:];f=np.linspace(0,1,min(240,k));l=l.copy();r=r.copy();l[-len(f):]*=f[::-1];r[:len(f)]*=f;x=np.concatenate([l,r])
        o.append(x);i=j
    return np.concatenate(o)
n=0;tot=0
for b,(tx,tk) in enumerate(zip(B,TK)):
    a,sr=sf.read(f't/b_{b}_{tk}.wav',dtype='float32');a=melodia(a,sr);a*=.09/np.sqrt((a[abs(a)>.01]**2).mean());sf.write('t/z.wav',a,sr);w=alin.palabras('t/z.wav',tx);i=0
    fr=re.findall(r'.*?[.!?…](?=\s[A-ZÁÉÍÓÚ¡¿]|$)',tx);
    for g in GR[b] if (GR:=[[1,2],[2,2],[1,3],[2,1,1]]) else []:
        x=' '.join(y.strip() for y in fr[i:i+g]);i+=g;c=len(x.split());q=w[:c];w=w[c:];f0=max(0,q[0][1]-.06);f1=q[-1][2]+.16
        if w:f1=min(f1,(q[-1][2]+w[0][1])/2+.02)
        y=aprieta(a[int(f0*sr):int(f1*sr)],sr,MP);k=180;y=y.copy();y[:k]*=np.linspace(0,1,k);y[-k*3:]*=np.linspace(1,0,k*3);sf.write(f'{D}espagueti_{n}.wav',y,sr);p=alin.palabras(f'{D}espagueti_{n}.wav',x);W.append([[u,round(v,3),round(z,3)] for u,v,z,_ in p]);F.append(x);print(n,round(len(y)/sr,2),x,'conf',round(min(z[3] for z in p),2));n+=1;tot+=len(y)/sr
json.dump(W,open(D+'palabras_espagueti.json','w'),ensure_ascii=False);json.dump(F,open('t/frases.json','w'),ensure_ascii=False);print('total',tot)
