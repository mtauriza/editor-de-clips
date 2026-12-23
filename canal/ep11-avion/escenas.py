from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
def cielo_(m,t,**k):
    paisaje(m,t,**{**dict(dia=1,nubes=.7,monte=.0,hor=-.35,sol=(1.35,.8),estrellas=0),**k});return m.lienzo(.4)
def nubes_(c,t,v=1.,a=.95,sem=3,n=7,y0=300,y1=1000):
    r=np.random.default_rng(sem)
    for i in range(n):e=.5+1.1*r.random();x=(r.random()*2700-t*v*90*e)%2700-380;nube(c,x,y0+(y1-y0)*r.random(),e,a*(.5+.5*r.random()))
def corriente(c,x,y,L,ang,t,sep=0.,a=1.,co=CI,n=11,desp=0.):
    """Líneas de aire alrededor de un ala (x,y,L,ang). sep = flujo despegado."""
    A_=math.radians(ang)
    for i in range(n):
        h=(i-(n-1)/2)*52;P=[]
        for u in np.linspace(-1.9,2.3,64):
            X=u*L*.5;cerca=math.exp(-(u/.9)**2)*math.exp(-(h/170)**2);s=1 if h<0 else -1
            Y=h-(46 if h<0 else -20)*cerca*(1.1 if h<0 else 1)
            d=sm(u,-.5,1.3)*math.exp(-(h/260)**2);Y+=d*(math.tan(A_)*L*.5*max(0,min(u,1.5)+.2)*1.15+22)*(1-sep*(h<0))
            if sep>0 and h<0 and u>-.2:Y+=sep*math.exp(-(h/170)**2)*(42*math.sin(u*9-t*9+i)*(u+.2)-30*(u+.2))
            P.append((x+X,y+Y+desp))
        poli(c,P,co,.30*a,3);flujo(c,P,t+i*.137,4,.42,BL,a*.95,5,7,6)
def persona_v(c,x,y,e,co=CI):persona(c,x,y,e,co)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3
    if t<t1:
        k=R(0,0,0,1.);c=cielo_(m,t,dia=.3,ocaso=.8,hor=-.2+.0*k);nubes_(c,t,2.,.55,3,6,500,1050);avion(c,lerp(560,1010,k),lerp(760,480,k),1.9,-9+3*k,t=t);dato(c,"200 toneladas","y vuela",500,250,A(0,.12,1),92)
    elif t<t3:
        c=fondo(m,t,(40,70,120));a=1;ala(c,900,520,1050,0);k=R(1,.45,1,.9);rot(c,"¿la forma del ala?",960,250,A(1,.5,2,.35),70,CI);poli(c,[(618,500)]+[(600+j*22,520-120*math.sin(max(0,min(1,j/36))*PI)**.8) for j in range(1,37)],AM,A(1,.6),8,10)
        e=A(2,.4);[linea(c,520,250,1420,820,CO,e*s,26,12) if s else None for s in(1,)];linea(c,1420,250,520,820,CO,e,26,12);rot(c,"error enorme",960,960,A(2,.6),74,CO,"ExtraBold")
    else:
        c=cielo_(m,t);nubes_(c,t,3,.9);g=180*R(3,.2,3,.8) if t<q(4)-.3 else 180*(1-R(4,0,4,.25));c.save();c.translate(960,470+20*math.sin(t*1.2));c.scale(1,math.cos(math.radians(g)) or .01);avion(c,0,0,1.7,-7,t=t,co=CO,helice=True);c.restore();rot(c,"¡cabeza abajo!",960,850,A(3,.6,4),70,AM);titulo(c,t,q.f[4]-.2,"¿Por qué vuela","realmente un avión?",108)
def mito(m,t,q):
    A,R=fases(t,q);t4=q(4)-.3
    if t<t4:
        c=fondo(m,t,(40,70,120));ala(c,880,540,1000,0);ini,fin=610,1610;per=3.4;real=t>=q(3)-.2;b=A(0,.4,1);rot(c,"curva",880,360,b,46,AM);rot(c,"plana",880,680,b,46,CI)
        if t>q(1)-.2:
            u=((t-q(1))%per)/per*1.25;sup=min(1,u*(1.42 if real else 1.0));inf=min(1,u*(1. if real else 1.0));Sx=lambda s:ini+(fin-ini)*s;ys=lambda s:530-128*math.sin(PI*min(1,s*1.05))**.8*(1-.45*s) if s<.95 else 530+(s-.95)*300;P=[(Sx(s),ys(s)) for s in np.linspace(0,1,40)];poli(c,P,AM,.5,4,0,(12,12));Q_=[(Sx(s),585+12*math.sin(PI*s)) for s in np.linspace(0,1,20)];poli(c,Q_,CI,.5,4,0,(12,12));circ(c,Sx(sup),ys(sup),24,AM,1,glow=20);circ(c,Sx(inf),585+12*math.sin(PI*inf),24,CI,1,glow=20)
        rot(c,"más camino → ¿corre más?",960,240,A(1,.2,2),56,AM);rot(c,"¿tienen una cita?",960,860,A(2,.35,3),64,CO);rot(c,"el de arriba llega mucho antes",960,860,A(3,.3),60,AM)
    else:
        c=cielo_(m,t);nubes_(c,t,1.5,.9);a=A(4,.05,5,.3);panel(c,230,250,660,470,a);ala_sim=lambda x,y,e,a:(relleno(c,ruta([(x-260*e,y),(x-240*e,y-46*e,x-100*e,y-50*e),(x+60*e,y-46*e,x+280*e,y),(x+60*e,y+46*e,x-100*e,y+50*e),(x-240*e,y+46*e,x-260*e,y)]),BL,(120,130,160),a,y-50*e,y+50*e));ala_sim(560,470,1.05,a);texto(c,"acrobático: igual arriba y abajo",560,660,34,BL,a,"Bold");b=A(4,.55,5,.3);panel(c,1030,250,660,470,b);X,Y=1360+16*math.sin(t*1.4),460+14*math.cos(t*1.7);forma(c,[(X-230,Y-10),(X+240,Y+20),(X-170,Y+74)],(255,255,255),(196,204,226),b);forma(c,[(X-230,Y-10),(X+240,Y+20),(X-196,Y+30)],(214,220,238),(150,160,190),b);texto(c,"de papel: planas",1360,660,34,BL,b,"Bold")
        d=A(5,.3);avion(c,960,470+14*math.sin(t),1.7,-4,d,t,CO,True);rot(c,"la forma ayuda... pero no es el secreto",960,880,A(5,.45),58,AM)
def _mano(c,x,y,e,ang):
    P_=(232,184,148);c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);relleno(c,ruta([(560,-52),(200,-60),(80,-66,20,-58),(-120,-62,-220,-40),(-262,-26,-262,-8),(-262,12,-220,16),(-80,30,20,44),(100,66,220,60),(560,60)]),P_,(190,136,104),1,-64,60);[linea(c,-240+i*4,-14+i*9-6,-70,-22+i*13,(170,116,88),.55,4) for i in range(3)];relleno(c,ruta([(30,26),(-40,56,-110,66),(-140,76,-120,92),(-20,96,90,56),(60,30,30,26)]),(222,172,138),(180,126,96),1,26,96);caja(c,330,-70,250,142,24,CI,(40,110,170));c.restore()
def mano(m,t,q):
    A,R=fases(t,q);an=-13*(R(2,.25,2,.55) if t<q(5)-.3 else 1);v=t*2.4
    paisaje(m,t*3,dia=1,nubes=.6,monte=.9,sol=(1.35,.82),hor=.22);c=m.lienzo(.4);r=np.random.default_rng(3)
    [arbol(c,(r.random()*2600-t*(420+0*i))%2600-300,860,1.2+.5*r.random()) for i in range(7)];caja(c,-10,850,1940,260,0,(84,88,100),(50,52,62));[caja(c,(i*420-t*900)%2520-300,960,220,14,6,BL,None,.8) for i in range(6)]
    if t<q(5)-.3:
        d=-150*R(2,.45,2,.7)*(1 if t<q(3) else 1);y=520+d+7*math.sin(t*7);relleno(c,ruta([(1240,1090),(1240,560),(1260,250,1600,210),(1930,200),(1930,1090)]),(210,70,60),(130,34,40),1,200,1080);relleno(c,ruta([(1320,560),(1340,330,1620,290),(1930,285),(1930,560)]),(60,80,110),(30,40,64),1,285,560);persona(c,1690,830,2.3,CI) if False else None;bola(c,1660,470,78,(232,184,148));q_=skia.Path();q_.addArc(skia.Rect.MakeLTRB(1578,384,1744,540),170,200);c.drawPath(q_,pin((60,40,36)));circ(c,1630,470,8,(30,24,30));poli(c,[(1612,506),(1630,518),(1652,514)],(120,60,50),1,5);relleno(c,ruta([(1540,560),(1560,540,1660,540),(1800,540,1830,560)]),CI,(40,110,170));linea(c,1320,560,1930,560,(130,34,40),1,14)
        _mano(c,960,y,.86,an);
        for i in range(9):
            h=(i-4)*46;f=min(1,abs(an)/13);P=[(120+j*46,y+h+(0 if j*46+120<700 else f*(j*46-580)*.42*math.exp(-(h/170)**2)*(1 if h>-60 else .8)) -(26 if h<0 else -10)*math.exp(-((j*46-660)/220)**2)*math.exp(-(h/120)**2)) for j in range(26)];flujo(c,P,t+i*.21,4,.6,BL,.9,5,7,5)
        rot(c,"plana: no pasa nada",620,230,A(1,.2,2),54,CI);rot(c,"¡zas!",560,220,A(2,.5,3),110,AM,"ExtraBold");rot(c,"cambió la inclinación",620,220,A(3,.3,4),60,AM);k=A(4,.25);flecha(c,620,y+110,560,y+330,CI,k,16);rot(c,"aire hacia abajo",560,y+400,k,44,CI);b=A(4,.65);flecha(c,900,y-90,900,y-290,AM,b,18);rot(c,"mano hacia arriba",860,y-330 if y>420 else 130,b,44,AM)
    else:
        k=R(5,.05,5,.5);_mano(c,960-300*k,480,.8,-12);ala(c,1250,500,760,12*0+11,k);rot(c,"un ala es una mano muy bien diseñada",960,820,A(5,.35),56,AM)
def _libro(c,x,y,e,a=1.,t=0.):
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);caja(c,-190,-260,380,520,12,(34,72,130),(16,34,74));caja(c,-190,-260,34,520,8,(22,48,92));[linea(c,-120,yy,160,yy,AM,.9,4) for yy in(-206,206)];texto(c,"STICK",20,-110,72,BL,1,"ExtraBold");texto(c,"AND",20,-52,40,AM,1,"Bold");texto(c,"RUDDER",20,20,62,BL,1,"ExtraBold");texto(c,"W. Langewiesche · 1944",20,176,24,GR,1,"SemiBold");avion(c,20,100,.42,-10,helice=True);c.restore()
def heli(c,x,y,e,t,a=1.):
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-120,-10),(-110,-90,20,-90),(120,-86,140,0),(120,60,0,60),(-90,60,-120,-10)]),CO,(140,40,44),1,-90,60);forma(c,[(-100,-40),(-330,-50),(-340,-30),(-100,20)],CO,(140,40,44));relleno(c,ruta([(40,-74),(116,-66,126,-4),(50,-4),(40,-74)]),(150,210,250),(70,130,190));linea(c,0,-88,0,-124,GR,1,9);w=250*math.cos(t*26);linea(c,-w,-126,w,-126,(210,216,230),1,9);c.drawOval(skia.Rect.MakeLTRB(-260,-138,260,-114),pin(BL,.22));[linea(c,s*60,58,s*76,96,GR,1,7) for s in(-1,1)];linea(c,-130,98,140,98,GR,1,8);circ(c,-336,-40,34,BL,.3,5);c.restore()
def libro(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t5=q(5)-.3;t6=q(6)-.3
    if t<t2:
        c=fondo(m,t,(90,64,50),(30,18,24),50,AM);k=A(1,.0);cientifico(c,lerp(960,560,k),1000,2.4,t,(120,84,56),brazo=.35);x=lerp(960,560,k);caja(c,x-76,1000-196*2.4,152,40,20,(90,60,40));[circ(c,x+s*34,1000-176*2.4,28,(150,200,230),.9) or circ(c,x+s*34,1000-176*2.4,28,(60,40,30),1,6) for s in(-1,1)];_libro(c,1300,540,1.35,k,t);dato(c,"1944","Wolfgang Langewiesche",420,230,A(0,.1,1,.3),96)
    elif t<t4:
        c=cielo_(m,t);nubes_(c,t,1.4,.5);ala(c,960,470,900,12);corriente(c,960,470,900,12,t);flecha(c,1420,640,1470,900,CI,A(2,.6),20);rot(c,"aire hacia abajo",1500,980,A(2,.6),52,CI);b=A(3,.1);flecha(c,900,380,900,130,AM,b,22);rot(c,"ala hacia arriba",620,190,b,52,AM);rot(c,"acción y reacción",560,980,A(3,.35),64,BL)
    elif t<t5:
        paisaje(m,t,dia=1,nubes=.5,monte=.8);c=m.lienzo(.4);y=360+12*math.sin(t*1.4);heli(c,960,y,1.4,t)
        for i in range(13):x=660+i*50;flujo(c,[(x,y-160),(x+(x-960)*.15,y+300),(x+(x-960)*.9,960)],t+i*.13,4,.8,BL,.9,6,7)
        persona(c,960,1000,1.3,CI);[linea(c,300+i*110,1000,300+i*110+30*math.sin(t*9+i)+(40 if i>5 else -40),950,(110,190,110),1,6) for i in range(12) if abs(i-6)>1];rot(c,"ese viento lo sostiene",960,150,A(4,.6),58,AM)
    elif t<t6:
        c=cielo_(m,t);nubes_(c,t,1.6,.8);avion(c,1360,360+8*math.sin(t),1.4,-3,t=t);
        for i in range(12):
            x=1330-i*110;u=min(1,i/9);[flecha(c,x,440+50*i*.6,x-16,440+50*i*.6+130,CI,A(5,.15)*(1-u*.8),8) for _ in(0,)]
        rot(c,"deja ese viento atrás",620,880,A(5,.4),58,CI)
    else:
        c=cielo_(m,t);nubes_(c,t,1.6,.7);avion(c,960,300+8*math.sin(t),1.5,-3,t=t);k=R(6,.05,6,.6);r=np.random.default_rng(2)
        for i in range(int(42*k)):x=360+(i%14)*92;y=560+(i//14)*110+((t*150+37*i)%60);caja(c,x-36,y-30,72,60,12,(150,214,250),(70,140,210),.75);texto(c,"1 t",x,y+10,26,(10,40,80),.9,"ExtraBold",sombra=False)
        rot(c,"toneladas de aire por segundo",960,1000,A(6,.3),60,AM)
def arriba(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3
    if t1<=t<t3:
        c=fondo(m,t,(80,110,130),(20,34,50));caja(c,860,40,64,250,12,GR,(110,120,140));caja(c,620,40,300,60,20,GR,(110,120,140));k=R(1,.5,1,.9);p=R(2,.45,2,.7);dx=lerp(240,40,k)-22*p;P=[(892,290),(892,520),(892,600)]
        for j in range(1,16):u=j/15;P.append((892+(170*u*u)*p+0*u,600+430*u))
        poli(c,P,(140,214,250),.85,42,10);flujo(c,P,t,9,1.3,BL,.9,7,6);c.save();c.translate(962+dx,650);c.rotate(8);c.drawOval(skia.Rect.MakeLTRB(-52,-130,60,130),pin((226,232,244)));relleno(c,ruta([(-30,-110),(-70,0,-30,110),(20,60,20,-60),(-30,-110)]),(250,252,255),(150,160,184),1,-110,110);linea(c,10,-124,150,-470,(200,208,224),1,22);c.restore();flecha(c,1330,650,1180,650,AM,p,14);rot(c,"¡la atrae!",1420,770,p,60,AM);rot(c,"cuchara, lado curvo",1420,930,A(1,.55,2,.4),46,CI)
    else:
        c=cielo_(m,t);nubes_(c,t,1.4,.4);ala(c,960,500,900,11);corriente(c,960,500,900,11,t);b=A(4,.1)
        for i in range(8):x=760+i*76;y=372+i*13;L_=150*math.sin(PI*(i+1.4)/10)*(1.2 if t>=q(5)-.2 else 1);flecha(c,x,y,x-6,y-L_,CO,b,10)
        d=A(5,.1);[flecha(c,790+i*110,740+i*20,786+i*110,650+i*20,AM,d,10) for i in range(5)];rot(c,"arriba: presión baja, tira",960,150,b,54,CO);rot(c,"abajo: presión alta, empuja",800,900,d,54,AM);rot(c,"se pega a la curva y sale hacia abajo",960,150,A(3,.2,4),52,CI);rot(c,"Newton y Bernoulli: la misma historia",960,1030,A(6,.4),54,VE)
def _vel(c,x,y,k,a=1.):
    """Velocímetro."""
    circ(c,x,y,110,NE,.85*a);circ(c,x,y,110,GR,a,6);[linea(c,x+88*math.cos(z),y+88*math.sin(z),x+104*math.cos(z),y+104*math.sin(z),BL,a,4) for z in np.linspace(PI*.8,PI*2.2,9)];z=PI*.8+PI*1.4*k;linea(c,x,y,x+82*math.cos(z),y+82*math.sin(z),CO,a,8,6);circ(c,x,y,12,BL,a);texto(c,"velocidad",x,y+78,24,GR,a,"Bold")
def angulo(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3;t6=q(6)-.3
    if t<t3:
        k=R(2,.05,2,.6);an=9 if t<q(1)-.2 else lerp(9,3,R(1,0,1,.4))+10*k;an=min(an,13);c=cielo_(m,t);nubes_(c,t,lerp(3.4,1.,k),.4);corriente(c,930,520,820,an,t*(1.5-.8*k));ala(c,930,520,820,an);linea(c,560,520,1560,520,BL,.7,4,0,(14,12));c.drawArc(skia.Rect.MakeLTRB(930-420,100,930+420,940),0,an,False,pin(AM,1,9));dato(c,f"{an:.0f}°","ángulo de ataque",1550,350,A(0,.3),96);_vel(c,300,820,.9 if t<q(1) else .9-.65*k,A(1,.0));rot(c,"rápido: poco ángulo",960,960,A(1,.45,2),56,CI);rot(c,"lento: más ángulo",960,960,A(2,.5),56,AM)
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.5,monte=.8,hor=.2);c=m.lienzo(.4);caja(c,-10,900,1940,190,0,(76,80,92),(46,48,58));[caja(c,(i*300-t*330)%2100-90,980,170,14,4,BL) for i in range(7)];k=R(3,0,3,1.);avion(c,lerp(560,1040,k),lerp(480,740,k),1.7,-9,t=t);rot(c,"lento, con la nariz levantada",960,200,A(3,.3),58,AM)
    elif t<t5:
        k=R(4,.4,4,.9);c=cielo_(m,t);nubes_(c,t,1.8,.7);caja(c,0,0,1920,1080,0,BL,None,0);ala(c,900,560,1000,4);c.save();c.translate(1540+70*k,600+34*k);c.rotate(4+34*k);forma(c,[(-60,-22),(190,6),(-60,22)],(214,220,236),(120,132,164));c.restore();c.save();c.translate(1690+130*k,640+120*k);c.rotate(4+52*k);forma(c,[(-60,-18),(130,4),(-60,18)],(214,220,236),(120,132,164));c.restore() if True else None
        c.save();c.translate(630-54*k,565+26*k);c.rotate(-24*k);relleno(c,ruta([(-20,10),(-20,-50,60,-66),(20,-20,40,22),(-20,10)]),(236,240,248),(140,150,180));c.restore();flecha(c,1500,800,1700,880,AM,k,12);rot(c,"se estiran, se curvan y crecen",960,230,A(4,.4),58,AM)
    elif t<t6:
        paisaje(m,t,dia=.9,ocaso=.3,nubes=.5,monte=.8);c=m.lienzo(.4);k=R(5,.05,5,.6);x,y=lerp(560,930,k),lerp(300,610,k);linea(c,860,730,1500,690,(110,78,56),1,30);linea(c,1500,690,1930,560,(110,78,56),1,46);f=.5+.5*math.sin(t*7*(1-.6*k))
        for s in(-1,1):
            for i in range(9):z=math.radians(200+i*13 if s<0 else -20-i*13);L_=230+40*math.sin(i*.8);xx=x+s*-0+L_*math.cos(z)*(1 if s<0 else 1);yy=y-10+L_*math.sin(z)*(.5+.6*f);linea(c,x,y,xx,yy,(150-i*7,100-i*4,66),1,30-1.6*i)
        c.save();c.translate(x,y);c.rotate(-38);relleno(c,ruta([(-120,0),(-60,-50,40,-44),(110,-30,120,0),(100,40,0,42),(-80,36,-120,0)]),(176,120,80),(110,70,50),1,-50,42);c.restore();bola(c,x+88,y-78,36,(240,240,244));forma(c,[(x+118,y-86),(x+160,y-70),(x+116,y-62)],AM);circ(c,x+98,y-84,6,(20,20,24));[linea(c,x+20+s*18,y+40,x+26+s*22,y+98,AM,1,8) for s in(-1,1)];rot(c,"abre las plumas para posarse",960,960,A(5,.35),56,AM)
    else:
        c=cielo_(m,t);nubes_(c,t,3,.7);y=440+14*math.sin(t*1.3);c.save();c.translate(960,y);c.rotate(-9);c.scale(1,-1);avion(c,0,0,1.9,0,t=t,co=CO,helice=True);c.restore();[flecha(c,760+i*130,y+110,745+i*130,y+250,CI,A(6,.35),12) for i in range(4)];rot(c,"el ala vuelve a empujar aire hacia el suelo",960,900,A(6,.45),54,CI)
def _tras(c,x,y,e,ang):
    """Avión visto de atrás."""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e)
    for s in(-1,1):forma(c,[(s*40,18),(s*420,-34),(s*424,-24),(s*40,44)],(226,232,246),(130,140,170));circ(c,s*170,30,30,(180,190,214));circ(c,s*170,30,18,(50,54,70));forma(c,[(s*20,-20),(s*150,-36),(s*152,-28),(s*20,-4)],(206,212,232),(120,130,160))
    relleno(c,ruta([(-60,0),(-60,-60,0,-64),(60,-60,60,0),(60,60,0,62),(-60,60,-60,0)]),(250,251,255),(150,160,190),1,-64,62);forma(c,[(-7,-40),(-4,-200),(4,-200),(7,-40)],AM,(170,100,40));c.restore()
def giro(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3 or t>=t5:
        c=cielo_(m,t);nubes_(c,t,.5,.6);k=R(1,.05,1,.4) if t<t3 else .55+.05*math.sin(t);an=28*k;x=960-(170*R(2,.1,2,.9) if t<t3 else 120)
        if t<q(1)-.3:
            a=A(0,.35);_tras(c,960,480+8*math.sin(t),1.5,0);circ(c,960,230,150,CO,A(0,.75),7,12);rot(c,"¿como un volante?",960,860,a,58,AM);linea(c,860,130,1060,330,CO,A(0,.85),16,8)
        else:
            _tras(c,x,520+8*math.sin(t),1.5,-an);z=math.radians(-90-an);L_=330;b=A(1,.0) if t<t3 else 1;X,Y=x+L_*math.cos(z),520+L_*math.sin(z);flecha(c,x+70*math.cos(z),520+70*math.sin(z),X,Y,CI,b,16);d=A(1,.55) if t<t3 else 1;linea(c,X,Y,X,520,GR,d*.7,3,0,(12,10));flecha(c,x-70,520,X,520,AM,d,14);rot(c,"tira hacia el costado",X-60,800,d,46,AM);rot(c,"el ala lo arrastra",960,940,A(2,.4,3),60,CI)
            if t>=t5:rot(c,"el timón: ayudante, no jefe",960,940,A(5,.35),60,AM);circ(c,x-235*math.sin(math.radians(an))*1.0,520-235*math.cos(math.radians(an)),90,AM,A(5,.1),6,12)
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.5,monte=.8);c=m.lienzo(.4);relleno(c,ruta([(300,1090),(500,760,960,740),(1420,760,1620,1090)]),(84,88,100),(50,52,62),1,740,1080);c.drawPath(ruta([(960,1090),(940,860,960,744)]),pin(BL,.6,6,0,(26,22)));c.save();c.translate(960,1000);c.rotate(-24+3*math.sin(t*1.5));circ(c,0,-86,86,(28,28,36),1,20);linea(c,0,-86,0,-250,CO,1,16);linea(c,-90,-262,90,-262,GR,1,12);persona(c,0,-120,1.9,CI);c.restore();flecha(c,760,560,560,600,AM,A(3,.4),14);rot(c,"no gira de golpe: se inclina",960,190,A(3,.4),58,AM)
    else:
        c=fondo(m,t,(70,76,96),(24,26,40),30);an=-22*R(4,.0,4,.3);c.save();c.translate(960,540);c.rotate(an);caja(c,-1300,300,2600,900,0,(120,110,104),(70,64,66));caja(c,-1300,-900,2600,1230,0,(196,200,212),(140,146,164));p=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-640,-260,-330,170),120,120);c.save();c.clipRRect(p,True);c.save();c.rotate(-an);pp=pin(BL);c.restore();c.drawRect(skia.Rect.MakeLTRB(-640,-260,-330,170),pin((110,180,236)));c.save();c.translate(-485,-40);c.rotate(-an);c.drawRect(skia.Rect.MakeLTRB(-400,40,400,400),pin((96,150,96)));c.restore();c.restore();c.drawRRect(p,pin((236,238,246),1,18));caja(c,-240,230,900,40,14,(230,226,220),(150,146,146));caja(c,60,80,190,150,24,BL,(190,196,214));c.drawOval(skia.Rect.MakeLTRB(66,66,244,104),pin((92,56,36)));c.drawArc(skia.Rect.MakeLTRB(220,104,310,200),-90,180,False,pin(BL,1,16));[poli(c,[(110+i*40+8*math.sin(j*.7+t*2+i),50-j*12) for j in range(9)],BL,.35,6) for i in range(3)];c.restore();rot(c,"el café no se derrama",960,960,A(4,.25),62,AM)
def perdida(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2 or (t3<=t<t4):
        an=8+14*R(0,.3,1,.55) if t<t2 else 22;s=R(1,.45,1,.7) if t<t2 else 1;c=cielo_(m,t);corriente(c,900,540,860,an,t,s);ala(c,900,540,860,an);r=np.random.default_rng(4)
        for i in range(7):z=t*5+i*1.7;xx=980+i*90;yy=440+i*18+20*math.sin(i*2);c.drawArc(skia.Rect.MakeLTRB(xx-44,yy-44,xx+44,yy+44),math.degrees(z),250,False,pin(CO,s*.8,6))
        dato(c,f"{an:.0f}°","ángulo de ataque",1560,250,1,96,CO if an>15 else AM);rot(c,"el aire se despega",600,200,s if t<t2 else 0,60,CO);rot(c,"no es el motor: es el ala",800,200,A(3,.3,4),60,CO)
    elif t<t3:
        k=R(2,.1,2,1.);c=cielo_(m,t);nubes_(c,t,1.,.7);avion(c,960,lerp(330,560,k*k),1.8,-24+16*k,t=t);[linea(c,700+i*90,300+500*((t*1.4+i*.3)%1)-140,700+i*90,300+500*((t*1.4+i*.3)%1),BL,.5*k,4) for i in range(7)];rot(c,"PÉRDIDA",960,930,A(2,.5),100,CO,"ExtraBold")
    else:
        fase=1 if t<q(5)-.3 else 2;c=cielo_(m,t);nubes_(c,t,1.6,.6);p=R(5,.15,5,.45);z=R(5,.5,5,.9);an=lerp(-22,14,p)-20*z;y=lerp(420,620,R(4,.2,5,.3))-170*z;y=560+60*math.sin(0)+(-160*z)+(60*(1-p)) ;avion(c,820,y,1.8,an if fase==2 else -22,t=t);px,py=1560,830;caja(c,px-150,py,300,60,20,(50,54,70),(26,28,38));g=26 if fase==1 else 26-60*p+24*z;g=g*(R(4,.45,4,.7) if fase==1 else 1);c.save();c.translate(px,py+10);c.rotate(g);linea(c,0,0,0,-210,GR,1,18);caja(c,-26,-300,52,110,22,(40,42,54),(16,18,26));c.restore()
        rot(c,"instinto: tirar",1500,420,A(4,.35,5),50,CO);rot(c,"¡peor!",820,240,A(4,.8,5,.1),84,CO,"ExtraBold");rot(c,"correcto: bajar la nariz",1570,470,A(5,.2),50,VE);rot(c,"el ala resucita",820,240,A(5,.75,6),74,VE,"ExtraBold");rot(c,"se entrena hasta que sale solo",860,240,A(6,.35),56,AM)
def motor(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=cielo_(m,t,dia=.35,ocaso=.6);nubes_(c,t,2,.6);y=420+60*R(1,.0,1,1.);avion(c,960,y,1.9,4*R(1,.1,1,.5),t=t);circ(c,960-20,y+118,60,CO,A(0,.5)*(.6+.4*math.sin(t*8)),6,14);rot(c,"motores apagados",960,190,A(0,.5,1),64,CO);[flujo(c,[(1500,y-70+i*46),(420,y-90+i*46)],t+i*.2,5,.6,BL,A(1,.45),6,8) for i in range(5)];rot(c,"el ala solo necesita viento",960,880,A(1,.45),58,CI)
    elif t<t3:
        paisaje(m,t,dia=1,nubes=.5,monte=.8);c=m.lienzo(.4);forma(c,[(0,480),(1920,960),(1920,1090),(0,1090)],(110,180,110),(50,110,70));u=max(0,min(1,(t-t2)/(t3-t2)));x=lerp(200,1500,u**1.4);y=480+x*.25;c.save();c.translate(x,y);c.rotate(14);[circ(c,s*92,-62,60,(30,30,38),1,11) or [linea(c,s*92,-62,s*92+54*math.cos(t*8+j),-62+54*math.sin(t*8+j),GR,.8,3) for j in range(6)] for s in(-1,1)];poli(c,[(-92,-62),(-20,-150),(70,-150),(0,-62),(-92,-62)],CO,1,11);linea(c,0,-62,-26,-176,CO,1,11);poli(c,[(92,-62),(64,-180),(96,-196)],CO,1,11);persona(c,-14,-74,1.2,CI,brazo=.35);c.restore();rot(c,"sin pedalear, sigues andando",960,200,A(2,.3),58,AM)
    elif t<t5:
        k=R(3,.1,3,.9) if t<t4 else R(4,.15,4,.85);oc=t>=t4;paisaje(m,t,dia=1 if not oc else .25,ocaso=0 if not oc else .5,nubes=.4,monte=0 if oc else .6,mar=1 if oc else 0,hor=.12);c=m.lienzo(.4);P=[(240,240),(1700,880)];linea(c,*P[0],*P[1],BL,.6,4,0,(16,14));avion(c,lerp(240,1640,k),lerp(240,830,k),1.0,10*(1-sm(k,.85,1)),t=t)
        if not oc:flecha(c,170,860,170,260,CI,1,8);texto(c,"10 km",170,930,46,CI,1,"ExtraBold");flecha(c,260,980,1700,980,AM,1,8);texto(c,"más de 100 km",980,955,56,AM,1,"ExtraBold")
        else:
            forma(c,[(1480,900),(1580,820),(1680,850),(1760,790),(1900,900)],(90,150,90),(40,80,60));dato(c,f"{int(19*k)} min","planeando sobre el Atlántico, 2001",620,820,A(4,.3),110);rot(c,"todos sobrevivieron",1300,250,A(4,.85),60,VE)
    else:
        c=cielo_(m,t);nubes_(c,t,2.4,.7);y=520+10*math.sin(t*1.2);avion(c,960,y,1.9,-3,t=t);a=A(5,.2);flecha(c,1420,y,1720,y-14,AM,a,20);rot(c,"motor: empuja",1560,y-80,a,48,AM);flecha(c,500,y-10,260,y,CO,a,14);rot(c,"aire: frena",330,y-80,a,44,CO);b=A(5,.65);flecha(c,960,y-90,960,y-330,CI,b,20);rot(c,"ala: sostiene",1190,y-260,b,48,CI);flecha(c,960,y+130,960,y+350,GR,b,20);rot(c,"peso",1080,y+300,b,44,GR)
def turbulencia(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3;f=lambda x:46*math.sin(x*.0062+t*2.1)+22*math.sin(x*.013-t*2.9)
    if t<t3:
        c=cielo_(m,t,dia=.8);nubes_(c,t,2.,.8);b=A(1,.0)
        for i in range(8):P=[(j*40,330+i*80+f(j*40+i*50)*(.6+.1*i)) for j in range(50)];poli(c,P,CI,.32,5);flujo(c,P,t*.6+i*.13,6,.14,BL,.7,5,7)
        [flecha(c,x,820-(0 if s<0 else 160),x,660+(0 if s<0 else 160),AM if s<0 else CO,b*.9,14) for x,s in((330,-1),(620,1),(1380,-1),(1650,1))];y=500+f(960);avion(c,960,y,1.6,-4+.05*f(1100)*3,t=t)
        if t<q(1)-.3:barco(c,350,900+f(350)*.5,.7,1,4*math.sin(t*2));rot(c,"como un barco sobre las olas",960,200,A(0,.35,1),58,AM)
        a=A(2,.1);linea(c,1500,300,1500,820,GR,a,5);rot(c,"sientes cientos de metros",1420,230,a,46,CO);rot(c,"son unos pocos",1420,900,A(2,.55),52,VE)
    elif t<t5:
        k=(.5+.5*math.sin(t*2.1))*.35 if t<q(4)-.3 else R(4,.2,4,.75);c=cielo_(m,t) if t<q(4)-.3 else fondo(m,t,(70,76,96),(24,26,40));P=lambda u,s:(960+s*(120+720*u),620-460*k*u*u-26*u)
        for s in(-1,1):
            Q_=[P(u,s) for u in np.linspace(0,1,20)];forma(c,[(x,y-26*(1-i/22)) for i,(x,y) in enumerate(Q_)]+[(x,y+26*(1-i/22)) for i,(x,y) in list(enumerate(Q_))[::-1]],(236,240,250),(130,142,172));X,Y=P(.38,s);circ(c,X,Y+48,46,(170,180,206));circ(c,X,Y+48,32,(60,66,84));[linea(c,*P(u,s),P(u,s)[0],1080,AM,.7*(t>=q(4)-.3),4) for u in(.3,.55,.8,1.)]
        circ(c,960,600,128,(246,248,255));circ(c,960,600,128,(150,160,190),1,6);[circ(c,960+s*46,566,24,(60,90,140)) for s in(-1,1)];linea(c,960,472,960,330,(226,232,246),1,24);rot(c,"está hecha para doblarse",960,900,A(3,.35,4),58,AM);b=A(4,.45);linea(c,1800,600,1800,160,CO,b,5);rot(c,"varios metros",1650,240 if False else 700,b,50,CO)
    else:
        c=cielo_(m,t,dia=.4,ocaso=.6);nubes_(c,t,1.6,.8,9,8,650,1050);avion(c,960,430+10*math.sin(t*.9),1.9,-3,t=t);rot(c,"el ala sabe lo que hace",960,850,A(5,.5),68,AM,"ExtraBold")
def cierre(m,t,q):
    c=cielo_(m,t,dia=.3,ocaso=.7);nubes_(c,t,1.4,.55,5,7,500,1050);avion(c,1420,620+12*math.sin(t*.8),1.5,-5,1-sm(t,q(5)-.4,q(5)),t);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    c=cielo_(m,3,dia=.5,ocaso=.5);nubes_(c,3,1,.7,9,6,700,1050);avion(c,1230,470,3.1,-12);[flecha(c,1000+i*170,760+i*-20,980+i*170,960+i*-20,CI,1,24) for i in range(4)];return c
# --- escena extra
def flaps(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t3 or t4<=t<t6:
        f=R(1,.45,1,.8) if t<t3 else 1;s=R(4,.1,4,.4) if t>=t4 else 0;c=fondo(m,t,(130,190,240),(210,230,248),0,BL);[nube(c,(300+i*600-t*60)%2200-140,230+i*120,1.0,.7) for i in range(3)]
        if t<q(1)-.3:
            c=fondo(m,t,(200,206,220),(150,156,176),0,BL);caja(c,560,140,800,820,300,(150,206,250),(220,236,250));c.save();p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(560,140,800,820),300,300);c.clipPath(p,True);[nube(c,(700+i*400-t*50)%1700+300,300+i*120,.9,.9) for i in range(3)];relleno(c,ruta([(560,960),(980,640),(1290,420),(1330,440),(1180,700),(1100,960)]),(214,220,234),(140,150,176),1,420,960);c.restore();c.drawPath(p,pin(BL,1,26));return
        x,y=960,520;relleno(c,ruta([(x-430,y+20),(x-420,y-90,x-160,y-96),(x+120,y-86,x+300,y-6),(x+290,y+26),(x-100,y+44,x-430,y+20)]),(222,228,240),(140,150,178),1,y-96,y+44)
        c.save();c.translate(x+290+60*f,y+8+16*f);c.rotate(36*f);relleno(c,ruta([(-20,-14),(60,-22,200,10),(60,26,-20,16),(-34,0,-20,-14)]),AM,(200,120,40),1,-22,26);c.restore()
        if s>0:[(c.save(),c.translate(x+40+i*90,y-78+i*26),c.rotate(18-70*s),caja(c,-100,-8,100,14,5,CO),c.restore()) for i in range(2)]
        for j in range(6):
            dy=-150+j*52;up=dy<0;P=[(x-900,y+dy*1.2),(x-430,y+dy*1.1-(30 if up else -30)),(x-100,y+dy-(60 if up else -50)),(x+300,y+dy*.8+40*f+(0 if up else 40)),(x+900,y+dy*.8+(60+260*f)*(1-s))]
            if s>0 and up:P=P[:3]+[(x+200,y+dy-150*s+20*math.sin(t*9+j)),(x+900,y+dy-160*s+50*math.sin(t*7+j*2))]
            xs=np.linspace(0,1,40);P=[(np.interp(u,np.linspace(0,1,5),[p[0] for p in P]),np.interp(u,np.linspace(0,1,5),[p[1] for p in P])) for u in xs];poli(c,P,(70,120,200) if not(s and up) else CO,.35,4);flujo(c,P,t+j*.13,6,.5,(30,80,180) if not(s and up) else CO,.9,8,9)
        rot(c,"flaps",1480,300,A(1,.72,2),84,AM,"ExtraBold");flecha(c,1560,650,1560,860,VE,A(2,.4,3),18);rot(c,"más aire hacia abajo",960,930,A(2,.4,3),58,VE);rot(c,"tapas arriba, a propósito",960,930,A(4,.5,5),58,CO)
        if t>=q(5)-.3:flecha(c,x-60,y+90,x-60,y+300,CO,A(5,.35),26);rot(c,"todo el peso a las ruedas",960,930,A(5,.4),58,AM)
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.4,monte=.7);c=m.lienzo(.4);k=R(3,.2,3,.85);x,y=lerp(300,1080,k),lerp(260,640,k**1.5);caja(c,980,850,460,26,10,(130,90,60));caja(c,1190,870,40,220,6,(110,76,52));c.save();c.translate(x,y);c.rotate(-34*k);c.scale(1.5,1.5);w=(60*math.sin(t*(9-3*k)))
        relleno(c,ruta([(-60,10),(-190,-40-40*k),(-200,10),(-190,60*k+20),(-60,30)]),(170,176,196),(110,116,140),1,-80,80);relleno(c,ruta([(-80,10),(-40,-50,40,-44),(90,-60,110,-40),(120,-10,70,20),(0,70,-80,30)]),(190,196,214),(120,128,156),1,-60,70);bola(c,96,-46,30,(130,150,170));forma(c,[(122,-50),(156,-40),(122,-34)],AM);circ(c,104,-52,5,(20,20,24));relleno(c,ruta([(-30,-20),(-70,-130-w,-10,-210-w),(60,-150-w,50,-20)]),(214,218,232),(140,148,176),1,-230,0);[linea(c,d,56,d+4,90,CO,1,6) for d in(-6,16)];c.restore();rot(c,"alas abiertas, cola abierta",620,900,A(3,.45),54,AM)
    else:paisaje(m,t,dia=1,ocaso=.8,nubes=.4,monte=.5);c=m.lienzo(.5);k=R(6,.1,6,.8);caja(c,-10,900,1940,200,0,(70,74,90),(40,42,54));[caja(c,(i*300-t*240*(1-.7*k))%2100-160,975,150,14,4,BL) for i in range(7)];avion(c,960,lerp(420,790,k),1.6,-5*(1-k)*0-4*(1-k),1,t,BL);rot(c,"dejar de volar, justo a tiempo",960,180,A(6,.5),62,AM)
