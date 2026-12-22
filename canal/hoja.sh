#!/bin/bash
# Hoja de control: hoja.sh EPISODIO SALIDA.png  (un cuadro por frase, 6 columnas)
cd "$(dirname "$0")"; python - "$1" "$2" "${3:-0}" "${4:-1}" <<'P' 2>&1 | grep -v Fontc
import sys;ep,out,pa,to=sys.argv[1:5];sys.argv=['r',ep,'x'];exec(open('render.py').read().split('if __name__')[0].replace('__file__','"render.py"'))
from motor import Motor;import escenas as E2;from PIL import Image
T=tiempos();m=Motor(A+'/cache');L=[(s,i) for s in T for i in range(len(s['ini'])) if s['id'] not in('cta',)];L=L[len(L)*int(pa)//int(to):len(L)*(int(pa)+1)//int(to)]
C=5;w,h=480,270;o=Image.new('RGB',(C*w,(len(L)+C-1)//C*h))
for j,(s,i) in enumerate(L):cuadro(m,E2,T,round((s['t0']+s['ini'][i]+.72*(s['fin'][i]-s['ini'][i]))*FPS));o.paste(Image.fromarray(m.buf[...,:3]).resize((w,h),1),(j%C*w,j//C*h))
o.save(out)
P
