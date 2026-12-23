from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140);ORO=(255,206,80);AZN=(150,190,255)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,**k):paisaje(m,t,**{**dict(dia=1,nubes=.3,monte=0),**k});return m.lienzo(.4)
def agn(c,x,y,R,a=1.,co=(255,170,90)):
    if a<=.004 or R<1:return
    resplandor(c,x,y,R*2.6,co,.55*a);circ(c,x,y,R*1.22,co,a,R*.13,R*.35);circ(c,x,y,R*1.1,(255,236,200),.8*a,R*.05,R*.1);circ(c,x,y,R,(2,2,6),a)
def estr(c,x,y,R,t,a=1.):resplandor(c,x,y,R*3,AZN,.7*a);bola(c,x,y,R,(200,220,255),a,R*.6)
def malla(c,t,F,x0=160,x1=1760,y0=330,y1=930,nx=33,ny=15,co=(110,160,240),a=.6,persp=.5):
    """Tela vista en perspectiva; F(u,v) da la altura."""
    def P(i,j):
        u=-1+2*i/(nx-1);v=-1+2*j/(ny-1);e=lerp(1-persp,1,(v+1)/2);return (960+u*(x1-x0)/2*e,lerp(y0,y1,((v+1)/2)**1.15)-F(u,v)*e)
    G_=[[P(i,j) for i in range(nx)] for j in range(ny)]
    for j in range(ny):poli(c,G_[j],co,a*(.4+.6*j/ny),2.5)
    for i in range(nx):poli(c,[G_[j][i] for j in range(ny)],co,a*.7,2)
    return P
def pozo(u,v,u0,v0,h,s):return -h/(1+(((u-u0)**2+((v-v0)*.8)**2)/s))
def olas(u,v,t,A_,f=22,w=9):d=math.hypot(u,v*.8);return A_*math.sin(d*f-t*w)*min(1,d*5)*math.exp(-d*.9)
def gancho(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(60,50,110),(14,12,34),40,VI);s=math.sin((t-T[0])*7)*.16*R(0,.4,0,.55);[linea(c,300+i*110,120,300+i*110,1000,VI,.25,3) for i in range(13)];c.save();c.translate(960,980);c.scale(1-s,1+s);persona(c,0,0,3.,CI);c.restore();dato(c,"14/09/2015","",430,240,A(0,.05),70,AM)
    elif n==1:
        m.cielo(90+t*.2,8,.6,.8);s=math.sin((t-T[1])*7)*.07;m.esfera(760,560,300,0,rot=.25+t*.01,T=t,L=(-.6,.2,.8));m.esfera(1480,360,90,3,rot=.3,T=t,L=(-.6,.2,.8));c0=m.lienzo(.6);im=c0.getSurface().makeImageSnapshot() if hasattr(c0,"getSurface") and c0.getSurface() else None;c=c0
        if im:c.save();c.translate(960,540);c.scale((1+.07)*(1-s),(1+.07)*(1+s));c.drawImageRect(im,skia.Rect.MakeXYWH(-960,-540,1920,1080),skia.SamplingOptions(skia.FilterMode.kLinear));c.restore()
        rot(c,"el planeta entero",960,1000,A(1,.55),62,AM)
    elif n==2:
        c=fondo(m,t,(40,50,90),(10,12,28),0,CI);[(caja(c,x-240,300,480,300,16,(16,24,40)),c.drawRoundRect(skia.Rect.MakeXYWH(x-240,300,480,300),16,16,pin(BL,.6,5)),poli(c,[(x-220+i*7,450+(6+80*math.exp(-((i-32-(0))/9)**2)*R(2,.5,2,.75))*math.sin(i*(.9+.02*i))) for i in range(63)],co,1,6,10)) for x,co in((460,CO),(1460,CI))];linea(c,710,450,1210,450,AM,.8,5,0,[14,12]);rot(c,"3.000 km",960,400,A(2,.2),50,AM);rot(c,"las dos lo notaron",960,780,A(2,.65),62,VE)
    elif n==3:
        c=espacio(m,t);u=t-T[3];g=2.6;z=t*(2+min(u,g)*2.);d=max(0,260*(1-min(1,u/g)**2));[agn(c,960+s*d*math.cos(z),460+s*d*.4*math.sin(z),80) for s in(-1,1)] if u<g else agn(c,960,460,112);[c.drawOval(skia.Rect.MakeLTRB(960-r_*1.6,460-r_*.7,960+r_*1.6,460+r_*.7),pin(AZN,.6*max(0,1-r_/800),7,12)) for r_ in[((t*330)%130)+130*i for i in range(7)] if u>g*.6];rot(c,"como una gelatina",960,980,A(3,.75),60,AM)
    else:c=espacio(m,t);P=malla(c,t,lambda u,v:olas(u,v,t,46),y0=420,y1=1080,a=.7);titulo(c,t,q.f[4]-.2,"Ondas","gravitacionales",150)
def tela(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    c=espacio(m,t,k=.5)
    if n<=0:malla(c,t,lambda u,v:30*math.sin(u*4+t*1.5)*math.cos(v*3+t),a=.7);rot(c,"no es un vacío quieto",960,190,A(0,.4),62,AM)
    elif n==1:
        k=R(1,.12,1,.3);P=malla(c,t,lambda u,v:pozo(u,v,0,0,230*k,.05),a=.75);bola(c,960,lerp(250,770,k),74,AM,1,30);k2=A(1,.6);z=t*2.2;r_=.52;u,v=r_*math.cos(z),r_*math.sin(z);e=lerp(.5,1,(v+1)/2);bola(c,960+u*800*e,lerp(330,930,((v+1)/2)**1.15)-pozo(u,v,0,0,230,.05)*e-22,20,CI,k2,14);rot(c,"eso es la gravedad",960,150,A(1,.35),62,AM)
    else:
        w=6. if n==2 else 7.;z=t*w/2;h=R(2,.75,3,.3) if n==2 else (R(2,.75,3,.3) if n==3 else 1);a_=.13;U=[(a_*math.cos(z)*s,a_*math.sin(z)*s*1.3) for s in(-1,1)];malla(c,t,lambda u,v:pozo(u,v,*U[0],110,.012)+pozo(u,v,*U[1],110,.012)+olas(u,v,t,52*h,20,w*1.3),a=.75,nx=41,ny=19)
        for u,v in sorted(U,key=lambda p:p[1]):e=lerp(.5,1,(v+1)/2);bola(c,960+u*800*e,lerp(330,930,((v+1)/2)**1.15)+66*e,44,AM,1,24)
        n==3 and rot(c,"olas",960,170,A(3,.1),90,CI);n==4 and rot(c,"es el espacio, ondulando",960,170,A(4,.4),62,CI)
def einstein(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    c=fondo(m,t,(90,76,62),(32,24,26),0,AM);caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));E=lambda x,e=2.4,br=0.:cientifico(c,x,1000,e,t,(96,84,80),(220,220,226) if n else (60,50,50),1,br,barba=False)
    if n<=0:E(480,br=.6);dato(c,"1916","las predijo",1300,300,A(0,.08),110,AM);rot(c,"«nunca las veremos»",1300,560,A(0,.55),58,CO)
    elif n==1:E(480);dato(c,"1936","dejó de creer",1300,230,A(1,.05),90,CO);u=R(1,.7,1,1);x,y=lerp(900,1700,u),lerp(620,520,u);caja(c,x-120,y-80,240,160,8,(246,240,222),(226,214,190));poli(c,[(x-120,y-80),(x,y+20),(x+120,y-80)],(180,150,110),1,5)
    elif n==2:
        E(480,br=1.);p=A(2,.03);x,y=1260,520;caja(c,x-240,y-330,480,640,8,(246,240,222),(226,214,190));[caja(c,x-200,y-270+i*50,400-(i*67)%120,10,4,(120,116,120)) for i in range(11)];circ(c,x+20,y-20,110,CO,p,9);rot(c,"error",x,y+390,p,60,CO);k=A(2,.35);[linea(c,480+math.cos(z)*150,560+math.sin(z)*130,480+math.cos(z)*200,560+math.sin(z)*175,CO,k*(.5+.5*math.sin(t*10)),10) for z in(-2.4,-1.9,-1.2,-.7)]
    elif n==3:E(480,br=.3);x=1260;caja(c,x-300,300,600,360,10,(246,240,222),(226,214,190));texto(c,"No existen",x,440,72,(60,60,80),1,"Bold","c",False);k=R(3,.5,3,.65);linea(c,x-190,420,x-190+380*k,420,CO,1 if k>0 else 0,12);texto(c,"Existen",x,580,84,(40,140,80),A(3,.7),"ExtraBold","c",False)
    else:E(480);persona(c,1300,1000,2.4,CI,1,.8);rot(c,"hasta los genios",960,250,A(4,0),72,AM)
def tu(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=fondo(m,t,(60,50,110),(14,12,34),30,VI);s=math.sin((t)*3.2)*.22*(1 if n else .4)
        c.save();c.translate(1300,520);c.scale(1-s,1+s);[circ(c,270*math.cos(z),270*math.sin(z),13,CI,1,0,12) for z in np.linspace(0,2*PI,25)[:-1]];c.restore();[flecha(c,1300,520+d*330,1300,520+d*(330+90*s*3),CO,abs(s)*3,12) for d in(-1,1)] if s>.03 else None
        c.save();c.translate(560,900);c.scale(1-s,1+s);persona(c,0,0,2.7,CI);c.restore();n and rot(c,"alto y flaco" if s>0 else "bajo y gordo",560,1000,1,54,AM)
    elif n==2:
        c=espacio(m,t);m.cielo(90+t*.2,8,.6,.7);m.esfera(1000,540,200,0,rot=.3+t*.01,T=t,L=(-.6,.2,.8));m.esfera(1580,540,150,1,T=t);c=m.lienzo(.6);caja(c,380,300,90,480,6,(170,110,90),(120,74,60));[linea(c,380,300+i*60,470,300+i*60,(100,60,50),1,4) for i in range(9)];[poli(c,[(x+26*math.sin(y*.02),y) for y in range(180,920,16)],AZN,.55,9,14) for x in[((t*330+i*260)%2300)-200 for i in range(9)]];rot(c,"nada las detiene",960,120,A(2,.2),62,AM)
    elif n==3:
        c=fondo(m,t,(60,60,100),(16,16,36),30,CI);persona(c,960,960,2.8,CI,1,.5+.5*math.sin(t*9));[c.drawArc(skia.Rect.MakeLTRB(1090-r_,430-r_,1090+r_,430+r_),-60,120,False,pin(AZN,.35*(1-r_/800),5)) for r_ in[((t*300)%140)+140*i+40 for i in range(5)]];rot(c,"tú también haces olas",960,180,A(3,.15),62,AM);rot(c,"muy, muy poquito",1500,860,A(3,.45),50,CI)
    else:
        c=espacio(m,t);caja(c,300,760,520,24,8,(150,156,176));persona(c,560,762,1.7,CI,1,1);k=R(4,.55,4,.85);agn(c,1360,lerp(-250,520,k),170);rot(c,"algo más pesado",1360,880,A(4,.7),58,AM)
def choque(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    def par(c,cx,cy,D,z,R1=100,R2=84,f=.42):
        L=[(cy+D*.45*f*math.sin(z),cx+D*.45*math.cos(z),R1,(255,170,90)),(cy-D*.55*f*math.sin(z),cx-D*.55*math.cos(z),R2,(120,170,255))];[agn(c,x,y,r_,1,co) for y,x,r_,co in sorted(L)]
    def olitas(c,k=1.,v=300,sep=110):[c.drawOval(skia.Rect.MakeLTRB(960-r_*1.6,480-r_*.7,960+r_*1.6,480+r_*.7),pin(AZN,.5*k*max(0,1-r_/850),6,12)) for r_ in[((t*v)%sep)+sep*i for i in range(8)]]
    c=espacio(m,t)
    if n<=0:par(c,960,500,760,t*.8);rot(c,"hace 1.300 millones de años",960,960,A(0,.05),56,AM)
    elif n==1:par(c,960,440,620,t*1.4);dato(c,"36 soles","",480,870,A(1,.08),76,(255,190,110));dato(c,"29 soles","",1440,870,A(1,.28),76,AZN)
    elif n==2:
        g=q(2,.78);u=t-g;k=min(1,(t-T[2])/(g-T[2]));w0=t-T[2];D=560*(1-k**2.5)+90;z=1.4*w0+5.5*k*w0;olitas(c,k,420,90)
        if u<0:par(c,960,480,D,z);rot(c,"cada vez más rápido",960,960,A(2,.15),56,AM)
        else:agn(c,960,480,150);[circ(c,960,480,u*1400*(1-.18*i),BL,max(0,1-u*1.1),14,30) for i in range(3)];resplandor(c,960,480,900,BL,max(0,1-u*1.4))
    elif n==3:
        a=[A(3,.08),A(3,.38),A(3,.72)];agn(c,360,400,120,a[0]);agn(c,860,400,102,a[0],(120,170,255));texto(c,"+",615,430,110,BL,a[0],"ExtraBold");texto(c,"=",1110,430,110,BL,a[1],"ExtraBold");agn(c,1500,400,165,a[2]);[texto(c,s,x,690,84,co,al,"ExtraBold") for s,x,co,al in(("36",360,(255,190,110),a[0]),("29",860,AZN,a[0]),("62",1500,CO,a[2]))];rot(c,"¿no eran 65?",960,900,A(3,.85),66,AM)
    elif n==4:
        k=R(4,.35,4,.8);[(resplandor(c,560+i*400,440,200*(1-k*.6),(255,200,100),.7*(1-k)),circ(c,560+i*400,440,95,(255,214,120),1-k),[circ(c,560+i*400,440,95+r_*k*4,AZN,.6*k*(1-r_/160),6,10) for r_ in(30,70,110,150)]) for i in range(3)];rot(c,"faltan tres soles",960,180,A(4,0),70,AM);dato(c,"0,2 segundos","y ya eran olas",960,840,A(4,.68),84,CI)
    else:
        r=np.random.default_rng(4);k=1-R(5,.1,5,.4);u=sm(t,T[5]+.2,T[5]+1.2);resplandor(c,960,500,1100*u,(200,220,255),.9);circ(c,960,500,240*u,BL,.95,0,80);rot(c,"más que todas las estrellas juntas",960,960,A(5,.35),62,AM)
def regla(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        paisaje(m,t,dia=1,nubes=.2,monte=0,hor=.35);c=m.lienzo(.4);caja(c,-10,560,1940,540,0,(50,140,190),(14,60,110));[c.drawOval(skia.Rect.MakeLTRB(260-r_,760-r_*.24,260+r_,760+r_*.24),pin(BL,.8*max(0,1-r_/1500)**2,6)) for r_ in[((t*140)%110)+110*i for i in range(14)]];persona(c,1700,900,1.4,CO);rot(c,"casi no llega nada",1300,470,A(0,.4),58,AM)
    elif n==1:
        c=fondo(m,t,(50,50,100),(12,12,30),30,CI);caja(c,160,200,1600,90,10,ORO,(200,150,50));[linea(c,180+i*40,200,180+i*40,240+20*(i%5==0),(80,60,30),1,4) for i in range(40)];rot(c,"4 kilómetros",960,370,A(1,.18),54,ORO);k=A(1,.45);bola(c,960,640,130,CO,k,40);rot(c,"un protón",560,640,k,50,CO);k2=A(1,.4);linea(c,960,830,960,860,CI,k2,3,8);dato(c,"÷ 1.000","eso se movió",1400,640,A(1,.5),90,CI)
    elif n==2:
        c=espacio(m,t);persona(c,240,860,1.6,CI);resplandor(c,1660,420,160,(255,210,140),1);circ(c,1660,420,34,(255,240,200));linea(c,330,640,1600,430,AM,.8,6,8,[18,12]);dato(c,"40 billones de km","",900,350,A(2,.15),76,AM);k=A(2,.6);circ(c,1120,800,150,(24,28,46),k);circ(c,1120,800,150,BL,k,8);linea(c,1190,905,1260,990,BL,k,20);linea(c,1030,850,1215,745,(150,100,60),k,12);rot(c,"el grosor de un pelo",1560,800,k,50,CI)
    elif n==3:c=fondo(m,t,(70,64,80),(22,18,30),0,AM);[cientifico(c,x,1000,2.1,t,co,pe,1,br,fe) for x,co,pe,br,fe in((520,(240,242,250),(60,44,36),.8,False),(960,(240,242,250),(140,120,90),.3,True),(1400,(200,210,230),(40,34,40),0,False))];rot(c,"no era un chiste",960,250,A(3,.35),68,AM)
    else:c=fondo(m,t,(90,70,60),(28,20,26),0,CO);k=R(4,0,4,.5);dato(c,f"{int(40*k)} años","de trabajo",960,360,1,170,AM);r=np.random.default_rng(3);[(lambda u,x:(c.save(),c.translate(x+60*math.sin(u*9+i),u*1200-60),c.rotate(40*math.sin(u*7+i)),caja(c,-50,-24,100,48,6,(120,190,130),(80,140,90)),circ(c,0,0,14,(60,110,70)),c.restore()))((t*.16+r.random())%1,r.random()*1920) for i in range(18)];rot(c,"«tiran el dinero»",960,860,A(4,.5),56,CO)
def weber(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    c=fondo(m,t,(80,84,96),(26,28,38),0,AM);caja(c,-10,900,1940,190,0,(100,90,90),(60,52,56));W=lambda x,br=.3:cientifico(c,x,1000,2.3,t,(90,96,120),(130,120,116),1,br)
    def cil(x,y,e,s=0.):
        dx=s*7*math.sin(t*60);c.save();c.translate(x+dx,y);c.scale(e,e);[linea(c,X,-420,X,-110,(180,186,204),1,6) for X in(-150,150)];caja(c,-330,-115,660,230,40,(206,212,228),(120,128,150));c.drawOval(skia.Rect.MakeLTRB(290,-115,370,115),pin((170,178,198)));[caja(c,-60+i*44,-130,30,26,4,ORO) for i in range(3)];c.restore()
    if n<=0:W(960,.4);rot(c,"Joseph Weber",960,300,A(0,.3),60,AM);rot(c,"años sesenta",960,390,A(0,.6),46,BL)
    elif n==1:s=R(1,.65,1,.75);W(330);cil(1180,520,1.15,s);[c.drawArc(skia.Rect.MakeLTRB(1180-r_*1.5,520-r_,1180+r_*1.5,520+r_),-30,60,False,pin(AM,.7*s*(1-r_/600),8)) for r_ in[((t*300)%110)+110*i+250 for i in range(3)]];rot(c,"barra de aluminio",1180,790,A(1,.1),50,AM)
    elif n==2:
        if t<q(2,.4):c.save();c.translate(960,500);c.rotate(-5);caja(c,-420,-360,840,740,6,(240,236,224),(214,208,192));texto(c,"EL DIARIO",0,-260,80,(30,30,40),1,"ExtraBold","c",False);linea(c,-380,-220,380,-220,(30,30,40),1,5);texto(c,"¡OÍMOS LAS ONDAS!",0,-120,66,(30,30,40),1,"ExtraBold","c",False);caja(c,-380,-60,360,300,4,(150,150,160));[caja(c,20,-50+i*36,360-(i*53)%80,10,3,(130,128,130)) for i in range(8)];c.restore()
        else:[(cil(x,430,.52),rot(c,"nada",x,700,A(2,.75),50,CO)) for x in(380,960,1540)]
    elif n==3:W(960,0);rot(c,"nunca lo aceptó",960,300,A(3,.1),60,AM)
    else:c=dia_(m,t);W(300,.8);caja(c,820,260,300,660,8,(120,80,56),(84,56,40));caja(c,838,278,264,624,4,(255,240,200));forma(c,[(838,278),(700,330),(700,950),(838,902)],(150,100,66),(110,72,50));[persona(c,1240+i*150,1000-(i%2)*30,1.4,(CI,AM,VE,CO)[i%4],A(4,.1+.1*i),0) for i in range(4)];rot(c,"también abre la puerta",1300,190,A(4,.7),58,AM)
def pulsar_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=2:
        c=espacio(m,t);D=520*(1 if n<2 else 1-.45*R(2,.1,2,.7));z=t*1.5;L=[(480+s*D*.4*math.sin(z),960+s*D*math.cos(z),s) for s in(-1,1)];c.drawOval(skia.Rect.MakeLTRB(960-D,480-D*.4,960+D,480+D*.4),pin(BL,.3,3))
        for y,x,s in sorted(L):
            if s>0:z2=t*5;[forma(c,[(x,y),(x+900*math.cos(z2+d-.05),y+900*math.sin(z2+d-.05)*.5),(x+900*math.cos(z2+d+.05),y+900*math.sin(z2+d+.05)*.5)],AZN,None,.28) for d in(0,PI)]
            estr(c,x,y,40,t)
        n<=0 and rot(c,"una pista",960,940,A(0,.3),66,AM);n==1 and (dato(c,"1974","Hulse y Taylor",330,200,A(1,.03),76,AM),rot(c,"late como un reloj",960,940,A(1,.55),56,CI));n==2 and rot(c,"cada vuelta, más corta" if t<q(2,.62) else "¿a dónde va la energía?",960,960,A(2,.2),58,CO)
    elif n==3:
        c=fondo(m,t,(40,50,90),(12,14,34),0);panel(c,260,150,1400,720,1);linea(c,360,780,1580,780,BL,.8,5);linea(c,360,220,360,780,BL,.8,5);f=lambda u:270+480*u**2;k=R(3,.1,3,.5);poli(c,[(380+1160*u,f(u)) for u in np.linspace(0,max(.02,k),50)],CI,1,8,10);[circ(c,380+1160*u,f(u)+5*math.sin(i*5),13,CO,sm(t,q(3,.5+.4*u),q(3,.5+.4*u)+.2)) for i,u in enumerate(np.linspace(.03,.98,15))];rot(c,"línea: Einstein",800,640,A(3,.2),48,CI);rot(c,"puntos: lo medido",800,720,A(3,.6),48,CO);rot(c,"coincide",960,970,A(3,.8),70,VE)
    else:
        c=dia_(m,t);caja(c,-10,900,1940,190,0,(110,160,100),(60,96,60));s=14*math.sin(t*2.6);c.save();c.translate(1000,910);[c.drawPath(ruta([(0,0),(10,-300,s*3,-560)]),pin((120,84,58),1,46))];r=np.random.default_rng(2);[circ(c,s*3+(r.random()-.5)*620+s*2,-580+(r.random()-.5)*360,70+50*r.random(),((60,150,90),(80,176,100),(50,130,80))[i%3]) for i in range(26)];c.restore();[(lambda u:c.drawOval(skia.Rect.MakeLTRB(u-18,260+i*90+30*math.sin(t*3+i)-9,u+18,260+i*90+30*math.sin(t*3+i)+9),pin((90,180,100))))(((t*420+i*390)%2100)-60) for i in range(6)];rot(c,"no ves el viento, ves la rama",960,150,A(4,.2),58,AM)
def ele(c,x,y,e,t,s=0.,dif=0.,a=1.,on=True):
    """LIGO: esquina en (x,y); s estira un brazo y encoge el otro; dif=brillo del detector."""
    L1,L2=900*e*(1+s),620*e*(1-s);[linea(c,x,y,X,Y,(70,80,110),a,54*e) for X,Y in((x+L1,y),(x,y-L2))]
    on and [linea(c,x0,y0,x1,y1,CO,a,9*e,16) for x0,y0,x1,y1 in((x-260*e,y,x+L1,y),(x,y,x,y-L2))]
    caja(c,x-360*e,y-40*e,110*e,80*e,10,(190,198,216),(110,120,146),a);c.save();c.translate(x,y);c.rotate(45);caja(c,-8*e,-62*e,16*e,124*e,4,CI,None,a);c.restore();caja(c,x+L1,y-60*e,22*e,120*e,6,BL,(170,180,205),a);caja(c,x-60*e,y-L2-22*e,120*e,22*e,6,BL,(170,180,205),a)
    if on:[(circ(c,x+(u*L1),y,11*e,BL,a,0,14),circ(c,x,y-(u*L2),11*e,BL,a,0,14)) for u in[abs(((t*.6)%1)*2-1)]]
    linea(c,x,y,x,y+150*e,CO,a*dif,9*e,16);circ(c,x,y+190*e,46*e,(26,30,46),a);circ(c,x,y+190*e,46*e,BL,a,5);dif>0 and resplandor(c,x,y+190*e,190*e,(255,90,80),a*dif);circ(c,x,y+190*e,30*e,(255,110,90),a*dif)
def ligo(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=dia_(m,t,monte=.8);caja(c,-10,640,1940,460,0,(196,176,120),(150,126,84));x,y=700,900;[(linea(c,x,y,X,Y,(120,126,146),1,34),linea(c,x,y-8,X,Y-6,(214,220,234),1,14)) for X,Y in((1880,760),(120,690))];caja(c,x-120,y-80,240,130,10,(230,234,244),(160,168,190));dato(c,"LIGO","dos túneles de 4 km",960,300,A(0,.1),120,AM)
    elif n==1:c=fondo(m,t,(50,50,90),(12,12,28),0,CO);ele(c,620,760,1.,t);[rot(c,s,x,y,A(1,u),46,co) for s,x,y,u,co in(("láser",300,860,.08,CO),("espejo",1500,890,.6,BL),("espejo",860,150,.68,BL))]
    elif n==2:
        if t<q(2,.6):
            c=dia_(m,t);caja(c,-10,560,1940,540,0,(200,96,70),(150,64,50));[linea(c,-10,y,1930,y,BL,.9,6) for y in(600,800,1000)];u=min(1,(t-T[2])/(q(2,.58)-T[2]));x=200+1400*u;[persona(c,x,y-12*abs(math.sin(t*9)),1.5,CI,1,.6) for y in(780,980)];caja(c,1640,560,26,530,0,BL);rot(c,"llegan a la vez",960,200,A(2,.4),62,AM)
        else:c=fondo(m,t,(20,20,40),(4,4,12),0);ele(c,620,760,1.,t);rot(c,"oscuridad",980,950,A(2,.8),62,CI)
    elif n==3:s=.10*math.sin((t-T[3])*3.2);c=fondo(m,t,(50,50,90),(12,12,28),0,CO);[poli(c,[(x+30*math.sin(y*.02),y) for y in range(-10,1100,20)],AZN,.25,8) for x in[((t*330+i*300)%2300)-200 for i in range(8)]];ele(c,620,760,1.,t,s,min(1,abs(s)*11));rot(c,"un destello",980,950,A(3,.75),62,CO)
    else:c=fondo(m,t,(50,40,60),(12,8,18),0,AM);caja(c,760,160,400,820,10,(130,88,60),(90,60,42));[caja(c,800,y,320,300,6,(110,74,50),(80,52,38)) for y in(210,590)];circ(c,1110,580,18,ORO);z=abs(math.sin(t*5));[c.drawArc(skia.Rect.MakeLTRB(960-r_,440-r_,960+r_,440+r_),0,360,False,pin(AM,z*(1-r_/360),7)) for r_ in(80,150,220,290)];rot(c,"toc, toc",1450,440,1,80,AM)
def cuervo(c,x,y,e,t,pic=0.,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);co=(34,36,50);[linea(c,X,-10,X-6,60,(60,56,60),a,8) for X in(-14,20)];relleno(c,ruta([(-190,10),(-120,-60,-60,-90),(20,-120,80,-70),(100,-20,40,10),(-60,30,-190,10)]),(52,56,80),co,a,-110,20);c.save();c.translate(70,-80);c.rotate(46*pic);circ(c,24,-30,44,co,a);forma(c,[(58,-50),(150,-20),(56,-12)],(90,90,100),None,a);circ(c,38,-42,8,BL,a);circ(c,40,-42,4,(0,0,0),a);c.restore();forma(c,[(-100,-60),(30,-70),(-60,0),(-180,0)],(70,74,104),None,a);c.restore()
def ruido(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(50,40,60),(12,8,18),0,AM);[(c.drawArc(skia.Rect.MakeLTRB(x-r_,y-r_,x+r_,y+r_),0,360,False,pin(co,(.5+.5*math.sin(t*6+x))*(1-r_/300),6))) for x,y,co in((300,300,CO),(700,700,AM),(1200,260,CI),(1600,720,VE),(1000,520,VI)) for r_ in(60,120,180)];[rot(c,"toc",x,y,.6+.4*math.sin(t*6+x),54,co) for x,y,co in((300,300,CO),(700,700,AM),(1200,260,CI),(1600,720,VE),(1000,520,VI))]
    elif n==1:
        c=dia_(m,t);k=0 if t<q(1,.3) else 1 if t<q(1,.52) else 2;sh=6*math.sin(t*50)
        if k==0:caja(c,-10,860,1940,230,0,(84,88,102),(56,60,74));x=960+400*math.sin((t-T[1])*.6-.6);caja(c,x-420,520,560,300,14,CO,(150,40,44));caja(c,x+150,600,220,220,16,(230,234,244),(160,168,190));caja(c,x+240,630,110,90,8,(120,180,220));[(circ(c,x+X,850,54,(28,30,40)),circ(c,x+X,850,22,(160,166,184))) for X in(-300,-170,270)]
        elif k==1:u=min(1,(t-q(1,.3))/1.);c.save();c.translate(1000,910);c.rotate(-84*u*u);arbol(c,0,0,3.4);c.restore();caja(c,-10,900,1940,190,0,(110,160,100),(60,96,60))
        else:playa(c,t,760)
        c2=c;caja(c,1380,120,420,220,14,(14,20,34));poli(c,[(1400+i*7,230+(18+50*abs(math.sin(t*2)))*math.sin(i*1.3+t*20)*math.sin(i*.4)) for i in range(55)],CO,1,5,8)
    elif n==2:c=dia_(m,t,monte=.8);caja(c,-10,820,1940,270,0,(236,232,220),(196,186,166));caja(c,-10,700,1940,90,40,(170,178,198),(100,108,130));[c.drawOval(skia.Rect.MakeLTRB(420+i*150,676,560+i*150,726),pin((230,244,255))) for i in range(8)];[cuervo(c,x,690,1.2 if i!=1 else 1.5,t,max(0,math.sin(t*9+i*2))) for i,x in enumerate((420,860,1340))] if t>q(2,.5) else rot(c,"¿?",960,480,1,150,AM);rot(c,"cuervos con sed",960,210,A(2,.55),70,AM)
    elif n==3:
        c=fondo(m,t,(50,60,90),(12,16,30),0,CI)
        if t<q(3,.55):x=960;s=30*math.sin(t*2);caja(c,x-300+8*math.sin(t*30),100,600,30,8,(150,158,180));[linea(c,x+8*math.sin(t*30)+d,130,x+s*.4+d,380,BL,1,4) for d in(-70,70)];caja(c,x-110+s*.4,380,220,90,10,(190,198,216),(120,128,150));[linea(c,x+s*.4+d,470,x+d,660,BL,1,3) for d in(-80,80)];circ(c,x,780,130,(180,220,250),.55);circ(c,x,780,130,BL,1,8,14);rot(c,"péndulo de péndulos",1500,500,A(3,.15),50,AM);rot(c,"espejo quieto",1420,800,A(3,.4),50,CI)
        else:relleno(c,ruta([(360,320),(700,280,1240,310),(1500,300,1640,420),(1560,560,1480,680),(1360,800,1300,900),(1180,780,1000,820),(700,840,420,680),(340,500,360,320)]),(90,110,150),(50,66,100),1,280,900);[(resplandor(c,x,y,130,CO,.8),circ(c,x,y,20,CO),rot(c,s,x+(0),y+90,1,44,BL)) for x,y,s in((500,390,"Hanford"),(1120,720,"Livingston"))];linea(c,500,390,1120,720,AM,.8,5,8,[14,12]);rot(c,"dos máquinas",960,130,A(3,.65),60,AM)
    else:c=fondo(m,t,(50,60,90),(12,16,30),0,CI);[(caja(c,x-260,560,520,280,16,(14,20,34)),c.drawRoundRect(skia.Rect.MakeXYWH(x-260,560,520,280),16,16,pin(BL,.6,5)),poli(c,[(x-240+i*8,700+(60 if j==0 else 5)*math.sin(i*1.3+t*20)*math.sin(i*.35)) for i in range(61)],CO if j==0 else VE,1,6,8)) for j,x in enumerate((500,1420))];cuervo(c,500,552,1.5,t,max(0,math.sin(t*9)));rot(c,"a las dos, no",960,220,A(4,.45),72,VE)
def chirp(x):  # x 0..1
    if x<.8:return .25*(1+2.2*x**3)*math.sin(2*PI*(3.2*x+7.5*x**5)*2)
    return math.exp(-(x-.8)*26)*.85*math.sin(2*PI*((3.2*.8+7.5*.8**5)*2+(x-.8)*26))
def dia(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=dia_(m,t,ocaso=.7,monte=.8);caja(c,-10,760,1940,330,0,(196,176,120),(150,126,84));caja(c,700,600,520,260,10,(230,234,244),(160,168,190));c.save();c.translate(960,520);c.rotate(-3);caja(c,-250,-70,500,130,12,AM);texto(c,"EN PRUEBAS",0,18,64,(40,34,30),1,"ExtraBold","c",False);c.restore()
    elif n==1:c=fondo(m,t,(50,50,80),(14,14,28),0,AM);caja(c,-10,900,1940,190,0,(100,74,60),(60,44,38));caja(c,720,240,980,560,24,(40,44,60),(24,26,38));caja(c,744,264,932,500,10,(10,18,32));k=R(1,.08,1,.35);N=max(2,int(260*k));poli(c,[(770+i*3.4,514-190*chirp(i/259)) for i in range(N)],CI,1,7,12);caja(c,1130,800,160,100,0,(60,64,84));cientifico(c,400,1000,2.4,t,(90,110,140),(170,140,90),1,.6);rot(c,"¿es una broma?",400,330,A(1,.55),58,AM)
    elif n==2:c=fondo(m,t,(70,50,60),(20,14,24),0,CO);[(persona(c,x,1000,1.9,co,A(2,u)),caja(c,x+44,600,26,80,10,(24,26,36),None,A(2,u)),rot(c,"yo no",x,540,A(2,u+.2),46,BL)) for x,co,u in((300,CO,0.),(740,CI,.12),(1180,VE,.24),(1620,VI,.36))];rot(c,"nadie había sido",960,220,A(2,.6),66,AM)
    elif n==3:
        c=fondo(m,t,(40,50,90),(10,12,28),0,CI);panel(c,180,160,1560,680,1);N=max(2,int(300*R(3,.02,3,.35)));[poli(c,[(230+dx+i*4.6,y-150*chirp(i/299)+4*math.sin(i*1.9+dx)) for i in range(N)],co,1,6,10) for y,co,dx in((350,CO,0),(670,CI,34))];[texto(c,s,220,y,40,co,1,"Bold","l") for s,y,co in(("Livingston",220,CO),("Hanford",550,CI))];rot(c,"7 milésimas de diferencia",960,930,A(3,.45),58,AM)
    else:c=fondo(m,t,(90,40,70),(24,10,26),30,AM);[forma(c,[(x,0),(x-60,1000),(x+260,1000)],(255,240,200),None,.10) for x in(300,900,1500)];caja(c,-10,840,1940,250,0,(90,60,70),(50,34,46));cientifico(c,960,860,2.5,t,(60,66,90),(110,100,96),1,A(4,.8));caja(c,900,720,120,150,8,(150,104,70),(110,74,50));[circ(c,60+i*110,1080,50,(20,16,30)) for i in range(18)];rot(c,"«¡lo logramos!»",960,200,A(4,.78),84,AM);dato(c,"5 meses","en secreto",330,360,A(4,.05),64,CI)
def sonido_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=fondo(m,t,(40,60,90),(10,14,30),30,CI);u=((t-T[0])%2.4)/1.4;caja(c,150,360,240,360,20,(60,66,90),(34,38,56));circ(c,270,600,80,(24,26,38));circ(c,270,600,80+6*math.sin(t*30)*(u<1),(150,158,180),1,8);circ(c,270,450,40,(24,26,38));N=max(2,int(260*min(1,u)));poli(c,[(470+i*4.0,540-240*chirp(i/259)) for i in range(N)],CI,1,9,14)
        k=A(1,.55);x,y=1660,560+8*math.sin(t*4);k>0 and (relleno(c,ruta([(x-100,y),(x-90,y-90,x,y-90),(x+90,y-90,x+96,y-10),(x+80,y+80,x-10,y+80),(x-90,y+70,x-100,y)]),(190,130,80),(120,80,54),k,y-90,y+80),circ(c,x-60,y-80,54,(200,140,90),k),forma(c,[(x-108,y-90),(x-150,y-74),(x-106,y-64)],AM,None,k),circ(c,x-74,y-92,8,(20,20,26),k),forma(c,[(x+80,y-20),(x+190,y-60),(x+180,y-6)],(140,94,60),None,k),rot(c,"como un gorrión",1560,820,k,50,AM));rot(c,"tuuup",960,200,A(0,.75),90,AM)
    elif n==2:
        c=espacio(m,t);persona(c,360,1000,2.,CI,1,.5);c.save();c.translate(620,700);c.rotate(-30);caja(c,-120,-34,280,68,14,(200,206,222),(120,128,150));caja(c,150,-46,60,92,10,CO);c.restore();linea(c,620,760,540,1000,(120,128,150),1,14);linea(c,620,760,700,1000,(120,128,150),1,14);dish_=(1400,820);caja(c,1380,820,40,190,0,(150,158,180));c.save();c.translate(1400,780);c.rotate(-30);c.drawArc(skia.Rect.MakeLTRB(-210,-230,210,110),0,180,True,pin((220,226,240)));linea(c,0,60,0,-120,(150,158,180),1,8);circ(c,0,-120,14,CO);c.restore();rot(c,"siempre luz",960,180,A(2,.75),64,AM)
    elif n==3:
        k=A(3,.5);c=fondo(m,t,(50,50,50) if k<.5 else (100,50,90),(12,12,12) if k<.5 else (24,12,34),0,BL);caja(c,360,140,1200,680,10,(20,20,24));caja(c,384,164,1152,632,4,(150,150,150) if k<.5 else (110,170,220),(90,90,90) if k<.5 else (60,100,160));[persona(c,x,790,1.9,(120,120,120) if k<.5 else co,1,.5+.5*math.sin(t*4+x)) for x,co in((760,CO),(1160,CI))];k<.5 and [linea(c,(i*317+int(t*12)*91)%1150+385,166,(i*317+int(t*12)*91)%1150+385,794,BL,.18,3) for i in range(5)];rot(c,"película muda" if k<.5 else "¡con sonido!",960,930,1,62,BL if k<.5 else AM);k>=.5 and [c.drawArc(skia.Rect.MakeLTRB(960+s*620-r_,480-r_,960+s*620+r_,480+r_),-40 if s>0 else 140,80,False,pin(AM,.9*(1-r_/300),9)) for s in(-1,1) for r_ in[((t*200)%80)+80*i for i in range(3)]]
    else:c=espacio(m,t,k=.35);k=A(4,.55);circ(c,960,460,150,(2,2,6));circ(c,960,460,150,(60,60,80),.5,4);[circ(c,960,460,r_,AM,k*(1-r_/800),8,12) for r_ in[160+((t*260)%130)+130*i for i in range(5)]];rot(c,"no brilla... pero suena",960,950,A(4,.35),66,AM)
def oro(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=espacio(m,t);k=R(0,.2,0,1);D=520*(1-.6*k);z=t*(2+3*k);[estr(c,960+s*D*math.cos(z),500+s*D*.4*math.sin(z),46,t) for s in(-1,1)];rot(c,"dos estrellas de neutrones",960,960,A(0,.5),58,CI)
    elif n==1:
        paisaje(m,t,dia=0,monte=.7,estrellas=1.);c=m.lienzo(.6);k=A(1,.55);g=(1500,240);[(lambda x:(caja(c,x-60,860,120,90,4,(200,206,222),(130,138,160)),c.drawArc(skia.Rect.MakeLTRB(x-70,790,x+70,930),180,180,True,pin((224,230,242))),(lambda z:(c.save(),c.translate(x,860),c.rotate(math.degrees(z)),caja(c,20,-14,90,28,6,(110,118,146)),c.restore()))(lerp(-1.6,math.atan2(g[1]-860,g[0]-x),R(1,.1,1,.35)))))(200+i*300) for i in range(6)];resplandor(c,*g,170,(255,190,120),k*(1-.4*R(1,.8,1,1)));circ(c,*g,13,BL,k,0,30);circ(c,*g,70,CI,k,5,8,[12,10]);dato(c,"70 observatorios","mirando al mismo punto",600,250,A(1,.2),76,AM)
    elif n==2:c=fondo(m,t,(60,40,90),(14,10,28),40,AM);ficha(c,560,480,560,460,"lo vimos","",1,ORO,lambda c:(resplandor(c,0,-30,170,ORO,.9),circ(c,0,-30,36,BL)));ficha(c,1360,480,560,460,"lo oímos","",A(2,.4),CI,lambda c:poli(c,[(-200+i*2.,-30-90*chirp(i/200)) for i in range(201)],CI,1,6,10));rot(c,"por primera vez",960,170,A(2,.05),64,AM)
    elif n==3:
        c=espacio(m,t);r=np.random.default_rng(5);u=min(1,(t-T[3])/2.5);resplandor(c,700,520,560,(255,190,90),.8);[(lambda z,d:circ(c,700+d*u*math.cos(z),520+d*u*math.sin(z),4+7*r.random(),ORO,.9,0,10))(r.random()*6.28,80+460*r.random()) for _ in range(150)];dato(c,"oro","varias Tierras de oro",1480,480,A(3,.35),150,ORO)
    else:
        c=fondo(m,t,(80,60,50),(24,18,22),30,ORO);relleno(c,ruta([(560,1090),(600,820,700,760),(760,560),(790,330,850,330),(910,330,910,560),(920,760),(1000,740,1010,820),(1040,980,1000,1090)]),PIEL,(180,124,96),1,330,1090);c.drawOval(skia.Rect.MakeLTRB(752,560,924,640),pin(ORO,1,34));c.drawOval(skia.Rect.MakeLTRB(752,556,924,632),pin((255,240,180),.8,8));resplandor(c,840,600,260,ORO,.5+.2*math.sin(t*3));k=A(4,.3);[circ(c,840,600,r_,AZN,.5*k*(1-r_/700),6,10) for r_ in[((t*160)%110)+110*i+100 for i in range(5)]];rot(c,"el recuerdo de un temblor",1440,420,A(4,.75),50,AM)
def sorpresa(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(3)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(30,30,50),(8,8,16),0);k=R(0,.1,0,.6);caja(c,560,160,800,700,8,(120,84,60),(80,56,42));caja(c,584,184,752,652,0,(10,12,30));r=np.random.default_rng(3);[circ(c,600+720*r.random(),200+620*r.random(),1.5+2*r.random(),BL,.9) for _ in range(120)];agn(c,960,500,150*k,1);[forma(c,[(960+s*376,184),(960+s*(376+230*k),130),(960+s*(376+230*k),890),(960+s*376,836)],(150,106,74),(110,76,54)) for s in(-1,1)]
    elif n==1:c=espacio(m,t);agn(c,560,480,90,1);agn(c,1300,480,300*R(1,0,1,.3)+1);rot(c,"lo esperado",560,720,1,50,CI);rot(c,"demasiado grande",1300,930,A(1,.25),58,CO)
    else:
        c=espacio(m,t,k=.6);P={0:[(300+i*190,190,42) for i in range(4)]+[(1120+i*190,190,42) for i in range(4)],1:[(395,430,64),(775,430,64),(1215,430,64),(1595,430,64)],2:[(585,670,94),(1405,670,94)],3:[(960,890,130)]};al=[A(2,.05),A(2,.3),A(2,.5),A(2,.72)]
        for g in(0,1,2):[linea(c,x,y,*P[g+1][i//2][:2],AZN,.6*al[g+1],6) for i,(x,y,_) in enumerate(P[g])]
        [agn(c,x,y,r_,al[g]) for g in P for x,y,r_ in P[g]];rot(c,"abuelos",150,90,al[0],38,BL);rot(c,"nieto",1290,900,al[3],50,AM)
def futuro(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:c=espacio(m,t);r=np.random.default_rng(8);k=R(0,.05,0,.8);[(lambda x,y,f:f<k and (agn(c,x,y,13),circ(c,x,y,13+((t*40+i*17)%70),AZN,.6*(1-((t*40+i*17)%70)/70),3)))(100+1720*r.random(),100+760*r.random(),r.random()) for i in range(110)];rot(c,"cientos de choques",960,980,A(0,.25),66,AM)
    elif n==1:
        m.cielo(90+t*.2,8,.6,.8);m.esfera(230,860,130,0,rot=t*.02,T=t,L=(.6,.2,.8));c=m.lienzo(.6);z=t*.12;P=[(1080+400*math.cos(z+i*2.094-PI/2),510+350*math.sin(z+i*2.094-PI/2)) for i in range(3)];[linea(c,*P[i],*P[(i+1)%3],CO,.9,7,16) for i in range(3)];[(c.drawOval(skia.Rect.MakeLTRB(x-70,y-34,x+70,y+34),pin((60,80,150))),caja(c,x-34,y-26,68,52,10,(220,226,240),(150,158,178))) for x,y in P];dato(c,"2,5 millones de km","cada lado",1080,520,A(1,.4),66,AM);rot(c,"LISA",1080,960,A(1,.15),60,CI)
    elif n==2:c=espacio(m,t,k=.4);k=R(2,.2,2,.7);resplandor(c,960,500,900*k,(255,200,140),.9*k);circ(c,960,500,30+30*math.sin(t*8)*.2,BL,k,0,60);[circ(c,960,500,r_,(255,230,200),k*.7*max(0,1-r_/1000),12,20) for r_ in[((t*200)%120)+120*i for i in range(8)]];rot(c,"el eco del Big Bang",960,960,A(2,.35),66,AM)
    else:c=fondo(m,t,(70,60,80),(22,18,30),30,AM);c.save();c.translate(960,480);c.rotate(-3);caja(c,-420,-300,840,620,8,(244,242,236));caja(c,-380,-260,760,440,4,(12,14,30));poli(c,[(-360+i*4,-40-190*(.3+.7*math.sin(i*.05)**2)*math.sin(i*.55+t*5)*(1-abs(i-90)/130)) for i in range(181)],AM,1,6,12);texto(c,"el universo, recién nacido",0,260,48,(50,50,70),1,"Bold","c",False);c.restore();rot(c,"una foto... en audio",960,960,A(3,.55),60,AM)
def cierre(m,t,q):
    c=espacio(m,t);z=t*1.6;L=[(500+s*80*math.sin(z),1510+s*190*math.cos(z)) for s in(-1,1)];[c.drawOval(skia.Rect.MakeLTRB(1510-r_*1.4,500-r_*.7,1510+r_*1.4,500+r_*.7),pin(AZN,.45*max(0,1-r_/520),6,10)) for r_ in[((t*130)%100)+100*i for i in range(6)]];[agn(c,x,y,64) for y,x in sorted(L)];cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(90,8,.6,.8);c=m.lienzo(.9);[c.drawOval(skia.Rect.MakeLTRB(1420-r_*1.2,540-r_,1420+r_*1.2,540+r_),pin(AZN,.8*max(0,1-r_/900),14,20)) for r_ in range(160,900,95)];agn(c,1270,600,150);agn(c,1580,480,130,1,(120,170,255));return c
