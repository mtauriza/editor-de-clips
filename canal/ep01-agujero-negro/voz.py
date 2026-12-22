"""Genera build/voz/<escena>_<n>.wav con Kokoro. Uso: voz.py MODELOS_DIR [parte total]"""
import sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from guion import ESCENAS
VOZ,VEL=os.environ.get("VOZ","em_alex"),float(os.environ.get("VEL","0.9"))
m=sys.argv[1]; p,n=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1)
k=Kokoro(m+"/kokoro.onnx",m+"/voices.bin"); os.makedirs("build/voz",exist_ok=True)
L=[(e[0],i,x) for e in ESCENAS for i,x in enumerate(e[3])]
for s,i,x in L[p::n]:
    a,sr=k.create(x,voice=VOZ,speed=VEL,lang="es-419"); a=np.asarray(a,dtype="f")
    z=np.where(np.abs(a)>0.01)[0]; a=a[max(0,z[0]-800):z[-1]+1800]
    f=np.linspace(0,1,240,dtype="f"); a[:240]*=f; a[-240:]*=f[::-1]
    sf.write(f"build/voz/{s}_{i}.wav",a,sr)
