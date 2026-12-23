from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
HI=(255,140,60);FR=(120,180,255)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,**k):paisaje(m,t,**{**dict(dia=1,nubes=.3,monte=0),**k});return m.lienzo(.4)
def mar(m,T,*k):agua(m,T,*k);return m.lienzo(.4)
def suelo(c,y=900,A_=(110,160,100),B_=(60,96,60)):caja(c,-10,y,1940,1100-y,0,A_,B_)
def tierra(m,t,x,y,R,L=(-.6,.2,.8),k=.6,rot_=None,f=0):m.cielo(90+t*.2,8,.6,k);m.esfera(x,y,R,0,rot=(.3+t*.03 if rot_ is None else rot_),T=t,L=L);f and f();return m.lienzo(.6)
def brujula(c,x,y,r,ang,a=1.,co=(200,160,80)):
    """ang: grados desde arriba (norte rojo)."""
    if a<=.004:return
    circ(c,x,y,r*1.12,co,a);circ(c,x,y,r,(244,240,226),a);circ(c,x,y,r*1.12,(255,230,160),a*.8,5)
    for i in range(36):q=i*PI/18;l=.80 if i%9==0 else .88;linea(c,x+math.sin(q)*r*l,y-math.cos(q)*r*l,x+math.sin(q)*r*.95,y-math.cos(q)*r*.95,(70,64,70),a,r*(.03 if i%9==0 else .014))
    for i,s in enumerate("NESO"):q=i*PI/2;texto(c,s,x+math.sin(q)*r*.64,y-math.cos(q)*r*.64+r*.07,r*.2,(60,56,70),a,"ExtraBold","c",False)
    c.save();c.translate(x,y);c.rotate(ang);forma(c,[(0,-r*.72),(r*.11,0),(-r*.11,0)],(236,76,70),None,a);forma(c,[(0,r*.72),(r*.11,0),(-r*.11,0)],(90,100,130),None,a);circ(c,0,0,r*.06,co,a);c.restore()
def barra(c,x,y,e,ang=0,a=1.,N_="N",S_="S"):
    if a<=.004:return
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);caja(c,-150,-44,150,88,8,(236,84,76),(180,50,50),a);caja(c,0,-44,150,88,8,(96,150,240),(50,90,180),a);texto(c,N_,-76,22,60,BL,a,"ExtraBold","c",False);texto(c,S_,76,22,60,BL,a,"ExtraBold","c",False);c.restore()
def viento(c,t,x0,x1,n=60,a=.9,sem=1,fx=None,co=(255,214,120),vel=.35):
    r=np.random.default_rng(sem)
    for i in range(n):
        u=(t*vel*(.8+.4*r.random())+r.random())%1;y0=r.random()*1080;P=[(fx or(lambda x,y:(x,y)))(lerp(x0,x1,max(0,u-d)),y0) for d in(.03,.015,0)];poli(c,P,co,a*min(1,u*8,(1-u)*8),3,6)
def desvio(X,Y,R):
    def f(x,y):
        d=y-Y;s=1 if d>=0 else -1;k=1/(1+math.exp(-(x-(X-R*1.2))/(R*.28)));w=R*1.05+max(0,x-X)*.16
        return x,Y+s*lerp(abs(d),w+abs(d)*(1-.42),k)
    return f
def magneto(c,X,Y,R,t,a=1.,co=CI,s=1.):
    """Magnetosfera aplastada a la izquierda y con cola a la derecha."""
    for i in range(5):
        L=R*(1.25+.45*i)*s;P=[(X-min(L,R*3)*math.sin(z)**3*.8,Y-L*math.sin(z)**2*math.cos(z)*1.35) for z in np.linspace(.03,PI-.03,40)];poli(c,P,co,a*(.8-.1*i),4,8)
        K=L*(1.4+.65*i);P=[(X+K*math.sin(z)**3,Y-L*math.sin(z)**2*math.cos(z)*1.2) for z in np.linspace(.03,PI-.03,50)];poli(c,P,co,a*(.8-.1*i),4,8)
def gancho(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=dia_(m,t,hor=.35);suelo(c,560,(120,150,96),(84,112,70));forma(c,[(800,560),(1120,560),(1640,1090),(280,1090)],(70,74,84),(50,52,62));[forma(c,[(952-i*2,600+i*70),(968+i*2,600+i*70),(972+i*3,636+i*78),(948-i*3,636+i*78)],BL,None,.9) for i in range(3)];k=R(0,.6,0,.85)
        c.save();c.translate(960,980);c.scale(1.5,1);texto(c,"18R" if k<.5 else "19R",0,0,190,BL,abs(1-2*k),"ExtraBold","c",False);c.restore();persona(c,1330,1010,1.2,(255,170,60),A(0,.5),.5);caja(c,1380,880,70,16,8,(200,170,120),None,A(0,.5));avion(c,460,280,.7,0,1,t);rot(c,"Tampa, 2011",1500,180,A(0,.05),54,AM)
    elif n==1:c=fondo(m,t,(60,64,90),(16,18,32),0,CI);brujula(c,960,520,340,9*R(1,.5,1,.8)+2*math.sin(t*3));rot(c,"se movió el norte",960,1000,A(1,.55),62,CO)
    elif n==2:
        c=fondo(m,t,(40,90,130),(12,30,56),0,CI);circ(c,960,540,400,(210,230,244));circ(c,960,540,400,BL,.8,6);[circ(c,960,540,r_,(120,160,190),.5,2) for r_ in(130,265)];[linea(c,960,540,960+400*math.cos(z),540+400*math.sin(z),(120,160,190),.4,2) for z in np.linspace(0,2*PI,13)];relleno(c,ruta([(620,700),(700,640,760,690),(840,720,850,800),(800,860,760,880),(660,820,620,700)]),(130,170,120),(90,130,90),1,640,880);relleno(c,ruta([(1100,200),(1240,240,1320,400),(1250,440,1200,380),(1120,330,1100,200)]),(190,170,120),(140,120,80),1,200,440)
        k=R(2,.1,2,.85);P=[(800,740),(860,660),(930,560),(1010,450),(1130,330)];S_=[(np.interp(u,[0,.35,.6,.8,1],[p[0] for p in P]),np.interp(u,[0,.35,.6,.8,1],[p[1] for p in P])) for u in np.linspace(0,max(.02,k),40)];poli(c,S_,CO,1,9,12);bola(c,*S_[-1],20,CO,1,24);rot(c,"Canadá",620,930,1,48,BL);rot(c,"Siberia",1400,300,1,48,BL);dato(c,"decenas de km","cada año",1580,760,A(2,.65),64,AM)
    elif n==3:c=fondo(m,t,(40,40,70),(8,8,18),0);persona(c,960,210,.8,CI);tierra_corte(c,960,2150,1940,1,-28,28);z=R(3,.3,3,.8);linea(c,960,240,960,240+600*z,AM,1,6,10,[16,12]);[c.drawArc(skia.Rect.MakeLTRB(960+dx-90,1010-50+20*math.sin(t+dx),960+dx+90,1010+50),t*150%360,230,False,pin((255,240,180),.8,8,12)) for dx in(-560,-280,0,280,560)];rot(c,"casi 3.000 km",1240,560,A(3,.45),60,AM)
    else:c=tierra(m,t,960,540,240);iman_campo(c,960,540,240,t,.9,CI,-8);titulo(c,t,q.f[4]-.2,"El escudo","que se mueve",140)
def iman(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=tierra(m,t,960,540,230);iman_campo(c,960,540,230,t,R(0,.2,0,.7),CI,-8);rot(c,"líneas invisibles",960,1010,A(0,.35),54,CI)
    elif n==1:c=fondo(m,t,(60,64,90),(16,18,32),0,CI);w=(t-T[1]);brujula(c,660,540,320,130*math.exp(-w*.9)*math.cos(w*4));barra(c,1400,540,1.3,90);rot(c,"un imán que gira",960,1000,A(1,.3),58,AM)
    elif n==2:
        c=tierra(m,t,620,560,300);k=A(2,.35);barra(c,620,560,1.5,-90,.85*k);rot(c,"polo sur",620,190,k,60,FR);rot(c,"polo norte",620,960,k,60,CO);brujula(c,1400,520,220,2*math.sin(t*2));rot(c,"«norte», por costumbre",1400,860,A(2,.75),52,AM)
    elif n==3:
        c=fondo(m,t,(90,100,110),(36,40,50),0,AM);caja(c,240,60,620,1100,40,(230,236,244),(180,188,204));linea(c,240,430,860,430,(130,138,156),1,6);caja(c,780,480,24,240,12,(130,138,156));c.save();c.translate(520,250);c.rotate(-4);caja(c,-120,-110,240,290,4,(255,246,200));[linea(c,-90,-50+i*44,80-(i*37)%60,-50+i*44,(120,120,130),1,5) for i in range(5)];c.restore();bola(c,520,150,30,CO,1,8);dato(c,"× 100","el imán de la nevera gana",1380,430,A(3,.55),170,AM)
    else:c=tierra(m,t,960,540,90);iman_campo(c,960,540,90+0*R(4,.3,4,.8),t,1,CI,-8,7);k=R(4,.4,4,.8);rot(c,"flojito, pero enorme",960,1000,A(4,.5),62,AM)
def carabela(c,x,y,e,t):
    c.save();c.translate(x,y);c.rotate(3*math.sin(t*2));c.scale(e,e);relleno(c,ruta([(-190,-60),(-170,50,-120,60),(0,74,110,60),(180,30,210,-50),(120,-10,0,-10),(-110,-10,-120,-60),(-150,-64,-190,-60)]),(150,96,58),(86,52,34),1,-60,70);[linea(c,-160,8+i*18,176-i*18,8+i*18,(70,42,28),.7,3) for i in range(3)]
    for X,h,w in((-90,210,56),(20,270,80),(120,190,50)):
        linea(c,X,-10,X,-h,(96,62,40),1,9);b=14+5*math.sin(t*2+X);[relleno(c,ruta([(X-w,y0),(X+b,y0+(y1-y0)*.2,X+b,y0+(y1-y0)*.8),(X+b,y1,X-w,y1),(X-w*.4,(y0+y1)/2,X-w,y0)][:1]+[(X+w,y0),(X+w+b*2,(y0+y1)/2,X+w,y1),(X-w,y1),(X-w+b*2,(y0+y1)/2,X-w,y0)]),(250,244,226),(214,200,170),1,y0,y1) for y0,y1 in((-h+14,-60),)]
        if X==20:linea(c,X+b*.6,-h+50,X+b*.6,-90,(210,60,60),1,12);linea(c,X-34,-h*.62,X+54,-h*.62,(210,60,60),1,12)
        forma(c,[(X,-h),(X+44,-h-12),(X,-h-24)],(230,80,70))
    c.restore()
def historia(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=fondo(m,t,(110,80,56),(40,26,22),0,AM);caja(c,560,240,800,680,20,(150,116,70),(110,80,48));circ(c,960,580,270,(206,170,96));circ(c,960,580,270,(120,88,48),1,8);[linea(c,960+215*math.cos(z),580+215*math.sin(z),960+255*math.cos(z),580+255*math.sin(z),(120,88,48),1,7) for z in np.linspace(0,2*PI,25)];w=(t-T[0])%7;c.save();c.translate(960,580);c.rotate(420*math.exp(-w*.9));c.drawOval(skia.Rect.MakeLTRB(-80,-86,80,64),pin((60,62,76)));c.drawOval(skia.Rect.MakeLTRB(-56,-64,56,34),pin((96,98,116)));caja(c,-16,40,32,220,14,(60,62,76));c.restore();rot(c,"sur",960,980,A(0,.6),60,AM);rot(c,"hace 2.000 años",330,180,A(0,.1),50,BL)
    elif n==1:
        paisaje(m,t,dia=0,monte=0,estrellas=1.);c=m.lienzo(.6);suelo(c,820,(24,60,100),(8,24,50));k=t<q(1,.62);carabela(c,520,830,1.5,t);resplandor(c,960,170,150,BL,.8 if k else .3);circ(c,960,170,12,BL,1,0,30);k and linea(c,560,640,940,190,AM,A(1,.35),5,8,[14,12])
        if not k:forma(c,[(1180,830),(1300,560),(1420,420),(1560,600),(1720,830)],(110,116,140),(50,54,72));rot(c,"¿montaña de hierro?",1450,330,1,52,CO)
        else:rot(c,"¿la estrella polar?",1360,200,A(1,.35),52,AM)
    elif n==2:c=fondo(m,t,(90,70,56),(30,22,24),0,AM);caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));cientifico(c,400,1000,2.4,t,(60,50,60),(90,64,44),1,.7,barba=True);bola(c,1180,560,230,(130,134,156));iman_campo(c,1180,560,230,t,.45,CI,0,3,False);z=(t-T[2])*.7;x,y=1180+300*math.sin(z),560-300*math.cos(z);c.save();c.translate(x,y);an=math.degrees(math.atan2(2*math.cos(z)**2-math.sin(z)**2,-3*math.sin(z)*math.cos(z)))+90;c.rotate(an);forma(c,[(0,-52),(13,0),(-13,0)],CO);forma(c,[(0,52),(13,0),(-13,0)],(150,160,190));c.restore();rot(c,"William Gilbert, 1600",960,140,A(2,.1),54,AM)
    else:c=tierra(m,t,1330,540,330);brujula(c,480,480,240,3*math.sin(t*2));flecha(c,760,560,960,620,AM,A(3,.55),12);rot(c,"mira al suelo",480,880,A(3,.55),64,AM)
def nucleo_(c,x,y,R,t,a=1.):
    circ(c,x,y,R,(240,120,40),a);p=pin(BL,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),R,[col((255,220,130),a),col((250,140,50),a),col((190,70,30),a)]));c.drawCircle(x,y,R,p)
    for i in range(7):
        z=i*2*PI/7+t*.25;X,Y=x+R*.66*math.cos(z),y+R*.66*math.sin(z);P=[(X+R*.26*u*math.cos(u*11+t*3),Y+R*.26*u*math.sin(u*11+t*3)) for u in np.linspace(.1,1,36)];poli(c,P,(255,244,190),a*.85,5,8)
    bola(c,x,y,R*.34,(255,236,170),a,R*.15)
def motor(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(50,50,80),(12,12,26),0,AM);tierra_corte(c,960,540,420,1,0,359.9);barra(c,960,540,.9,-78,1);rot(c,"¿un imán de verdad?",960,1030,A(0,.2),54,AM);k=A(0,.75);[linea(c,960-150*s,390,960+150*s,690,CO,k,18,10) for s in(-1,1)]
    elif n==1:
        c=fondo(m,t,(80,50,46),(26,14,18),0,HI);k=R(1,.1,1,.4);barra(c,620,520,1.5);circ(c,620,520,10,HI,0);c.save();resplandor(c,620,520,420,HI,.8*k);c.restore();fogata(c,620,900,1.1,t,1);u=max(0,(t-q(1,.38)));[(lambda y:caja(c,x-24,min(960,y+u*u*900),48,14,7,(210,216,230)))(yy) for x,yy in((330,620),(420,640),(840,640),(910,610))];dato(c,"5.500 °C","casi como la superficie del Sol",1400,480,A(1,.6),110,AM)
    elif n==2:c=fondo(m,t,(50,50,80),(12,12,26),0,AM);tierra_corte(c,760,540,430,1,0,359.9);nucleo_(c,760,540,236,t);rot(c,"hierro líquido",760,1030,A(2,.3),58,HI);k=A(2,.6);bola(c,1500,540,118,(190,194,206),k);rot(c,"la Luna",1500,740,k,48,BL)
    elif n==3:
        c=fondo(m,t,(70,50,56),(24,14,22),0,HI)
        if t<q(3,.5):
            caja(c,520,360,880,480,30,(150,156,176),(90,96,116));caja(c,560,400,800,400,20,(200,90,40),(255,150,60));[flujo(c,[(960+s*30,770),(960+s*30,440),(960+s*330,440),(960+s*330,770),(960+s*30,770)],t,12,.12,(255,240,190),1,10) for s in(-1,1)];fogata(c,960,1070,.6,t,1);rot(c,"como la sopa",960,220,A(3,.25),60,AM)
        else:nucleo_(c,960,540,400,t);z=t*60;c.drawArc(skia.Rect.MakeLTRB(500,80,1420,1000),z%360,80,False,pin(CI,.9,12,10));c.drawArc(skia.Rect.MakeLTRB(500,80,1420,1000),(z+180)%360,80,False,pin(CI,.9,12,10));rot(c,"espirales",1560,540,A(3,.7),60,CI)
    elif n==4:
        paisaje(m,t,dia=.12,monte=0,estrellas=.6);c=m.lienzo(.6);suelo(c,860,(50,54,70),(26,28,40));z=t*6
        for X in(620,1160):circ(c,X,740,140,(30,34,48),1,16);circ(c,X,740,140,(180,190,210),1,4);[linea(c,X,740,X+135*math.cos(z+i*PI/4),740+135*math.sin(z+i*PI/4),(170,180,200),.7,3) for i in range(8)]
        [linea(c,*p,CI,1,14) for p in((620,740,760,540),(760,540,1080,540),(1080,540,860,740),(860,740,620,740),(860,740,760,540),(1080,540,1160,740),(1080,540,1060,450))];linea(c,1060,450,1130,430,(200,206,222),1,12);caja(c,700,500,110,24,12,(50,54,70));circ(c,860,740,44,(150,160,180),1,8);linea(c,860+60*math.cos(z*.6),740+60*math.sin(z*.6),860-60*math.cos(z*.6),740-60*math.sin(z*.6),BL,1,10);caja(c,1036,630,34,70,8,AM);circ(c,1150,500,24,(255,244,200));forma(c,[(1160,500),(1900,330),(1900,800)],(255,240,180),None,.28);resplandor(c,1150,500,150,(255,240,180),.9);rot(c,"dinamo",1040,860+90,A(4,.2),54,AM)
    else:
        c=fondo(m,t,(50,40,70),(14,10,26),0,HI);nucleo_(c,960,540,190,t);[(lambda x,s,co,a:(panel(c,x-220,470,440,140,a),texto(c,s,x,560,58,co,a,"ExtraBold")))(x,s,co,a) for x,s,co,a in((360,"magnetismo",CI,A(5,.1)),(1560,"corriente",AM,A(5,.1)))];k=A(5,.2)
        P=[(960-560*math.cos(z),430-300*math.sin(z)) for z in np.linspace(.1,PI-.1,40)];Q=[(960+560*math.cos(z),650+300*math.sin(z)) for z in np.linspace(.1,PI-.1,40)];[(poli(c,p,co,k*.7,7,10),flujo(c,p,t,9,.3,BL,k,9)) for p,co in((P,AM),(Q,CI))];rot(c,"se pedalea sola",960,190 if 0 else 1010,A(5,.7),62,AM)
def escudo(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        m.cielo(90+t*.2,8,.6,.6);m.esfera(-60,540,480,1,T=t);c=m.lienzo(.8);n==1 and viento(c,t,380,1960,90,.9*A(1,.12));rot(c,"viento solar",1200,960,A(1,.75),64,AM);n==1 and dato(c,"+1 millón","de km por hora",1300,220,A(1,.35),88,CI)
    elif n==2:
        if t<q(2,.45) or t>=q(2,.99):c=tierra(m,t,1020,540,130,L=(-1,.1,.3));magneto(c,1020,540,130,t,.8);viento(c,t,-40,1960,90,.9,1,desvio(1020,540,330))
        elif t<q(2,.68):
            paisaje(m,t,dia=.8,tormenta=.5,monte=0);c=m.lienzo(.4);suelo(c);persona(c,960,980,2.2,CI);linea(c,1040,560,1040,800,(120,84,60),1,12);relleno(c,ruta([(640,560),(700,260,1040,250),(1380,260,1440,560),(1040,500,640,560)]),CO,(160,40,50),1,250,560);r=np.random.default_rng(2)
            for i in range(110):x=r.random()*1920;y=((t*1.3*(.8+.4*r.random())+r.random())%1)*1000;(640<x<1440 and y>300) or linea(c,x,y,x-4,y+34,(170,210,255),.7,3)
        else:c=fondo(m,t,(40,130,180),(20,80,130),0);[poli(c,[desvio(960,540,260)(x,y) for x in range(-20,1960,30)],BL,.25+.2*math.sin(t*3+y),5) for y in range(20,1080,64)];viento(c,t,-40,1960,60,.8,3,desvio(960,540,260),BL);bola(c,960,540,230,(130,126,130));rot(c,"como un río",960,560,1,54,BL)
    elif n==3:
        c=tierra(m,t,560,540,80,L=(-1,.1,.3));magneto(c,560,540,95,t,.85);viento(c,t,-40,1960,80,.7,1,desvio(560,540,250));k=A(3,.12);flecha(c,120,200,300,330,CO,k,9);rot(c,"aplastado",240,140,k,50,CO);rot(c,"la cola",1500,200,A(3,.4),56,CI);k=A(3,.65);bola(c,1080,700,26,(200,204,214),k);rot(c,"Luna",1080,790,k,40,BL)
    else:paisaje(m,t,dia=0,monte=1.,estrellas=1.);c=m.lienzo(.8);aurora(c,t,R(4,.1,4,.4),540,430);persona(c,1500,1010,1.3,CI,1,.6);rot(c,"chispas del escudo",620,960 if 0 else 200,A(4,.7),58,VE)
def tormenta(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(3)];n=sum(t>=x for x in T)-1
    if n<=0:
        m.cielo(90+t*.2,8,.6,.6);m.esfera(60,540,420,1,T=t);m.esfera(1540,540,90,0,rot=.3+t*.03,T=t,L=(-1,.1,.3));c=m.lienzo(.8);u=R(0,.15,0,.7);x=lerp(420,1300,u);[bruma(c,x+60*math.cos(i*2.4),540+(i-6)*46*(.5+u),90+60*u,(255,150,70),.35) for i in range(13)];s=1+.09*math.sin(t*26)*sm(u,.8,1);magneto(c,1540,540,75*s,t,.9);rot(c,"¡achís!",620,170,A(0,.12),90,AM)
    elif n==1:
        paisaje(m,t,dia=0,monte=0,estrellas=.8);c=m.lienzo(.8)
        if t<q(1,.38):aurora(c,t,1,560,430,cols=((255,90,100),(220,70,120),(180,60,150)));playa(c,t,860);[(linea(c,x,900,x+30*s,560,(60,44,40),1,24),[linea(c,x+30*s,560,x+30*s+170*math.cos(z),560+90*math.sin(z)+30,(30,70,50),1,18) for z in(-2.8,-2.1,-1.2,-.4,.2,3.1)]) for x,s in((260,1),(1660,-1))];dato(c,"1859","auroras en el Caribe",960,220,A(1,.05),100,AM)
        else:
            c=fondo(m,t,(80,60,50),(26,18,22),0,AM);caja(c,-10,800,1940,290,0,(120,84,60),(76,52,40));cientifico(c,480,960,2.2,t,(60,70,90),(60,44,36),1,.5);caja(c,860,730,420,70,10,(160,110,70),(110,74,50));caja(c,900,690,340,20,8,ORO:=(230,190,90));circ(c,1240,680,20,(40,40,50));[rayo(c,1120,690,1120+200*math.cos(z),690+200*math.sin(z),4,int(t*14)+i,(.4+.6*((int(t*14)+i)%2)),1.) for i,z in enumerate((-2.4,-1.5,-.7))];resplandor(c,1120,680,220,CI,.7);k=A(1,.68);caja(c,1480,660,200,140,10,(70,74,90));texto(c,"+  -",1580,745,60,BL,1,"ExtraBold","c",False);[linea(c,1580-120*s,620,1580+120*s,840,CO,k,16,8) for s in(-1,1)];rot(c,"sin batería",1580,560,k,50,CO)
    else:c=tierra(m,t,960,540,170,L=(-1,.1,.3));magneto(c,960,540,170,t,.9);rot(c,"y el escudo estaba encendido",960,1000,A(2,.1),58,CI)
def marte_(m,x,y,R,t,ag=0.):
    m.esfera(x,y,R,2,A=(.74,.36,.2),B=(.5,.22,.14),rot=t*.03,T=t)
def marte(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    def rojo(c,hum=0.,y=620):caja(c,-10,y,1940,1100-y,0,(196,110,70),(130,62,42));forma(c,[(-10,y+4),(260,y-160),(520,y-60),(760,y-190),(1100,y+4)],(170,90,60),(150,76,50));forma(c,[(900,y+4),(1300,y-120),(1600,y-210),(1940,y-60),(1940,y+4)],(160,84,56),(150,76,50))
    if n<=0:m.cielo(90+t*.2,8,.6,.7);m.esfera(480,540,250,0,rot=.3+t*.03,T=t);marte_(m,1380,540,140,t);c=m.lienzo(.6);rot(c,"Tierra",480,890,1,54,CI);rot(c,"Marte",1380,790,1,54,CO)
    elif n==1:c=dia_(m,t,ocaso=.25);rojo(c);relleno(c,ruta([(820,640),(700,760,900,860),(1100,960,700,1100),(1500,1100),(1500,960,1200,840),(900,740,900,640)]),(70,150,210),(40,100,170),1,640,1090);[linea(c,840+i*70+20*math.sin(t+i),760+i*52,930+i*70+20*math.sin(t+i),760+i*52,BL,.6,5) for i in range(6)];dato(c,"4.000 millones","de años atrás",960,220,A(1,.2),84,AM)
    elif n==2:
        if t<q(2,.55):
            c=fondo(m,t,(70,60,70),(22,18,28),0,AM);caja(c,-10,860,1940,230,0,(120,86,64),(70,50,40));vap=lambda x,y,k:[poli(c,[(x+d+16*math.sin(y_*.03+t*3+d),y-y_) for y_ in range(0,240,12)],BL,.5*k,9) for d in(-60,0,60)];caja(c,980,520,560,340,30,(200,80,70),(130,44,46));caja(c,940,560,640,40,20,(130,44,46));vap(1260,490,1);caja(c,360,700,170,160,20,BL,(190,196,214));circ(c,540,770,44,BL,1,16);vap(445,670,1-R(2,.2,2,.45));rot(c,"fría",445,960 if 0 else 420,A(2,.4),56,CI);rot(c,"todavía hirviendo",1260,200,A(2,.4),52,CO)
        else:c0=fondo(m,t,(50,40,56),(14,10,22),0);k=1-R(2,.6,2,.9);iman_campo(c0,960,540,250,t,.9*k,CI,-8);circ(c0,960,540,250,(190,96,62));circ(c0,960,540,120,tuple(lerp(a,b,k) for a,b in zip((90,60,60),(255,170,80))));resplandor(c0,960,540,200,HI,.8*k);rot(c0,"se apagó",960,980,A(2,.85),64,CO)
    elif n==3:
        m.cielo(90+t*.2,8,.6,.6);marte_(m,820,540,260,t);c=m.lienzo(.6);viento(c,t,-40,1960,60,.7);r=np.random.default_rng(6);[(lambda u,z:circ(c,820+270*math.cos(z)+u*1000,540+270*math.sin(z)*(1+u*.2),7*(1-u)+2,(255,200,170),.8*(1-u),0,8))((t*.25+r.random())%1,(r.random()-.5)*2.6) for i in range(80)];rot(c,"se le va el aire",1300,960,A(3,.3),60,CO)
    elif n==4:c=dia_(m,t,ocaso=.9,nubes=0);rojo(c);relleno(c,ruta([(820,640),(700,760,900,860),(1100,960,700,1100),(1500,1100),(1500,960,1200,840),(900,740,900,640)]),(120,58,40),(96,44,32),1,640,1090);r=np.random.default_rng(3);[(lambda x,y,s:c.drawOval(skia.Rect.MakeLTRB(x-s,y-s*.6,x+s,y+s*.6),pin((130,70,50))))(r.random()*1920,680+r.random()*380,10+30*r.random()) for _ in range(40)];viento(c,t,-40,1960,30,.3,4,None,(255,190,150),.5);rot(c,"ríos secos",960,220,A(4,.6),64,AM)
    else:c=fondo(m,t,(70,46,46),(22,12,18),0,CO);brujula(c,960,500,280,t*70);rot(c,"no fue la única causa, pero ayudó",960,920,A(5,.2),56,AM)
def vuelta(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=dia_(m,t,monte=.8);suelo(c,860);relleno(c,ruta([(1000,900),(1060,560,1300,520),(1600,500,1700,900)]),(96,90,98),(56,52,62),1,500,900);cientifico(c,640,1000,2.,t,(110,90,70),(60,50,46),1,.6,barba=True);dato(c,"1906","Bernard Brunhes",420,250,A(0,.05),100,AM)
    elif n==1:
        fr=R(1,.42,1,.62);c=fondo(m,t,(90,40,30),(30,12,14),0,HI);caja(c,260,180,1400,680,30,tuple(lerp(a,b,fr) for a,b in zip((255,140,50),(110,100,108))),tuple(lerp(a,b,fr) for a,b in zip((200,60,30),(66,60,70))));r=np.random.default_rng(5)
        for i in range(8):
            for j in range(4):z=(40*math.sin(t*3+i*2+j*3)*(1-fr)+(r.random()-.5)*8);c.save();c.translate(350+i*174,270+j*166);c.rotate(z);flecha(c,0,46,0,-46,BL,1,9);c.restore()
        flecha(c,130,700,130,320,CI,1,14);rot(c,"norte",130,260,1,46,CI);rot(c,"lava líquida" if fr<.5 else "roca: congeladas",960,960,1,58,HI if fr<.5 else BL)
    elif n==2:c=fondo(m,t,(60,56,80),(16,14,28),0,CO);k=R(2,.35,2,.6);caja(c,560,220,800,600,40,(110,100,108),(66,60,70));[(c.save(),c.translate(700+i*174,350+j*170),c.rotate(180*k),flecha(c,0,54,0,-54,CO,1,11),c.restore()) for i in range(4) for j in range(3)];flecha(c,330,700,330,320,CI,1,14);rot(c,"norte de hoy",330,250,1,46,CI);rot(c,"¡al revés!",960,960,A(2,.55),72,CO)
    elif n==3:
        c=tierra(m,t,960,520,320,rot_=.2+t*.12);[(lambda x,y,a:(circ(c,x,y,62,(96,88,96),a),circ(c,x,y,62,BL,a,5),flecha(c,x,y-38,x,y+38,CO,a,10)))(x,y,A(3,u)) for x,y,u in((480,300,.25),(1460,330,.4),(420,720,.5),(1500,740,.55),(960,140,.6))];rot(c,"todas decían lo mismo",960,980,A(3,.7),58,AM)
    else:c=tierra(m,t,960,520,220);k=R(4,.35,4,.8);iman_campo(c,960,520,220,t,.9,CI,-8+180*k);c.save();c.translate(960,520);c.rotate(-8+180*k);flecha(c,0,150,0,-330,CO,1,14);c.restore();rot(c,"era el planeta",960,1000,A(4,.15),64,AM)
def dorsal(c,t,k,flechas=True,franjas=1.):
    caja(c,-10,-10,1940,700,0,(20,80,130),(8,40,80));y=620
    for i in range(8,-1,-1):
        w=k*110+i*110
        for s in(-1,1):
            x=960+s*(w-55) if 1 else 0;co=((230,110,80) if i%2 else (90,140,230));co=tuple(lerp(b,a,franjas) for a,b in zip(co,(90,84,92)));x0,x1=sorted((960+s*max(0,(i-1+k)*110),960+s*(i+k)*110));caja(c,x0,y,x1-x0+1,230,0,co,tuple(v*.55 for v in co))
            franjas>.5 and x1-x0>60 and flecha(c,(x0+x1)/2,y+(150 if i%2 else 70),(x0+x1)/2,y+(70 if i%2 else 150),BL,.9,8)
    caja(c,-10,850,1940,240,0,(200,80,40),(120,40,26));forma(c,[(930,620),(990,620),(1060,1000),(860,1000)],(255,190,80),HI);resplandor(c,960,640,170,HI,.9);[circ(c,960+20*math.sin(i*2+t),600-((t*60+i*50)%200),10,(200,230,255),.4) for i in range(5)]
def fondo_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(16,70,120),(4,18,44),60,CI);caja(c,-10,900,1940,190,0,(60,66,84),(30,34,48));bruma(c,960,900,380,(255,120,60),.35);rot(c,"en el fondo del mar",960,300,A(0,.3),64,CI)
    elif n==1:c=fondo(m,t,(20,80,130),(8,40,80),0);dorsal(c,t,((t-T[1])*.16)%1,franjas=0.);[flecha(c,960+s*220,560,960+s*520,560,AM,A(1,.5),14) for s in(-1,1)];rot(c,"dos cintas transportadoras",960,300,A(1,.7),58,AM)
    elif n==2:
        c=fondo(m,t,(20,80,130),(8,40,80),0);dorsal(c,t,.5,franjas=R(2,.3,2,.6));x=lerp(300,1600,R(2,0,2,1));caja(c,-10,-10,1940,190,0,(150,200,236),(190,224,244));barco(c,x,190,.9);linea(c,x-60,190,x-240,470,BL,.8,3);caja(c,x-300,455,90,34,16,AM);rot(c,"como una cebra",960,330,A(2,.7),60,AM)
    elif n==3:c=fondo(m,t,(20,80,130),(8,40,80),0);dorsal(c,t,.5);linea(c,960,200,960,600,BL,A(3,.2),5,8,[16,12]);[flecha(c,960+s*60,400,960+s*760,400,AM,A(3,.4),10) for s in(-1,1)];rot(c,"en espejo",960,260,A(3,.4),64,AM)
    else:c=fondo(m,t,(60,56,80),(16,14,28),0,AM);caja(c,460,220,1000,600,40,(60,64,84),(34,38,54));caja(c,560,290,800,330,20,(236,226,200));caja(c,680,360,560,190,90,(34,38,54));[(circ(c,x,455,72,BL),[linea(c,x,455,x+66*math.cos(t*2+i*PI/3),455+66*math.sin(t*2+i*PI/3),(60,64,84),1,14) for i in range(6)],circ(c,x,455,26,(60,64,84))) for x in(790,1130)];[caja(c,600+((i*60-t*60)%720),660,30,90,4,(230,110,80) if i%2 else (90,140,230)) for i in range(12)];dato(c,"cientos","de cambios grabados",960,950,A(4,.6),64,AM)
def cuando(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=dia_(m,t,ocaso=.6,monte=.9);suelo(c,860,(150,140,80),(96,86,50));[(persona(c,x,980,e,(140,100,70),1,b),linea(c,x+60*e,760,x+80*e,1000,(100,70,50),1,8)) for x,e,b in((1180,1.4,.5),(1440,1.2,0),(1640,.8,.8))];dato(c,"780.000","años atrás",560,330,A(0,.15),120,AM)
    elif n<=2:
        c=fondo(m,t,(50,60,90),(14,18,34),0,CI);xs=[0,.03,.12,.16,.19,.30,.33,.72,.78,.80,.90];k=R(1,.05,1,.6)
        for i,u in enumerate(xs):v=xs[i+1] if i+1<len(xs) else 1;x0,x1=200+1520*u,200+1520*min(v,k) if v>k else 200+1520*v;x1>x0 and caja(c,x0,300,x1-x0+1,170,0,(230,110,80) if i%2 else (90,140,230))
        c.drawRect(skia.Rect.MakeXYWH(200,300,1520,170),pin(BL,.7,5));flecha(c,1720,220,1720,290,AM,1,8);rot(c,"hoy",1720,180,1,44,AM)
        if n==1:rot(c,"¿estamos atrasados?",960,640,A(1,.7),66,CO)
        else:
            caja(c,300,620,16,380,6,(150,158,180));caja(c,220,600,180,110,14,CI);texto(c,"BUS",310,676,56,(20,30,50),1,"ExtraBold","c",False);persona(c,520,1000,1.7,CO);k1=R(2,.38,2,.62);[((lambda x:(caja(c,x,760,330,210,26,AM,(200,140,50)),[caja(c,x+24+j*74,790,58,70,8,(190,226,250)) for j in range(4)],[circ(c,x+X,970,32,(30,32,42)) for X in(80,250)]))(lerp(2000,-900,k1)+i*390)) for i in range(2)] if 0<k1<1 else None;k2=A(2,.68);caja(c,200+1520*.33,300,1520*.39,170,0,AM,None,.25*k2);dato(c,"40 millones","de años sin ninguno",1240,780,k2,80,AM)
    elif n==3:c=fondo(m,t,(60,56,70),(20,18,28),0,AM);caja(c,-10,820,1940,270,0,(130,92,66),(80,56,42));brujula(c,960,480,270,3*math.sin(t*2));rot(c,"miles de años",960,960,A(3,.6),66,AM)
    else:c=fondo(m,t,(60,60,100),(16,16,34),0,CI);k=R(4,0,4,.7);[(persona(c,130+i*88,900-(i%2)*40-200*math.sin(i/20*PI),.8,arco_iris(i,20),sm(k,i/22,i/22+.05))) for i in range(20)];rot(c,"más de 100 generaciones",960,1000,A(4,.1),58,AM)
def debil(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:c=tierra(m,t,560,540,190);k=R(0,.2,0,.9);iman_campo(c,560,540,190,t,1-.35*k,CI,-8,4);dato(c,"-10 %","en 200 años",1440,480,A(0,.5),170,CO)
    elif n==1:c=tierra(m,t,900,540,380,rot_=.36);k=A(1,.15);[bruma(c,930+dx,660+dy,120,(255,60,70),.5*k*(.8+.2*math.sin(t*3))) for dx,dy in((0,0),(130,20),(-110,-20))];r=np.random.default_rng(2);[(lambda u,x:linea(c,x+260*(1-u),60+u*600,x+260*(1-u)+16,60+u*600-40,AM,k*(1-u)*.9,4,8))((t*.5+r.random())%1,800+260*r.random()) for _ in range(30)];rot(c,"una abolladura",1520,680,k,58,CO)
    elif n==2:
        u=((t-T[2])/(q(3)-T[2]));x=lerp(200,1720,min(1,max(0,u)));m.cielo(90+t*.2,8,.6,.6);m.esfera(960,1750,1200,0,rot=.1+t*.01,T=t);c=m.lienzo(.6);caja(c,680,-10,560,900,0,(255,70,80),(120,20,40),.30);rot(c,"zona débil",960,120,1,50,CO);z=680<x<1240;y=430-((x-960)/900)**2*-60;c.save();c.translate(x,y);c.rotate(-8);[caja(c,X,-26,130,52,4,(70,100,190),(40,60,130)) for X in(-60-140,60+10)] if 0 else [caja(c,-40,s*70-(45 if s<0 else 0)-22+22,110,90,4,(70,100,190),(40,60,130)) for s in(-1.4,1)];caja(c,-130,-46,260,92,20,(214,220,234),(140,148,170));caja(c,120,-52,40,104,8,(60,64,84) if z else (255,240,200));c.restore();(not z) and resplandor(c,x+150,y-20,90,(255,240,200),.8);rot(c,"zzz..." if z else "Hubble",x,y-150,1,52,CI if z else BL)
    else:c=fondo(m,t,(50,60,90),(14,18,34),0,CI);grafica(c,340,820,1240,520,lambda u:.5+.2*math.sin(u*11)+.12*math.sin(u*23+1)+(.12*sm(u,.7,.9)+.27*sm(u,.8,.96)),R(3,.1,3,.6),CI,1,"tiempo","fuerza del campo");k=A(3,.72);linea(c,340,560,1580,560,AM,k,5,0,[16,12]);rot(c,"promedio",470,530 if 0 else 620,k,42,AM);rot(c,"sube y baja, sin darse vuelta",960,1010,A(3,.45),54,BL)
def pasaria(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(50,50,100),(12,12,30),40,VI);texto(c,"¿Y si...?",960,600,190,AM,A(0,.0),"ExtraBold")
    elif n==1:
        c=tierra(m,t,760,540,220);k=R(1,.05,1,.4);[iman_campo(c,760+dx,540+dy,60,t,.75*k,co,an+12*math.sin(t+an),3) for dx,dy,an,co in((-150,-120,40,CI),(150,-100,-60,VI),(-60,170,110,VE),(160,120,200,AM))];iman_campo(c,760,540,220,t,.8*(1-k),CI,-8);[(brujula(c,1500,y,110,an+20*math.sin(t*2+y),A(1,u)),rot(c,s,1500,y+190,A(1,u),44,BL)) for y,an,u,s in((260,250,.55,"Madrid"),(680,80,.78,"Lima"))]
    elif n==2:
        paisaje(m,t,dia=0,monte=0,estrellas=1.);c=m.lienzo(.8);aurora(c,t,1,520,430);i=0 if t<q(2,.55) else 1 if t<q(2,.78) else 2;suelo(c,880,(40,44,60),(18,20,32));SI=(16,20,34)
        if i==0:forma(c,[(500,890),(620,890),(740,560),(1180,560),(1300,890),(1420,890)],SI);[caja(c,560+j*62,830-j*68,800-j*124,64,0,SI) for j in range(5)];caja(c,840,470,240,90,0,SI)
        elif i==1:caja(c,930,300,60,600,0,SI);forma(c,[(930,302),(960,230),(990,302)],SI);[caja(c,x,890-h,150,h,0,SI) for x,h in((200,240),(400,330),(600,200),(1180,300),(1380,220),(1580,360))]
        else:[forma(c,[(x-w,890),(x,890-w*1.15),(x+w,890)],SI,None) for x,w in((620,330),(1140,420),(1560,210))]
        rot(c,("México","Buenos Aires","Egipto")[i],960,1000,1,62,VE)
    elif n==3:c=fondo(m,t,(130,104,76),(60,44,36),0,AM);[caja(c,-10,i*180,1940,182,0,co,tuple(v*.85 for v in co)) for i,co in enumerate(((190,160,120),(168,130,96),(182,150,110),(150,114,84),(166,132,98),(134,100,76)))];[(c.drawOval(skia.Rect.MakeLTRB(x-60,y-34,x+60,y+34),pin((236,226,200),1,7)),[linea(c,x-40+j*20,y-26,x-40+j*20,y+26,(236,226,200),1,5) for j in range(5)],) if j_%2 else espiral_f(c,x,y) for j_,(x,y) in enumerate([(200+i*310+(i%2)*40,90+j*180) for i in range(6) for j in range(6)])];[(flecha(c,110,y+50*s,110,y-50*s,CO if s<0 else CI,1,12)) for y,s in((90,1),(270,-1),(450,1),(630,-1),(810,1),(990,-1))];rot(c,"la vida siguió",960,540,A(3,.4),76,AM)
    else:
        paisaje(m,t,dia=0,monte=0,estrellas=.8);c=m.lienzo(.8);aurora(c,t,.6,430,330);ap_=t>=q(4,.4);suelo(c,900,(30,34,48),(12,14,24));r=np.random.default_rng(4)
        for i in range(13):h=200+300*r.random();x=40+i*145;caja(c,x,900-h,120,h,2,(34,40,58),(22,26,40));[caja(c,x+16+a*34,900-h+20+b*46,20,26,2,(255,226,140) if (i*3+a*5+b*7)%3 and not ap_ else (50,56,74)) for a in range(3) for b in range(int(h/50))]
        nave_=(1500,240);caja(c,1440,215,120,50,8,(200,206,222));[caja(c,x,205,90,70,4,(60,90,170)) for x in(1340,1570)];ap_ and rayo(c,1500,100,1500,230,6,int(t*9),1,1.);rot(c,"el enchufe, no tanto",960,1000,A(4,.7),60,AM)
def espiral_f(c,x,y):poli(c,[(x+52*u*math.cos(u*15),y+52*u*math.sin(u*15)) for u in np.linspace(.05,1,60)],(236,226,200),1,8)
def tortuga(c,x,y,e,t,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);z=20*math.sin(t*2.4)
    for X,Y,s,l in((90,-30,-1,150),(90,30,1,150),(-100,-26,-1,80),(-100,26,1,80)):c.save();c.translate(X,Y);c.rotate(s*(64+z)+90*0);c.drawOval(skia.Rect.MakeLTRB(-6,-24,l,24),pin((120,160,110),a));c.restore()
    c.drawOval(skia.Rect.MakeLTRB(120,-34,210,34),pin((140,180,124),a));circ(c,184,-14,6,(20,24,30),a);c.drawOval(skia.Rect.MakeLTRB(-150,-100,150,100),pin((110,90,60),a));[c.drawOval(skia.Rect.MakeLTRB(X-34,Y-28,X+34,Y+28),pin((150,126,80),a)) for X,Y in((0,0),(-78,0),(78,0),(-40,-52),(40,-52),(-40,52),(40,52))];c.restore()
def petirrojo(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-60,-150),(-190,-120,-190,10),(-170,150,0,150),(130,140,250,30),(120,-20,60,-90),(20,-170,-60,-150)]),(140,116,90),(110,90,72),a,-150,150);relleno(c,ruta([(-110,-130),(-200,-60,-186,40),(-150,110,-60,80),(-30,-10,-60,-90),(-80,-130,-110,-130)]),(236,110,50),(210,80,40),a,-130,110);circ(c,-104,-84,17,(20,20,26),a);circ(c,-109,-90,5,BL,a);forma(c,[(-172,-86),(-236,-66),(-176,-54)],(80,70,70),None,a);[linea(c,X,146,X-6,220,(100,76,60),a,9) for X in(-30,30)];c.restore()
def animales(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:c=mar(m,t,20,.6,1.);tortuga(c,lerp(300,1000,R(0,0,1,0)),560,1.5,t)
    elif n==1:
        if t<q(1,.55):c=mar(m,t,20,.6,1.);tortuga(c,960+60*math.sin(t*.5),560,1.6,t);rot(c,"décadas en el mar",960,200,A(1,.25),58,CI)
        else:c=fondo(m,t,(30,110,160),(10,60,110),0);relleno(c,ruta([(1300,-10),(1240,200,1340,380),(1420,560,1300,760),(1240,900,1330,1090),(1930,1090),(1930,-10)]),(226,200,140),(180,150,96),1,0,1090);[poli(c,[(x+60*math.sin(y*.006+x*.004),y) for y in range(-10,1100,30)],CI,.5,4,6) for x in range(80,1900,150)];tortuga(c,lerp(300,1150,R(1,.55,1,.95)),560,.7,t);circ(c,1340,560,60,CO,.6+.4*math.sin(t*5),8,14);rot(c,"su playa",1580,570,1,56,CO)
    elif n==2:
        if t<q(2,.5):c=dia_(m,t,monte=.5);linea(c,300,790,1620,760,(110,80,60),1,30);petirrojo(c,960,560,1.4);rot(c,"petirrojo",1480,300,A(2,.05),54,HI)
        else:c=dia_(m,t,monte=.8);[bruma(c,960+dx,330+dy,r_,(30,40,120),.55) for dx,dy,r_ in((0,0,240),(-220,60,170),(220,60,170),(0,-130,170))];[nube(c,((x+t*20)%2200)-100,y,.7) for x,y in((200,180),(1500,240))];c.drawRect(skia.Rect.MakeWH(1920,1080),pin((255,120,60),.06));rot(c,"¿así ve el norte?",960,900,A(2,.68),62,AM)
    else:c=dia_(m,t,ocaso=.6,monte=.5);suelo(c);persona(c,480,1000,2.2,CI,1,.5);brujula(c,650,690,70,4*math.sin(t*3));[(lambda x,y:poli(c,[(x-34,y-22*math.sin(t*9+i)),(x,y),(x+34,y-22*math.sin(t*9+i))],(40,40,60),1,8))(900+((t*90)%900)+i*70*(-1 if i%2 else 1)*.9,360+abs(i-3)*34) for i in range(7)];rot(c,"ellos la llevan puesta",1240,900,A(3,.45),56,AM)
def cierre(m,t,q):c=tierra(m,t,1510,500,150);iman_campo(c,1510,500,150,t,.8,CI,-8,3);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):c=tierra(m,1.,1420,540,270,k=.7);iman_campo(c,1420,540,270,1.,1,CI,24,4,False);c.save();c.translate(1420,540);c.rotate(24);flecha(c,0,-270,0,-520,CO,1,34);c.restore();return c
