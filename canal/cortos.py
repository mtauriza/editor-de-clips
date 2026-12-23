"""Shorts verticales (1080x1920) a partir de un episodio terminado. Uso: cortos.py EPISODIO [n]
Cada entrada de SHORTS es (escena, primera frase, última frase, título)."""
import sys,json,os,subprocess,numpy as np,skia,math
A=os.path.dirname(os.path.abspath(__file__));EP=os.path.abspath(sys.argv[1].rstrip("/"));sys.path[:0]=[A,EP]
import guion as G
from comunes import *
B=EP+"/build";V=f"{B}/{os.path.basename(EP)}.mp4";O=EP+"/shorts";os.makedirs(O,exist_ok=True);AN,AL,YC,HC=1080,1920,560,608;CI_=3.2
T={x["id"]:x for x in json.load(open(B+"/tiempos.json"))};D={e[0]:e[3] for e in G.ESCENAS}
PAL={e:json.load(open(f"{B}/voz/palabras_{e}.json")) for e in D if os.path.exists(f"{B}/voz/palabras_{e}.json")}  # tiempos reales por palabra
def empuje(esc,i0,i1,t0):
    """Acercamiento suave que se reinicia en cada frase: da ritmo de montaje."""
    s=T[esc];o="1"
    for j,n in enumerate(range(i0,i1+1)):
        a=s["ini"][n]+s["t0"]-t0-.08;b=(s["ini"][n+1] if n<i1 else s["dur"]+9)+s["t0"]-t0-.08;d=max(1,min(b-a,6));o+=f"+gte(t,{a:.3f})*lt(t,{b:.3f})*"+(f"(0.03*min(1,(t-{a:.3f})/{d:.3f}))" if j%2==0 else f"(0.03-0.03*min(1,(t-{a:.3f})/{d:.3f}))")
    return o
def renglones(s,z,mx,p="ExtraBold"):
    f=fuente(z,p);o=[""]
    for w in s.replace(" %","\u00a0%").split(" "):
        if f.measureText((o[-1]+" "+w).strip())>mx:o.append("")
        o[-1]=(o[-1]+" "+w).strip()
    return o
def marco(s,ruta):
    """Título, borde del cuadro y nombre del canal sobre transparente."""
    sf=skia.Surface(AN,AL);c=sf.getCanvas();c.clear(0);z=86;R=renglones(s,z,960)
    while len(R)>3 or max(fuente(z,"ExtraBold").measureText(r) for r in R)>960:z-=4;R=renglones(s,z,960)
    y=YC-70-(len(R)-1)*z*1.16
    for i,r in enumerate(R):texto(c,r,540,y+i*z*1.16,z,AM if i==len(R)-1 else BL,1,"ExtraBold")
    c.drawRect(skia.Rect.MakeLTRB(0,YC-4,AN,YC),pin(AM));c.drawRect(skia.Rect.MakeLTRB(0,YC+HC,AN,YC+HC+4),pin(AM))
    logo(c,300,1602,.15,1.);texto(c,"@ahoralose_ciencia",362,1610,42,BL,.95,"Bold","l");sf.makeImageSnapshot().save(ruta,skia.kPNG)
def tarjeta():
    """Cierre animado común a todos los shorts (se genera una sola vez)."""
    o=A+"/cache/cierre_corto.mp4"
    if os.path.exists(o):return o
    os.makedirs(A+"/cache",exist_ok=True);SR=48000;n=int(CI_*SR);t=np.arange(n)/SR;a=np.zeros(n)
    for j,k in enumerate((57,64,69,72,76,81)):
        u=np.clip(t-.25-j*.13,0,None);w=2*np.pi*440*2**((k-69)/12)*u;a+=(np.sin(w)+.4*np.sin(2*w)*np.exp(-6*u))*np.exp(-2*u)*np.minimum(1,u*200)*.09
    import soundfile as sfi;sfi.write(o+".wav",np.stack([a,a],1)*np.clip((CI_-t)/.5,0,1)[:,None],SR)
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgra","-s",f"{AN}x{AL}","-r","30","-i","-","-i",o+".wav","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",o],stdin=subprocess.PIPE);sf=skia.Surface(AN,AL)
    for i in range(int(CI_*30)):
        t=i/30;c=sf.getCanvas();q=pin(BL);q.setShader(skia.GradientShader.MakeRadial(skia.Point(540,760),1300,[col((30,64,128),1),col((8,14,36),1)]));c.drawRect(skia.Rect.MakeWH(AN,AL),q)
        logo(c,540,800,.72,t,sm(t,0,.35),sm(t,.15,.8),sm(t,.05,.6));w=fuente(118,"ExtraBold").measureText("Ahora lo sé")
        a=sm(t,.5,.95);x=540-w/2;x+=texto(c,"Ahora ",x,1040,118,BL,a,"ExtraBold","l");texto(c,"lo sé",x,1040,118,AM,a,"ExtraBold","l")
        b=sm(t,.9,1.35);texto(c,"Mira el video completo",540,1160,56,BL,b,"Bold");texto(c,"en el canal",540,1230,56,BL,b,"Bold")
        d=sm(t,1.3,1.7);z=1-.08*math.exp(-((t-2.1)/.1)**2);c.save();c.translate(540,1390);c.scale(z,z);caja(c,-250,-62,500,124,62,CO,None,d);texto(c,"Suscríbete",0,20,58,(20,12,16),d,"ExtraBold",sombra=False);c.restore();campana(c,850,1390,.8,AM,d,14*math.sin((t-2.1)*18)*math.exp(-max(0,t-2.1)*2.2)*(t>2.1))
        p.stdin.write(sf.makeImageSnapshot().tobytes())
    p.stdin.close();assert p.wait()==0;return o
def ass(esc,i0,i1,t0,ruta):
    h=lambda x:"%d:%02d:%05.2f"%(x//3600,x//60%60,x%60);s=T[esc]
    o=["[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: S,Montserrat ExtraBold,96,&H00FFFFFF,&H00180A06,&H80000000,0,1,7,3,5,40,40,0\n\n[Events]\nFormat: Layer, Start, End, Style, Text"]
    for n in range(i0,i1+1):
        P=D[esc][n].split();L=[len(w)+1.5+(3 if w[-1] in ",;:" else 6 if w[-1] in ".?!…" else 0) for w in P];L[-1]=len(P[-1])+1.5;a,b=s["ini"][n]+s["t0"]-t0,s["fin"][n]+s["t0"]-t0;K=np.concatenate([[0],np.cumsum(L)])/sum(L)*(b-a)+a
        if PAL.get(esc):K=np.array([z[1]+a for z in PAL[esc][n]]+[PAL[esc][n][-1][2]+a])
        gr=[];k=0
        while k<len(P):
            j=k+1
            while j<len(P) and j-k<4 and len(" ".join(P[k:j+1]))<=17 and P[j-1][-1] not in ",.?!;:…":j+=1
            gr.append((k,j));k=j
        for k,j in gr:
            for w in range(k,j):
                tx=" ".join(("{\\c&H54B4FF&}%s{\\c&HFFFFFF&}"%x if v==w else x) for v,x in enumerate(P[k:j],k));fin=K[w+1] if w<j-1 or j<len(P) else b+.25
                an="\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)" if w==k else ""
                o.append(f"Dialogue: 0,{h(max(0,K[w]))},{h(fin)},S,{{\\pos(540,1330){an}}}{tx}")
    open(ruta,"w").write("\n".join(o)+"\n")
def corto(n):
    esc,i0,i1,ti=G.SHORTS[n];s=T[esc];i1=min(i1,len(D[esc])-1);a=s["t0"]+max(.55 if i0==0 else 0,s["ini"][i0]-.18);sig=s["ini"][i1+1]-.12 if i1+1<len(s["ini"]) else s["dur"]-.5
    b=s["t0"]+min(s["fin"][i1]+.75,sig);d=b-a;X=f"{B}/corto{n+1}";marco(ti,X+".png");ass(esc,i0,i1,a,X+".ass");c=tarjeta();o=f"{O}/short{n+1}.mp4";assert d+CI_<59.5,(ti,d)
    Y=f"scale={AN}:{HC}:flags=lanczos,"
    if PAL.get(esc):z=empuje(esc,i0,i1,a);Y=f"scale=w='2*trunc({AN}*({z})/2)':h='2*trunc({HC}*({z})/2)':eval=frame:flags=lanczos,crop={AN}:{HC},"
    F=(f"[0:v]split[x][y];[x]scale=-2:480,crop=270:480,boxblur=9:2,eq=brightness=-0.12:saturation=1.15,scale={AN}:{AL}:flags=bicubic,format=gbrp[f0];color=c=0x14305e:s={AN}x{AL}:r=30,format=gbrp[base];[base][f0]blend=all_mode=screen:shortest=1,format=yuv420p[f];[y]{Y}unsharp=3:3:0.35[v];[f][v]overlay=0:{YC}[a1];[a1][1:v]overlay=0:0[a2];[a2]ass={X}.ass,fps=30,format=yuv420p,settb=AVTB[a3];"
       f"[2:v]fps=30,format=yuv420p,settb=AVTB[k];[a3][k]xfade=transition=fade:duration=0.35:offset={d-.35:.3f}[vo];[0:a]afade=t=in:d=0.12,afade=t=out:st={d-.5:.3f}:d=0.5[s1];[2:a]aresample=48000[s2];[s1][s2]acrossfade=d=0.35:c1=nofade:c2=nofade,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]")
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{a:.3f}","-t",f"{d:.3f}","-i",V,"-i",X+".png","-i",c,"-filter_complex",F,"-map","[vo]","-map","[ao]","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",o],check=True)
    print(o,round(d+CI_-.35,1),"s ·",ti)
if __name__=="__main__":
    for n in ([int(sys.argv[2])-1] if len(sys.argv)>2 else range(len(G.SHORTS))):corto(n)
