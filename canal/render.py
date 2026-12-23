"""Línea de tiempo + render. Uso: render.py EPISODIO tiempos | cuadros OUT.png esc:t ... | video OUT.mp4 desde hasta"""
import sys,os,json,subprocess
A=os.path.dirname(os.path.abspath(__file__));EP=os.path.abspath(sys.argv[1]);sys.path[:0]=[A,EP]
FPS=30;os.environ.setdefault("LP_NUM_THREADS","1");B=EP+"/build"
def tiempos():
    import soundfile as sf
    import guion as G;ESCENAS=G.ESCENAS;pau=getattr(G,"PAUSA_",.30)
    T=[];g=0.
    for s,_,_,L,*_ in ESCENAS:
        x=.8 if s=="gancho" else .4 if s=="cta" else .75;i,f=[],[]
        for n in range(len(L)):
            d=sf.info(f"{B}/voz/{s}_{n}.wav").duration;i.append(x);f.append(x+d);x+=d+pau
        x=4.9 if s=="intro" else x+{"gancho":2.7,"cierre":13.,"cta":.8}.get(s,.65);x=round(x*FPS)/FPS;T.append(dict(id=s,t0=g,dur=x,ini=i,fin=f));g+=x
    return T
def cuadro(m,E,T,n):
    from dibujo import velo,sm
    t=n/FPS
    for s in T:
        if t<s["t0"]+s["dur"]-1e-6:break
    import dibujo;P=[x["id"] for x in T if x["id"] not in("gancho","intro","cta","cierre")];dibujo.PARTE[0]=P.index(s["id"])+1 if s["id"] in P else None;dibujo.PARTE[1]=False  # numera las partes por orden
    u=t-s["t0"];(getattr(E,s["id"],None) or getattr(__import__("comunes"),s["id"]))(m,u,E.Q(s["ini"],s["fin"],s["dur"]))
    if dibujo.PARTE[0] and not dibujo.PARTE[1] and u<4.8:K=m.sf.getCanvas();K.resetMatrix();__import__("comunes").capitulo_placa(K,1,[x[1] for x in __import__("guion").ESCENAS if x[0]==s["id"]][0],u)  # la escena no dibujó su rótulo
    if s["id"] not in("intro","cta","cierre"):  # acercamiento suave que alterna en cada frase: ritmo de montaje
        n=max(0,sum(u>=x-.12 for x in s["ini"])-1);a=s["ini"][n]-.12;b=s["ini"][n+1]-.12 if n+1<len(s["ini"]) else s["dur"];k=sm(u,a,max(b,a+1.5));z=1+.04*(k if n%2==0 else 1-k)
        if z>1.0005:
            import skia
            c=m.sf.getCanvas();I=m.sf.makeImageSnapshot();c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540);c.drawImage(I,0,0,skia.SamplingOptions(skia.FilterMode.kLinear));c.restore()
    velo(m.sf.getCanvas(),max(1-sm(u,0,.55),sm(u,s["dur"]-(1.6 if s["id"]=="cierre" else .5),s["dur"]-.02)),(0,0,0));m.sf.flushAndSubmit()
if __name__=="__main__":
    T=tiempos();N=round((T[-1]["t0"]+T[-1]["dur"])*FPS);json.dump(T,open(B+"/tiempos.json","w"))
    if sys.argv[2]=="tiempos":print(N,"cuadros",N/FPS/60,"min",[(s["id"],round(s["dur"],1)) for s in T]);sys.exit()
    from motor import Motor;import escenas as E;os.makedirs(A+"/cache",exist_ok=True);m=Motor(A+"/cache")
    if sys.argv[2]=="cuadros":
        from PIL import Image
        K=sys.argv[4:];w,h=800,450;o=Image.new("RGB",(3*w,(len(K)+2)//3*h));D={s["id"]:s for s in T}
        for j,k in enumerate(K):
            i,p=k.split(":");s=D[i];a=p.split(",");x=s["ini"][int(a[0])]+(s["fin"][int(a[0])]-s["ini"][int(a[0])])*float(a[1])
            cuadro(m,E,T,round((s["t0"]+x)*FPS));o.paste(Image.fromarray(m.buf[...,:3]).resize((w,h),1),(j%3*w,j//3*h))
        o.save(sys.argv[3])
    else:
        a,b=int(sys.argv[4]),min(N,int(sys.argv[5]))
        p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgba","-s","1920x1080","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","12M","-bufsize","24M","-threads","1","-pix_fmt","yuv420p","-g","60",sys.argv[3]],stdin=subprocess.PIPE)
        for n in range(a,b):cuadro(m,E,T,n);p.stdin.write(m.buf.tobytes())
        p.stdin.close();sys.exit(p.wait())
