from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
HI=(255,140,60);FR=(120,180,255);MO=(255,206,90)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,**k):paisaje(m,t,**{**dict(dia=1,nubes=.3,monte=0),**k});return m.lienzo(.4)
def suelo(c,y=900,A_=(110,160,100),B_=(60,96,60)):caja(c,-10,y,1940,1100-y,0,A_,B_)
def cuarto(m,t,A_=(56,60,96),co=AM):c=fondo(m,t,A_,tuple(v*.26 for v in A_),0,co);return c
def elec(c,x,y,r=20,a=1.):resplandor(c,x,y,r*3,CI,.7*a);bola(c,x,y,r,CI,a,r*.6)
def moneda(c,x,y,r,z,a=1.):
    w=max(.06,abs(math.cos(z)));c.save();c.translate(x,y);c.scale(w,1);circ(c,0,0,r,(200,150,50),a);circ(c,0,0,r*.9,MO,a);circ(c,0,0,r*.76,(200,150,50),a,4);texto(c,"C" if math.cos(z)>0 else "+",0,r*.34,r*.95,(150,100,30),a,"ExtraBold","c",False);c.restore()
def paquete(c,x,y,L,t,co=CI,a=1.,amp=60,lam=46):
    """Ola localizada."""
    P=[(x+u*L,y+amp*math.exp(-(u*2.4)**2)*math.sin(u*L/lam*2*PI/1.-t*9)) for u in np.linspace(-1,1,120)];poli(c,P,co,a,6,12)
def pared(c,x,y0,y1,w=60,a=1.,co=(150,110,90)):
    caja(c,x-w/2,y0,w,y1-y0,4,co,tuple(v*.6 for v in co),a);[linea(c,x-w/2,y,x+w/2,y,tuple(v*.45 for v in co),a,3) for y in np.arange(y0+40,y1,40)]
# --- doble rendija vista desde arriba: emisor izq, pared en x=900, pantalla en x=1600
XR=900;XP=1600;R1,R2=440,640
def mesa_r(c,a=1.):
    for y0,y1 in((120,R1-34),(R1+34,R2-34),(R2+34,960)):caja(c,XR-14,y0,28,y1-y0,4,(190,198,216),(110,120,146),a)
    caja(c,XP,120,30,840,6,(230,234,244),(160,168,190),a)
def inten(y,k=1.,modo=2):
    if modo==2:return (math.cos((y-540)*PI/118)**2)*math.exp(-((y-540)/270)**2)
    return math.exp(-((y-R1+30)/46)**2)+math.exp(-((y-R2-30)/46)**2)
def franjas(c,a,modo=2,co=CI):[caja(c,XP+36,y,150,7,0,co,None,a*min(1,inten(y+3,1,modo))) for y in range(130,950,7)]
def ondas_r(c,t,a=1.,co=CI,x0=240):
    c.save();c.clipRect(skia.Rect.MakeLTRB(x0,120,XR-14,960));[circ(c,x0,540,r,co,a*.6,4) for r in[((t*150)%60)+60*i for i in range(12)]];c.restore();c.save();c.clipRect(skia.Rect.MakeLTRB(XR+14,120,XP,960))
    for y in(R1,R2):[circ(c,XR+14,y,r,co,a*.62*(1-r/1000),4) for r in[((t*150)%60)+60*i for i in range(14)]]
    c.restore()
def puntos(c,N,modo=2,sem=1,a=1.,co=CI,W_=150):
    r=np.random.default_rng(sem);k=0;i=0
    while k<N and i<9000:
        i+=1;y=130+820*r.random();v=r.random();x=XP+38+W_*r.random()
        if v<inten(y,1,modo):circ(c,x,y,4,co,a);k+=1
def emisor(c,a=1.,co=(150,158,180)):caja(c,90,480,130,120,16,co,tuple(v*.55 for v in co),a);caja(c,215,518,40,44,6,(60,66,86),None,a)
def gancho(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=cuarto(m,t,(70,80,110));suelo(c,900,(120,90,70),(76,54,42));pared(c,1400,200,900,120);persona(c,320,1000,2.,CI,1,.5+.4*math.sin(t*4));u=(t*.8)%1;x=lerp(460,1310,1-abs(2*u-1));bola(c,x,680-190*math.sin(PI*(abs(2*u-1))) if 0 else 680-120*math.sin(PI*u*2)**2,40,CO);rot(c,"rebota siempre",860,200,A(0,.4),60,AM)
    elif n==1:
        c=cuarto(m,t,(40,50,100),CI);pared(c,960,140,940,70);u=((t-T[1])%3.2)/3.2;k=sm(u,.42,.62);elec(c,lerp(260,880,min(1,u/.45)),540,26,1-k);elec(c,lerp(1040,1700,max(0,(u-.5)/.5)),540,26,k);rot(c,"del otro lado",1400,240,A(1,.4),60,CI)
    elif n==2:c=cuarto(m,t,(60,44,110),VI);k=A(2,0);[(elec(c,960+s*330,460+20*math.sin(t*2),54,.55+.25*math.sin(t*5+s))) for s in(-1,1)];[elec(c,960+430*math.sin(i*2.4+t*.6),460+230*math.sin(i*1.7+t*.8),16,.35) for i in range(16)];rot(c,"en dos sitios a la vez",960,860,A(2,.05),62,AM)
    elif n==3:
        m.cielo(90+t*.2,8,.6,.6);m.esfera(520,500,290,1,T=t);c=m.lienzo(.7);k=A(3,.6);caja(c,1240,180,360,700,46,(40,44,60),(20,22,32),k);caja(c,1262,212,316,636,30,(90,170,240),(80,60,190),k);k>0 and [caja(c,1290+(i%3)*96,260+(i//3)*110,70,70,18,arco_iris(i,12),None,k) for i in range(12)];rot(c,"gracias a eso",960,980,A(3,.35),60,AM)
    else:c=cuarto(m,t,(40,30,70),VI);[caja(c,960-(420-i*44),330+i*74,2*(420-i*44),66,4,tuple(v*(1-i*.09) for v in (120,110,170))) for i in range(9)];resplandor(c,960,1000,420,CI,.8+.1*math.sin(t*3));titulo(c,t,q.f[4]-.2,"Física","cuántica",170)
def planck(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    if n<=0:c=cuarto(m,t,(70,44,44),HI);k=R(0,0,0,.6);co=(lerp(100,255,k),lerp(100,90,k),lerp(110,50,k));resplandor(c,960,520,520,HI,.8*k);c.save();c.translate(960,520);c.rotate(-8);caja(c,-460,-50,920,100,20,co,tuple(v*.75 for v in co));c.restore();rot(c,"¿por qué rojo?",960,860,A(0,.4),64,AM)
    elif n==1:c=cuarto(m,t,(84,70,60));caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));cientifico(c,500,1000,2.5,t,(46,46,60),(120,110,104),1,.2,barba=False);dato(c,"1900","Max Planck",1280,320,A(1,.08),130,AM);rot(c,"«un acto de desesperación»",1280,640,A(1,.7),52,CO)
    elif n==2:
        c=cuarto(m,t,(50,60,100),CI);suelo(c,900,(70,80,120),(40,46,76));forma(c,[(120,900),(820,420),(820,900)],(120,130,170),(70,78,116));u=.5+.5*math.sin(t*1.2);bola(c,lerp(160,790,u),lerp(832,400,u),34,AM);rot(c,"rampa",470,980,1,50,BL)
        k=A(2,.42);[caja(c,1080+i*140,900-(i+1)*110,140,(i+1)*110,0,(120,130,170),(70,78,116),k) for i in range(5)];j=int(2.5+2.5*math.sin(t*1.1))%5 if 1 else 0;z=(t*1.4)%8;j=[0,1,2,3,4,3,2,1][int(z)];bola(c,1150+j*140,900-(j+1)*110-36,34,CI,k);rot(c,"escalera",1430,980,k,50,BL);rot(c,"nunca en el medio",960,200,A(2,.85),60,CO)
    elif n==3:c=cuarto(m,t,(56,70,70),VE);[moneda(c,420+i*270,460,[120,104,90,78,64][i],.3*math.sin(t*2+i)) for i in range(5)];rot(c,"la más pequeña",1500,640,A(3,.3),48,AM);k=A(3,.6);k>0 and (c.save(),c.clipRect(skia.Rect.MakeLTRB(860,700,960,960)),moneda(c,960,820,90,0,k),c.restore(),[linea(c,960-110*s,720,960+110*s,920,CO,k,16,8) for s in(-1,1)])
    elif n==4:c=cuarto(m,t,(60,50,100),VI);r=np.random.default_rng(2);[(lambda x,y,b:caja(c,x-30,y-30+14*math.sin(t*2+b*9),60,60,12,arco_iris(int(b*10),10),None,.9))(120+1680*r.random(),140+560*r.random(),r.random()) for _ in range(36)];rot(c,"cuántica = en porciones",960,880,A(4,.35),72,AM)
    else:c=cuarto(m,t,(84,70,60));caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));cientifico(c,500,1000,2.5,t,(46,46,60),(200,200,206),1,0);rot(c,"«solo es un truco»",1240,420,1,60,BL);k=R(5,.45,5,.6);linea(c,950,404,950+580*k,404,CO,1 if k>0 else 0,12);rot(c,"era verdad",1240,620,A(5,.65),84,VE)
def bronce(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=dia_(m,t);suelo(c,860,(236,214,150),(200,168,104));persona(c,480,1000,2.,(255,120,110));rot(c,"en la playa",480,1040,1,40,BL);caja(c,960,-10,970,1100,0,(84,64,70),(44,32,40));persona(c,1260,1000,2.,CI);resplandor(c,1620,760,300,HI,.8);caja(c,1500,560,260,420,20,(90,94,110),(50,52,66));[caja(c,1530,610+i*76,200,34,17,(255,140+20*math.sin(t*4+i),60)) for i in range(4)];rot(c,"junto a la estufa",1440,1040,1,40,BL);caja(c,954,-10,12,1100,0,BL)
    elif n==1:
        c=cuarto(m,t,(56,56,90));caja(c,954,60,8,960,4,BL,None,.4);r=np.random.default_rng(4);[(lambda x,u:circ(c,x,-20+u*980,20,(255,210,170)))(100+780*r.random(),(t*.45+r.random())%1) for _ in range(34)];k=A(1,.55);[(lambda x,y:(bola(c,x,y,92,(110,80,220),k),[circ(c,x+dx,y+dy,9,(30,20,70),k) for dx,dy in((-16,-34),(12,-38),(0,-12))]))(1240+i*430,(-120+((t*.35+i*.5)%1)*1200)) for i in range(2)];rot(c,"estufa",490,1010,1,56,HI);rot(c,"ultravioleta",1440,1010,k,56,VI)
    elif n==2:
        c=cuarto(m,t,(90,66,56));caja(c,-10,820,1940,270,0,(190,140,90),(130,90,58));g=q(2,.38);h=t-g;f=sm(h,0,.7)
        for i,(dx,dy) in enumerate(((0,0),(90,-30),(90,30),(180,-60),(180,0),(180,60))):
            c.save();c.translate(1360+dx+f*(60+40*i),800+dy);c.rotate(f*(70+14*i)*(1 if i%2 else -1));relleno(c,ruta([(-30,0),(-44,-70,-22,-130),(-34,-190,0,-196),(34,-190,22,-130),(44,-70,30,0)]),BL,(190,196,214),1,-196,0);caja(c,-21,-146,42,14,0,CO);c.restore()
        if h<0:r=np.random.default_rng(2);[(lambda u,y:circ(c,lerp(100,1320,u) if u<.8 else lerp(1076+0,760,(u-.8)/.2),y-120*math.sin(u*PI),20,(255,240,220)))((t*.8+r.random())%1,620+150*r.random()) for _ in range(22)]
        else:x=lerp(100,2100,min(1,h*.62+.0));bola(c,x,740,90,(110,80,220));[circ(c,x+90*.4*math.cos(t*9+j),740+36*math.sin(t*9+j),9,(30,20,70)) for j in(0,.8,1.6)]
        rot(c,"una sola basta" if h>0 else "ni mil alcanzan",960,220,1,66,AM)
    else:c=cuarto(m,t,(84,70,60));caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));cientifico(c,560,1000,2.5,t,(96,84,80),(220,220,226),1,.7);bola(c,1240,460,150,MO,1,40);circ(c,1240,460,122,(190,140,40),1,6);texto(c,"NOBEL",1240,480,58,(140,94,20),1,"ExtraBold","c",False);rot(c,"por la luz en paquetes",1240,720,A(3,.2),54,AM);rot(c,"no por la relatividad",1240,820,A(3,.65),46,CO)
def rendijas(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    c=cuarto(m,t,(44,50,96),CI)
    if n<=0:mesa_r(c,R(0,.1,0,.4));emisor(c);rot(c,"doble rendija",1250,180,A(0,.5),62,AM)
    elif n==1:
        mesa_r(c);emisor(c);r=np.random.default_rng(3)
        for i in range(16):
            u=(t*.55+i/16)%1;s=i%2;ye=(R1-30 if s==0 else R2+30)+50*(r.random()-.5);yr=(R1,R2)[s];x=lerp(260,XP,u);bola(c,x,np.interp(x,[260,XR,XP],[540,yr,ye]),15,CO)
        franjas(c,R(1,.2,1,.7),1,CO);rot(c,"bolitas: 2 franjas",640,180,A(1,.5),52,CO)
    elif n==2:ondas_r(c,t,1,CI);mesa_r(c);franjas(c,R(2,.55,2,.95),2,CI);rot(c,"olas: muchas franjas",560,180,A(2,.75),52,CI)
    elif n==3:
        [panel(c,x-380,200,760,680,1) for x in(500,1420)];[caja(c,500-30+dx,300,60,400,8,CO) for dx in(-130,130)];[caja(c,1420+i*88-24,300,48,400,8,CI,None,1-abs(i)*.22) for i in range(-3,4)];rot(c,"bolitas",500,800,1,58,CO);rot(c,"olas",1420,800,A(3,.5),58,CI)
    else:
        mesa_r(c);emisor(c)
        for i in range(12):u=(t*.7+i/12)%1;x=lerp(260,XP,u);elec(c,x,np.interp(x,[260,XR,XP],[540,(R1,R2)[i%2],540+(i*137%560)-280]),11)
        if n==4:rot(c,"¿electrones?",560,180,A(4,.05),60,AM);k=A(4,.65);[(caja(c,XP+36,y-30,150,60,4,BL,None,.2*k),texto(c,"?",XP+111,y+22,60,AM,k,"ExtraBold")) for y in(R1-30,R2+30)]
        else:puntos(c,1500,2,1,1);rot(c,"¡muchas!",560,180,1,90,CO)
def uno(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=cuarto(m,t,(44,50,96),CI);mesa_r(c);emisor(c);u=((t-T[0])%1.6)/1.6
        if n<=0:x=lerp(260,XP,u);elec(c,x,np.interp(x,[260,XR,XP],[540,(R1,R2)[int((t-T[0])/1.6)%2],420+(int(t/1.6)*97)%260]),18);rot(c,"de a uno",560,180,A(0,.45),64,AM);puntos(c,int((t-T[0])/1.6)+1)
        else:k=R(1,.1,1,.8);N=int(3+1900*k**3);puntos(c,N);rot(c,f"{N} electrones".replace("000","000"),560,180,1,60,CI)
    elif n==2:c=cuarto(m,t,(30,34,70),CI);elec(c,960+50*math.sin(t),470,40);rot(c,"completamente solo",960,760,A(2,.2),62,BL);rot(c,"¿con quién se cruzó?",960,880,A(2,.6),62,AM)
    elif n==3:c=cuarto(m,t,(44,50,96),CI);u=((t-T[3])%4)/4;ondas_r(c,t,min(1,u*6)*(1-sm(u,.82,.88)));mesa_r(c);emisor(c);puntos(c,600,a=.5);u>.86 and (elec(c,XP+110,482,18,1),circ(c,XP+110,482,30+300*(u-.86),BL,1-(u-.86)*7,5));rot(c,"viaja como ola, llega como bolita",820,1020,A(3,.5),54,AM)
    else:
        c=dia_(m,t);caja(c,-10,-10,1940,1100,0,(120,176,110),(90,146,90));P=ruta([(250,540),(420,540,460,300),(600,230,960,230),(1320,230,1460,300),(1500,540,1680,540)]);Q=ruta([(250,540),(420,540,460,780),(600,850,960,850),(1320,850,1460,780),(1500,540,1680,540)]);[c.drawPath(p,pin((84,88,102),1,100)) for p in(P,Q)];[c.drawPath(p,pin(BL,.7,4,0,[26,22])) for p in(P,Q)]
        casa(c,190,600,1.) if 0 else (caja(c,90,460,200,170,6,(240,220,190),(200,176,140)),forma(c,[(70,460),(190,350),(310,460)],(200,84,70)));caja(c,1640,330,200,300,6,(150,160,190),(96,104,136));[caja(c,1662+a*56,352+b*56,36,34,2,(255,236,160)) for a in range(3) for b in range(4)]
        u=min(1,max(0,(t-T[4])/(q(4,.9)-T[4])));[(lambda p:persona(c,p.x(),p.y()+44,1.,CI,.75 if u<1 else 1))(skia.PathMeasure(p,False).getPosTan(u*skia.PathMeasure(p,False).getLength())[0] if not isinstance(skia.PathMeasure(p,False).getPosTan(0),type(None)) else None) for p in(P,Q)];u>=.97 and rot(c,"¡pum!",1480,540 if 0 else 420,1,80,CO)
def detector(c,x,y,a=1.,on=True):
    caja(c,x-46,y-30,92,60,12,(60,66,90),(36,40,58),a);circ(c,x+18,y,20,BL,a);circ(c,x+22,y,10,(30,40,80),a);circ(c,x-28,y-12,7,CO if on else GR,a)
def mirar(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=2:
        c=cuarto(m,t,(44,50,96),CI);on=True if n<2 else ((t-T[2])//1.7)%2==1
        if n<=0:on=t>q(0,.45)
        ondas_r(c,t,.25 if on else 1);mesa_r(c);emisor(c)
        if n<=0:franjas(c,1,2,CI);k=R(0,.35,0,.6);[detector(c,980,lerp(-100,y,k)) for y in(R1-80,R2+80)];rot(c,"a hacer trampa",500,180,A(0,.1),58,AM)
        else:franjas(c,1,1 if on else 2,CO if on else CI);on and [(detector(c,980,y),linea(c,980,y+(40 if y<540 else -40),915,R1 if y<540 else R2,CO,.8,4,8)) for y in(R1-80,R2+80)];rot(c,"mirado: 2 franjas" if on else "sin mirar: muchas",520,180,1,56,CO if on else CI)
    elif n==3:c=cuarto(m,t,(64,56,90),VI);[ficha(c,x,470,460,440,s,"",A(3,u),co,ic) for x,s,u,co,ic in((420,"una persona",.12,GR,lambda c:persona(c,0,130,1.5,CI)),(960,"una mente",.3,GR,lambda c:(circ(c,0,-10,90,(240,170,180)),[poli(c,[(-70+i*28+10*math.sin(y*.1),y) for y in range(-80,60,8)],(190,110,130),1,6) for i in range(6)])),(1500,"un choque",.62,VE,lambda c:(elec(c,50,-10,30),bola(c,-70+30*math.sin(t*4),-10,24,AM),flecha(c,-150,70,-20,20,AM,1,8))))];k=A(3,.42);[linea(c,x-s*170,300,x+s*170,640,CO,k,14,8) for x in(420,960) for s in(-1,1)];rot(c,"mirar = tocar",960,860,A(3,.72),80,AM)
    else:
        c=cuarto(m,t,(26,28,50),FR);caja(c,-10,900,1940,190,0,(50,50,76),(26,26,44))
        if t<q(4,.55):caja(c,720,560,560,220,50,(200,90,90),(130,50,56));caja(c,660,640,130,240,40,(200,90,90),(130,50,56));caja(c,1210,640,130,240,40,(200,90,90),(130,50,56));caja(c,760,720,480,130,30,(224,120,116),(160,70,74));u=(t*1.1)%1;bola(c,lerp(100,650,min(1,u*2)) if u<.5 else lerp(650,200,u*2-1),700-(90*math.sin(u*2*PI) if u>.5 else 0)*-1,22,AM);rot(c,"ni se entera",1000,300,A(4,.35),58,AM)
        else:h=t-q(4,.55);x,y=1280+90*math.sin(h*7)+120*h*0,430+70*math.sin(h*9);f=abs(math.sin(t*14));[c.drawOval(skia.Rect.MakeLTRB(*sorted((x,x+s*95*(.3+.7*f))),*(0,0))) if 0 else forma(c,[(x,y),(x+s*100*(.3+.7*f),y-80),(x+s*110*(.3+.7*f),y+10),(x+s*70*(.3+.7*f),y+70)],VI,(120,70,220)) for s in(-1,1)];linea(c,x,y-34,x,y+44,(40,30,60),1,12);persona(c,360,1000,2.2,CI,1,.5+.5*math.sin(t*9));[bola(c,lerp(480,1900,u),640-250*math.sin(u*2.4),30,CO) for u in[((t*.9+i/3)%1) for i in range(3)]];rot(c,"una mariposa, a pelotazos",960,960,1,56,AM)
def gatito(c,x,y,e,a=1.,vivo=True,co=(110,104,130)):
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);vivo or c.rotate(0);relleno(c,ruta([(-70,120),(-100,0,0,-10),(100,0,70,120),(0,140,-70,120)]),co,tuple(v*.6 for v in co),a,-10,130);poli(c,[(70+60*math.sin(u*2.6),110-u*100) for u in np.linspace(0,1,20)],co,a,20);[forma(c,[(s*66,-60),(s*62,-140),(s*14,-96)],co,None,a) for s in(-1,1)];circ(c,0,-46,70,co,a)
    for s in(-1,1):
        if vivo:circ(c,s*27,-54,15,(200,240,120),a);c.drawOval(skia.Rect.MakeLTRB(s*27-4,-67,s*27+4,-41),pin((20,20,26),a))
        else:[linea(c,s*27-11,-54-d*11,s*27+11,-54+d*11,BL,a,6) for d in(-1,1)]
        [linea(c,s*24,-22+j*8,s*92,-34+j*16,BL,a*.7,3) for j in(0,1,2)]
    forma(c,[(-8,-32),(8,-32),(0,-22)],(255,150,160),None,a);c.restore()
def gato(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=cuarto(m,t,(56,44,110),VI);[elec(c,960+s*300,480,50,.5+.35*math.sin(t*5+s*1.5)) for s in(-1,1)];paquete(c,960,480,420,t,VI,.6,50,90);rot(c,"superposición",960,780,A(0,.6),84,AM)
    elif n==1:
        c=cuarto(m,t,(80,60,56));caja(c,-10,760,1940,330,0,(150,104,72),(96,64,44));k=R(1,.82,1,.88)
        if k<.5:c.drawOval(skia.Rect.MakeLTRB(800,770,1120,810),pin((60,38,28),.6));moneda(c,960,630,150,t*9);rot(c,"¿cara?",420,400,A(1,.2),60,AM);rot(c,"¿cruz?",1500,400,A(1,.3),60,CI);rot(c,"las dos, girando",960,230,A(1,.5),64,BL)
        else:c.save();c.translate(960,860);c.scale(1,.45);moneda(c,0,0,190,0);c.restore();rot(c,"tuvo que decidirse",960,300,1,66,CO)
    elif n==2:c=cuarto(m,t,(84,70,60));caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));cientifico(c,520,1000,2.5,t,(70,90,80),(80,64,54),1,.8);[circ(c,506+s*24 if 0 else 520+s*26,1000-2.5*152,20,(40,40,50),0,5) for s in(-1,1)];rot(c,"Erwin Schrödinger",1220,280,A(2,.02),56,AM);rot(c,"«¡ridículo!»",1220,440,A(2,.4),70,CO);gatito(c,1220,760,1.5,A(2,.8))
    elif n==3:
        c=cuarto(m,t,(60,56,90),VI);caja(c,460,240,1000,640,12,(190,150,100),(140,104,66));caja(c,500,280,920,560,6,(36,32,50),(22,20,34));z=.5+.5*math.sin(t*3);gatito(c,820,690,1.6,.25+.75*z,True);gatito(c,820,690,1.6,1-z,False,(150,150,170));atomo(c,1220,440,70,t,1,2,AM);caja(c,1180,640,80,150,16,(120,220,120),(60,130,70));caja(c,1196,606,48,40,6,(200,206,222));rot(c,"veneno",1220,830-0,1,36,VE);linea(c,1220,510,1220,600,BL,.7,4,0,[10,10]);rot(c,"vivo y muerto",960,980,A(3,.55),64,AM)
    else:c=cuarto(m,t,(80,50,70),RO if 0 else CO);[(c.save(),c.translate(x,y),c.rotate(z),caja(c,-150,-190,300,380,10,(244,242,236)),caja(c,-130,-170,260,270,6,co),c.restore(),gatito(c,x,y,.9)) for x,y,z,co in((420,470,-6,(120,200,240)),(960,440,3,(255,200,110)),(1500,480,-3,(200,150,255)))];rot(c,"era una burla",960,880,A(4,0),68,AM)
def duda(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    def auto(c,x,y,e,a=1.):c.save();c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-220,0),(-210,-40,-110,-46),(-60,-90,10,-86),(60,-50,220,-20),(226,0)]),CO,(150,30,40),a,-90,0);caja(c,-240,-84,50,16,4,(40,44,60),None,a);linea(c,-200,-74,-190,-30,(40,44,60),a,8);[(circ(c,X,2,36,(26,28,38),a),circ(c,X,2,14,(170,176,194),a)) for X in(-140,130)];circ(c,-20,-84,20,AM,a);c.restore()
    if n<=0:c=cuarto(m,t,(50,56,100),CI);r=np.random.default_rng(1);[elec(c,960+230*r.normal()+20*math.sin(t*3+i),460+110*r.normal(),12,.5) for i in range(40)];rot(c,"incertidumbre",960,840,A(0,.5),84,AM)
    elif n==1:
        c=cuarto(m,t,(56,64,80));[(caja(c,x-410,240,820,520,8,(244,242,236)),caja(c,x-384,266,768,430,4,(150,200,236),(200,220,236)),caja(c,x-384,600,768,96,0,(96,98,110))) for x in(500,1420)];auto(c,500,630,1.35);k=A(1,.55);c.save();c.clipRect(skia.Rect.MakeLTRB(1036,266,1804,696));[auto(c,1200+i*24,630,1.35,.10*k) for i in range(20)];[linea(c,1050,500+i*34,1780,500+i*34,BL,.4*k,4) for i in range(4)];c.restore();rot(c,"dónde está",500,860,A(1,.3),56,CI);rot(c,"que corre",1420,860,A(1,.72),56,AM)
    elif n==2:
        c=cuarto(m,t,(50,56,100),CI);k=.5+.5*math.sin((t-T[2])*1.3-1.57);s=lerp(300,34,k);r=np.random.default_rng(2);[elec(c,620+s*r.normal()*.8,420+s*r.normal()*.5,10,.5) for i in range(46)];z=lerp(.05,1.5,k);[flecha(c,1380,420,1380+260*math.cos(b),420+260*math.sin(b),AM,.75,8) for b in np.linspace(-z,z,9)];rot(c,"dónde",620,800,1,56,CI);rot(c,"hacia dónde",1430,800,1,56,AM)
    else:c=cuarto(m,t,(50,44,90),VI);k=A(3,.62);caja(c,300,300,480,330,20,(50,54,70),(28,30,42));circ(c,540,465,110,(20,22,32));circ(c,540,465,80,(70,110,180));circ(c,510,436,20,BL,.7);caja(c,340,262,110,44,8,(50,54,70));kk=A(3,.35);[linea(c,540-s*230,300,540+s*230,630,CO,kk,14,8) for s in(-1,1)];rot(c,"no es la cámara",540,760,kk,54,CO);elec(c,1380,460,60,.4+.3*math.sin(t*4));rot(c,"las dos respuestas",1380,680,k,54,AM);rot(c,"no existen a la vez",1380,770,k,54,AM)
def grande(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    def sillon(c,x,y,e,a):[caja(c,x+e*X,y+e*Y,e*W_,e*H_,e*r_,A_,B_,a) for X,Y,W_,H_,r_,A_,B_ in((-200,-240,400,200,50,(90,150,200),(50,90,140)),(-260,-150,100,190,40,(90,150,200),(50,90,140)),(160,-150,100,190,40,(90,150,200),(50,90,140)),(-170,-80,340,110,30,(120,180,224),(70,120,170)))]
    if n<=0:c=cuarto(m,t,(90,76,64));caja(c,-10,820,1940,270,0,(150,110,78),(96,66,46));caja(c,945,60,30,1020,0,(230,220,204));k=A(0,.55);[sillon(c,x,840,1.3,.35+.25*math.sin(t*4+x)) for x in(480,1440)];texto(c,"¿?",480,360,120,AM,k,"ExtraBold");texto(c,"¿?",1440,360,120,AM,k,"ExtraBold")
    elif n==1:c=cuarto(m,t,(50,60,100),CI);gatito(c,960,620,2.4);r=np.random.default_rng(3);[(lambda u,z:bola(c,960+lerp(900,170,min(1,u*2) if u<.5 else 2-2*u)*math.cos(z+(u>.5)*.5),560+lerp(560,170,min(1,u*2) if u<.5 else 2-2*u)*math.sin(z+(u>.5)*.5),10,(180,220,255)))((t*.9+r.random())%1,r.random()*6.28) for _ in range(70)];rot(c,"cada choque es una mirada",960,980,A(1,.5),60,AM)
    elif n==2:c=cuarto(m,t,(70,90,80),VE);r=np.random.default_rng(5);[persona(c,80+i%16*120+30*math.sin(t*6+i*2),560+(i//16)*200+14*abs(math.sin(t*7+i)),1.2,arco_iris(i%10,10),1,.5+.5*math.sin(t*5+i)) for i in range(16)];[persona(c,20+i*125+30*math.sin(t*6+i*2),1090,1.7,arco_iris((i*3)%10,10)) for i in range(16) if abs(20+i*125-960)>240];moneda(c,960+20*math.sin(t*9),820,120,t*9);rot(c,"imposible",960,180,A(2,.5),66,CO)
    elif n==3:
        c=cuarto(m,t,(30,40,76),CI);r=np.random.default_rng(6);c.save();c.translate(560,500);c.rotate(t*14);P=[(230*r.normal()*.62,230*r.normal()*.62) for _ in range(90)];[linea(c,*P[i],*P[(i*7+3)%90],GR,.25,4) for i in range(90)];[bola(c,x,y,17,(AM,CI,CO,BL)[i%4]) for i,(x,y) in enumerate(P)];c.restore();dato(c,"2.000 átomos","una sola molécula",1380,380,A(3,.4),92,AM);rot(c,"por varias ranuras a la vez",1380,640,A(3,.7),50,CI)
    else:c=espacio(m,t);k=(t-T[4]);[(elec(c,300,560,20),circ(c,620,560,54,AM),gatito(c,1000,600,1.),0)[-1]];m_=A(4,.4);circ(c,1500,540,170,(110,180,140),m_);circ(c,1500,540,170,BL,m_*.6,4);texto(c,"?",1500,600,170,BL,m_,"ExtraBold");flecha(c,240,800,1720,800,AM,1,10);rot(c,"¿hay un límite?",960,920,A(4,.0),62,AM)
def tunel(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    def colina(c,a=1.):relleno(c,ruta([(200,860),(640,860,760,560),(860,300,960,300),(1060,300,1160,560),(1280,860,1720,860),(1720,960),(200,960)]),(120,110,170),(60,54,100),a,300,960)
    if n<=0:c=cuarto(m,t,(40,50,100),CI);pared(c,960,140,940,70);u=((t-T[0])%3)/3;elec(c,lerp(260,880,u),540,30)
    elif n==1:
        c=cuarto(m,t,(40,50,100),CI);P=[(x,540-(170 if x<920 else 170*math.exp(-(x-920)/46) if x<1000 else 170*math.exp(-80/46))*math.sin(x*.045-t*6)) for x in range(120,1800,6)];pared(c,960,140,940,80,.75);poli(c,P,CI,1,8,14);k=A(1,.55);circ(c,1300,540,130,AM,k,7,10,[16,12]);rot(c,"un poquito asoma",1400,760,k,56,AM)
    elif n==2:c=cuarto(m,t,(40,50,100),CI);colina(c);u=((t-T[2])%3)/3;k=sm(u,.4,.55);linea(c,740,760,1180,760,AM,.6,6,8,[18,14]);elec(c,lerp(260,740,min(1,u/.42)),lerp(830,760,min(1,u/.42)),28,1-k);elec(c,lerp(1180,1660,max(0,(u-.52)/.48)),lerp(760,830,max(0,(u-.52)/.48)),28,k);rot(c,"efecto túnel",960,200,A(2,.05),84,AM)
    elif n==3:
        if t<q(3,.8):
            c=cuarto(m,t,(110,60,30),HI);d=lerp(560,190,abs(math.sin((t-T[3])*1.1)));[(resplandor(c,960+s*d,500,200,CO,.8),bola(c,960+s*d,500,80,CO,1,20),texto(c,"+",960+s*d,536,110,BL,1,"ExtraBold")) for s in(-1,1)];k=max(0,1-(d-190)/160);[flecha(c,960+s*60,500,960+s*(60+50*k),500,BL,k,12) for s in(-1,1)];rot(c,"se repelen",960,800,A(3,.4),64,AM)
        else:m.cielo(90,8,.6,.8);c=m.lienzo(.6);circ(c,960,520,290,(60,46,44));r=np.random.default_rng(1);[circ(c,960+250*math.cos(i*2.4)*math.sqrt(i/30),520+250*math.sin(i*2.4)*math.sqrt(i/30),16+20*r.random(),(80,60,56),.7) for i in range(30)];rot(c,"debería estar apagado",960,960,1,62,CO)
    elif n==4:c=cuarto(m,t,(110,60,30),HI);colina(c);r=np.random.default_rng(3);[(lambda u,y,ok:(lambda x:bola(c,x,y,18,CO if not ok else AM,.95))(lerp(220,1700,u) if ok else lerp(220,690,1-abs(2*u-1))))((t*(.5+.4*r.random())+r.random())%1,700+130*r.random(),i<2) for i in range(34)];rot(c,"casi nunca... pero alcanza",960,180,A(4,.4),64,AM)
    else:c=dia_(m,t,ocaso=.3);suelo(c);sx,sy=1500,260;persona(c,620,1000,3.,CI,1,.2);[linea(c,1400-i*30,330+i*16,770-i*8,560+i*26,MO,.35+.15*math.sin(t*3+i),10,12) for i in range(5)];rot(c,"era imposible",1360,820,A(5,.6),70,AM)
def dado(c,x,y,L,n_,ang=0,co=BL,a=1.):
    c.save();c.translate(x,y);c.rotate(ang);caja(c,-L/2,-L/2,L,L,L*.18,co,tuple(v*.75 for v in co),a);d=L*.26;P={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0)]}[n_];[circ(c,X*d,Y*d,L*.09,(30,34,60),a) for X,Y in P];c.restore()
def guante(c,x,y,e,s,co,a=1.):
    c.save();c.translate(x,y);c.scale(e*s,e);caja(c,-60,-20,120,130,30,co,tuple(v*.6 for v in co),a);[caja(c,-58+i*30,-110+abs(i-1.4)*14,27,130,13,co,None,a) for i in range(4)];c.save();c.translate(58,50);c.rotate(38);caja(c,-14,-96,30,110,15,co,None,a);c.restore();caja(c,-66,96,132,34,8,BL,None,a);c.restore()
def enlace(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    if n<=0:c=cuarto(m,t,(40,40,70),FR);caja(c,360,640,1000,160,30,(130,90,64),(84,56,42));caja(c,420,560,860,120,40,(110,140,200),(70,90,150));caja(c,440,520,220,90,34,BL,(200,206,222));circ(c,560,500,62,PIEL_:=(226,176,140));relleno(c,ruta([(494,500),(480,420,560,424),(650,420,628,500),(560,450,494,500)]),(220,220,226),(190,190,200),1,420,500);[circ(c,X,500,7,(30,30,40)) for X in(542,580)];rot(c,"Einstein no dormía",960,260,A(0,.3),60,AM);[texto(c,"?",760+i*130,440-40*math.sin(t*2+i),80,AM,.8,"ExtraBold") for i in range(3)]
    elif n==1:
        k=R(1,.4,1,.8);c=espacio(m,t);d=lerp(110,690,k);paquete(c,960,480,d,t,VI,.7,46,80);[elec(c,960+s*d,480,44) for s in(-1,1)];rot(c,"juntas",960,700,1-k if k<1 else 0,56,AM);rot(c,"1.000 km",960,700,A(1,.8),60,AM)
    elif n==2:
        c=espacio(m,t);h=(t-T[2])%3.2;j=int((t-T[2])/3.2);v=[5,2,6,3][j%4];sp=h<1.5;f=int(t*14)%6+1;[(dado(c,960+s*560,460,250,(f if sp else (v if s<0 else 7-v)),t*500 if sp else 0,BL if s<0 else (190,225,255))) for s in(-1,1)];linea(c,560,460,1360,460,VI,.7,6,14,[8,18]);(not sp) and rot(c,"hacen juego",960,780,1,66,AM)
    elif n==3:
        c=cuarto(m,t,(84,70,60));k=R(3,.68,3,.78);[(caja(c,x-190,430,380,330,10,(190,150,100),(140,104,66)),) for x in(520,1400)]
        lerp(0,1,k);guante(c,520,lerp(600,320,k),1.3,1,CO,k);caja(c,330,560 if k>0 else 430,380,200,10,(190,150,100),(140,104,66));guante(c,1400,600,1.3,-1,CO,A(3,.88));rot(c,"izquierdo",520,860,A(3,.78),50,BL);rot(c,"derecho",1400,860,A(3,.88),50,BL);rot(c,"¿estaba escrito?",960,150,A(3,.2),62,AM)
    elif n==4:c=cuarto(m,t,(56,50,100),VI);guante(c,560,440,1.6,1,CO);k=A(4,.3);[linea(c,560-s*190,250,560+s*190,660,CO,k,18,10) for s in(-1,1)];rot(c,"no eran guantes",560,800,k,58,CO);k=A(4,.68);bola(c,1380,430,160,MO,k,40);circ(c,1380,430,130,(190,140,40),k,6);texto(c,"2022",1380,456,86,(140,94,20),k,"ExtraBold","c",False);rot(c,"Aspect, Clauser, Zeilinger",1380,700,k,44,AM)
    else:c=espacio(m,t);[dado(c,960+s*600,440,190,int(t*3)%6+1,0) for s in(-1,1)];k=A(5,.1);caja(c,860,370,200,140,8,(246,240,222),(226,214,190),k);poli(c,[(860,370),(960,456),(1060,370)],(180,150,110),k,5);k=A(5,.35);[linea(c,960-s*150,310,960+s*150,570,CO,k,18,10) for s in(-1,1)];rot(c,"no eliges qué número sale",960,780,A(5,.5),58,AM)
def usos(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(3)];n=sum(t>=x for x in T)-1
    if n<=0:c=cuarto(m,t,(60,60,90));caja(c,770,160,380,760,46,(40,44,60),(20,22,32));caja(c,794,196,332,688,30,(90,170,240),(80,60,190));[caja(c,826+(i%3)*96,250+(i//3)*120,74,74,18,arco_iris(i,15)) for i in range(15)]
    elif n==1:
        c=cuarto(m,t,(56,60,100),CI)
        def luz(c):resplandor(c,0,-10,170,(255,240,180),.9);circ(c,0,-20,60,(255,248,214));caja(c,-26,36,52,46,8,(160,168,190))
        def cod(c):[caja(c,-110+i*18,-80,(6,12,8,4)[i%4],130,0,BL) for i in range(13)];linea(c,-130,-14+50*math.sin(t*4),130,-14+50*math.sin(t*4),CO,1,7,14)
        def res(c):circ(c,0,-20,110,BL);circ(c,0,-20,66,(40,50,80));caja(c,-150,10,300,26,10,(170,180,204))
        def chip(c):caja(c,-80,-90,160,160,10,(40,60,70),(24,36,46));[caja(c,-60+(i%6)*21,-70+(i//6)*21,14,14,2,VE if (i*7+int(t*6))%5 else AM) for i in range(36)]
        [ficha(c,x,500,410,470,s,"",A(1,u),co,ic) for x,s,u,co,ic in((270,"teléfono",.03,VE,chip),(730,"luz LED",.42,AM,luz),(1190,"láser",.6,CO,cod),(1650,"resonancia",.85,CI,res))];rot(c,"todo esto es cuántica",960,880,A(1,.9),58,AM)
    else:c=cuarto(m,t,(60,46,100),VI);caja(c,380,380,560,230,30,(60,120,220),(30,60,140));caja(c,940,425,170,140,6,(210,216,230),(150,158,178));[caja(c,1000,455+i*50,60,26,2,(50,56,74)) for i in(0,1)];circ(c,430,495,24,(20,24,44));k=A(2,.3);pared(c,1420,330,660,50,k);[(lambda u:elec(c,lerp(1290,1560,u),410+i*50,11,k*(1-.8*math.exp(-((u-.5)/.14)**2))))((t*.6+i*.23)%1) for i in range(5)];rot(c,"efecto túnel",1420,740,k,48,CI);rot(c,"fantasmas en el llavero",960,900,A(2,.75),62,AM)
LAB=["###############","#S..#.....#...#","#.#.#.###.#.#.#","#.#...#...#.#.#","#.#####.###.#.#","#.....#.....#.#","###.#.#####.#.#","#...#.....#.#F#","###############"]
def dist_lab():
    D={(1,1):0};q=[(1,1)]
    while q:
        i,j=q.pop(0)
        for a,b in((0,1),(1,0),(0,-1),(-1,0)):
            p=(i+a,j+b)
            if LAB[p[0]][p[1]]!="#" and p not in D:D[p]=D[(i,j)]+1;q.append(p)
    return D
DL=dist_lab()
def camino():
    p=next((i,j) for i in range(9) for j in range(15) if LAB[i][j]=="F");C=[p]
    while DL[C[-1]]>0:C.append(next(x for a,b in((0,1),(1,0),(0,-1),(-1,0)) for x in[(C[-1][0]+a,C[-1][1]+b)] if x in DL and DL[x]==DL[C[-1]]-1))
    return C[::-1]
def compu(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=cuarto(m,t,(40,46,80),MO);[(caja(c,960-w/2,y,w,26,13,MO,(180,130,50)),[linea(c,960+dx*w/2,y+20,960+dx*w/2*.8,y+140,MO,.9,6) for dx in(-.8,-.4,0,.4,.8)]) for y,w in((160,760),(300,620),(440,480),(580,340))];caja(c,870,720,180,130,10,(40,60,90),(24,36,60));resplandor(c,960,785,150,CI,.6+.3*math.sin(t*3));rot(c,"computadora cuántica",1500,740,A(0,.4),58,AM)
    elif n==1:
        c=cuarto(m,t,(44,50,90),CI);L=86;x0,y0=960-15*L/2,130;ag=t>q(1,.45);mx=max(DL.values());PF=camino()
        if ag:
            k=R(1,.48,1,.8)*(mx+1);f=R(1,.84,1,.96);[caja(c,x0+j*L,y0+i*L,L+1,L+1,0,CI,(50,130,210),.85*sm(k,d-.2,d+.8)*(1-f*((i,j) not in PF))) for (i,j),d in DL.items()]
        [caja(c,x0+j*L,y0+i*L,L+1,L+1,0,(110,116,160),(80,86,126)) for i in range(9) for j in range(15) if LAB[i][j]=="#"]
        fi,fj=PF[-1];bola(c,x0+(fj+.5)*L,y0+(fi+.5)*L,24,MO,1,14)
        if not ag:
            H=[(1,1),(2,1),(3,1),(4,1),(5,1),(5,2),(5,3),(6,3),(7,3),(7,2),(7,1),(7,2),(7,3),(6,3),(5,3),(5,4),(5,5),(6,5),(7,5)];u=min(len(H)-1.01,max(0,(t-q(1,.12))*3.4));a_,b_=H[int(u)],H[int(u)+1];f=u%1;x,y=x0+(lerp(a_[1],b_[1],f)+.5)*L,y0+(lerp(a_[0],b_[0],f)+.5)*L;c.drawOval(skia.Rect.MakeLTRB(x-32,y-20,x+32,y+20),pin((206,206,216)));[circ(c,x+18,y-18*s,11,(236,180,190)) for s in(-1,1)];linea(c,x-32,y,x-66,y+10,(236,180,190),1,5)
        rot(c,"normal: un camino, luego otro" if not ag else "cuántica: todos a la vez",960,1000,1,56,AM if not ag else CI)
    elif n==2:c=cuarto(m,t,(50,70,90),VE);[ficha(c,x,480,560,500,s,"",A(2,u),co,ic) for x,s,u,co,ic in((560,"tu correo",.12,CO,lambda c:(caja(c,-130,-90,260,180,10,(246,240,222)),poli(c,[(-130,-90),(0,20),(130,-90)],(180,150,110),1,6),[linea(c,-s*170,-120,s*170,120,CO,1,14,8) for s in(-1,1)])),(1360,"medicinas",.6,VE,lambda c:([linea(c,120*math.cos(i*PI/3+t*.3),-20+120*math.sin(i*PI/3+t*.3),120*math.cos((i+1)*PI/3+t*.3),-20+120*math.sin((i+1)*PI/3+t*.3),BL,1,10) for i in range(6)],[bola(c,120*math.cos(i*PI/3+t*.3),-20+120*math.sin(i*PI/3+t*.3),32,(CI,CO,AM)[i%3]) for i in range(6)])))]
    else:c=cuarto(m,t,(44,50,90),CI);circ(c,960,500,300,(150,200,250),.12);circ(c,960,500,300,CI,.8,6,12);moneda(c,960,500,140,t*9);r=np.random.default_rng(2);[(lambda u,z:bola(c,960+lerp(900,318,min(1,2*u) if u<.5 else 2-2*u)*math.cos(z),500+lerp(700,318,min(1,2*u) if u<.5 else 2-2*u)*math.sin(z),11,(200,220,255)))((t*.7+r.random())%1,r.random()*6.28) for _ in range(30)];rot(c,"que nadie la toque",960,960,A(3,.5),62,AM)
def sentido(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=cuarto(m,t,(60,56,90),VI);[(persona(c,x,980,1.9,co,1,.5+.5*math.sin(t*3+x)),rot(c,s,x,470,A(0,u),54,co)) for x,co,s,u in((400,CI,"¡así!",.2),(960,AM,"¡no, así!",.35),(1520,CO,"¡nada de eso!",.5))];rot(c,"no nos ponemos de acuerdo",960,240,A(0,.6),60,BL)
    elif n==1:c=cuarto(m,t,(40,56,80),VE);panel(c,300,200,560,640,1);[(caja(c,350,260+i*90,60,60,12,VE),poli(c,[(362,292+i*90),(376,306+i*90),(400,274+i*90)],(20,60,40),1,8),caja(c,440,278+i*90,340-(i*53)%120,22,8,(150,160,190))) for i in range(6)];rot(c,"las cuentas: perfectas",580,920,1,50,VE);k=A(1,.45);caja(c,1180,300,360,360,30,(40,36,60),(16,14,28),k);texto(c,"?",1360,580,260,AM,k,"ExtraBold");rot(c,"qué pasa ahí abajo",1360,760,k,50,AM)
    elif n==2:
        c=cuarto(m,t,(44,40,90),VI);k=R(2,.05,2,.5)
        def rama(x,y,an,L,g,i):
            if g>5:return
            f=min(1,max(0,k*6.5-g));X,Y=x+L*math.cos(an)*f,y+L*math.sin(an)*f;f>0 and linea(c,x,y,X,Y,arco_iris((i*3+g)%8,8),.9,max(2,14-g*2.2),6);f>=1 and [rama(X,Y,an+s*(.42-.03*g),L*.78,g+1,i*2+(s>0)) for s in(-1,1)]
        rama(960 if t<q(2,.62) else 620,1000,-PI/2,230,0,0);rot(c,"todas ocurren",1500,260,A(2,.35),54,AM);rot(c,"«mala pregunta»",1440,620,A(2,.75),60,CO)
    elif n==3:c=cuarto(m,t,(84,70,60));caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));caja(c,1000,180,800,480,10,(40,80,66),(26,54,46));poli(c,[(1080,560),(1200,440),(1320,440),(1440,560)],BL,.9,6);poli(c,[(1080+0,300),(1200,440)],BL,.9,6);poli(c,[(1320,440),(1440,300)],BL,.9,6);poli(c,[(1200+i*4,440+14*math.sin(i*.9)) for i in range(31)],AM,1,5);cientifico(c,560,1000,2.5,t,(200,190,170),(60,48,42),1,.7);rot(c,"Richard Feynman",560,250,A(3,.02),54,AM);rot(c,"«nadie la entiende»",1400,780,A(3,.65),62,CO)
    else:c=cuarto(m,t,(56,70,100),VE);persona(c,960,1000,2.8,CI,1,.0);[texto(c,"?",960+260*math.cos(t*1.2+i*1.26),330+90*math.sin(t*1.2+i*1.26),90,arco_iris(i,5),1,"ExtraBold") for i in range(5)];rot(c,"vas muy bien",1500,700,A(4,.4),70,VE)
def cierre(m,t,q):c=espacio(m,t);atomo(c,1510,500,170,t,1,5,CI);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(90,8,.6,.5);c=m.lienzo(.9);resplandor(c,1420,520,560,VI,.8);[circ(c,1420,520,r_,CI,.6*(1-r_/620),10,16) for r_ in range(300,600,70)];gatito(c,1330,640,2.3);c.save();c.clipRect(skia.Rect.MakeLTRB(1430,0,1920,1080));gatito(c,1530,640,2.3,.85,False,(190,190,210));c.restore();return c
