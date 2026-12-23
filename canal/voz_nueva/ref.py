# referencia: la voz 2 con las pausas recortadas y un 8 % más ágil
import numpy as np,soundfile as sf,subprocess
a,sr=sf.read('models/m_n1_12.wav',dtype='float32');h=int(.01*sr);e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);s=e<.012;keep=np.ones(len(e),bool);i=0
while i<len(e):
    if s[i]:
        j=i
        while j<len(e) and s[j]:j+=1
        if j-i>26:keep[i+13:j-13]=False
        i=j
    else:i+=1
b=np.concatenate([a[i*h:(i+1)*h] for i in range(len(e)) if keep[i]]);sf.write('t/ref0.wav',b,sr);subprocess.run('ffmpeg -y -v error -i t/ref0.wav -af rubberband=tempo=1.08 t/ref.wav || ffmpeg -y -v error -i t/ref0.wav -af atempo=1.08 t/ref.wav',shell=True)
print(len(a)/sr,len(b)/sr)
