import sys,numpy as np,soundfile as sf
def f0(a,sr):
    n=int(.04*sr);h=int(.01*sr);o=[];e=[]
    for i in range(0,len(a)-n,h):
        x=a[i:i+n]-a[i:i+n].mean();E=np.sqrt((x**2).mean());e.append(E)
        if E<.012:o.append(0);continue
        r=np.fft.irfft(abs(np.fft.rfft(x*np.hanning(n),2*n))**2)[:n];w=np.hanning(n);rw=np.fft.irfft(abs(np.fft.rfft(w,2*n))**2)[:n];r=r/r[0]/(rw/rw[0]+1e-3);l,u=int(sr/420),int(sr/110);k=l+r[l:u].argmax();o.append(sr/k if r[k]>.6 else 0)
    return np.array(o),np.array(e)
for p in sys.argv[1:]:
    q=p.split('+');a=[];
    for z in q:
        x,sr=sf.read(z);x=x if x.ndim==1 else x.mean(1);a+=[x,np.zeros(int(.4*sr))]
    a=np.concatenate(a);a=a/abs(a).max()*.8;f,e=f0(a,sr);v=f[f>0];st=12*np.log2(v/np.median(v));s=e<.012;d=np.diff(np.r_[0,s,0]);P=(np.where(d<0)[0]-np.where(d>0)[0])*.01;P=P[P>.15]
    en=20*np.log10(e[e>.012]);print(f"{q[0].split('/')[-1]:22} {len(a)/sr:5.1f}s tono {np.median(v):.0f}Hz  p10-p90 {np.percentile(st,90)-np.percentile(st,10):.1f} st  desv {st.std():.1f}  energía {en.std():.1f}dB  pausas {len(P)} {P.min():.2f}-{P.max():.2f}")
