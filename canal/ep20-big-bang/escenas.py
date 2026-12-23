from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
from functools import lru_cache
PIEL=(226,176,140)
GX=[(-.82,-.55,.8,.5,.3),(-.45,.42,.6,.35,1.2),(-.30,-.62,.55,.8,2.),(.02,-.30,.7,.45,.7),(.38,.52,.75,.3,2.6),(.58,-.50,.9,.6,1.7),(.86,.18,.6,.4,.1),(-.75,.10,.5,.7,2.2),(.30,.02,.45,.5,.9),(-.10,.70,.5,.35,1.5),(.78,.72,.5,.6,.4)]
TIN=((.6,.7,1.),(1.,.8,.6),(.8,.7,1.),(.6,.9,1.))
def galas(m,t,k,cx=960,cy=540,a=1.,e=1.):
    """Campo de galaxias; k = factor de separación."""
    m.cielo(90+t*.2,8,.6,.45)
    for i,(x,y,s,inc,r) in enumerate(GX):
        X=cx+x*900*k;Y=cy+y*480*k
        if -200<X<2120 and -200<Y<1280:galaxia(m,X,Y,110*s*e,inc,.3+t*.04,r,a,TIN[i%4])
@lru_cache(1)
def mapa():
    r=np.random.default_rng(11);h,w=512,1024;f=np.fft.fft2(r.normal(size=(h,w)));ky=np.fft.fftfreq(h)[:,None]*h;kx=np.fft.fftfreq(w)[None]*w;k=np.hypot(ky,kx*.5)+1;g=np.fft.ifft2(f*k**-1.15*np.exp(-(k/70)**2)*(1+1.4*np.exp(-((k-22)/9)**2))).real;g=(g-g.mean())/g.std();u=np.clip(g/4.4+.5,0,1)
    P=np.array([(20,30,120),(40,120,210),(150,215,220),(250,235,160),(245,150,60),(170,40,40)],float);x=u*5;i=np.minimum(x.astype(int),4);z=(x-i)[...,None];o=np.dstack([P[i]*(1-z)+P[i+1]*z,np.full((h,w),255.)]).astype(np.uint8).copy();return skia.Image.fromarray(o,colorType=skia.kRGBA_8888_ColorType)
def cmb(c,x,y,R,t,a=1.,borde=1):
    if a<=.004:return
    r=skia.Rect.MakeLTRB(x-R,y-R*.5,x+R,y+R*.5);p=skia.Path();p.addOval(r);c.save();c.clipPath(p,True);c.drawImageRect(mapa(),r,skia.SamplingOptions(skia.FilterMode.kLinear),pin(BL,a));c.restore();c.drawOval(r,pin(CI,.6*a*borde,4,8))
def tele(c,x,y,e,t,modo="nieve",a=1.):
    c.save();c.translate(x,y);c.scale(e,e);linea(c,-20,-250,-130,-400,(170,176,196),a,8);linea(c,20,-250,130,-400,(170,176,196),a,8);caja(c,-330,-250,660,480,40,(150,96,62),(96,58,40),a);caja(c,-290,-210,440,400,50,(20,22,30),None,a);c.save();c.clipRect(skia.Rect.MakeXYWH(-272,-192,404,364));r=np.random.default_rng(int(t*24))
    if modo=="nieve":
        im=skia.Image.fromarray(np.dstack([np.repeat((r.random((92,102,1))**1.4*235).astype(np.uint8),3,2),np.full((92,102,1),255,np.uint8)]).copy(),colorType=skia.kRGBA_8888_ColorType);c.drawImageRect(im,skia.Rect.MakeXYWH(-272,-192,404,364),skia.SamplingOptions(),pin(BL,a))
    c.restore();[circ(c,220,-130+i*100,30,(220,200,160),a) for i in(0,1)];[linea(c,190,70+i*24,260,70+i*24,(60,36,28),a,7) for i in range(4)];[linea(c,s*200,230,s*230,300,(80,50,36),a,18) for s in(-1,1)];c.restore()
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        c=fondo(m,t,(70,56,70),(20,16,30),0,AM);caja(c,-10,880,1940,210,0,(110,76,58),(66,46,40));tele(c,900,600,1.35,t);b=A(0,.6);r=np.random.default_rng(4);[circ(c,900+(-262+r.random()*384)*1.35,600+(-182+r.random()*344)*1.35,13+4*math.sin(t*5+i),AM,b,5,14) for i in range(9)];rot(c,"luz del Big Bang",1560,340,b,60,AM);poli(c,[(1400,370),(1240,440),(1090,520)],AM,b,5,8);rot(c,"no es una metáfora",1560,700,A(1,.02),50,CI)
    elif t<t3:
        k=R(2,0,2,.5);galas(m,t,.5+.5*k,a=.6);c=m.lienzo(.6);[(ficha(c,400+i*560,540,500,420,ti,"",A(2,z),CO,None),(linea(c,400+i*560-150,340,400+i*560+150,620,CO,A(2,z+.1),16,12),linea(c,400+i*560+150,340,400+i*560-150,620,CO,A(2,z+.1),16,12))) for i,(ti,z) in enumerate((("una explosión",.36),("en un lugar",.52),("¿el comienzo?",.7))) if i<2];ficha(c,1520,540,500,420,"¿el comienzo?","",A(2,.7),AM,None);[reventar(c,400,460,t%1.6,.1,AM,120)];pin_(c,960,480,A(2,.52));texto(c,"?",1520,520,170,AM,A(2,.7),"ExtraBold")
    elif t<t4:c=espacio(m,t);resplandor(c,960,540,500+60*math.sin(t*2),(255,220,160),.8);bola(c,960,540,18,BL,1,60);rot(c,"entonces, ¿qué fue?",960,900,A(3,.05),64,BL)
    else:
        k=1-R(4,0,4,.85);galas(m,-t*4,max(.02,k),a=min(1,k*3),e=.4+.6*k);c=m.lienzo(.7);resplandor(c,960,540,200+700*(1-k),(255,225,170),.15+.85*(1-k)**2);bola(c,960,540,6+20*(1-k),BL,1-k,50);texto(c,"«« REBOBINANDO",300,110,46,CI,A(4,.02)*(.6+.4*(math.sin(t*6)>0)),"Bold");titulo(c,t,q.f[4]-.2,"El Big Bang","el primer cuadro",150)
def pin_(c,x,y,a=1.,co=CO,e=1.):
    if a<=.004:return
    relleno(c,ruta([(x,y+90*e),(x-20*e,y+40*e,x-60*e,y+10*e,x-60*e,y-30*e),(x-60*e,y-110*e,x+60*e,y-110*e,x+60*e,y-30*e),(x+60*e,y+10*e,x+20*e,y+40*e,x,y+90*e)]),co,tuple(v*.6 for v in co),a,y-90*e,y+90*e);circ(c,x,y-30*e,24*e,BL,a)
def pista(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:galas(m,0,1,a=.8);c=m.lienzo(.5);caja(c,-10,900,1940,190,0,(40,36,60),(20,18,34));cientifico(c,960,1010,1.9,t,(120,110,130),(230,230,236),1,.4,barba=0);rot(c,"eterno y quieto",960,170,A(0,.3),70,CI);rot(c,"Einstein",1290,880,A(0,.7),50,BL)
    elif t<t3:
        k=1+.32*(t-t1)/(t3-t1);galas(m,t,k);c=m.lienzo(.6);bola(c,960,540,12,CI,1,40);texto(c,"nosotros",960,600,40,CI,1,"Bold");e=A(1,.55)
        for x,y,s,_,_ in GX:
            X=960+x*900*k;Y=540+y*480*k;d=math.hypot(x,y);v=(60 if t<t2 else 60+170*d*R(2,0,2,.3)*1.);n=math.hypot(X-960,Y-540);ux,uy=(X-960)/n,(Y-540)/n;flecha(c,X+ux*50,Y+uy*50,X+ux*(50+v),Y+uy*(50+v),CO if v>150 else AM,e,9)
        rot(c,"cuanto más lejos, más rápido" if t>=t2 else "Edwin Hubble, 1929",960,130,A(1,.1),62,AM)
    elif t<t4:k=1-.35*R(3,.3,3,1);galas(m,t,k);c=m.lienzo(.6);rot(c,("hoy" if t<q(3,.4) else "ayer" if t<q(3,.7) else "el año pasado"),960,150,1,80,CI,"ExtraBold");[flecha(c,960+s*820,980,960+s*560,980,CI,A(3,.4),14) for s in(-1,1)]
    elif t<t5:k=.65*(1-R(4,0,4,.5));galas(m,-t*3,k+.02,a=min(1,k*4),e=.3+k);c=m.lienzo(.7);z=R(4,.15,4,.5);resplandor(c,960,540,300+300*z,(255,225,170),z);bola(c,960,540,26*z,BL,z,60);[rot(c,s,x,y,A(4,u),56,co) for s,x,y,u,co in(("cada estrella",430,320,.55,AM),("cada galaxia",1490,320,.68,CI),("tú",960,880,.86,VE))]
    else:c=fondo(m,t,(60,50,90),(18,14,36),60,AM);cientifico(c,560,1000,2.7,t,(28,28,38),(60,50,46),1,.4);caja(c,524,1000-2.7*128,70,14,5,BL);bola(c,1300,480,60+8*math.sin(t*3),(255,220,150),A(5,.3),120);dato(c,"átomo primitivo","Georges Lemaître",1300,800,A(5,.6),70,AM)
def pan_(c,x,y,k,t,a=1.,marca=0):
    """Pan de pasas creciendo; k 0..1. Devuelve posiciones de las pasas."""
    e=.55+.55*k;c.save();c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-560,240),(-640,0,-560,-230,-300,-250),(-150,-330,150,-330,300,-250),(560,-230,640,0,560,240),(300,280,-300,280,-560,240)]),(236,184,116),(176,112,62),a,-320,270);c.restore();P=[(-420,-60),(-250,90),(-190,-150),(-40,20),(60,-190),(160,110),(290,-60),(430,80),(-80,180),(400,-140)];O=[]
    for i,(u,v) in enumerate(P):X,Y=x+u*e,y+v*e;c.save();c.translate(X,Y);c.rotate(i*37);c.drawOval(skia.Rect.MakeLTRB(-34,-23,34,23),pin((74,34,52),a));c.drawArc(skia.Rect.MakeLTRB(-20,-12,20,12),200,120,False,pin((130,76,96),a,4));c.restore();O.append((X,Y))
    return O
def horno(m,t,k):
    c=fondo(m,t,(60,60,74),(26,26,36),0,AM);caja(c,130,70,1660,960,40,(110,116,134),(70,74,92));caja(c,200,200,1520,760,30,(50,24,20),(90,40,26));resplandor(c,960,930,800,(255,130,50),.45);[linea(c,220,880+i*24,1700,880+i*24,(255,140,60),.5,8,10) for i in(0,1)];[circ(c,330+i*180,135,30,(40,42,56)) for i in range(3)];texto(c,"%d min"%(k*40),1560,155,52,AM,1,"Bold");return c
def pan(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=espacio(m,t);k=R(0,.45,0,1);[reventar(c,960,540,(t-q(0,.4))%2.2,.1,co,R_,n,s) for co,R_,n,s in((AM,620,60,2),(CO,420,50,5))] if t>q(0,.4) else (circ(c,960,560,120,(40,42,56)),poli(c,[(1030,470),(1080,420),(1130,430)],(200,180,140),1,10),bola(c,1130,430,12,AM,1,30));e=A(0,.85);linea(c,500,200,1420,880,CO,e,34,20);linea(c,1420,200,500,880,CO,e,34,20)
    elif t<t2:
        c=fondo(m,t,(30,34,80),(8,8,26),30,CI);k=.55+.6*R(1,.4,1,1);[poli(c,[(960+u*150*k,540+v*110*k+8*math.sin(t+u)) for v in np.linspace(-6,6,25)],CI,.6,4,8) for u in range(-8,9)];[poli(c,[(960+u*150*k,540+v*110*k+8*math.sin(t+u)) for u in np.linspace(-8,8,33)],CI,.6,4,8) for v in range(-6,7)];[bola(c,960+u*150*k,540+v*110*k,13,AM,1,30) for u,v in((-3,-2),(2,1),(-1,2),(4,-2),(0,-1),(-4,1))];rot(c,"no en el espacio: el espacio mismo",960,150,A(1,.45),60,AM)
    elif t<t4:
        k=R(2,.15,2,.8);c=horno(m,t,k);P=pan_(c,960,560,k,t);o=P[3];circ(c,o[0],o[1],48,CI,A(2,.55),6,10);[flecha(c,lerp(o[0],p[0],.62),lerp(o[1],p[1],.62),lerp(o[0],p[0],.84),lerp(o[1],p[1],.84),BL,A(2,.65,3,.1),9) for i,p in enumerate(P) if i!=3];rot(c,"¿la del centro? ninguna",960,1000,A(3,.25),58,AM)
    else:galas(m,t,1+.12*(t-t4)/6,a=1);c=m.lienzo(.6);[poli(c,[(960+u*190*(1+.02*(t-t4)),y) for y in(-10,1090)],CI,.22,3) for u in range(-6,7)];[linea(c,-10,540+u*150*(1+.02*(t-t4)),1930,540+u*150*(1+.02*(t-t4)),CI,.22,3) for u in range(-4,5)];rot(c,"galaxias = pasas",560,900,A(4,.05),62,AM);rot(c,"espacio = masa",1380,900,A(4,.5),62,CI)
def donde(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=espacio(m,t);persona(c,620,980,3.6,AM,1,1);x,y=842,335;b=A(0,.4);resplandor(c,x,y,240,(255,220,160),b*(.7+.3*math.sin(t*4)));circ(c,x,y,30+((t*60)%110),AM,b*(1-((t*60)%110)/110),6);rot(c,"aquí",x+180,y-140,A(0,.6),74,AM,"ExtraBold")
    elif t<t2:
        m.cielo(90+t*.3,8,.6,.9);m.esfera(420,480,190,3,rot=.3,T=t,L=(-.4,.2,.9));m.esfera(960,560,210,0,rot=t*.08,T=t,L=(-.4,.2,.9));galaxia(m,1500,460,250,.5,.3+t*.05,.4);c=m.lienzo(.6);[pin_(c,x,y,A(1,u)) for x,y,u in((420,220,.02),(960,280,.5),(1500,300,.14))];rot(c,"en todas partes a la vez",960,960,A(1,.45),66,AM)
    elif t<t4:
        if t<t3:c=espacio(m,t,k=.9);x,y=960,560;caja(c,x-18,y+110,36,420,6,(120,110,120))
        else:c=fondo(m,t,(196,170,140),(130,104,90),0,BL);caja(c,-10,820,1940,270,0,(230,226,220),(170,166,166));caja(c,140,140,360,300,14,(240,240,244),(200,202,212));caja(c,1420,140,360,300,14,(240,240,244),(200,202,212));caja(c,1330,640,240,180,16,(70,76,92),(44,48,62));[circ(c,1390+i*120,632,44,(30,32,42)) for i in(0,1)];caja(c,1340,560,100,66,12,(200,70,60));[bruma(c,1390+10*math.sin(t+i),540-((t*60+i*40)%160),20+((t*60+i*40)%160)*.12,BL,.35*(1-((t*60+i*40)%160)/160)) for i in range(4)];x,y=900,430
        caja(c,x-340,y-130,680,260,14,(214,178,104),(150,112,56));caja(c,x-322,y-112,644,224,10,(60,50,40),None,.18);texto(c,"AQUÍ EMPEZÓ",x,y-6,78,(56,38,20),1,"ExtraBold",sombra=False);texto(c,"EL UNIVERSO",x,y+72,58,(56,38,20),1,"ExtraBold",sombra=False)
        if t<t3:e=A(2,.6);linea(c,x-400,y-180,x+400,y+180,CO,e,26,14);linea(c,x+400,y-180,x-400,y+180,CO,e,26,14)
        else:rot(c,"igual de cierto",900,960,A(3,.5),60,VE)
    else:galas(m,t,1);c=m.lienzo(.6);persona(c,960,980,2.8,CI);resplandor(c,960,700,420,(255,215,150),.5+.15*math.sin(t*2));rot(c,"no estás lejos de donde empezó todo",960,170,A(4,.3),60,AM)
def sopa(c,t,k,n=150,s=3,v=1.):
    r=np.random.default_rng(s);C=(CO,CI,AM,VE,VI,BL)
    for i in range(n):x=(r.random()*2000+t*v*600*(r.random()-.5))%2000-40;y=(r.random()*1160+t*v*600*(r.random()-.5))%1160-40;bola(c,x,y,7+8*r.random(),C[i%6],k,16)
def segundo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(255,200,120),(230,90,50),0,BL,bloom=.8);resplandor(c,960,540,900,BL,.7-.4*R(0,0,0,.4));sopa(c,t,1,190,3,2.4);dato(c,"billones de billones","de grados",960,300,A(0,.25),80,BL);rot(c,"sin átomos: partículas y luz",960,930,A(0,.6),58,AM)
    elif t<t2:c=fondo(m,t,(70,90,120),(26,34,54),0,BL);circ(c,620,560,310,(26,28,38));circ(c,620,560,190,(130,136,152));circ(c,620,560,60,(60,64,80));[linea(c,620+300*math.cos(z),560+300*math.sin(z),620+262*math.cos(z),560+262*math.sin(z),(60,64,80),1,14) for z in np.linspace(0,6.28,29)];caja(c,920,540,110,40,8,AM);[bruma(c,1060+((t*500+i*70)%700),560+((t*500+i*70)%700)*.18*math.sin(i*2.4),16+((t*500+i*70)%700)*.10,(190,230,255),.5*(1-((t*500+i*70)%700)/700)) for i in range(20)];rot(c,"se expande → se enfría",1290,280,A(1,.2),64,CI);termometro(c,1700,560,380,1-.6*R(1,.3,1,1),1)
    elif t<t3:
        c=fondo(m,t,(200,90,50),(80,28,40),0,AM,bloom=.7);k=R(2,.3,2,.8);r=np.random.default_rng(5);sopa(c,t,.25,60,8,1.4)
        for i in range(16):
            x=140+(i%6)*320+40*math.sin(t+i);y=230+(i//6)*290+30*math.cos(t*1.2+i);circ(c,x,y,74,AM,k,5,10);[bola(c,x+lerp(200,30,k)*math.cos(z+t*2+i),y+lerp(160,30,k)*math.sin(z+t*2+i),20,co,1,20) for z,co in((0,CO),(2.09,CI),(4.18,CO))]
        dato(c,"0,000001 s","nacen los protones",960,900,A(2,.1),80,BL)
    elif t<t4:
        c=fondo(m,t,(70,36,80),(20,10,34),40,AM);g=q(3,.72);k=R(3,.6,3,.74);u=t-g
        for i in range(84):
            f=i%14;l=i//14;s=1 if l<3 else -1;x=960-s*(170+f*52)*(1-k);y=250+(l%3)*190+40*math.sin(i*2.);
            if u<0:bola(c,x,y,17,CI if s>0 else CO,1,16)
        if u>0:resplandor(c,960,440,1100,BL,max(0,1-u*.9));[reventar(c,960,250+i*190,t,g,AM,500,30,i) for i in range(3)]
        bola(c,960 if u>0 else 230,440 if u>0 else 860,24 if u>0 else 17,CI,1,50);rot(c,"materia: 1.000.000.001",480,150,A(3,.45,3,.72),50,CI);rot(c,"antimateria: 1.000.000.000",1420,150,A(3,.28,3,.72),50,CO);rot(c,"sobró una",960,640,A(3,.85),76,CI,"ExtraBold")
    else:galas(m,t,1.05,a=.9);m.esfera(1380,600,190,0,rot=t*.1,T=t,L=(-.4,.2,.9));c=m.lienzo(.6);persona(c,620,960,2.4,AM);rot(c,"todo esto: lo que sobró",960,180,A(4,.3),68,CI)
def minutos(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3:
        h=1-.75*R(2,.2,2,.85);c=fondo(m,t,tuple(lerp(b,a,h) for a,b in zip((250,150,60),(50,50,90))),tuple(lerp(b,a,h) for a,b in zip((120,40,30),(14,14,34))),0,BL,bloom=.7);r=np.random.default_rng(6);k=R(1,.25,1,.8)
        for i in range(12):
            x=250+(i%4)*330+30*math.sin(t*2*h+i);y=300+(i//4)*230+26*math.cos(t*2.2*h+i);z=lerp(110,26,k if i%4==1 or i in(4,10,3) else 0);[bola(c,x+z*math.cos(j*1.57+t*h),y+z*math.sin(j*1.57+t*h),27,CO if j%2 else GR,1,14) for j in (range(4) if z<109 or i%4==1 or i in(4,10,3) else (1,))]
        s=(0,1)[t>=t1];reloj(c,1600,330,150,(1 if t<t1 else 1+180*R(1,0,1,1) if t<t2 else 180+1020*R(2,0,2,.8)),AM,1);texto(c,"1 segundo" if t<t1 else "%d min"%max(1,3*R(1,0,1,1)) if t<t2 else "%d min"%(3+17*R(2,0,2,.8)),1600,570,60,BL,1,"ExtraBold");dato(c,"10.000 millones °C","",700,130,A(0,.3,1,.1),64,AM);rot(c,"protones + neutrones = helio",700,960,A(1,.35,2,0),56,AM);rot(c,"horno apagado",1600,760,A(2,.65),52,CI)
    elif t<t4:
        c=fondo(m,t,(80,60,50),(30,20,24),0,AM);caja(c,560,90,800,900,16,(250,244,228),(226,214,190));texto(c,"MENÚ",960,220,96,(60,40,36),1,"ExtraBold",sombra=False);linea(c,660,260,1260,260,(150,120,90),1,4);[(texto(c,a_,650,380+i*100,58,(60,40,36),A(3,.1+.18*i),"Bold",0,sombra=False),texto(c,b,1090,380+i*100,58,(200,80,50),A(3,.1+.18*i),"ExtraBold",0,sombra=False)) for i,(a_,b) in enumerate((("Hidrógeno","75 %"),("Helio","25 %")))];[(texto(c,s,960,640+i*90,50,(150,136,130),A(3,.6+.1*i),"Bold",sombra=False),linea(c,760,622+i*90,1160,622+i*90,(200,80,50),A(3,.64+.1*i),7)) for i,s in enumerate(("Oxígeno","Hierro","Carbono"))]
    elif t<t5:
        m.cielo(90,8,.6,.4);galaxia(m,520,480,330,.5,.3+t*.05,.4);c=m.lienzo(.6);r=np.random.default_rng(5);[bruma(c,520+460*(r.random()-.5)*2,480+300*(r.random()-.5)*2,120,(80,120,200),.22) for i in range(12)]
        for i,(n,a_,b,co) in enumerate((("Hidrógeno","75 %","75 %",CI),("Helio","25 %","25 %",AM))):y=430+i*170;texto(c,n,1000,y,50,co,1,"Bold",0);texto(c,a_,1420,y,62,BL,1,"ExtraBold");texto(c,b,1680,y,62,BL,A(4,.5),"ExtraBold")
        texto(c,"teoría",1420,320,42,GR,1,"Bold");texto(c,"medido",1680,320,42,GR,A(4,.4),"Bold");rot(c,"¡la misma receta!",1400,800,A(4,.75),66,VE,"ExtraBold")
    else:c=fondo(m,t,(110,150,210),(50,70,130),0,BL);k=t-t5;[(lambda x,y,co:(poli(c,[(x+10*math.sin(j*.7+t*2+i),y+130+j*34) for j in range(9)],BL,.7,4),relleno(c,ruta([(x,y+130),(x-40,y+110,x-110,y+40,x-110,y-20),(x-110,y-160,x+110,y-160,x+110,y-20),(x+110,y+40,x+40,y+110,x,y+130)]),co,tuple(v*.6 for v in co),1,y-130,y+130),circ(c,x-44,y-60,18,BL,.6)))(480+i*320,480+(i%2)*90-k*10+16*math.sin(t*1.5+i),co) for i,co in enumerate((CO,AM,VE,VI))];rot(c,"helio: hecho en los primeros minutos",960,960,A(5,.3),60,AM)
def niebla(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        g=q(1,.62);k=sm(t,g,g+1.2);galas(m,t,1.,a=0) if 0 else None;c=fondo(m,t,tuple(lerp(a,b,k) for a,b in zip((255,190,110),(90,40,40))),tuple(lerp(a,b,k) for a,b in zip((210,110,60),(20,12,28))),0,BL,bloom=.7);r=np.random.default_rng(7);[bruma(c,(r.random()*2300+t*20)%2300-190,r.random()*1080,230+150*r.random(),(255,226,170),.42*(1-k)) for _ in range(34)];E=[(r.random()*1920,r.random()*1000) for _ in range(40)]
        for i,(x,y) in enumerate(E):
            P=(r.random()*1920,r.random()*1000);bola(c,x+(1-k)*30*math.sin(t*3+i),y+(1-k)*30*math.cos(t*4+i),11,CI,1,12)
            if k>0 and i%2:circ(c,x+34*math.cos(t*4+i)*0,y,34,CI,.6*k,3);bola(c,x,y,11,CO,k,10);bola(c,x+34*math.cos(t*4+i),y+34*math.sin(t*4+i),7,CI,k,8)
        for f in range(5):
            o=[(300+f*330+260*math.sin(j*2.7+f*1.9),540+330*math.sin(j*1.9+f)) for j in range(14)];u=(t*1.6+f*2)%12;j=int(u);p=[o[j-2],o[j-1],o[j],(lerp(o[j][0],o[j+1][0],u-j),lerp(o[j][1],o[j+1][1],u-j))] if j>1 else [o[0],(lerp(o[0][0],o[1][0],min(1,u)),lerp(o[0][1],o[1][1],min(1,u)))];poli(c,p,(255,255,200),.95*(1-k),7,14)
        [flujo(c,[(-100,150+i*190),(2020,150+i*190)],t*3,5,.4,(255,240,180),k,9,14,60) for i in range(5)]
        if t<t1 and t>q(0,.72):0
        rot(c,"niebla brillante",960,150,A(0,.2,1,.0),66,BL);dato(c,"380.000 años","la niebla se despeja",960,860,A(1,.12),84,AM)
    elif t<t3:c=espacio(m,t);k=(t-t2)*620;[(lambda z:linea(c,960+k*.35*math.cos(z),540+k*.35*math.sin(z),960+k*math.cos(z),540+k*math.sin(z),(255,226,160),.8,7,14))(i*.196) for i in range(32)];resplandor(c,960,540,500,(255,220,150),max(.2,1-k/2500));rot(c,"la luz queda libre",960,900,A(2,.1),66,AM)
    elif t<t4:
        c=noche_(m,t);casa(c,1250,960,2.6);linea(c,1180,540,1180,380,(170,176,196),1,8);[linea(c,1120-i*0,400+i*36,1240,400+i*36,(170,176,196),1,6) for i in range(3)];persona(c,620,1000,2.1,CI);[flujo(c,[(-60+i*150,-40),(420+i*150,1000)],t*1.4+i*.21,3,.35,(255,214,150),.9,8,14,40) for i in range(8)];dato(c,"13.800 millones de años","de viaje",620,250,A(3,.2),60,AM)
    else:c=espacio(m,t);cmb(c,960,520,700,t,1);rot(c,"la luz más antigua que se puede ver",960,980,A(4,.1),58,AM)
def noche_(m,t):paisaje(m,t,dia=0,ocaso=0,monte=.5,estrellas=1.);return m.lienzo(.6)
def paloma(c,x,y,e,t,a=1.,vuela=0.,co=(170,178,200)):
    c.save();c.translate(x,y);c.scale(e,e);b=8*math.sin(t*5) if not vuela else 0;relleno(c,ruta([(-120,10),(-80,-10),(-40,-50,30,-46),(60,-44,80,-20),(90,30,20,46),(-50,50,-120,10)]),co,tuple(v*.65 for v in co),a,-50,50);circ(c,72+b*.6,-52,30,(120,130,160),a);relleno(c,ruta([(50,-34),(96,-34),(90,-4),(50,0)]),(100,160,140),(90,110,150),a,-34,0);forma(c,[(98+b*.6,-58),(126+b*.6,-48),(98+b*.6,-42)],AM,None,a);circ(c,80+b*.6,-58,6,(200,60,40),a)
    if vuela:z=math.sin(t*16);relleno(c,ruta([(-40,-20),(-60,-60-90*z,-20,-120*z),(30,-60*z,40,-20)]),(200,206,224),(140,148,174),a,-130,130)
    else:relleno(c,ruta([(-70,0),(-20,-34,40,-20),(20,26,-70,14)]),(140,148,174),(110,118,146),a,-34,26);[linea(c,X,44,X,74,CO,a,6) for X in(-6,16)]
    c.restore()
def antena(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);[linea(c,X,330,X*.5,60,(110,116,136),a,20) for X in(-200,200)];linea(c,-230,330,230,330,(110,116,136),a,22);relleno(c,ruta([(-250,-60),(330,-330),(560,-300,600,40),(360,180),(-250,80)]),(196,202,216),(120,126,148),a,-330,180);relleno(c,ruta([(330,-330),(430,-160,400,40,360,180),(560,130,600,40),(600,-160,560,-300,330,-330)]),(40,44,60),(66,70,90),a,-330,180);caja(c,-420,-90,190,200,12,(150,156,176),(100,106,128),a);c.restore()
def palomas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2 or t4<=t<t5:
        if t>=t4:c=espacio(m,t);cmb(c,960,470,760,t,A(4,.4));antena(c,960,800,.7);rot(c,"¡era el Big Bang!",960,160,A(4,.5),84,AM,"ExtraBold")
        else:
            d=(int((t-t1)*.8)%2==0) if t>q(1,.75) else 1;paisaje(m,t,dia=float(d),nubes=.3,monte=.6,estrellas=1.);c=m.lienzo(.5);antena(c,900,700,1.05);[cientifico(c,300+i*150,1000,1.15,t+i,(BL,(200,210,230))[i],((70,50,40),(40,34,40))[i],1,0) for i in(0,1)];e=A(1,.4);P=[(1540+i*3.4,300+(10+14*math.sin(i*.9))*math.sin(i*1.7+t*40)) for i in range(100)];panel(c,1500,200,380,200,e);poli(c,P,CO,e,4,6);rot(c,"bzzzzzz",1690,450,e,46,CO);dato(c,"1964","Penzias y Wilson",330,250,A(1,.05),84,AM);rot(c,"por accidente",960,170,A(0,.4,1,0),66,AM)
    elif t<t3:
        c=fondo(m,t,(120,126,146),(50,54,70),0,BL);r=np.random.default_rng(3);[linea(c,960+280*math.cos(z),480+200*math.sin(z),960+1300*math.cos(z),480+900*math.sin(z),(80,86,106),.7,5) for z in np.linspace(0,6.28,17)];b=A(2,.35);relleno(c,ruta([(560,840),(600,960,960,980),(1320,960,1360,840),(1100,900,820,900,560,840)]),(150,110,70),(90,64,44),b,840,980);[linea(c,560+800*r.random(),870+50*r.random(),620+760*r.random(),890+50*r.random(),(180,136,90),b,5) for _ in range(40)];paloma(c,790,760,1.7,t,b);c.save();c.translate(1180,770);c.scale(-1,1);paloma(c,0,0,1.6,t+1,b,co=(210,206,214));c.restore();[(circ(c,(x:=200+1540*r.random()),(y:=180+400*r.random()),16+18*r.random(),BL,A(2,.7)),linea(c,x,y,x,y+40+50*r.random(),BL,A(2,.7),12)) for _ in range(16)];rot(c,"«material blanco»",960,140,A(2,.8),60,BL);rot(c,"cables: bien",330,140,A(2,.03,2,.4),52,VE)
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.3,monte=.6);c=m.lienzo(.4);antena(c,900,720,1.05);k=t-t3;[paloma(c,1300+k*150+i*130,300-k*40+i*60+20*math.sin(t*4+i),.9,t+i*.2,1,1) for i in(0,1)];cientifico(c,420,1010,1.4,t,BL,(70,50,40),1,.6+.3*math.sin(t*8));linea(c,480,870,560,700+30*math.sin(t*8),(150,110,70),1,12);e=A(3,.5);panel(c,1420,560,440,220,e);poli(c,[(1450+i*3.9,670+(16+24*math.sin(i*.9))*math.sin(i*1.7+t*40)) for i in range(100)],CO,e,5,8);rot(c,"y sigue ahí",1640,850,e,56,CO)
    else:
        c=fondo(m,t,(70,60,80),(24,20,36),0,AM);k=t<q(5,.72);caja(c,-10,880,1940,210,0,(110,76,58),(66,46,40))
        if k:[cientifico(c,560+i*280,1000,2.,t+i,(BL,CI,VE)[i],((60,50,46),(150,110,70),(40,34,40))[i],1,0) for i in range(3)];s=6*math.sin(t*50)*(t<q(5,.4));caja(c,1400+s,790,220,90,16,(200,50,50),(140,30,36));caja(c,1380+s,740,260,46,22,(220,70,66));circ(c,1510+s,835,28,BL);b=A(5,.48);caja(c,330,170,900,190,40,BL,(226,230,240),b);forma(c,[(640,350),(740,350),(620,450)],(226,230,240),None,b);texto(c,"Muchachos, se nos adelantaron",780,285,50,(30,34,50),b,"Bold",sombra=False)
        else:[cientifico(c,560+i*280,1000,2.2,t+i,(40,42,60),((70,50,40),(40,34,40))[i],1,.5) for i in(0,1)];circ(c,1380,480,170,AM,1,0,20);circ(c,1380,480,146,(224,170,70));circ(c,1380,480,146,(180,124,40),1,6);texto(c,"NOBEL",1380,500,66,(110,70,20),1,"ExtraBold",sombra=False);paloma(c,1380,800,1.1,t);rot(c,"1978",1380,250,1,54,AM)
def foto(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=espacio(m,t);caja(c,330,140,1260,740,10,(250,246,236),(230,224,210));caja(c,370,180,1180,580,4,(14,14,26));cmb(c,960,470,560,t,1);texto(c,"mi primera foto",960,845,56,(70,60,80),A(0,.4),"Bold",sombra=False)
    elif t<t2:c=fondo(m,t,(90,80,120),(30,26,50),0,AM);caja(c,-10,900,1940,190,0,(110,76,58),(66,46,40));persona(c,560,980,2.7,(150,110,170));circ(c,560,980-2.7*186,48,(234,234,240));dato(c,"80 años","hoy",560,250,1,80,AM);flecha(c,1060,560,820,560,BL,A(1,.35),14);caja(c,1200,700,420,200,30,(240,236,226),(200,196,190));[linea(c,1230+i*60,640,1230+i*60,760,(210,206,200),1,10) for i in range(7)];circ(c,1330,730,58,PIEL);c.drawArc(skia.Rect.MakeLTRB(1300,725,1324,742),10,160,False,pin((40,30,30),1,5));c.drawArc(skia.Rect.MakeLTRB(1336,725,1360,742),10,160,False,pin((40,30,30),1,5));caja(c,1380,700,210,110,40,CI,(70,140,200));dato(c,"19 horas","de nacido: la foto",1410,430,A(1,.5),80,CI)
    elif t<t3:c=espacio(m,t);c.save();c.translate(960,520);c.scale(1.25,1.25);cmb(c,0,0,760,t,1);c.restore();e=A(2,.35);circ(c,760,430,90,BL,e,6,10);circ(c,1180,560,90,BL,e,6,10);dato(c,"0,00001 °C","de diferencia, más o menos",960,930,A(2,.55),84,AM)
    else:
        k=R(3,.1,4,.45);galas(m,t,1,a=k) if t>=t4 or k>.4 else m.cielo(90,8,.6,.2);c=m.lienzo(.6);r=np.random.default_rng(8);C=[(960+x*900,540+y*480) for x,y,*_ in GX]
        for i in range(520):
            x,y=r.random()*1920,r.random()*1080;p=min(C,key=lambda z:math.hypot(z[0]-x,z[1]-y));u=min(1,k*1.15)*(.85+.1*r.random());bola(c,lerp(x,p[0],u),lerp(y,p[1],u*.98),5,(255,214,150),.85*(1-.7*k),10)
        rot(c,"la gravedad junta lo que ya estaba junto",960,130,A(3,.15,4,0),54,AM);rot(c,"las manchitas son galaxias",960,130,A(4,.2),60,AM);pin_(c,1482,250,A(4,.7),CO,.9);rot(c,"tú",1600,200,A(4,.75),56,CO)
def oscuridad(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        g=q(1,.62);u=t-g;c=fondo(m,t,(20,18,34),(3,3,8),0,VI,bloom=.9);r=np.random.default_rng(9);k=R(1,.05,1,.6);[(lambda x,y,s:bruma(c,lerp(x,960+60*math.cos(i),k*.8)+20*math.sin(t*.4+i),lerp(y,500+50*math.sin(i),k*.8),s*(1-.5*k),(70,60,110),.35*(1-sm(u,0,1.5))))(r.random()*1920,r.random()*1080,170+130*r.random()) for i in range(44)];dato(c,"100 millones de años","sin una sola estrella",960,250,A(0,.45,1,0),70,GR)
        if u>0:z=min(1,u*1.2);resplandor(c,960,500,900,(120,170,255),.8*z);bola(c,960,500,60*z,(220,236,255),1,140);[linea(c,960-L*math.cos(a_),500-L*math.sin(a_),960+L*math.cos(a_),500+L*math.sin(a_),(190,216,255),.8*z,5,16) for a_,L in((0,520*z),(1.57,340*z),(.785,200*z),(2.356,200*z))];rot(c,"la primera estrella",960,930,A(1,.85),68,CI)
    elif t<t3:
        g=q(2,.42);u=t-g;c=espacio(m,t,k=.35);
        if u<0:resplandor(c,820,540,640,(110,160,255),.8);circ(c,820,540,260+8*math.sin(t*3),(170,204,255),1,0,60);circ(c,820,540,190,(224,238,255),.6);bola(c,1400,540,17,AM,1,30);texto(c,"el Sol",1400,630,42,AM,1,"Bold");rot(c,"gigantes, azules, breves",960,960,A(2,.05),56,CI)
        else:resplandor(c,960,540,1200,BL,max(0,1-u*1.5));[reventar(c,960,540,t,g+i*.12,co,900,60,i) for i,co in enumerate((CI,AM,CO))];[(bola(c,960+min(1,u*.8)*d*math.cos(z),540+min(1,u*.8)*d*.62*math.sin(z),62,co,1,40),texto(c,s,960+min(1,u*.8)*d*math.cos(z),556+min(1,u*.8)*d*.62*math.sin(z),50,(20,20,34),1,"ExtraBold",sombra=False)) for z,d,s,co in((3.6,620,"C",GR),(5.6,560,"O",CI),(1.57,480,"Fe",CO),(.4,680,"C",GR),(2.6,640,"O",CI))];rot(c,"carbono · oxígeno · hierro",960,1000,A(2,.7),56,AM)
    elif t<t4:
        galas(m,t,1.1,cx=1200,a=.8,e=.6);c=m.lienzo(.6);c.save();c.translate(480,620);forma(c,[(-330,110),(330,60),(300,150),(-280,210)],(190,170,220),(110,96,150));[forma(c,[(60+X*1.0+58*math.cos(k*PI/3+PI/6),-150+Y+58*math.sin(k*PI/3+PI/6)) for k in range(6)],(250,206,90),(214,150,50)) for X,Y in [(100*a_+50*b,87*b) for a_ in range(-2,3) for b in range(-2,3) if abs(a_+b)<=2 and (a_,b)!=(0,0)]];linea(c,60,-150,250,-190,(60,64,80),1,8);c.restore();rot(c,"telescopio James Webb",480,930,A(3,.1),50,AM);flecha(c,900,480,1660,480,CI,A(3,.5),16);rot(c,"más lejos = más atrás",1300,300,A(3,.6),64,CI)
    else:
        c=espacio(m,t,k=.5);x,y=960,500;c.save();p=skia.Path();p.addCircle(x,y,330);c.clipPath(p,True);circ(c,x,y,330,(14,10,22));r=np.random.default_rng(4);[bola(c,x+(r.random()-.5)*640,y+(r.random()-.5)*640,3+7*r.random(),((255,190,120),CI,(255,120,90))[i%3],.8,14) for i in range(60)];resplandor(c,x,y,130,(255,90,60),1);bola(c,x,y,26,(255,150,110),1,50);c.restore();circ(c,x,y,330,BL,1,10);dato(c,"300 millones de años","tenía el universo",960,930,A(4,.2),70,AM);rot(c,"¿tan brillantes?",1540,300,A(4,.65),56,CO)
MES=("ENE","FEB","MAR","ABR","MAY","JUN","JUL","AGO","SEP","OCT","NOV","DIC")
def calendario(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t4:
        c=fondo(m,t,(50,50,100),(14,14,36),50,CI);k=(0 if t<t1 else 1);X=lambda i:255+(i%4)*470;Y=lambda i:230+(i//4)*290;act=-1 if t<t1 else 0 if t<t2 else min(8,int(1+8*R(2,0,2,.6))) if t<t3 else 11
        for i,n in enumerate(MES):
            v=1 if i==act else 0;h=.25 if act>=0 and i>act else 1;a=A(0,.35+.03*i) if t<t1 else 1;caja(c,X(i)-205,Y(i)-120,410,240,20,(110,100,190) if v else (46,48,86),(60,56,120) if v else (28,30,58),a);texto(c,n,X(i)-120,Y(i)-54,46,AM if v else BL,a*(.5+.5*h),"ExtraBold");[circ(c,X(i)-150+(j%10)*33,Y(i)-10+(j//10)*36,6,CI,a*(.2+.5*h)) for j in range(30)]
        if t1<=t<t2:reventar(c,X(0)-150,Y(0)-10,t,t1+.4,AM,200);bola(c,X(0)-150,Y(0)-10,16,BL,1,50);[bola(c,X(0)-150+j*33,Y(0)-10,10,CI,A(1,.6+.05*j),30) for j in(3,4,5)];rot(c,"Big Bang: 1 de enero, 0:00",960,1010,A(1,.1),54,AM)
        elif t2<=t<t3:bola(c,X(8)-150,Y(8)-10,20,AM,A(2,.5),40);bola(c,X(8)-90,Y(8)-10,13,CI,A(2,.6),30);rot(c,"Sol y Tierra: septiembre",960,1010,A(2,.5),54,AM)
        elif t>=t3:
            circ(c,X(11)-150+4*33,Y(11)-10+72,17,VE,A(3,.1),5);circ(c,X(11)-150+9*33,Y(11)-10+72,17,CO,A(3,.5),5);dino(c,620,900,1.6,t,A(3,.05));rot(c,"25: llegan · 30: se van",960,1010,A(3,.3),54,VE)
    elif t<t5:c=fondo(m,t,(50,40,90),(12,10,30),60,AM);dato(c,"31 de diciembre","",960,150,1,60,CI);reloj(c,960,540,270,0,AM,1);z=lambda u:-PI/2+2*PI*u;linea(c,960,540,960+200*math.cos(z(48/60)),540+200*math.sin(z(48/60)),BL,1,12);linea(c,960,540,960+130*math.cos(z(11.8/12)),540+130*math.sin(z(11.8/12)),BL,1,18);c.drawArc(skia.Rect.MakeLTRB(710,290,1210,790),198,72,True,pin(CO,.35*A(4,.6)));[persona(c,380+i*150,960,1.5,(CO,AM)[i]) for i in(0,1)];[(forma(c,[(1500+s*70-34,560),(1500+s*70+34,560),(1500+s*70+8,660),(1500+s*70-8,660)],(250,220,140),(230,180,90)),linea(c,1500+s*70,660,1500+s*70,760,BL,.8,6),linea(c,1500+s*70-30,760,1500+s*70+30,760,BL,.8,6)) for s in(-1,1)];rot(c,"faltan 12 minutos",960,930,A(4,.6),64,CO)
    else:
        c=fondo(m,t,(60,40,70),(16,10,28),40,AM);s=12*(1-R(5,0,5,.95));texto(c,"23:59:%02d"%min(59,int(60-s)),960,300,170,AM,1,"ExtraBold");rot(c,"los últimos 12 segundos",960,410,A(5,.7),56,BL)
        caja(c,-10,900,1940,190,0,(60,46,66),(34,26,44));forma(c,[(130,900),(330,600),(530,900)],(230,190,120),(170,130,80),A(5,.02));e=A(5,.14);[caja(c,650+i*62,680,34,220,4,(226,220,210),(170,164,160),e) for i in range(5)];forma(c,[(630,680),(790,590),(950,680)],(226,220,210),(180,174,170),e);persona(c,1160,910,1.3,(150,110,170),A(5,.25));persona(c,1290,910,1.3,(110,130,160),A(5,.28));e=A(5,.4);caja(c,1470,800,300,100,14,(250,200,210),(220,140,160),e);caja(c,1510,730,220,76,12,BL,(230,220,230),e);[(caja(c,1550+i*60,680,14,52,4,CI,None,e),bola(c,1557+i*60,664+3*math.sin(t*9+i),10,AM,e,26)) for i in range(3)]
def dino(c,x,y,e,t,a=1.):
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);co=(110,170,110);relleno(c,ruta([(-230,-40),(-150,-100,-90,-120),(0,-160,70,-110),(110,-150,120,-250),(130,-290,190,-280),(214,-262,196,-246),(160,-240,160,-200),(150,-90,90,-30),(-60,-10,-120,-50),(-180,-60,-230,-40)]),co,(60,110,80),a,-290,0);[caja(c,X,-60,30,62+3*math.sin(t*4+X),10,(80,136,92),None,a) for X in(-90,-40,20,60)];circ(c,166,-268,5,(20,24,20),a);c.restore()
def mol(c,x,y,e,a,t):
    c.save();c.translate(x,y);c.rotate(8*math.sin(t));c.scale(e,e);[bola(c,s*105,78,62,CI,a,30) for s in(-1,1)];bola(c,0,0,100,CO,a,30);texto(c,"O",0,24,72,BL,a,"ExtraBold");[texto(c,"H",s*108,98,54,(20,30,50),a,"ExtraBold",sombra=False) for s in(-1,1)];c.restore()
def vaso(c,x,y,e,a=1.,t=0):
    c.save();c.translate(x,y);c.scale(e,e);P=ruta([(-130,-360),(-100,0),(100,0),(130,-360)]);relleno(c,P,(200,226,244),(150,190,220),.25*a,-360,0);c.save();c.clipPath(P,True);caja(c,-140,-290+4*math.sin(t*2),280,300,0,(120,200,244),(50,120,200),.85*a);c.restore();c.drawPath(P,pin(BL,.75*a,6));c.restore()
def vaso_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(60,90,130),(18,28,56),0,CI);k=R(1,0,1,.25);caja(c,-10,900,1940,190,0,(120,84,62),(76,54,44));vaso(c,lerp(960,430,k),900,1.8,1,t)
        if t>=t1:circ(c,1280,500,330*k,(16,26,60),1);circ(c,1280,500,330*k,CI,1,6,10);[linea(c,540,560+s*60,1280-300*k*.9,500+s*180*k,CI,.5*k,3) for s in(-1,1)];mol(c,1280,470,1.4*k,k,t);rot(c,"oxígeno: de una estrella",1280,130,A(1,.4),50,CO);rot(c,"hidrógeno: NO",1280,900,A(1,.75),62,CI)
    elif t<t3:
        k=R(2,0,2,.5);galas(m,t,.3+.7*k,a=.5*k);c=m.lienzo(.7);resplandor(c,300,540,420,(255,220,160),1-.3*k);bola(c,300,540,30,BL,1,60);x=300+1240*k;linea(c,300,540,x,540,CI,.6,4,8,[18,14]);bola(c,x,540-60*math.sin(k*PI*3)*(1-k),44,CI,1,50);texto(c,"H",x,558-60*math.sin(k*PI*3)*(1-k),50,(20,30,50),1,"ExtraBold",sombra=False);vaso(c,1540,900,1.7,A(2,.6),t);rot(c,"Big Bang",300,800,1,54,AM);rot(c,"nadie lo volvió a fabricar",960,220,A(2,.3),58,CI)
    elif t<t4:
        c=fondo(m,t,(40,50,90),(12,14,34),40,CI);r=np.random.default_rng(3);persona(c,560,1000,4.2,(60,80,130));N=0
        [caja(c,1090+(i%5)*130,330+(i//5)*170,104,130,22,CI if i<6 else (70,74,100),(70,140,200) if i<6 else (44,46,70),A(3,.25+.04*i)) for i in range(10)];[texto(c,"H",1142+(i%5)*130,415+(i//5)*170,60,(16,26,50),A(3,.25+.04*i),"ExtraBold",sombra=False) for i in range(6)];rot(c,"6 de cada 10 átomos",1400,780,A(3,.4),62,CI)
    elif t<t5:c=fondo(m,t,(90,70,110),(28,20,44),40,AM);caja(c,-10,880,1940,210,0,(110,76,58),(66,46,40));caja(c,560,640,800,250,24,(250,214,190),(220,150,140));caja(c,680,450,560,200,24,BL,(236,220,226));[(caja(c,730+i*58,360,16,90,5,(CI,VE,CO)[i%3]),bola(c,738+i*58,340+3*math.sin(t*9+i),11,AM,1,28)) for i in range(9)];texto(c,"13.800.000.000",960,575,64,(190,70,90),A(4,.45),"ExtraBold",sombra=False);rot(c,"la edad de la mitad de tus átomos",960,150,A(4,.6),58,AM)
    else:c=fondo(m,t,(110,90,130),(40,30,60),0,AM);caja(c,660,120,600,820,300,(214,178,104),(150,112,56));caja(c,690,150,540,760,270,(170,200,226),(110,140,176));c.save();p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(690,150,540,760),270,270);c.clipPath(p,True);persona(c,960,1130,4.2,AM);c.restore();[poli(c,[(x-18,y),(x,y-18),(x+18,y),(x,y+18),(x-18,y)],BL,.5+.5*math.sin(t*5+x),6,14) for x,y in((590,300),(1330,260),(1360,700),(560,720))]
from importlib import util as _u
def _horm(c,x,y,e,t):
    c.save();c.translate(x,y);c.scale(e,e);[poli(c,[(X,0),(X+14*math.sin(t*14+i*2+s),-20),(X+22*math.sin(t*14+i*2+s),34)],(90,30,24),1,6) for i,X in enumerate((-16,2,20)) for s in(0,3)];c.drawOval(skia.Rect.MakeLTRB(-84,-34,-18,18),pin((170,60,40)));c.drawOval(skia.Rect.MakeLTRB(-24,-22,24,12),pin((190,74,50)));circ(c,44,-14,23,(170,60,40));circ(c,52,-20,5,BL);poli(c,[(54,-32),(70,-54),(88,-52)],(120,40,30),1,4);c.restore()
def tamano(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2 or t>=t4:
        f=t>=t4;galas(m,t,1.6 if f else 1,a=.25 if not f else .7);c=m.lienzo(.6);k=R(1,0,1,.4);r1=130;r2=lerp(130,420,k) if not f else lerp(420,300,R(4,0,4,.4));circ(c,960,540,r2,CI,.10+.05*k);circ(c,960,540,r2,CI,1,7,14);bola(c,960,540,9,BL,1,30);texto(c,"tú",960,510,36,BL,1,"Bold")
        if not f:circ(c,960,540,r1,AM,1,5,8,[16,12]);dato(c,"13.800","millones de años luz: no",380,300,A(0,.5),64,AM);dato(c,"46.000","millones: sí",1580,300,A(1,.35),80,CI)
        else:rot(c,"lo que alcanzamos a ver",960,700,A(4,.05),50,CI);[flecha(c,960+math.cos(z)*380,540+math.sin(z)*360,960+math.cos(z)*560,540+math.sin(z)*480,BL,A(4,.4)*(.6+.4*math.sin(t*3)),11) for z in np.arange(.4,6.4,.785)];rot(c,"¿infinito?",1560,180,A(4,.8),72,AM,"ExtraBold")
    elif t<t3:
        c=fondo(m,t,(90,110,140),(34,42,66),0,BL);k=R(2,.25,2,.8);x0=lerp(700,170,k);x1=lerp(1220,1750,k);u=k*.93+.02;X=lerp(x0+60,x1-60,.12+.8*k);h=lerp(70,34,k);caja(c,x0,600-h/2,x1-x0,h,16,(230,100,90),(170,60,60));[linea(c,lerp(x0,x1,i/10),600-h/2,lerp(x0,x1,i/10),600+h/2,(130,40,46),.7,5) for i in range(1,10)];[(circ(c,x,600,64,PIEL),caja(c,x-50 if s<0 else x-190+140,560,0,0,0,BL),caja(c,x-300 if s<0 else x+30,556,270,88,40,(80,110,190),(50,70,140))) for s,x in((-1,x0-30),(1,x1+30))];pin_(c,lerp(x0,x1,.12),500-h/2,1,AM,.7);_horm(c,X,560-h/2,1.1,t);a=A(2,.7);linea(c,lerp(x0,x1,.12),760,X,760,CI,a,6);rot(c,"mucho más de lo que caminó",960,840,a,56,CI)
    else:c=fondo(m,t,(40,40,90),(10,10,30),60,AM);foton(c,960,540,t) if 0 else flujo(c,[(200,540),(1720,540)],t,4,.35,(255,230,150),1,22,30,200);_horm(c,960,430,1.8,t);rot(c,"la luz es la hormiga",960,800,A(3,.1),72,AM)
def antes(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=espacio(m,t);resplandor(c,1300,540,500,(255,220,160),.9);bola(c,1300,540,24,BL,1,60);persona(c,420,980,2.4,CI);caja(c,-10,0,900*0+10,0,0,BL);texto(c,"?",860,640,300,AM,R(0,.1,0,.3),"ExtraBold");rot(c,"no se sabe",960,930,A(0,.75),76,CO,"ExtraBold")
    elif t<t2:
        c=fondo(m,t,(40,40,80),(12,12,30),40,CI);[(caja(c,x-190,220,380,480,16,co,tuple(v*.5 for v in co)),caja(c,x-190,220,40,480,10,tuple(v*.6 for v in co)),[texto(c,s,x+16,400+i*70,46,BL,1,"ExtraBold",sombra=False) for i,s in enumerate(L)]) for x,co,L in((480,(80,110,200),("LO","GRANDE")),(1440,(190,80,90),("LO","PEQUEÑO")))] if t>q(1,.5) else (texto(c,"0,0000000000000000",960,430,92,CI,1,"ExtraBold"),texto(c,"000000000000000000",960,540,92,CI,1,"ExtraBold"),texto(c,"0000000001 segundos",960,650,92,CI,1,"ExtraBold"),rot(c,"más atrás, las ecuaciones se rompen",960,900,A(1,.3),58,CO));a=A(1,.55);resplandor(c,960,460,260,AM,a);rayo(c,690,460,1230,460,8,int(t*8),a,1,2);rot(c,"hacen falta los dos a la vez",960,900,A(1,.78),58,AM)
    elif t<t3:
        paisaje(m,t,dia=0,aurora=.8,monte=0,estrellas=1.);c=m.lienzo(.6);relleno(c,ruta([(-10,1090),(-10,900),(500,760,960,750),(1420,760,1930,900),(1930,1090)]),(236,244,252),(160,184,220),1,750,1090);linea(c,960,760,960,470,(150,110,80),1,16);caja(c,800,440,320,90,10,(180,130,84),(130,90,60));texto(c,"POLO NORTE",960,500,42,BL,1,"ExtraBold");persona(c,700,860,1.7,CO,1,.6);b=A(2,.55);caja(c,280,310,470,130,30,BL,(226,230,240),b);forma(c,[(600,435),(660,435),(680,500)],(226,230,240),None,b);texto(c,"¿Por dónde al norte?",515,392,42,(30,34,50),b,"Bold",sombra=False);rot(c,"si el tiempo empezó ahí, no hay «antes»",960,180,A(2,.2),50,AM)
    elif t<t4:
        c=espacio(m,t,k=.5)
        if t<q(3,.58):u=(t-t3)/(q(3,.58)-t3);k=abs(1-2*u);P=lambda s:[(960+s*(40+420*abs(z)**.6),540+z*0) for z in(0,)];[poli(c,[(960+z*760,540+s*(16+330*abs(z)**.75)) for z in np.linspace(-1,1,81)],CI,.9,7,12) for s in(-1,1)];[c.drawOval(skia.Rect.MakeLTRB(960+z*760-(8+40*abs(z)),540-(16+330*abs(z)**.75),960+z*760+(8+40*abs(z)),540+(16+330*abs(z)**.75)),pin(CI,.35,3)) for z in np.linspace(-1,1,15)];z=-1+2*u;c.drawOval(skia.Rect.MakeLTRB(960+z*760-(8+40*abs(z)),540-(16+330*abs(z)**.75),960+z*760+(8+40*abs(z)),540+(16+330*abs(z)**.75)),pin(AM,1,9,16));rot(c,"¿un rebote?",960,970,A(3,.15),66,AM)
        else:[(lambda x,y,r,co,i:(circ(c,x,y,r,co,.14),circ(c,x,y,r,co,.9,6,12),c.drawArc(skia.Rect.MakeLTRB(x-r*.8,y-r*.8,x+r*.8,y+r*.8),200,50,False,pin(BL,.7,8)),[bola(c,x+r*.6*math.cos(j*2.4)*math.sqrt(j/9),y+r*.6*math.sin(j*2.4)*math.sqrt(j/9),4,BL,.9,8) for j in range(9)]))(x+14*math.sin(t+i),y+12*math.cos(t*.8+i),r,co,i) for i,(x,y,r,co) in enumerate(((960,520,190,AM),(480,360,140,CI),(1450,330,150,VI),(420,780,170,VE),(1480,760,190,CO),(960,200,80,CI),(830,850,90,VI)))];rot(c,"¿una burbuja entre muchas?",960,990,1,62,AM)
    else:c=fondo(m,t,(50,46,80),(14,12,30),40,AM);[ficha(c,480+i*480,500,420,400,s,"",1,co,(lambda s2,co: (lambda c:texto(c,s2,0,20,150,co,1,"ExtraBold")))("idea" if 0 else "?",co)) for i,(s,co) in enumerate((("sin «antes»",CI),("un rebote",AM),("burbujas",VI)))];rot(c,"pruebas: ninguna, por ahora",960,870,A(4,.35),66,CO)
def cierre(m,t,q):
    galas(m,t,1,a=.55);c=m.lienzo(.6);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):galas(m,3,1.05);c=m.lienzo(.9);resplandor(c,1340,560,700,(255,210,130),1);[(lambda z:linea(c,1340+120*math.cos(z),560+120*math.sin(z),1340+(420+160*math.sin(i*2.3))*math.cos(z),560+(420+160*math.sin(i*2.3))*math.sin(z),(255,226,160),.7,8,18))(i*.224) for i in range(28)];bola(c,1340,560,90,BL,1,160);return c
