from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
ESP=[(255,60,60),(255,150,50),(255,230,80),(90,220,110),(70,190,240),(80,100,240),(160,80,230)]
def espectro(c,x,y,w,h,lin_=(),a=1.,marco=True):
    n=len(ESP);p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeLinear([skia.Point(x,0),skia.Point(x+w,0)],[skia.Color(*v,int(255*a)) for v in ESP]));c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),p)
    for l in lin_:
        u,g,al=(l+(1.,))[:3] if len(l)<3 else l;caja(c,x+u*w-g/2,y,g,h,0,(8,8,14),None,a*al)
    if marco:c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pin(BL,a*.7,3))
def emision(c,x,y,w,h,L,a=1.):
    caja(c,x,y,w,h,0,(8,8,14),None,a)
    for u,g in L:
        k=u*(len(ESP)-1);i=min(int(k),len(ESP)-2);co=tuple(int(lerp(p,q,k-i)) for p,q in zip(ESP[i],ESP[i+1]));linea(c,x+u*w,y+4,x+u*w,y+h-4,co,a,g,10)
    c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),pin(BL,a*.7,3))
NA_=[(.33,7),(.345,7)];FE=[(.12,4),(.41,5),(.47,4),(.55,6),(.66,4)];CA_=[(.2,5),(.86,8),(.9,8)];H_=[(.06,8),(.62,8),(.8,7)]
SOL_=[(u,g*.8) for u,g in NA_+FE+CA_+H_]+[(u,2.5) for u in (.03,.16,.24,.29,.38,.51,.59,.7,.74,.77,.83,.95)]
def astro(c,x,y,R,co,a=1.,br=1.):resplandor(c,x,y,R*2.6,co,.6*br*a);circ(c,x,y,R,co,a);circ(c,x,y,R*.82,tuple(min(255,v+50) for v in co),.55*a)
def prisma_(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);forma(c,[(0,-170),(190,150),(-190,150)],(190,220,250),(110,150,200),.5*a);poli(c,[(0,-170),(190,150),(-190,150),(0,-170)],BL,a,7,8);linea(c,-20,-110,-120,80,BL,.5*a,8);c.restore()
def haz(c,x,y,k=1.,a=1.):
    linea(c,0,y+90,x-90,y+20,BL,a,16,16);
    for i,co in enumerate(ESP):forma(c,[(x+70,y-10+i*7),(x+70,y-3+i*7),(x+70+(1920-x)*k,y-170+i*92+92),(x+70+(1920-x)*k,y-170+i*92)],co,None,.75*a)
def globo(c,x,y,e,co,a=1.,t=0.):
    c.save();c.translate(x,y);c.rotate(4*math.sin(t*1.3+x));c.scale(e,e);poli(c,[(5*math.sin(i*.6+t),90+i*14) for i in range(18)],BL,.8*a,3);relleno(c,ruta([(0,100),(-90,40,-90,-100,0,-100),(90,-100,90,40,0,100)]),co,tuple(v*.55 for v in co),a,-100,100);forma(c,[(0,94),(-12,114),(12,114)],co,None,a);circ(c,-32,-42,16,BL,.5*a);c.restore()
def llama(c,x,y,e,t,A0,B0,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);resplandor(c,0,-120,210,A0,.7*a);
    for k,(co,al) in enumerate(((B0,.8),(A0,.9),((255,255,240),.7))):
        s=1-.28*k;w=70*s;h=(270+16*math.sin(t*9+k))*s;relleno(c,ruta([(0,0),(-w,-30,-w*.9,-h*.55),(-w*.5,-h*.8,12*math.sin(t*7),-h),(w*.6,-h*.7,w*.9,-h*.5),(w,-30,0,0)]),co,co,al*a,-h,0)
    c.restore()
def mechero(c,x,y,e,t,A0,B0,a=1.):
    caja(c,x-26*e,y,52*e,190*e,6,(180,186,204),(110,118,140),a);caja(c,x-90*e,y+185*e,180*e,34*e,10,(130,138,160),(80,86,104),a);llama(c,x,y,e,t,A0,B0,a)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=espacio(m,t);persona(c,480,1000,2.4,(110,84,70),1,.7);circ(c,480,0,0,BL);dato(c,"1835","Auguste Comte",480,300,A(0,.05),84,AM);astro(c,1400,430,80,(255,226,150),1,.8+.2*math.sin(t*3));rot(c,"«jamás lo sabremos»",1400,720,A(0,.55),66,CO)
    elif t<t2:c=espacio(m,t);persona(c,300,1000,1.6,CI,1,.9);linea(c,390,800,390+1100*R(1,.2,1,.8),800-520*R(1,.2,1,.8),GR,.7,5,0,[16,14]);astro(c,1600,220,60,(255,226,150),1,.8+.2*math.sin(t*3));rot(c,"¿y quién va?",1060,760,A(1,.5),60,AM)
    elif t<t3:c=fondo(m,t,(60,50,100),(16,14,34),50,VE);dato(c,"25 años","tardó en estar equivocado",960,480,A(2,.05),170,VE)
    elif t<t4:
        c=espacio(m,t);astro(c,620,540,190,(255,214,120));[ficha_fila(c,1330,250+i*140,s,v,co,A(3,.08+.17*i)) for i,(s,v,co) in enumerate((("ingredientes","hidrógeno, helio...",CI),("temperatura","5.500 °C",CO),("peso","330.000 Tierras",VI),("edad","4.600 millones",AM),("le quedan","5.000 millones",VE)))]
    else:c=fondo(m,t,(40,44,80),(10,12,26),30,BL);prisma_(c,760,520,1.2);haz(c,760,540,R(4,.1,4,.4));titulo(c,t,q.f[4]-.2,"¿De qué están hechas","las estrellas?",120)
def ficha_fila(c,x,y,s,v,co,a):
    panel(c,x-420,y-52,840,104,a);caja(c,x-420,y-40,10,80,5,co,None,a);texto(c,s,x-385,y+15,40,co,a,"Bold","l");texto(c,v,x-30,y+15,40,BL,a,"SemiBold","l")
def prisma(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(40,44,80),(8,10,22),30,BL);prisma_(c,760,520,1.3);haz(c,760,540,R(0,.3,0,.75));rot(c,"luz del Sol",250,470,1,48,AM)
    elif t<t2:
        c=fondo(m,t,(36,38,66),(8,10,22),0);k=R(1,.2,1,.6);espectro(c,160,300,1600,400,[(u,g*1.4,k) for u,g in SOL_]);rot(c,"¿agujeros en el arcoíris?",960,820,A(1,.3),64,AM);[flecha(c,160+u*1600,230,160+u*1600,290,CO,A(1,.6),9) for u in(.338,.55,.8,.06)]
    elif t<t3:
        c=fondo(m,t,(90,70,56),(34,24,22),0,AM);cientifico(c,440,1000,2.5,t,(70,80,110),(120,86,60),1,.6);espectro(c,860,300,880,230,[(u,g*.8) for u,g in SOL_]);n=int(574*R(2,.35,2,.65));dato(c,str(n),"líneas negras",1300,690,A(2,.3),120,AM);rot(c,"Joseph von Fraunhofer",440,330,A(2,.05),48,BL)
    else:
        c=fondo(m,t,(36,38,66),(8,10,22),0);k=R(3,.1,3,.45);espectro(c,360,260,1200,300,[(u,g*(1+k)) for u,g in SOL_]);caja(c,360,260,1200,300,0,BL,None,k);[caja(c,360+u*1200-g*(1+k)/2,260,g*(1+k),300,0,(8,8,14),None,k) for u,g in SOL_];texto(c,"7 501835 185925",960,640,64,BL,k,"Bold")
        if t<t4:rot(c,"un código de barras",960,820,A(3,.15),66,AM)
        else:yy=410+130*math.sin(t*2.6);linea(c,320,yy,1600,yy,(255,50,60),1,8,20);rot(c,"faltaba el lector",960,820,A(4,.2),66,CO)
def fuego(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    AZL=((120,180,255),(40,90,230));L=[("sal","sodio",((255,220,80),(255,160,30)),NA_),("cobre","cobre",((110,255,160),(20,190,120)),[(.4,5),(.46,8),(.5,6),(.57,5)]),("litio","litio",((255,110,120),(230,30,60)),[(.05,9),(.22,4)])]
    if t<t1:c=fondo(m,t,(80,66,60),(28,22,26),0,AM);caja(c,-10,840,1940,250,0,(120,86,64),(66,46,38));cientifico(c,460,860,2.1,t,(240,242,250),(60,44,36),1,.5,barba=True);cientifico(c,1460,860,2.1,t,(200,210,230),(150,110,70),1,-.0);mechero(c,960,650,.9,t,*AZL);rot(c,"Bunsen",460,330,A(0,.3),50,AM);rot(c,"Kirchhoff",1460,330,A(0,.3),50,CI)
    elif t<t2:
        c=fondo(m,t,(50,46,60),(14,12,20),0);n=0 if t<q(1,.68) else 1 if t<q(1,.85) else 2
        [(mechero(c,420+i*540,680,1.1,t+i,*(L[i][2] if t>=q(1,(.35,.7,.86)[i]) else AZL)),rot(c,L[i][0],420+i*540,980,A(1,(.3,.7,.86)[i]),54,L[i][2][0])) for i in range(3)]
        u=(t-q(1,.3))/1.;[circ(c,420+(i%5-2)*12,300+((u*200+i*37)%220),4,BL,1) for i in range(12) if 0<u<3]
    elif t<t3:
        c=espacio(m,t,k=.8);[reventar(c,x,y,(t-t2+d)%2.6,0,co,260,60,i) for i,(x,y,co,d) in enumerate(((400,330,(255,220,80),0),(960,260,(110,255,160),.9),(1520,360,(255,80,100),1.7)))];caja(c,-10,960,1940,130,0,(20,22,34));ciudad_(c,960,t,1) if 0 else None;[persona(c,x,1070,1.2,(30,34,50)) for x in(300,520,960,1300,1560)];[rot(c,s,x,620,A(2,.3+.15*i),50,co) for i,(s,x,co) in enumerate((("sodio",400,(255,220,80)),("cobre",960,(110,255,160)),("litio",1520,(255,110,120))))]
    elif t<t4:
        c=fondo(m,t,(36,38,66),(8,10,22),0);[(mechero(c,300,250+i*270,.5,t+i,*L[i][2]),emision(c,560,140+i*270,960,170,L[i][3],A(3,.1+.12*i)),rot(c,L[i][1],1690,225+i*270,A(3,.1+.12*i),50,L[i][2][0])) for i in range(3)];rot(c,"cada uno, su huella",960,1000,A(3,.6),58,AM)
    elif t<t5:
        c=fondo(m,t,(36,38,66),(8,10,22),0);espectro(c,360,180,1200,230,SOL_);texto(c,"Sol",330,310,54,AM,1,"Bold","c") if 0 else rot(c,"Sol",230,310,1,54,AM)
        i=0 if t<q(4,.72) else 1 if t<q(4,.86) else 2;nm,Ls,co=(("sodio",NA_,AM),("hierro",FE,(200,210,230)),("calcio",CA_,CI))[i];g=(q(4,.35),q(4,.72),q(4,.86))[i];k=_sm(t,g,g+.7);emision(c,360,lerp(760,430,k),1200,170,Ls,min(1,k*2+.0));rot(c,nm,230,lerp(860,530,k),min(1,k*2),50,co);[linea(c,360+u*1200,180,360+u*1200,600,co,.9*max(0,(k-.8)*5),4,10,[10,8]) for u,_ in Ls];rot(c,"encaja",960,760,max(0,(k-.8)*5),72,VE)
    else:c=espacio(m,t);astro(c,1500,300,110,(255,214,120));caja(c,360,800,700,34,8,(150,110,80),(90,64,48));[caja(c,x,834,30,220,0,(110,80,60)) for x in(400,990)];cientifico(c,260,1040,2.,t,(240,242,250),(60,44,36),1,.7,barba=True);prisma_(c,760,730,.45);poli(c,[(1420,370),(800,730)],AM,.9,8,14);[linea(c,720,735+i*4,520,720+i*13,co,.9,8) for i,co in enumerate(ESP)];rot(c,"desde una mesa",960,170,A(5,.6),64,AM)
def escal(c,x,y,E,a,co,nm,w=300):
    [(linea(c,x-w/2,y-h,x+w/2,y-h,co,a,12,6)) for h in E];[linea(c,x+s*w/2,y+10,x+s*w/2,y-E[-1]-30,co,.35*a,8) for s in(-1,1)];nm and rot(c,nm,x,y+90,a,52,co)
def escalera_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1;E1=[0,190,330,430]
    if n<=0:c=fondo(m,t,(50,46,90),(14,12,30),40,VI);[emision(c,460,200+i*190,1000,130,L_,1) for i,L_ in enumerate((H_,NA_,FE))];texto(c,"¿?",1660,560,190,AM,A(0,.3),"ExtraBold")
    elif n<=2:
        c=fondo(m,t,(50,46,90),(14,12,30),40,VI);atomo(c,480,560,230,t,1,1,CI);escal(c,1280,860,E1,1,CI,"",420)
        if n==1:
            z=((t-t0)/1.1 if (t0:=T[1]+.8)<t else 0);k=int(z)%3;u=_sm(z%1,.55,.95);h=lerp(E1[(0,1,2)[k]],E1[(1,2,0)[k]],u);X=(1280+90*math.sin(0));bola(c,X,860-h-32,30,AM,1,30);rot(c,"en el medio, no",1280,980,A(1,.7),54,CO);[(linea(c,1540-24,860-e-95-24,1540+24,860-e-95+24,CO,A(1,.7),9),linea(c,1540+24,860-e-95-24,1540-24,860-e-95+24,CO,A(1,.7),9)) for e in(0,)]
        else:
            D=(t-T[2]);u1=min(1,D/1.6);s=q(2,.55);ok=t>=s;v=min(1,(t-s)/1.3) if ok else 0;(foton(c,lerp(900,1700,u1),700,130,0,CO,1 if u1<1 else 0,14,60) if not ok else None);(foton(c,lerp(900,1240,v),760,130,0,VE,1 if v<1 else 0,20,34) if ok else None);h=0 if v<1 else 190*_sm(t,s+1.3,s+1.6);bola(c,1280,860-h-32,30,AM,1,30);rot(c,"no es la justa: pasa de largo" if not ok else "la justa: ¡sube!",1280,980,1,52,CO if not ok else VE)
    elif n==3:
        c=fondo(m,t,(50,46,90),(14,12,30),40,VI);[escal(c,x,800,E,A(3,.05+.25*i),co,nm,340) for i,(x,E,co,nm) in enumerate(((420,[0,190,330,430],CI,"hidrógeno"),(960,[0,90,160,300,350,480],(210,216,234),"hierro"),(1500,[0,260,300,470],VE,"oxígeno")))]
    else:
        c=espacio(m,t);m_=1;astro(c,200,540,260,(255,214,120));c.drawArc(skia.Rect.MakeLTRB(200-470,70,200+470,1010),-70,140,False,pin((255,170,90),.28,150));r=np.random.default_rng(3);cs=(ESP[2],ESP[3],ESP[5]);[circ(c,200+470*math.cos(z),540+470*math.sin(z)+8*math.sin(t*2+i),16,cs[i%3],1,0,14) for i,z in enumerate(np.linspace(-1.05,1.05,15))]
        for i,co in enumerate(ESP):
            y=300+i*80;ab=i in(2,3,5);x1=640 if ab else 1200;linea(c,430,y,x1,y,co,1,12,10);ab and linea(c,660,y,1200,y,co,.15,5)
        espec=[(.33,46),(.5,46),(.82,46)];c.save();c.translate(1330,560);c.rotate(90);espectro(c,-290,-90,580,180,[(u,g) for u,g in espec]);c.restore();rot(c,"atmósfera",760,190,A(4,.35),48,AM)
        if n==5:rot(c,"lo que falta dice quién estaba",1120,960,A(5,.1),60,VE)
        else:rot(c,"faltan colores",1560,960,A(4,.75),50,CO)
def helio(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=espacio(m,t);k=R(0,.2,0,.9) if n==0 else 1;X=560;resplandor(c,X,420,460,(255,240,210),.9*k);[poli(c,[(X+(215+j*22)*math.cos(z+.05*math.sin(j)),420+(215+j*22)*math.sin(z+.05*math.sin(j))) for j in range(12)],(255,240,220),.25*k,14,14) for z in np.linspace(0,2*PI,18)[:-1]];circ(c,X,420,215,(255,226,140));circ(c,X+(1-k)*330,420-(1-k)*120,218,(10,10,18))
        if n==1:emision(c,1000,220,780,190,[(.36,8)]+[(.06,6),(.62,6)],A(1,.25));flecha(c,1000+.36*780,560,1000+.36*780,425,AM,A(1,.45),14);rot(c,"¿y esta quién es?",1300,640,A(1,.5),60,AM);dato(c,"1868","eclipse de Sol",560,850,A(1,.05),84,CI)
    elif n==2:
        c=espacio(m,t);astro(c,960,470,210,(255,214,110));[linea(c,960+math.cos(z+t*.15)*270,470+math.sin(z+t*.15)*270,960+math.cos(z+t*.15)*350,470+math.sin(z+t*.15)*350,AM,.9,16,8) for z in np.linspace(0,2*PI,17)[:-1]];texto(c,"HELIOS" if t<q(2,.93) else "HELIO",960,950,150,AM,A(2,.72),"ExtraBold")
    elif n==3:
        c=fondo(m,t,(90,84,80),(34,30,34),0,AM);caja(c,-10,850,1940,240,0,(120,86,64),(66,46,38));cientifico(c,430,870,2.2,t,(240,242,250),(190,190,200),1,.6,barba=True);forma(c,[(900,850),(860,700),(960,580),(1130,560),(1270,660),(1290,850)],(120,116,130),(60,58,70));[bola(c,1010+i*56+10*math.sin(t+i),740-((t*60+i*70)%460),13,AM,max(0,1-((t*60+i*70)%460)/460)*A(3,.45),20) for i in range(4)];dato(c,"1895","27 años después",1580,360,A(3,.35),92,AM);rot(c,"William Ramsay",430,380,A(3,.4),48,BL)
    else:
        c=dia_(m,t);[persona(c,x,1000,e,co) for x,e,co in((420,1.3,CO),(700,1.7,CI),(1450,1.2,VE))];[globo(c,x,y+14*math.sin(t+i),1.25,co,1,t) for i,(x,y,co) in enumerate(((540,470,CO),(860,360,AM),(1120,480,CI),(1380,400,VI)))];rot(c,"descubierto primero en el Sol",960,150,A(4,.55),60,BL)
def dia_(m,t,**k):paisaje(m,t,dia=1,nubes=.3,monte=0,**k);return m.lienzo(.4)
def frasco(c,x,y,e,co,a=1.):caja(c,x-26*e,y-60*e,52*e,66*e,12*e,(200,220,240),None,.25*a);caja(c,x-22*e,y-44*e,44*e,46*e,9*e,co,tuple(v*.6 for v in co),a);caja(c,x-20*e,y-72*e,40*e,14*e,4*e,(170,130,96),None,a)
def receta(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3
    if t<t2:
        c=fondo(m,t,(70,56,60),(22,18,28),0,AM);[caja(c,130,176+r_*88+82-6,1100,10,3,(150,110,80)) for r_ in range(10)];n=100*R(0,.45,0,1)
        for i in range(100):
            if i>n:continue
            f,co=(q(1,.05),CI) if i<74 else (q(1,.3),AM) if i<98 else (q(1,.5),CO);k=_sm(t,f+(i%74)*.012,f+(i%74)*.012+.2);frasco(c,190+(i%20)*0+(i%10)*108,250+(i//10)*88,1.0,tuple(int(lerp(90,v,k)) for v in co))
        [dato(c,b,s,1560,y,A(1,u),76,co) for b,s,y,u,co in(("74","hidrógeno",280,.08,CI),("24","helio",520,.32,AM),("2","todo lo demás",760,.5,CO))]
    elif t<t3:
        m.cielo(90,8,.6,.6);m.esfera(520,540,330,1,T=t);c=m.lienzo(.7);caja(c,1200,430,400,14,6,BL);g=9*R(2,.45,2,.8);c.save();c.translate(1400,437);c.rotate(-g);linea(c,-300,0,300,0,(200,206,222),1,14);[linea(c,s*300,0,s*300+d,150,(200,206,222),1,4) for s in(-1,1) for d in(-80,80)];[caja(c,s*300-100,150,200,16,6,(200,206,222)) for s in(-1,1)];[(caja(c,-300-70+i*48,120-0,44,30,4,(255,214,80),(190,140,30)),) for i in range(3)];[caja(c,-300-46+i*48,88,44,30,4,(255,214,80),(190,140,30)) for i in range(2)];relleno(c,ruta([(210,150),(230,60,300,50),(370,60,390,150)]),(80,170,230),(20,80,160),1,50,150);c.restore();linea(c,1400,440,1400,820,(170,176,196),1,20);caja(c,1280,815,240,24,8,(170,176,196));rot(c,"oro del Sol",1100,740,A(2,.2),50,AM);rot(c,"todos los océanos",1640,700,A(2,.6),46,CI)
    else:
        m.cielo(90,8,.6,.6);m.esfera(1450,500,520,1,T=t);c=m.lienzo(.7);k=R(3,.0,3,.45);cohete(c,lerp(150,560,k),lerp(860,640,k),.9,1,t,1,62);rot(c,"mejor que no",560,300,A(3,.35),66,CO)
def cecilia(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1;CP=(150,90,120)
    def esc():c=fondo(m,t,(80,70,80),(28,22,32),0,AM);caja(c,-10,880,1940,210,0,(110,80,62),(60,42,36));return c
    if n<=0:c=esc();cientifico(c,560,1000,2.6,t,CP,(70,46,36),1,.6,True);[espectro(c,980,210+i*150,740,100,[(u*(.97+.03*i),g*.7) for u,g in SOL_[:14+i*3]]) for i in range(4)];dato(c,"1925","Cecilia Payne",560,240,A(0,.05),90,AM)
    elif n<=2:
        c=espacio(m,t,k=.6);k=0 if n==1 else R(2,.25,2,.55);L=[("hierro",CO,.36,.01),("roca",(190,150,110),.40,.01),("otros",VI,.24,.02),("helio",AM,.0,.25),("hidrógeno",CI,.0,.72)];astro(c,430,500,220,(255,214,120))
        for i,(s,co,a0,a1) in enumerate(L):h=max(6,lerp(a0,a1,k)*820);caja(c,820+i*200,850-h,140,h,10,co,tuple(v*.55 for v in co));texto(c,s,890+i*200,910,36,BL,1,"SemiBold")
        linea(c,790,852,1810,852,BL,.8,5);rot(c,"lo que todos creían" if k<.5 else "lo que dieron las cuentas",1300,120,1,58,CO if k<.5 else VE)
    elif n==3:
        c=esc();cientifico(c,500,1000,2.4,t,CP,(70,46,36),1,0,True);cientifico(c,1500,1000,2.6,t,(70,76,100),(180,180,190),1,.5);rot(c,"«imposible»",1500,290,A(3,.25),70,CO);b=A(3,.45);caja(c,800,330,400,480,8,(246,240,222),(226,214,190),b);[caja(c,840,390+i*34,320-(i*53)%90,8,3,(120,110,110),None,b) for i in range(8)];texto(c,"«casi con seguridad,",1000,710,32,CO,A(3,.65),"Bold",sombra=False);texto(c,"no es real»",1000,752,32,CO,A(3,.65),"Bold",sombra=False)
    elif n==4:c=esc();cientifico(c,560,1000,2.5,t,CP,(70,46,36),1,1.,True);cientifico(c,1360,1000,2.5,t,(70,76,100),(180,180,190),1,.5);dato(c,"1929","«tenía razón»",960,260,A(4,.4),110,VE)
    else:
        c=espacio(m,t);r=np.random.default_rng(7);[(lambda x,y,s:(circ(c,x,y,s*3,CI,.55,3),bola(c,x,y,s,CO,1,8),circ(c,x+s*3*math.cos(t*2+i),y+s*3*math.sin(t*2+i),s*.5,CI)))(1920*r.random(),1080*r.random(),6+9*r.random()) for i in range(70)];cientifico(c,960,1000,2.6,t,CP,(70,46,36),1,.7,True);rot(c,"la primera en saberlo",960,190,A(5,.35),70,AM)
def color(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1;K=[(90,84,90),(230,50,30),(255,140,40),(255,226,130),(255,250,235),(150,190,255)]
    if n<=1:
        c=fondo(m,t,(70,54,56),(20,16,24),0,CO);k=0 if n==0 else 5*R(1,.15,1,.95);i=min(4,int(k));co=tuple(int(lerp(a,b,k-i)) for a,b in zip(K[i],K[i+1]));resplandor(c,960,480,560,co,.6*min(1,k));caja(c,430,430,1060,110,20,co,tuple(v*.8 for v in co));caja(c,200,450,250,70,14,(110,76,56),(70,46,36));termometro(c,1690,820,560,.08+.17*k,1);rot(c,("frío","rojo","naranja","amarillo","blanco","azul")[int(k+.4)],960,760,min(1,k),72,co if k>.5 else BL)
    elif n==2:
        c=espacio(m,t);[(astro(c,x,470,R_,co,A(2,u),1),dato(c,b,s,x,860,A(2,u),64,co)) for x,R_,co,u,b,s in((400,200,(255,110,60),.12,"3.000 °C","roja"),(960,130,(255,224,130),.42,"5.500 °C","el Sol"),(1520,170,(140,180,255),.68,"+20.000 °C","azul"))]
    elif n==3:
        c=fondo(m,t,(160,190,210),(90,120,150),0,BL);caja(c,-10,760,1940,330,0,(240,244,250),(200,206,220));[(caja(c,x-24,420,48,340,16,(200,206,222),(140,148,170)),caja(c,x-24,420,190,48,20,(200,206,222),(150,158,180)),circ(c,x,390,58,co),linea(c,x+150,470,x+150,900,(180,220,245),.8,22)) for x,co in((560,(230,60,60)),(1260,(60,120,230)))];rot(c,"en el baño: rojo quema",520,250,1,52,CO);rot(c,"en el cielo: azul quema más",1400,250,A(3,.5),52,CI)
    else:
        paisaje(m,t,dia=0,monte=.6,estrellas=1.);c=m.lienzo(.6);P={"b":(760,250),"g":(1130,290),"1":(880,520),"2":(945,500),"3":(1010,480),"s":(820,790),"r":(1160,760)};[linea(c,*P[a_],*P[b_],BL,.3*A(4,.15),3) for a_,b_ in("bg","b1","g3","12","23","1s","3r","sr")];[astro(c,*v,9,BL,1,.8+.2*math.sin(t*4+v[0])) for k_,v in P.items() if k_ not in "br"];astro(c,*P["b"],17,(255,130,80));astro(c,*P["r"],17,(150,190,255));rot(c,"Betelgeuse: rojiza",420,250,A(4,.4),52,(255,150,100));rot(c,"Rigel: azulada",1500,760,A(4,.55),52,(160,200,255));rot(c,"Orión",960,110,A(4,.15),56,BL)
def ambu(c,x,y,e,t):
    c.save();c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-230,0),(-230,-210),(90,-210),(150,-120),(220,-90),(220,0)]),(246,248,252),(196,204,220),1,-210,0);caja(c,-230,-100,450,24,0,CO);forma(c,[(80,-190),(132,-116),(80,-116)],(120,180,220));caja(c,-120,-180,22,64,3,CO);caja(c,-141,-159,64,22,3,CO);k=int(t*5)%2;caja(c,-30,-236,60,28,8,(255,60,60) if k else (70,120,255));resplandor(c,0,-222,120,(255,60,60) if k else (70,120,255),.8);[(circ(c,X,2,42,(28,30,40)),circ(c,X,2,18,(160,166,184))) for X in(-140,130)];c.restore()
def ambulancia(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3
    if t<t1:c=espacio(m,t);x=lerp(500,1400,R(0,.1,0,1));[astro(c,x-i*46,440,60-6*i,(255,220,140),.5/(i+1) if i else 1,1 if i==0 else .2) for i in range(5,-1,-1)];espectro(c,360,720,1200,150,SOL_);rot(c,"¿se mueve?",960,190,A(0,.5),64,AM)
    elif t<t2:
        c=dia_(m,t);caja(c,-10,850,1940,240,0,(84,88,102),(56,60,74));u=(t-t1)/max(.1,t2-t1);x=960+math.sin((u-.5)*2.2)*560;v=-2. if 0 else 1;[(c.drawArc(skia.Rect.MakeLTRB(x+s*230-r_*(1 if s>0 else 1),700-r_,x+s*230+r_,700+r_),-40 if s>0 else 140,80,False,pin(co,max(0,1-r_/620),10))) for s,sep,co in((1,46,CI),(-1,120,CO)) for r_ in [((t*260)%sep)+sep*j for j in range(int(600/sep)) if ((t*260)%sep)+sep*j>10]];ambu(c,x,900,1.1,t);rot(c,"se acerca: agudo",1600,330,A(1,.25),50,CI);rot(c,"se aleja: grave",320,330,A(1,.45),50,CO)
    elif t<t3:
        c=espacio(m,t);a=t<q(2,.68);k=R(2,.3,2,.5) if a else -R(2,.68,2,.85);s=t-t2;astro(c,960,320,lerp(100,150,k) if k>0 else lerp(100,70,-k),(255,226,150));espectro(c,360,640,1200,190,[(u+.035*k,g) for u,g in SOL_ if .04<u<.94]);rot(c,"se acerca: hacia el azul" if a else "se aleja: hacia el rojo",960,940,abs(k),60,CI if a else CO);abs(k)>.1 and flecha(c,960-120*(1 if k>0 else -1),590,960+120*(1 if k>0 else -1),590,CI if k>0 else CO,abs(k),14)
    else:
        c=espacio(m,t);z=t*1.6;x,y=960+34*math.cos(z+PI),470+14*math.sin(z+PI);astro(c,x,y,130,(255,220,140));px,py=960+480*math.cos(z),470+190*math.sin(z);c.drawOval(skia.Rect.MakeLTRB(480,280,1440,660),pin(BL,.25,3));circ(c,px,py,34,CI,.25+.6*A(3,.75),5,8,[10,8]);d=.03*math.sin(z);espectro(c,460,790,1000,110,[(u+d,g) for u,g in SOL_ if .04<u<.94]);persona(c,220,1010,1.4,CO,.0+A(3,.5),0);rot(c,"baila a paso de trote",960,1000,A(3,.5),54,AM)
def peso(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    def par(c,cx,cy,D,z,f=.4):
        a_=(cx+D*.25*math.cos(z+PI),cy+D*.25*f*math.sin(z+PI));b=(cx+D*math.cos(z),cy+D*f*math.sin(z));return a_,b
    if n<=0:c=espacio(m,t);caja(c,560,820,800,60,16,(200,206,222),(130,138,160));caja(c,820,870,280,120,14,(20,26,40));texto(c,"ERROR",960,950,64,CO,.5+.5*math.sin(t*8),"ExtraBold",sombra=False);astro(c,960,lerp(260,560,R(0,.1,0,.5)),240,(255,214,120))
    elif n in(1,3):
        c=espacio(m,t);z=t*1.3;D=470;(X,Y),(x,y)=par(c,960,520,D,z);[c.drawOval(skia.Rect.MakeLTRB(960-d,520-d*.4,960+d,520+d*.4),pin(co,.5,4)) for d,co in((D,CI),(D*.25,AM))];L=[(Y,X,150,(255,214,120)),(y,x,70,(150,200,255))];[astro(c,x_,y_,R_,co) for y_,x_,R_,co in sorted(L)]
        if n==3:rot(c,"vuelta + tiempo + gravedad",960,890,A(3,.2),58,AM);dato(c,"= el peso","",960,1000,A(3,.65),70,VE)
        else:rot(c,"muchas viven de a dos",960,960,A(1,.2),58,CI)
    elif n==2:
        c=dia_(m,t);z=t*2.1;(X,Y),(x,y)=par(c,960,900,330,z,.22);c.drawOval(skia.Rect.MakeLTRB(960-330,900-73,960+330,900+73),pin(CO,.7,6));c.drawOval(skia.Rect.MakeLTRB(960-82,900-18,960+82,900+18),pin(CI,.7,6));L=sorted([(Y,X,2.4,CI),(y,x,1.25,CO)]);[persona(c,x_,y_+20,e,co) for y_,x_,e,co in L];linea(c,X+40*np.sign(x-X),Y-230,x-20*np.sign(x-X),y-130,PIEL,1,12);rot(c,"quien pesa más, se mueve menos",960,200,A(2,.5),60,AM)
    else:
        c=espacio(m,t);a_=A(4,.25);b=A(4,.6);k=R(4,.35,4,.6);astro(c,520,430,200,(150,190,255),a_*(1-.0*k),1+.4*math.sin(t*6)*.3);astro(c,1400,430,60,(255,110,60),b,.7);[(panel(c,x-320,760,640,40,a),caja(c,x-314,766,628*max(.01,f),28,10,co,None,a)) for x,f,co,a in((520,1-.93*k,CI,a_),(1400,1-.01*k,CO,b))];rot(c,"pesada: vive poco",520,900,a_,54,CI);rot(c,"liviana: una eternidad",1400,900,b,54,CO)
def edad(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=espacio(m,t);astro(c,960,440,150,(255,214,120));[linea(c,770+i*76,700,770+i*76,640,BL,0,1) for i in range(0)];rot(c,"¿cuántos años tienes?",960,800,A(0,.2),66,AM)
    elif n==1:
        c=dia_(m,t);caja(c,-10,900,1940,190,0,(96,140,84),(60,92,56));[arbol(c,x,930,e*(1),A(1,u)) for x,e,u in((560,.45,.6),(800,.95,.68),(1120,1.7,.72),(1450,2.5,.76))];a=A(1,.5);[c.drawOval(skia.Rect.MakeLTRB(320+i*40,925,340+i*40,937),pin((130,90,60),a)) for i in range(3)];b=A(1,.82);caja(c,1560,950,340,56,26,(130,92,64),(80,56,40),b);circ(c,1890,978,28,(190,150,110),b);circ(c,1890,978,15,(130,92,64),b,4);globo_ov(c,220,300,t);rot(c,"toda la película, a la vez",960,150,A(1,.85),62,AM);reloj(c,1680,300,90,t*300,BL,A(1,.15,1,.6))
    elif n<=3:
        c=espacio(m,t,k=.6);r=np.random.default_rng(11);k=(R(2,.5,2,.95)*3 if n==2 else 3.)
        for i in range(170):
            z,d=r.random()*6.28,abs(r.normal())*.42;x,y=700+d*560*math.cos(z),520+d*430*math.sin(z);g=r.random();cl=0 if g<.12 else 1 if g<.3 else 2 if g<.55 else 3;co,s=(((140,180,255),15),((245,248,255),11),((255,224,130),9),((255,120,70),6))[cl];al=1 if cl==3 else max(0,1-max(0,(k-cl)*1.6-r.random()*.5));astro(c,x,y,s,co,al,.9*al) if al>.01 else None
        for j,(s,co) in enumerate((("azules",(140,180,255)),("blancas",(245,248,255)),("amarillas",(255,224,130)),("rojas",(255,120,70)))):
            f=k>j+.5 and j<3;astro(c,1380,260+j*140,24,co,.25 if f else 1,.3 if f else 1);texto(c,s,1440,276+j*140,50,co,.4 if f else 1,"Bold","l");f and linea(c,1430,262+j*140,1700,262+j*140,CO,1,7)
        n==3 and rot(c,"edad del grupo: miles de millones",960,1000,A(3,.4),58,AM);n==2 and rot(c,"nacieron juntas",700,1000,A(2,.1,2,.5),54,CI)
    else:
        c=fondo(m,t,(90,50,110),(28,16,44),0,VI);caja(c,-10,900,1940,190,0,(80,56,100),(46,30,64));k=R(4,.35,4,.9);[linea(c,i*200,0,i*200+100,90,(AM,CI,CO,VE)[i%4],1,5) for i in range(0)];poli(c,[(x,90+50*math.sin(x/1920*PI*3)**2) for x in range(0,1930,20)],BL,.6,4);[bola(c,60+i*120,90+50*math.sin((60+i*120)/1920*PI*3)**2+20,14,(AM,CI,CO,VE,VI)[i%5],1,24) for i in range(16)];P=[(300,CO,2.),(560,CI,1.8),(820,VE,2.1),(1080,AM,1.7),(1340,VI,2.)];[persona(c,x+(900*max(0,_sm(k,.1+.25*o,.5+.25*o))),1010,e,co,1-_sm(k,.35+.25*o,.5+.25*o),.8 if o>2 else 0) for (x,co,e),o in zip(P,(9,2,1,9,0))];reloj(c,1640,360,150,(3+k*2)*3600,AM,1);rot(c,"según quién falta, qué hora es",840,240,A(4,.4),58,AM)
def globo_ov(c,x,y,t):y+=12*math.sin(t*2);c.drawOval(skia.Rect.MakeLTRB(x-60,y-90,x+60,y+10),pin((150,230,170),.6));c.drawOval(skia.Rect.MakeLTRB(x-150,y-34,x+150,y+36),pin((170,176,200)));[circ(c,x+i*56,y+8,10,AM,1,0,12) for i in(-2,-1,0,1,2)];circ(c,x,y-50,20,(90,190,110));[circ(c,x+s*8,y-54,5,(20,30,20)) for s in(-1,1)]
def camp(c,x,y,e,t,a=1.,co=(230,180,80)):
    c.save();c.translate(x,y);c.rotate(11*math.sin(t*3));c.scale(e,e);circ(c,0,205,22,(150,110,50),a);relleno(c,ruta([(0,0),(-50,0,-62,60),(-70,150,-110,190),(110,190),(70,150,62,60),(50,0,0,0)]),co,tuple(v*.55 for v in co),a,0,190);caja(c,-116,184,232,20,8,co,None,a);c.restore()
def campana(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=espacio(m,t);persona(c,480,1000,2.4,CI,1,.0);linea(c,540,615,600,560,PIEL,0,1);astro(c,1400,430,140,(255,214,120));[c.drawArc(skia.Rect.MakeLTRB(1400-r_,430-r_,1400+r_,430+r_),130,60,False,pin(AM,max(0,1-r_/760),9)) for r_ in[170+((t*170)%110)+j*110 for j in range(5)]];rot(c,"shhh... escucha",960,900,A(0,.45),62,AM)
    elif n==1:
        c=espacio(m,t);co=(255,206,110);resplandor(c,560,520,520,co,.7);P=[(560+(250+13*math.sin(6*z)*math.sin(t*2.6)+8*math.sin(11*z+1)*math.sin(t*3.7))*math.cos(z),520+(250+13*math.sin(6*z)*math.sin(t*2.6)+8*math.sin(11*z+1)*math.sin(t*3.7))*math.sin(z)) for z in np.linspace(0,2*PI,150)];pp=skia.Path();pp.addPoly([skia.Point(*v) for v in P],True);c.drawPath(pp,pin(co));[bruma(c,560+150*math.cos(i*1.05),520+150*math.sin(i*1.05),70,((255,120,60),(255,250,210))[(i+int(0))%2],.35+.35*math.sin(t*2.6+i*PI)) for i in range(6)];camp(c,1380,330,1.7,t);dato(c,"5 minutos","cada vaivén del Sol",1380,850,A(1,.65),72,AM)
    elif n==2:
        c=fondo(m,t,(36,40,76),(8,10,24),40,CI);astro(c,420,470,150,(255,214,120),1,.75+.25*math.sin(t*3));panel(c,760,230,1020,480,1);N=int(200*min(1,(t-T[2])/3.));poli(c,[(790+i*4.8,470+80*math.sin(i*.22)*(.6+.4*math.sin(i*.05))+26*math.sin(i*.61)) for i in range(max(2,N))],AM,1,6,10);rot(c,"su brillo tiembla",1270,800,A(2,.4),58,AM);rot(c,"esa es su nota",1270,910,A(2,.75),54,CI)
    elif n==3:
        c=fondo(m,t,(70,60,96),(22,18,36),0,AM);a=A(3,.3,3,.62) if t<q(3,.62) else 0
        if t<q(3,.3):camp(c,640,260,2.4,t*.5);camp(c,1360,420,.9,t*2.1);rot(c,"grande: grave",640,900,1,54,CO);rot(c,"chica: aguda",1360,900,1,54,CI)
        elif t<q(3,.5):
            for x,l in((640,.85),(1300,0)):relleno(c,ruta([(x-130,380),(x-110,760,x-60,780),(x+60,780),(x+110,760,x+130,380)]),BL,(196,202,220),1,380,780);circ(c,x+165,540,62,BL,1,24);c.drawOval(skia.Rect.MakeLTRB(x-128,350,x+128,410),pin((110,70,46) if l else (170,176,196)))
            [rot(c,s,x,900,1,54,co) for s,x,co in(("llena",640,CO),("vacía",1300,CI))]
        else:astro(c,620,500,280,(255,190,90));circ(c,620,500,120*R(3,.6,3,.85)+30,(150,200,255),.9,0,20);linea(c,340,850,900,850,BL,1,6);[linea(c,x,830,x,870,BL,1,6) for x in(340,900)];rot(c,"cuánto mide",1380,400,A(3,.6),58,AM);rot(c,"cuánto combustible quemó",1380,560,A(3,.78),50,CI)
    else:
        c=fondo(m,t,(30,70,80),(8,22,32),0,VE);caja(c,460,130,1000,700,40,(210,216,230),(150,158,178));caja(c,510,180,900,560,20,(6,14,18));c.save();pp=skia.Path();pp.addRoundRect(skia.Rect.MakeXYWH(510,180,900,560),20,20);c.clipPath(pp,True);forma(c,[(960,150),(1400,760),(520,760)],(40,60,64),(12,24,28));[circ(c,960,500,r_+6*math.sin(t*4+r_),(190,230,225),al,w_,6) for r_,al,w_ in((190,.9,10),(130,.5,6),(64,.95,0))];u=(t*200)%700;linea(c,510,150+u,1410,150+u,VE,.4,6,10);c.restore();rot(c,"ecografía de una estrella",960,930,A(4,.2),64,VE)
def meteo(c,x,y,e,rot_=0,a=1.):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(e,e);r=np.random.default_rng(2);P=[((150+34*r.random())*math.cos(z),(120+30*r.random())*math.sin(z)) for z in np.linspace(0,2*PI,15)[:-1]];forma(c,P,(120,104,100),(56,48,52),a);[circ(c,x_,y_,s,(66,56,60),a) for x_,y_,s in((-60,-30,24),(40,-50,16),(60,30,28),(-30,46,18),(0,0,12))];c.restore()
def sol_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=espacio(m,t);k=R(0,.35,0,.8);r=np.random.default_rng(8);[(lambda z,d,s:circ(c,960+d*math.cos(z+t*.25*300/d),500+.32*d*math.sin(z+t*.25*300/d),s,((190,150,120),(130,120,130))[i%2],.4+.6*k))(r.random()*6.28,260+560*r.random(),3+7*r.random()) for i in range(200)];astro(c,960,500,130,(255,214,120));rot(c,"las sobras",960,900,A(0,.6),66,AM)
    elif n==1:
        paisaje(m,t,dia=.1,ocaso=.6,monte=.7);c=m.lienzo(.6);u=min(1,(t-q(1,.35))/1.6);x,y=lerp(1800,860,u),lerp(-100,850,u);(u>=0 and (u<1 and [circ(c,x+i*20,y-i*20,34-i*1.5,(255,190-i*7,70),.6*(1-i/22),0,14) for i in range(22)],meteo(c,x,y,.5,t*100 if u<1 else 20)));u>=1 and [bruma(c,860+(i-4)*60,890,70,(190,160,140),max(0,.8-(t-q(1,.35)-1.6)*.4)) for i in range(9)];persona(c,340,1000,1.7,CI)
    elif n==2:
        c=fondo(m,t,(60,56,90),(18,16,34),40,VE);meteo(c,480,520,2.1,0);k=R(2,.15,2,.9);r=np.random.default_rng(3);[bola(c,480+230*(r.random()-.5)*2*.7,520+170*(r.random()-.5)*2*.7,13,VE if r.random()>k*.5 else (150,160,190),1,14) for _ in range(26)];x=1380;[(forma(c,[(x-150,520+s*290),(x+150,520+s*290),(x+12,520),(x-12,520)],(170,210,240),None,.22),poli(c,[(x-150,520+s*290),(x+150,520+s*290),(x+12,520),(x-12,520),(x-150,520+s*290)],BL,.9,6)) for s in(-1,1)];[caja(c,x-180,520+s*300-14,360,28,8,(170,126,86)) for s in(-1,1)];h=lerp(230,120,k);w_=lambda v:12+138*v/290;forma(c,[(x-w_(h),520-h),(x+w_(h),520-h),(x+12,520),(x-12,520)],VE);g=lerp(20,150,k);forma(c,[(x-w_(290)+4,804),(x+w_(290)-4,804),(x+w_(290-g),804-g+0),(x-w_(290-g),804-g)],(150,160,190));linea(c,x,520,x,804-g,VE,1,5,0,[10,8]);rot(c,"uranio",1680,340,A(2,.05),52,VE);rot(c,"plomo",1680,740,A(2,.25),52,(190,200,225))
    elif n==3:c=espacio(m,t);[meteo(c,x,300+20*math.sin(t+x),.6,t*12+x) for x in(420,960,1500)];dato(c,"4.567 millones","de años",960,640,A(3,.2),170,AM)
    else:
        c=espacio(m,t);astro(c,960,370,170,(255,214,120));x0,w=260,1400;panel(c,x0,690,w,70,1);k=R(4,.1,4,.4);caja(c,x0+5,695,(w-10)*.48*max(.02,k),60,14,AM,(220,120,40));kk=A(4,.6);linea(c,x0+w*.48,650,x0+w*.48,800,CO,k,8,10);rot(c,"4.600 millones vividos",x0+w*.24,850,k,46,AM);rot(c,"5.000 millones por vivir",x0+w*.74,850,A(4,.35),46,CI);rot(c,"justo en la mitad",960,980,A(4,.75),62,VE)
def vieja(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1;tb=q(1,.62)
    if n<=0:c=espacio(m,t);r=np.random.default_rng(5);[astro(c,120+1680*r.random(),120+760*r.random(),8+16*r.random(),((255,214,120),(150,190,255),(255,130,80))[i%3],1,.6) for i in range(34)];rot(c,"¿la más vieja? la más pobre",960,130,A(0,.4),64,AM)
    elif n==1 and t<tb:
        c=espacio(m,t);k=R(1,.05,1,.55);L=["hidrógeno","helio","carbono","oxígeno","hierro"];r=np.random.default_rng(6);u=(t-T[1])
        for i in range(90):x,y=1920*r.random(),760*r.random();fe=r.random()<k*.4;bola(c,x+12*math.sin(t+i),y,7 if not fe else 12,(CI if i%4 else AM) if not fe else CO,1,10)
        g=q(1,.35);reventar(c,960,400,t,g,(255,220,150),620,120);t<g and astro(c,960,400,110+20*math.sin(t*7),(170,200,255));rot(c,"las estrellas fabrican el hierro",960,900,A(1,.28),60,CO)
    elif n==1:
        c=fondo(m,t,(96,78,60),(38,28,24),0,AM);c.save();c.translate(960,470);c.rotate(-3);caja(c,-560,-350,1120,700,10,(240,232,214));caja(c,-510,-300,1020,600,4,(190,170,140),(120,100,80));[persona(c,x,290,1.7*e,co) for x,e,co in((-340,1.,(110,96,80)),(-120,1.1,(90,78,66)),(110,.75,(130,112,92)),(330,1.05,(100,86,72)))];c.restore();rot(c,"nadie tiene teléfono: es antigua",960,960,A(1,.8),60,AM)
    elif n==2:
        c=espacio(m,t);astro(c,560,440,170,(255,214,150));dato(c,"Matusalén","a 200 años luz",560,790,A(2,.15),80,AM);k=A(2,.42);[(panel(c,1050,y-30,760,60,k),caja(c,1055,y-25,750*f,50,12,co,None,k),texto(c,s,1050,y-52,42,BL,k,"SemiBold","l")) for y,f,co,s in((360,.86,CI,"edad del universo"),(560,.98,CO,"edad de la estrella"))];texto(c,"?!",1430,860,190,CO,A(2,.62),"ExtraBold")
    else:
        c=espacio(m,t);astro(c,560,440,170,(255,214,150));k=R(3,.05,3,.3);[(panel(c,1050,y-30,760,60,1),caja(c,1055,y-25,750*f,50,12,co),texto(c,s,1050,y-52,42,BL,1,"SemiBold","l")) for y,f,co,s in((360,.86,CI,"edad del universo"),(560,lerp(.98,.83,k),VE,"edad de la estrella"))];dato(c,"~13.000 millones","de años",560,790,A(3,.3),76,VE);rot(c,"una de las primeras luces",1430,790,A(3,.75),54,AM)
def cierre(m,t,q):
    c=espacio(m,t);astro(c,1540,470,210,(255,214,120));espectro(c,1240,820,600,90,SOL_);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(90,8,.6,.8);m.esfera(1420,430,330,1,T=3.);c=m.lienzo(.9);espectro(c,960,800,960,280,[(u,g*1.3) for u,g in SOL_],1,False);return c
