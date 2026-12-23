"""Animación de cada escena. f(m,t,q): m=motor, t=segundos en la escena, q=tiempos de las frases."""
import math,numpy as np,skia
from motor import W,H
from dibujo import *
from comunes import *
from piezas import *
import guion as G
pi=math.pi
def fmt(v):return f"{v:,.0f}".replace(",",".")
class Q:
    def __init__(s,ini,fin,dur):s.i,s.f,s.d=ini,fin,dur
    def __call__(s,n,x=0.):return s.i[n]+(s.f[n]-s.i[n])*x

def gancho(m,t,q):
    k=sm(t,0,q.d);tt=q.f[6]+.15
    m.bh(lerp(58,19,k**.8),lerp(4,9,k),20+t*.8,t,fov=.40,off=(0,.0),brillo=.62)
    c=m.lienzo(.5,1-.35*sm(t,tt-.3,tt+.6))
    y=lerp(840,690,sm(t,q(3),q(6)));astronauta(c,960+14*math.sin(t*.5),y,lerp(.95,.42,sm(t,0,q(6))),1,8*math.sin(t*.4),a=ap(t,1.2,tt,1.))
    for i,s in enumerate(("¿Qué verías?","¿Qué sentirías?","¿Dolería?")):subir(c,s,(430,960,1490)[i],250,t,q(4,(0,.4,.75)[i]),q(5),z=58,p="Bold",co=(CI,AM,CO)[i])
    a=sm(t,tt,tt+.8);velo(c,a*.45)
    texto(c,"¿Qué pasaría si cayeras",960,500+20*(1-a),92,BL,a,"ExtraBold");texto(c,"en un agujero negro?",960,612+20*(1-a),92,AM,a,"ExtraBold")
    linea(c,960-260*a,668,960+260*a,668,AM,a,4,8)

def escape(m,t,q):
    m.cielo(200+t*.4,14,.6,.8);t4,t5=q(4)-.3,q(5)-.3
    k4=sm(t,t4,t4+1.2);k5=sm(t,t5,t5+1.2);ap8=sm(t,q(7,.75),q(8))
    # Radio de la Tierra comprimida (km): escala logarítmica
    e=sm(t,q(5,.55),q(7,.72));Rk=6371*(8.87e-6/6371)**e;ve=min(11.186*math.sqrt(6371/Rk),299792)
    x=lerp(lerp(960,560,k4),960,k5);y=lerp(lerp(1010,520,k4),520,k5);R=lerp(lerp(420,235,k4),330,k5)*lerp(1,.055,e)
    if ap8<1:m.esfera(x,y,max(R,2),0,rot=.30+t*.006,T=t,alfa=1-ap8)
    s=ap(t,t4+.5,t5+.4,.9)
    if s>0:m.esfera(1360,520,235,1,T=t,alfa=s,rot=t*.004,luz=.9)
    if ap8>0:m.bh(lerp(60,24,sm(t,q(8),q.d)),10,30+t,t,fov=.42,off=(0,.037),disco=0.,skyk=.85) if ap8>=1 else None
    c=m.lienzo(.45)
    capitulo(c,1,"¿Qué es un agujero negro?",t)
    # lanzamientos
    al=1-sm(t,t4-.5,t4)
    def tiro(t0,h,dur,dx,esc=False,co=AM):
        u=(t-t0)/dur
        if u<0 or al<=0:return
        f=lambda v:(960+dx*v,592-(h*v*(1.6-.6*min(v,1)) if esc else 4*h*v*(1-v)))
        n=np.linspace(max(0,(0 if esc else 0)),min(u,1.6 if esc else 1),60);a=al*(1-sm(t,t0+dur+1.2,t0+dur+2.2) if not esc else 1)
        poli(c,[f(v) for v in n],co,a*.55,4,8);X,Y=f(min(u,1.6 if esc else 1))
        if Y>-40:circ(c,X,Y,13,BL,a,glow=14)
    tiro(q(0,.38),150,3.6,-210);tiro(q(1,.05),330,3.4,-330,co=CI);tiro(q(2,.12),900,3.4,300,True,VE)
    texto(c,"11 km/s",1440,240,76,VE,ap(t,q(2,.2),t4,.6),"ExtraBold");texto(c,"y ya no regresa",1440,292,34,BL,ap(t,q(2,.6),t4,.6),"Medium")
    subir(c,"Velocidad de escape",480,250,t,q(3,.05),t4,z=54,p="Bold",co=AM);subir(c,"el “boleto” para salir de un mundo",480,304,t,q(3,.45),t4,z=32,p="Medium")
    for i,(X,n,v) in enumerate(((560,"Tierra",11.2),(1360,"Sol",618))):
        t0=q(4,(.05,.55)[i]);a=ap(t,t0,t5+.3);g=sm(t,t0,t0+1.4);texto(c,n,X,850,42,GR,a,"Bold");texto(c,(f"{v*g:.1f}".replace(".",",") if i==0 else fmt(v*g))+" km/s",X,920,68,(CI,AM)[i],a,"ExtraBold")
    # compresión
    a=ap(t,q(5,.4),q(8,.9),.7)
    if a>0:
        r=f"{fmt(Rk)} km" if Rk>=1 else f"{fmt(Rk*1000)} m" if Rk>=.001 else f"{Rk*1e6:.0f} mm";full=ve>=299000
        texto(c,"radio",330,470,32,GR,a,"Medium");texto(c,r,330,540,64,BL,a,"ExtraBold");texto(c,"velocidad de escape",1580,470,32,GR,a,"Medium");texto(c,("300.000" if full else fmt(ve))+" km/s",1580,540,64,CO if full else AM,a,"ExtraBold")
        for i in range(8):
            z=i*pi/4+.4;p=26*((t*1.2)%1);b=a*(1-sm(t,q(7,.5),q(7,.7)))*(1-(t*1.2)%1);r0=R+120-p;flecha(c,960+math.cos(z)*r0,520+math.sin(z)*r0,960+math.cos(z)*(r0-52),520+math.sin(z)*(r0-52),CI,b,6)
        texto(c,"misma masa, mucho más pequeña",960,930,38,BL,ap(t,q(6),q(7,.4)),"Medium")
        texto(c,"= velocidad de la luz",1580,600,36,CO,ap(t,q(8,.05),q(8,.9)),"Bold")
    # rayos que no salen
    b=ap(t,q(9,.05),q(10,.35),.7)
    if b>0:
        for i in range(14):
            z=i*2*pi/14+.2;u=((t*.55+i*.37)%1);r=lambda v:62+86*4*v*(1-v);vs=np.linspace(max(0,u-.22),u,14);A=lambda v:z+.9*v
            poli(c,[(960+math.cos(A(v))*r(v),520+math.sin(A(v))*r(v)) for v in vs],AM,b*.95*math.sin(pi*u)**.4,4,7)
    subir(c,"No es un hueco.",960,860,t,q(10,.12),q.d-.3,z=52,p="Bold");subir(c,"Es un lugar del que no se puede salir.",960,930,t,q(10,.42),q.d-.3,z=44,co=AM)

PL=[(150,5,.24,(.62,.55,.50),(.35,.30,.28)),(235,9,.62,(.95,.78,.5),(.75,.5,.3)),(345,11,1.0,None,None),(455,8,1.88,(.9,.42,.25),(.55,.22,.14)),(665,30,4.2,(.93,.8,.62),(.62,.42,.28)),(890,25,7.5,(.93,.84,.62),(.7,.58,.38))]
def aspiradora(m,t,q):
    tc=q(1,.52);k=sm(t,tc,tc+1.2);z=sm(t,q(5,.15),q(5,.95));cx,cy=960,500;os=1-z
    if z>.02:m.bh(lerp(420,16,sm(t,q(5,.1),q(5,1))**.35),12,40+t*.5,t,disco=0.,off=(0,(540-cy)/540),fov=.42,skyk=.9)
    else:m.cielo(40+t*.5,12,.42,.75)
    P=[]
    for i,(r,R,T,A,B) in enumerate(PL):
        th=i*1.9+t*1.15/T**.75;s=1+z*7;P.append((cx+r*s*math.cos(th),cy+r*s*.40*math.sin(th),R,i,A,B,th))
    luz=lerp(1.15,.24,k)
    def pl(front):
        for X,Y,R,i,A,B,th in P:
            if (math.sin(th)>0)==front and os>.05 and -200<X<W+200:
                L=(cx-X,-(cy-Y)*2.2,120)
                m.esfera(X,Y,R*1.25*(1+.18*math.sin(th)),0 if i==2 else 2,rot=t*.03,L=L,A=A or (1,1,1),B=B or (1,1,1),luz=luz,alfa=os)
    pl(False)
    if k<1:m.esfera(cx,cy,64*(1-k*.5),1,T=t,alfa=1-k,luz=1.)
    pl(True);c=m.lienzo(.5);capitulo(c,2,"El mito de la aspiradora",t)
    for i,(r,*_) in enumerate(PL):
        s=1+z*7;a=.33*os*(1 if i!=2 else 1.6);c.drawOval(skia.Rect.MakeLTRB(cx-r*s,cy-r*s*.4,cx+r*s,cy+r*s*.4),pin(CI if i==2 else GR,a,2 if i!=2 else 3))
    b=k*(1-sm(t,q(5,.1),q(5,.25)));circ(c,cx,cy,9,(0,0,0),b);circ(c,cx,cy,10,AM,b,2.5,8)
    X,Y=P[2][:2];a=ap(t,q(2,.1),q(5));circ(c,X,Y,30,CI,a,2.5,6);texto(c,"Tierra",X,Y-44,30,CI,a,"Bold")
    subir(c,"Misma masa, misma órbita",960,150,t,q(3,.12),q(4,.95),z=54,p="Bold",co=VE);subir(c,"(pero a oscuras y con muchísimo frío)",960,206,t,q(3,.5),q(4,.95),z=32,p="Medium",co=GR)
    a=ap(t,q(0,.45),q(1,.3));texto(c,"No son aspiradoras",960,150,60,BL,a,"ExtraBold")
    subir(c,"Lo raro ocurre solo muy cerca",960,150,t,q(5,.6),q.d-.3,z=50,p="Bold",co=AM)

def anatomia(m,t,q):
    el=lerp(lerp(lerp(24,14,sm(t,0,q(1))),3.2,sm(t,q(1,.7),q(2,.2))),16,sm(t,q(5)-.5,q(5)+2.5));D=lerp(lerp(34,25,sm(t,0,q(1))),21,sm(t,q(5)-.5,q(6)))
    m.bh(D,el,30+t*.7,t,fov=.42);c=m.lienzo(.5);capitulo(c,3,"Anatomía de un monstruo",t)
    R=540/.42*2.6/D  # radio aparente de la sombra
    etiqueta(c,"Disco de acreción",1370,560,1230,860,t,q(1,.12),q(2),AM,sub="gas girando a millones de grados")
    etiqueta(c,"La parte de atrás del disco",960,540-R*1.55,1170,190,t,q(2,.1),q(4),CI,sub="la luz se curva por encima")
    # recuadro: camino de la luz visto de costado
    a=ap(t,q(3,.05),q(5),.8)
    if a>0:
        panel(c,70,640,760,360,a,op=.88);ox,oy=430,850;texto(c,"Visto de costado",110,694,28,GR,a,"Bold","l")
        linea(c,ox-250,oy,ox-62,oy,AM,a,9,8);linea(c,ox+62,oy,ox+160,oy,AM,a*.8,9,8);circ(c,ox,oy,38,(0,0,0),a);circ(c,ox,oy,39,BL,a*.7,2)
        k=sm(t,q(3,.2),q(3,.9))
        P=[]
        for s in np.linspace(0,1,80):
            b=[(1-s)**3,3*s*(1-s)**2,3*s*s*(1-s),s**3];P.append((sum(u*v for u,v in zip(b,(ox-185,ox-95,ox+40,ox+288))),sum(u*v for u,v in zip(b,(oy-4,oy-135,oy-105,oy-8)))))
        n=max(2,int(len(P)*k));poli(c,P[:n],CI,a,4,8);circ(c,*P[n-1],7,BL,a,glow=10)
        texto(c,"tu ojo",ox+305,oy+44,24,BL,a,"Bold");circ(c,ox+305,oy-6,13,BL,a,3);circ(c,ox+305,oy-6,5,CI,a);texto(c,"atrás del disco",ox-190,oy+48,24,AM,a,"Medium")
    etiqueta(c,"La sombra",960+R*.35,540-R*.35,1290,170,t,q(5,.15),q(6,.7),BL,sub="de aquí no nos llega luz")
    b=ap(t,q(6,.55),q.d-.3);circ(c,960,540,R/2.6*1.02,CO,b,4,10,dash=(14,12))
    etiqueta(c,"Horizonte de sucesos",960-R*.28,540-R*.28,620,170,t,q(6,.6),q.d-.3,CO,sub="el punto de no retorno")

def espagueti(m,t,q):
    k=sm(t,q(0),q(7));D=lerp(26,9.5,sm(t,0,q.d)**1.1)
    m.bh(D,8,70+t*.6,t,disco=0.,off=(0,-1.02),fov=.55,skyk=.9);c=m.lienzo(.4);capitulo(c,4,"Te conviertes en espagueti",t)
    d=sm(t,q(3),q(7));s=1+.10*sm(t,q(3),q(4))+.55*sm(t,q(5,.0),q(5,.28))+1.15*sm(t,q(5,.3),q(5,.95))+2.6*sm(t,q(6,.4),q(7,.55))
    e=lerp(1.45,1.0,sm(t,q(5),q(6)));e*=lerp(1,.62,sm(t,q(6,.4),q(7,.5)));y=lerp(-260,395,sm(t,.3,q(0,.7)));fin=sm(t,q(7,.55),q(7,1.0))
    fl=1-sm(t,q(2),q(3));astronauta(c,960+12*math.sin(t*.6)*fl,y+12*math.sin(t*.9)*fl,e,s,5*math.sin(t*.5)*fl,1-fin)
    if fin>0:
        r=np.random.default_rng(3);n=700;X=r.normal(size=n)*38*e/math.sqrt(s);Y=(r.random(n)*2-1)*140*e*s;v=r.random(n);g=max(0,t-q(7,.55))
        for i in range(n):
            yy=y+Y[i]+(Y[i]+200)*g*g*.12*(.5+v[i]);xx=960+X[i]*(1-.12*g)+math.sin(v[i]*40+g)*6*g
            if yy<1000:circ(c,xx,yy,1.5+2.6*v[i],(BL,AM,CI)[i%3],fin*(1-sm(t,q.d-1.2,q.d-.1)))
    a=ap(t,q(2,.2),q(6,.4));h=118*e*s;w=lerp(70,250,d)*sm(t,q(2,.2),q(3,.3))
    A=y-h*1.1;B=y+h*1.2
    flecha(c,1190,A,1190,A+max(w*.42,20)*1.,CI,a,8);texto(c,"cabeza: menos gravedad",1230,A+26,30,CI,ap(t,q(3,.35),q(5)),"Bold","l")
    flecha(c,1190,B-30,1190,B-30+w,AM,a,12);texto(c,"pies: más gravedad",1230,B+26,30,AM,ap(t,q(3,.1),q(5)),"Bold","l")
    b=ap(t,q(4,.1),q(6));j=8*math.sin(t*7)
    flecha(c,960,y-h*1.35,960,y-h*1.35-90-j,CO,b,12);flecha(c,960,y+h*1.4,960,y+h*1.4+90+j,CO,b,12)
    b2=ap(t,q(5,.6),q(6,.3))
    for sg in(-1,1):flecha(c,960+sg*250,y,960+sg*(150-j),y,VE,b2,9)
    subir(c,"Caída libre: no sientes nada",430,300,t,q(1,.1),q(2,.1),z=42,co=BL,p="Bold")
    subir(c,"Espaguetización",470,330,t,q(6,.4),q(7,.55),z=68,p="ExtraBold",co=AM);subir(c,"(sí, es el término real)",470,384,t,q(6,.72),q(7,.55),z=32,p="Medium",co=GR)
    subir(c,"~10 veces la masa del Sol",430,240,t,q(0,.5),q(1,.95),z=36,p="Medium",co=GR)

_c={}
def ciudad():
    if "ci" not in _c:
        s=skia.Surface(W,H);c=s.getCanvas();r=np.random.default_rng(5);c.clear(col((5,8,16)))
        for i in range(17):
            z=r.random()*2*pi;P=[(960,540)]
            for j in range(26):z+=r.normal()*.10;P.append((P[-1][0]+math.cos(z)*44,P[-1][1]+math.sin(z)*44))
            poli(c,P,(255,170,80),.35,2,5)
        for R in(120,230,350):poli(c,[(960+R*(1+.08*math.sin(3*a+R))*math.cos(a),540+R*(1+.08*math.sin(3*a+R))*math.sin(a)) for a in np.linspace(0,2*pi,120)],(255,180,90),.4,2,5)
        n=30000;rr=np.abs(r.normal(size=n))**1.2*235;th=r.random(n)*2*pi;X=960+np.round(rr*np.cos(th)/7)*7;Y=540+np.round(rr*np.sin(th)/7)*7;b=r.random(n)
        for i in range(n):c.drawCircle(float(X[i]),float(Y[i]),.8+1.3*float(b[i])**3,pin((255,205,135) if b[i]<.8 else (200,225,255),.25+.7*b[i]))
        _c["ci"]=s.makeImageSnapshot()
    return _c["ci"]
def negro(c,x,y,r,a=1.):
    circ(c,x,y,r+min(6,r*.02),AM,a*.75,min(7,max(3,r*.03)),min(26,max(6,r*.09)));circ(c,x,y,r,(0,0,0),a);circ(c,x,y,r,(255,226,180),a*.9,2.5)
def tamano(m,t,q):
    t2,t4,t5=q(2)-.35,q(4)-.35,q(5)-.35;m.cielo(100+t*.4,-10,.6,.6)
    sg=ap(t,t2+.4,t4+.3,.9)
    if sg>0:
        z=lerp(5.5,1,sm(t,q(3)-.3,q(3,.45)));m.esfera(lerp(500,330,sm(t,q(3)-.3,q(3,.45))),540,21*z,1,T=t,alfa=sg,luz=.9)
    c=m.lienzo(.45);capitulo(c,5,"El tamaño lo cambia todo",t) if t<q(1)-.3 else None
    a=ap(t,q(0,.1),q(1)-.3)
    g=sm(t,q(0,.55),q(0,.95));negro(c,560,500,60,a);negro(c,1300,500,lerp(60,290,g),a);texto(c,"pequeño",560,640,36,GR,a,"Bold");texto(c,"gigante",1300,850,44,AM,a*g,"Bold")
    a=ap(t,q(1)-.4,t2+.4,.7)
    if a>0:
        c.save();z=lerp(1.18,1.0,sm(t,q(1)-.4,t2));c.translate(960,540);c.scale(z,z);c.translate(-960,-540);c.drawImage(ciudad(),0,0,skia.SamplingOptions(skia.FilterMode.kLinear),pin(BL,a))
        b=a*sm(t,q(1,.12),q(1,.4));circ(c,960,540,300,(0,0,0),b*.62);circ(c,960,540,303,AM,b,6,22);linea(c,660,900,1260,900,BL,b,3);linea(c,660,886,660,914,BL,b,3);linea(c,1260,886,1260,914,BL,b,3);c.restore();texto(c,"60 km",960,970*1.0,50,BL,b,"ExtraBold")
    if sg>0:
        z=lerp(5.5,1,sm(t,q(3)-.3,q(3,.45)));R=21*18.2*z;x=lerp(620+R+90,1130,sm(t,q(3)-.3,q(3,.45)));negro(c,x,540,R,sg)
        texto(c,"Sol",lerp(500,330,sm(t,q(3)-.3,q(3,.45))),lerp(710,630,sm(t,q(3)-.3,q(3,.45))),36,AM,sg,"Bold")
        b=sg*sm(t,q(3,.35),q(3,.6));texto(c,"Sagitario A*",1130,505,58,BL,b,"ExtraBold");texto(c,"4 millones de soles",1130,565,34,GR,b,"Medium");texto(c,"25 millones de km",1130,620,38,AM,b*sm(t,q(3,.4),q(3,.7)),"Bold")
        texto(c,"Sagitario A*",1330,170,58,BL,ap(t,q(2,.35),q(3)),"ExtraBold")
    a=ap(t,t4+.2,t5+.4,.8)
    if a>0:
        z=lerp(1.25,1,sm(t,t4,t5));R=450*z;negro(c,960,540,R,a);u=R/128.4
        for i,(r,co) in enumerate(((5.2,AM),(9.6,(236,214,150)),(19.2,(160,230,236)),(30.1,(96,140,255)))):
            b=a*ap(t,q(4,.42+.06*i));circ(c,960,540,r*u,co,b,2.5,5);w=t*(1.1/(i+1))+i*2;circ(c,960+r*u*math.cos(w),540+r*u*math.sin(w),6,co,b,glow=6)
        circ(c,960,540,3.5,BL,a,glow=8);texto(c,"M87*",960,235,60,BL,a,"ExtraBold");texto(c,"6.500 millones de soles",960,285,32,GR,a,"Medium")
        etiqueta(c,"Órbita de Neptuno",960+30.1*u*.8,540+30.1*u*.6,1470,860,t,q(4,.72),t5+.4,(96,140,255),sub="el planeta más lejano")
    # comparación de mareas
    a=ap(t,t5+.3,q(7)-.2,.8)
    if a>0:
        negro(c,480,800,46,a);texto(c,"pequeño",480,920,36,GR,a,"Bold");negro(c,1440,2260,1500,a);texto(c,"gigante",1440,920,36,GR,a,"Bold");linea(c,960,200,960,900,GR,a*.4,2)
        astronauta(c,480,400,.95,1.32+.05*math.sin(t*5),0,a);astronauta(c,1440,400,1.1,1,3*math.sin(t*.7),a)
        b=a*sm(t,q(6,.05),q(6,.3));flecha(c,640,270,640,320,CI,b,8);flecha(c,640,490,640,690,AM,b,12);flecha(c,1600,270,1600,390,CI,b,9);flecha(c,1600,490,1600,612,AM,b,9)
        texto(c,"muy distinto",660,430,32,CO,b,"Bold","l");texto(c,"casi igual",1624,450,32,VE,b,"Bold","l")
        linea(c,360,560,360,752,GR,a*.9,2,dash=(8,8));texto(c,"cerca del centro",340,668,28,GR,a,"Medium","r")
        texto(c,"centro: lejísimos",1440,1000,28,GR,a,"Medium")
    a=ap(t,q(7)-.1,q.d+1,.8)
    if a>0:
        velo(c,a*.5);k=sm(t,q(7),q(7,.6))
        def perf(x0,f,co,s):
            P=[(x0+u,f(u)) for u in np.linspace(-360,360,240)];n=max(2,int(240*k));pa=skia.Path();pa.moveTo(P[0][0],1080);[pa.lineTo(*map(float,p)) for p in P[:n]];pa.lineTo(P[n-1][0],1080);pa.close();c.drawPath(pa,pin(co,a*.16));poli(c,P[:n],co,a,6,10);texto(c,s,x0,240,44,co,a,"Bold")
        f1=lambda u:470+110*math.exp(-((u+360)/500)**2)*0+ (0 if u<40 else 600*(1-math.exp(-(u-40)/26)));f2=lambda u:470+190*(1/(1+math.exp(-u/120)))
        perf(1400,f1,CO,"Pequeño: precipicio");perf(520,f2,VE,"Gigante: colina suave")
        astronauta(c,1400,470-72,.5,1,0,a*k);astronauta(c,520,f2(0)-72,.5,1,0,a*k)

def tiempo(m,t,q):
    g0,g1=q(3)-.4,q(4)-.2;gps=ap(t,g0,g1,.8);dz=sm(t,q(4),q(5));own=ap(t,q(8)-.3,q(9)-.1,.8)
    if t>g0+.8 and t<g1-.8:
        m.cielo(150+t,10,.6,.7);m.esfera(640,560,270,0,rot=.36+t*.012,T=t)
    elif own>=1:m.bh(7.,6,t*1.2,t,fov=.75,disco=0.,off=(0,-.35),skyk=1.)
    else:m.bh(lerp(20,15,dz),7,110+t*.35,t,off=(-.62,-.05),fov=.46,rout=11,brillo=.5)
    tr=max(sm(t,g0,g0+.8)*(1-sm(t,g0+.8,g0+1.6)),sm(t,g1-1.6,g1-.8)*(1-sm(t,g1-.8,g1)),sm(t,q(8)-.3,q(8)+.5)*(1-sm(t,q(8)+.5,q(8)+1.2)),sm(t,q(9)-.9,q(9)-.1)*(1-sm(t,q(9)-.1,q(9)+.6)))
    c=m.lienzo(.45,1-tr);capitulo(c,6,"El tiempo se rompe",t)
    if t>g0+.8 and t<g1-.8:
        a=1-tr
        for i in range(4):
            w=t*.35+i*pi/2;X,Y=640+430*math.cos(w),560+170*math.sin(w);b=a*(.35 if math.sin(w)<0 and abs(X-640)<270 else 1);nave(c,X,Y,.26,b,t)
        c.drawOval(skia.Rect.MakeLTRB(210,390,1070,730),pin(CI,a*.3,2))
        reloj(c,1400,330,120,t*1.12*4,CI,a);reloj(c,1400,730,120,t*4,AM,a);texto(c,"Satélite",1560,325,40,CI,a,"Bold","l");texto(c,"un poquito más rápido",1560,368,25,GR,a,"Medium","l");texto(c,"Suelo",1560,725,40,AM,a,"Bold","l");texto(c,"diferencia exagerada para que se vea",1400,1000,24,GR,a,"Medium")
        return
    if own>=1:
        a=1-tr;astronauta(c,620,470,1.7,1,4*math.sin(t*.6),a);reloj(c,1330,440,200,t*5,AM,a);texto(c,"Tu reloj",1330,730,50,AM,a,"Bold");texto(c,"un segundo sigue siendo un segundo",1330,784,32,BL,a*sm(t,q(8,.55),q(8,.75)),"Medium");return
    a=1-tr
    # ritmo del reloj del que cae, visto desde la nave
    ini=q(5)
    def fase(x):
        if x<ini:return x*5
        return ini*5+5*2.6*(1-math.exp(-(x-ini)/2.6))
    red=sm(t,q(6,.05),q(6,1));des=sm(t,q(7,.1),q(7,.95));fz=t>q(9)-.1
    sx=540*.62*16/9;ax=lerp(1080,680,1-math.exp(-max(0,t-q(0,.2))/11));ay=lerp(300,440,1-math.exp(-max(0,t-q(0,.2))/11))
    if not fz:
        ph=fase(t)/5;sal=.5+.5*math.sin(ph*3.0);astronauta(c,ax,ay,.62,1,62,a*(1-.93*des)*sm(t,.3,1.2),saludo=sal,tinte=(red*.92,1-.45*red))
        nave(c,1560,300+8*math.sin(t),.95,a*sm(t,q(0,.3),q(0,.5)),t);b=a*sm(t,q(1,.05),q(1,.4))
        reloj(c,1560,650,105,t*5,CI,b);texto(c,"Tu amiga",1560,815,36,CI,b,"Bold");reloj(c,1200,650,105,fase(t),AM,b*(1-.6*des));texto(c,"Tú (visto por ella)",1200,815,36,AM,b,"Bold")
        subir(c,"La gravedad frena el tiempo",1330,160,t,q(2,.05),q(3)-.4,z=48,p="Bold",co=BL)
        u=ap(t,q(5,.6),q(6,.05));
        for i,s in enumerate(("minutos","horas","años")):texto(c,s,1130+i*200,930,44,(BL,AM,CO)[i],u*sm(t,q(5,(.66,.8,.9)[i]),q(5,(.72,.86,.97)[i])),"Bold")
        subir(c,"La luz se enrojece y se apaga",1380,930,t,q(6,.1),q(7),z=42,co=CO,p="Bold");subir(c,"Para ella, nunca cruzas",1380,930,t,q(7,.1),q(8)-.2,z=44,p="Bold")
    else:
        velo(c,a*.3);reloj(c,1130,430,150,q(8)*5+(t-q(8))*.6,AM,a);reloj(c,1560,430,150,t*5,CI,a);texto(c,"Tú",1130,660,44,AM,a,"Bold");texto(c,"Tu amiga",1560,660,44,CI,a,"Bold")
        subir(c,"Los dos tienen razón",1345,800,t,q(9,.02),z=60,p="ExtraBold");subir(c,"No existe un reloj universal",1345,868,t,q(9,.35),z=38,p="Medium",co=GR)

def cruce(m,t,q):
    r0,r1=q(2)-.5,q(6)-.3;tr=max(sm(t,r0-.7,r0)*(1-sm(t,r0,r0+.7)),sm(t,r1-.7,r1)*(1-sm(t,r1,r1+.7)));lim=1230
    if t<r0:
        m.bh(lerp(15,6.2,sm(t,0,r0)),5,t*1.5,t,fov=.62,disco=0.);c=m.lienzo(.4,1-tr);astronauta(c,960+10*math.sin(t*.6),560,lerp(1.25,.34,sm(t,0,r0)),1,6*math.sin(t*.7),1-tr);capitulo(c,7,"Cruzar la frontera",t)
        for i,s in enumerate(("ni un golpe","ni un destello","ni un cartel")):subir(c,s,(420,960,1500)[i],220,t,q(1,(.38,.56,.74)[i]),r0-.4,z=46,p="Bold",co=BL)
        return
    if t<r1:
        m.rio(t);c=m.lienzo(.25,1-tr);a=1-tr
        for i in range(9):  # flechas de corriente
            x=120+i*180;v=.18+1.0*(x/1728)**2.6;ph=(t*(.35+v))%1;L=40+110*v;flecha(c,x+ph*40,880,x+ph*40+L,880,BL,a*.55*math.sin(pi*ph),6,0)
        # pez 1: remonta en la zona lenta. pez 2: se mantiene en el límite y luego cae
        t3=q(3,.4);x1=lerp(760,250,sm(t,t3,q(4,.9)));pez(c,x1,400+14*math.sin(t*1.7),1.25,t,AM,a*sm(t,t3-.6,t3))
        t4=q(4,.35);x2=lim+10*math.sin(t*2);d=max(0,t-q(5,.62));x2+=22*d+34*d**2.2
        pez(c,x2,600+10*math.sin(t*2.1),1.25,t*1.7,CO,a*sm(t,t4-.6,t4)*(1-sm(x2,1660,1830)))
        b=a*sm(t,q(4,.4),q(4,.8));linea(c,lim,170,lim,910,CO,b,4,10,dash=(18,16));texto(c,"punto de no retorno",lim,122,40,CO,b,"Bold")
        texto(c,"corriente lenta",330,122,34,CI,a*ap(t,q(3,.05),q(4,.9)),"Bold");texto(c,"cascada",1790,122,34,BL,a*sm(t,q(2,.6),q(2,.9)),"Bold");return
    # río de espacio
    m.bh(17,38,t*.4,t,fov=.46,disco=0.,skyk=.55);c=m.lienzo(.35,1-tr);a=1-tr;RH=182;r=np.random.default_rng(11);n=420;z=r.random(n)*2*pi;ph=r.random(n);al=r.random(n)
    for i in range(n):  # partículas en caída: dr/dt ~ r^-1/2  =>  r^(3/2) lineal
        u=(ph[i]+t*.085)%1;f=lambda v:980*(max(0,1-v))**(2/3);ra,rb=f(u),f(max(0,u-.012-.006*al[i]))
        if ra>RH*.98:
            w=z[i];linea(c,960+ra*math.cos(w),540+ra*math.sin(w),960+rb*math.cos(w),540+rb*math.sin(w),CI,a*(.25+.6*al[i])*min(1,u*8),2.2)
    circ(c,960,540,RH,CO,a*sm(t,q(7,.0),q(7,.2)),4,12,dash=(16,12))
    for i in range(6):
        w=i*pi/3+.35;k=sm(t,q(6,.55),q(6,.8));R=RH+10+6*math.sin(t*3+i) if i%2 else 330+34*(t-q(6,.55));pez(c,960+R*math.cos(w),540+R*math.sin(w),.72,t+i,AM,a*k*(1-sm(R,400,470)),rot=math.degrees(w))
    subir(c,"El río es el espacio",400,190,t,q(6,.1),q.d-.2,z=46,p="Bold",co=CI);subir(c,"El pez es la luz",400,250,t,q(6,.6),q.d-.2,z=46,p="Bold",co=AM)
    subir(c,"Horizonte: el espacio cae tan rápido como la luz",960,985,t,q(7,.25),q.d-.2,z=42,p="Bold",co=CO)

def dentro(m,t,q):
    d0,d1=q(2)-.5,q(5)-.3;s0=q(6)-.3
    if t<d0 or d1<=t<s0:
        # vista hacia afuera: el cielo se encoge (ilustrativo)
        u=sm(t,0,d0)*.5 if t<d0 else .5+.5*sm(t,d1,s0);m.cielo(t*1.5,8,lerp(1.1,3.2,u),1.25);c=m.lienzo(.5);R=lerp(900,150,u)
        p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,540),R*1.25,[col((0,0,0),0),col((0,0,0),0),col((0,0,0),1)],[0,.72,1]));c.drawRect(skia.Rect.MakeWH(W,H),p)
        circ(c,960,540,R,CI,.35,3,16);tr=sm(t,d0-.7,d0) if t<d0 else max(1-sm(t,d1,d1+.7),sm(t,s0-.6,s0));capitulo(c,8,"Adentro",t)
        if t<d0:astronauta(c,960,560,.8,1,t*4,.95)
        texto(c,"espacio",700,250,58,CI,ap(t,q(1,.1),d0-.3),"ExtraBold");texto(c,"tiempo",1220,250,58,AM,ap(t,q(1,.2),d0-.3),"ExtraBold")
        b=ap(t,q(1,.4),d0-.3);flecha(c,870,215,1050,215,BL,b,5,4);flecha(c,1070,255,880,255,BL,b,5,4)
        if t>=d1:
            n=max(0,66*(1-sm(t,q(5,.45),s0)));texto(c,f"{n:.0f} s",960,560,120,AM if n>15 else CO,ap(t,q(5,.25),s0),"ExtraBold");texto(c,"desde el horizonte hasta el centro",960,625,32,BL,ap(t,q(5,.3),s0),"Medium")
        velo(c,tr,(0,0,0));return
    m.cielo(250+t*.3,-20,.6,.45);c=m.lienzo(.4)
    if t<d1:
        a=min(sm(t,d0,d0+.7),1-sm(t,d1-.7,d1));x0,xh,yb,yt=420,860,900,190;esc=(xh-x0)
        # conos de luz en coordenadas de Eddington-Finkelstein entrantes: dt/dr=-1 y (r+1)/(r-1)
        p=pin(CO);p.setShader(skia.GradientShader.MakeLinear([skia.Point(x0,0),skia.Point(xh,0)],[col(CO,a*.34),col(CO,a*.05)]));c.drawRect(skia.Rect.MakeLTRB(x0,yt,xh,yb),p)
        P=[(x0+7*(-1)**i,yt+i*(yb-yt)/40) for i in range(41)];poli(c,P,CO,a,4,8);linea(c,xh,yt,xh,yb,AM,a,4,8,dash=(16,12));flecha(c,1500,yb+34,1720,yb+34,GR,a,4,0);texto(c,"distancia",1480,yb+44,28,GR,a,"Medium","r");flecha(c,1790,yb,1790,yt+30,GR,a,4,0);texto(c,"futuro",1790,yt,28,GR,a,"Medium")
        texto(c,"centro",x0,yt-28,32,CO,a,"Bold");texto(c,"horizonte",xh,yt-28,32,AM,a,"Bold")
        def cono(r,y,b,co):
            X=x0+r*esc;L=165;d1_=np.array([-1.,-1.]);s=(r+1)/(r-1) if abs(r-1)>1e-3 else 1e3;d2=np.array([1.,-s]) if r>1 else np.array([-1.,s]) ;d1_/=np.linalg.norm(d1_);d2/=np.linalg.norm(d2)
            if r<1 and d2[1]>0:d2=-d2 if d2[0]>0 else d2*np.array([1,-1])*np.array([1,1])
            A=(X+d1_[0]*L,y+d1_[1]*L);B=(X+d2[0]*L,y+d2[1]*L);h=skia.Path();h.moveTo(X,y);h.lineTo(*map(float,A));h.lineTo(*map(float,B));h.close();c.drawPath(h,pin(co,b*.35));poli(c,[(X,y),A],co,b,4,6);poli(c,[(X,y),B],co,b,4,6);circ(c,X,y,8,BL,b,glow=8)
        cono(2.75,640,a*sm(t,q(2,.05),q(2,.3)),CI);cono(1.7,640,a*sm(t,q(2,.2),q(2,.45)),CI);cono(1.0001,640,a*sm(t,q(3,.0),q(3,.2)),AM);cono(.5,640,a*sm(t,q(3,.2),q(3,.45)),CO)
        texto(c,"afuera: puedes elegir",1390,770,38,CI,a*ap(t,q(2,.1),q(4,1.2)),"Bold");texto(c,"adentro: todo futuro",640,730,30,BL,a*sm(t,q(3,.45),q(3,.65)),"Bold");texto(c,"lleva al centro",640,768,30,BL,a*sm(t,q(3,.45),q(3,.65)),"Bold")
        subir(c,"El centro no es un lugar: es un momento",1335,330,t,q(4,.05),d1-.5,z=36,p="Bold",co=AM);subir(c,"y no puedes esquivarlo, como al lunes",1335,382,t,q(4,.5),d1-.5,z=30,p="Medium");return
    # embudo hacia la singularidad
    a=sm(t,s0,s0+.8);dud=sm(t,q(7,.45),q(8));w=t*.25;f=1-.85*dud
    def P(r,th):
        z=min(620,58/(r+.012)**.92);return 960+r*820*math.cos(th+w),330+r*820*.30*math.sin(th+w)+z*.95
    for r in np.geomspace(.045,1,17):poli(c,[P(r,x) for x in np.linspace(0,2*pi,90)],CI,a*f*(.25+.5*(1-r)),2)
    for i in range(28):poli(c,[P(r,i*2*pi/28) for r in np.geomspace(.045,1,46)],CI,a*f*.34,1.8)
    X,Y=960,P(.045,0)[1]+8;g=1+.25*math.sin(t*5);circ(c,X,Y,10*g,BL,a*f,glow=22)
    texto(c,"densidad = ∞",1400,760,56,CO,ap(t,q(6,.45),q(7,.6)),"ExtraBold");texto(c,"singularidad",1400,694,36,BL,ap(t,q(6,.15),q(7,.6)),"Bold")
    # pieza faltante
    b=ap(t,q(7,.62),q(8,.15));
    if b>0:
        for i in range(4):
            for j in range(3):
                x,y=690+i*140,330+j*140;fal=(i,j)==(2,1);r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,128,128),18,18)
                if fal:c.drawRRect(r,pin(CO,b,4,dash=(12,10)));texto(c,"?",x+64,y+92,80,CO,b*(.6+.4*math.sin(t*5)),"ExtraBold")
                else:c.drawRRect(r,pin((28,52,92),b*.95));c.drawRRect(r,pin(CI,b*.8,2.5))
    e=sm(t,q(8,.12),q(8,.55))
    if e>0:
        if "int" not in _c:
            s=skia.Surface(500,700);k=s.getCanvas();k.clear(skia.ColorBLACK);k.drawString("?",250-fuente(720,"ExtraBold").measureText("?")/2,590,fuente(720,"ExtraBold"),pin((255,255,255)));im=s.makeImageSnapshot().toarray()[...,0];yy,xx=np.nonzero(im>128);r=np.random.default_rng(2);ix=r.choice(len(xx),1500);_c["int"]=(xx[ix]+710.,yy[ix]+190.,r.normal(size=(1500,2)),r.random(1500))
        x,y,no,v=_c["int"]
        for i in range(1500):
            k=1-e;X=x[i]+no[i,0]*(700*k+3*math.sin(t+v[i]*9));Y=y[i]+no[i,1]*(420*k+3*math.cos(t*1.2+v[i]*9));c.drawCircle(X,Y,1.4+2.2*v[i],pin((AM,BL,CI)[i%3],e*(.5+.5*math.sin(t*2+v[i]*20)**2)))
        texto(c,"Nadie lo sabe… todavía",960,1000,46,BL,sm(t,q(8,.5),q(8,.8)),"Bold")

def cierre(m,t,q):
    e0,e1=q(4)-.3,q(5)-.4;fin=q.f[7]+.3
    if e0+.6<t<e1-.1:
        k=sm(t,q(4,.4),q(4,.7));m.bh(50,72,90,t*.6,fov=.30,brillo=.55,rout=9,skyk=.15);c=m.lienzo(.9)
        im=skia.Image.fromarray(m.buf.copy(),skia.kRGBA_8888_ColorType);p=pin(BL,k);b=.1+26*k;p.setImageFilter(skia.ImageFilters.Blur(b,b));c.drawImage(im,0,0,skia.SamplingOptions(),p)
        a=ap(t,q(4,.3),e1);texto(c,"2019 · M87*",960,150,60,AM,a,"ExtraBold");texto(c,"Telescopio del Horizonte de Sucesos",960,204,32,BL,a,"Medium");texto(c,"Recreación ilustrativa, no es la fotografía original",960,1010,26,GR,a,"Medium");velo(c,max(1-sm(t,e0+.6,e0+1.2),sm(t,e1-.7,e1-.1)),(0,0,0));return
    k=sm(t,0,q.d);m.bh(lerp(24,46,k),lerp(10,18,k),200+t*.7,t,fov=.42,off=(lerp(.42,0,sm(t,e0,e1)),0));c=m.lienzo(.5)
    cierre_comun(c,t,q,G.IDEAS,G.PROX);velo(c,max(sm(t,e0,e0+.6)*(t<e1),1-sm(t,e1-.1,e1+.7) if t>=e1-.1 else 0),(0,0,0))
def mini(m):
    m.bh(19,9,20,6.,fov=.36,off=(.36,.0),brillo=.7);c=m.lienzo(.6,1.1);astronauta(c,1090,860,1.05,1.5,24);return c
# --- escena extra
def prueba(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t6=q(6)-.3
    if t<t1:c=espacio(m,t,60,k=.7);circ(c,960,500,170,(0,0,0));circ(c,960,500,172,GR,.5,4,8,(12,14));texto(c,"?",960,570,200,AM,A(0,.3),"ExtraBold");return
    if t<t3:
        c=espacio(m,t,80,k=.5);circ(c,960,520,10,(0,0,0));circ(c,960,520,30+6*math.sin(t*3),CO,A(1,.6),4,10,(8,8))
        for i,(a,e,g,v,co) in enumerate(((430,.86,20,1.0,CI),(330,.6,100,1.6,AM),(260,.7,200,2.1,(255,170,140)),(480,.5,300,.7,BL))):
            M=t*v+i;E=M
            for _ in range(6):E=E-(E-e*math.sin(E)-M)/(1-e*math.cos(E))
            f=lambda E:(960+a*(math.cos(E)-e)*math.cos(math.radians(g))-a*math.sqrt(1-e*e)*math.sin(E)*math.sin(math.radians(g)),520+(a*(math.cos(E)-e)*math.sin(math.radians(g))+a*math.sqrt(1-e*e)*math.sin(E)*math.cos(math.radians(g)))*.8)
            k=1 if i==0 or t<q(2)-.3 else .3;poli(c,[f(z) for z in np.linspace(0,2*PI,70)],co,.35*k,3);bola(c,*f(E),14,co,k,22)
        dato(c,"16 años","una vuelta completa",1560,840,A(2,.05),84,CI);rot(c,"giran alrededor de... nada",960,980,A(1,.6,2),56,AM);return
    if t<t6:
        m.cielo(100+t*.4,8,.6,.6);m.esfera(760,520,330,0,rot=t*.03+1.2,T=t,L=(-.2,.3,.95));c=m.lienzo(.5);P=[(760+330*x,520+330*y) for x,y in((-.62,-.45),(-.35,-.72),(-.72,.02),(-.2,.55),(.1,.8),(.35,-.55),(.62,-.2),(-.5,.35))]
        for i,(x,y) in enumerate(P):
            a=A(4,.05+i*.05);bola(c,x,y,13,AM,a,24);linea(c,x,y,1500,300,AM,.35*a,3)
        circ(c,760,520,350,CI,A(3,.5),6,14,(20,16));circ(c,1500,300,34,(0,0,0),1);circ(c,1500,300,38,(255,170,80),1,9,16);rot(c,"un telescopio como la Tierra",760,980,A(3,.4,5),54,CI);panel(c,1230,520,540,300,A(5,.0));texto(c,"Nueva York → París",1500,620,42,BL,A(5,.0),"Bold");texto(c,"leer un diario",1500,710,60,AM,A(5,.2),"ExtraBold");return
    c=espacio(m,t,60,k=.35);k=R(6,.2,6,.7)
    for i in range(46):z=i*PI/23+.05*math.sin(t);w=.55+.45*math.sin(z-.2);circ(c,960+190*math.cos(z),500+190*math.sin(z),66,(255,int(110+90*w),int(30+50*w)),.10+.24*w*k,glow=46)
    circ(c,960,500,112,(6,3,2),.92*k,glow=26);dato(c,"2019","",330,250,A(6,.05),110,AM);rot(c,"6.500 millones de soles",960,950,A(7,.45),64,AM,"ExtraBold")
