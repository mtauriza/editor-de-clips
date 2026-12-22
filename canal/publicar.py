"""Miniatura, descripción de YouTube y guion con tiempos. Uso: publicar.py EPISODIO [miniatura|textos]"""
import sys,os,json,subprocess
A=os.path.dirname(os.path.abspath(__file__));EP=os.path.abspath(sys.argv[1].rstrip("/"));sys.path[:0]=[A,EP];que=sys.argv[2] if len(sys.argv)>2 else ""
import guion as G
if que!="textos":
    from motor import Motor;import escenas as E,skia;from comunes import *;from PIL import Image
    m=Motor(A+"/cache");c=E.mini(m);L=[x for x in G.MINI if x];p=pin(BL);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(1150,0)],[col((4,7,20),.86),col((4,7,20),0.)]));c.drawRect(skia.Rect.MakeWH(W,H),p)
    z=min([210]+[210*1060/fuente(210,"Black").measureText(x) for x in L]);y=560-(len(L)-1)*z*.52+z*.36
    for i,x in enumerate(L):
        f=fuente(z,"Black");b=skia.TextBlob(x,f);q=pin((4,8,22),1,26);q.setStrokeJoin(skia.Paint.kRound_Join);yy=y+i*z*1.04;c.drawTextBlob(b,80,yy,pin((0,0,0),.6,30,18));c.drawTextBlob(b,80,yy,q);c.drawTextBlob(b,80,yy,pin(AM if i==len(L)-1 else BL))
    logo(c,1810,178,.17,1.);m.sf.flushAndSubmit()
    import numpy as np
    Image.fromarray(np.array(m.buf[...,:3])).resize((1280,720),1).save(EP+"/miniatura.jpg",quality=93,subsampling=0);print(EP+"/miniatura.jpg")
if que!="miniatura":
    T=json.load(open(EP+"/build/tiempos.json"));k=lambda x:"%d:%02d"%(x//60,x%60)
    cap="\n".join(f"{k(t['t0'])} {e[1]}" for t,e in zip(T,G.ESCENAS) if t["id"] not in("intro","cta"))
    tags=[x.strip() for x in G.ETIQUETAS.split(",")];h=" ".join("#"+"".join(w[:1].upper()+w[1:] for w in x.replace("%","").split()) for x in tags[:3])
    tierra="Texturas: la Tierra, de la NASA; la Luna, del proyecto three.js.\n"
    o=f"""# {G.TITULO}

## Título
{G.TITULO}

## Descripción (copiar y pegar)
```
{G.DESCRIPCION}

👍 Si te gustó, dale me gusta, compártelo y suscríbete a @ahoralose_ciencia: el cielo y la Tierra, explicados simple.

CAPÍTULOS
{cap}

SOBRE ESTE VIDEO
Animaciones originales, hechas para explicar: los tamaños y las distancias no siempre están a escala.
Narración con voz sintética. Música original.
{tierra}
{h}
```

## Etiquetas
{G.ETIQUETAS}

## Ajustes
- Categoría: Educación · Idioma: español · No es contenido creado para niños
- Miniatura: `miniatura.jpg` · Subtítulos: `subtitulos_es.srt`
- Pantalla final: últimos 12 segundos, con un video a la izquierda, otro a la derecha y el botón de suscripción en el centro
- Comentario fijado: {(lambda s:"¿"+s[1:2].upper()+s[2:] if s[:1]=="¿" else s)(G.ESCENAS[-1][3][-2].split("Y cuéntanos: ")[-1] if "Y cuéntanos: " in G.ESCENAS[-1][3][-2] else "¿Qué tema quieres que expliquemos?")}

## Shorts
"""
    for i,(s,a,b,t) in enumerate(G.SHORTS):o+=f"""
### shorts/short{i+1}.mp4
**Título:** {t} #Shorts

**Descripción:** {G.TITULO} Míralo completo en @ahoralose_ciencia. {h}

**Video relacionado:** enlázalo con el episodio completo.
"""
    open(EP+"/youtube.md","w").write(o);subprocess.run([sys.executable,A+"/guion_md.py",EP],stdout=subprocess.DEVNULL,check=True);print(EP+"/youtube.md")
