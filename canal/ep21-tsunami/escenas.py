from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,monte=0.,**k):paisaje(m,t,dia=1,nubes=.3,monte=monte,**k);return m.lienzo(.4)
def agua_(c,F,a=1.,A=(70,170,210),B=(10,50,100),esp=1.,y1=1090,x0=-20,x1=1940,paso=12):
    """Agua bajo la curva y=F(x)."""
    P=[(x,F(x)) for x in range(x0,x1+paso,paso)];q=skia.Path();q.addPoly([skia.Point(*p) for p in P]+[skia.Point(x1+paso,y1),skia.Point(x0,y1)],True);y0=min(p[1] for p in P);p=pin(BL,a);p.setShader(lin(0,y0,0,y1,A,B,a));c.drawPath(q,p)
    if esp>0:poli(c,P,(226,246,255),a*esp,7,8)
def arena(c,F,A=(214,184,130),B=(120,92,66),x0=-20,x1=1940):
    P=[(x,F(x)) for x in range(x0,x1+20,20)];q=skia.Path();q.addPoly([skia.Point(*p) for p in P]+[skia.Point(x1+20,1100),skia.Point(x0,1100)],True);p=pin(BL);p.setShader(lin(0,min(p_[1] for p_ in P),0,1090,A,B,1));c.drawPath(q,p)
def espuma(c,F,t,a=1.,x0=0,x1=1920,n=60,r=16):
    g=np.random.default_rng(3)
    for i in range(n):x=x0+(x1-x0)*g.random();circ(c,x+14*math.sin(t*3+i),F(x)+10*g.random()-4,r*(.4+.8*g.random()),(240,250,255),a*(.55+.4*math.sin(t*4+i)))
def pato(c,x,y,e,rot_=0):
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(e,e);relleno(c,ruta([(-80,-20),(-100,-60,-60,-40),(-20,-30,10,-34),(70,-30,60,10),(50,44,-10,44),(-70,44,-80,-20)]),(255,214,60),(230,160,30),1,-60,44);circ(c,34,-64,38,(255,214,60));forma(c,[(66,-70),(104,-58),(66,-48)],(255,140,50));circ(c,46,-72,6,(30,30,40));relleno(c,ruta([(-40,-10),(10,-16,20,8),(-10,24,-40,-10)]),(240,180,40),(220,150,30),1,-16,24);c.restore()
def palmera(c,x,y,e,t,incl=0.):
    c.save();c.translate(x,y);c.scale(e,e);w=8*math.sin(t*1.4+x)+incl;c.drawPath(ruta([(0,0),(20+w*.3,-140,40+w,-280)]),pin((130,92,60),1,20));[poli(c,[(40+w+s*u*150*math.cos(z),-280-60*math.sin(u*PI)*(1-.3*abs(z))+u*u*90+u*30*math.sin(z)*2) for u in np.linspace(0,1,9)],co,1,16) for s,z,co in((-1,.2,(40,130,70)),(1,.2,(40,130,70)),(-1,.9,(60,160,86)),(1,.9,(60,160,86)),(-1,-.7,(50,146,78)),(1,-.7,(50,146,78)))];c.restore()
def edificio(c,x,y,w,h,co=(150,156,178),luz=1):
    caja(c,x,y-h,w,h,4,co,tuple(v*.6 for v in co));[caja(c,x+14+j*((w-20)/max(1,int(w/40))),y-h+20+i*44,20,24,2,(255,234,160) if (i*7+j*3+int(x))%4 else (90,100,126)) for i in range(int((h-20)/44)) for j in range(max(1,int(w/40)))]
def auto_(c,x,y,e,co=(230,80,76),r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(e,e);relleno(c,ruta([(-130,0),(-126,-40,-80,-44),(-50,-86,0,-88),(60,-86,86,-44),(130,-40,130,0)]),co,tuple(v*.5 for v in co),1,-88,0);relleno(c,ruta([(-60,-46),(-36,-76,0,-76),(44,-76,64,-46)]),(190,220,240),(130,160,190),1,-76,-46);[circ(c,s*74,2,25,(24,26,34)) for s in(-1,1)];c.restore()
def barquito(c,x,y,e,r=0,co=(230,90,70)):
    c.save();c.translate(x,y);c.rotate(r);c.scale(e,e);relleno(c,ruta([(-130,-30),(-110,30,-80,34),(80,34),(120,20,150,-40),(-130,-30)]),co,tuple(v*.55 for v in co),1,-40,34);caja(c,-50,-100,90,70,8,BL,(206,214,230));caja(c,-36,-86,26,26,4,(90,150,200));caja(c,2,-86,26,26,4,(90,150,200));linea(c,60,-34,60,-150,(120,90,70),1,6);c.restore()
def nina(c,x,y,e,t,grita=0,co=(255,120,150)):
    persona(c,x,y,e,co,1,.9 if grita else 0);[c.drawPath(ruta([(x+s*28*e,y-176*e),(x+s*50*e,y-160*e,x+s*(44+4*math.sin(t*4))*e,y-120*e)]),pin((90,56,36),1,13*e)) for s in(-1,1)]
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t3:
        k=R(0,.55,0,1) if t<t1 else 1;c=dia_(m,t);H=0 if t<t1 else R(1,0,2,1);c.save();relleno(c,ruta([(-10,560),(1930,560),(1930,1090),(-10,1090)]),(30,110,170),(14,70,120),1,560,1090)
        if H>0:agua_(c,lambda x:565-(20+110*H)+8*math.sin(x*.02+t*2),1,(40,120,170),(16,70,120),.9,y1=640)
        yb=lerp(760,650,k);arena(c,lambda x:yb+20*math.sin(x*.003)+6*math.sin(t+x*.01),(206,176,124),(150,118,84));espuma(c,lambda x:yb+20*math.sin(x*.003)+6*math.sin(t+x*.01),t,1,n=90);c.restore()
        if k>.3:[(relleno(c,ruta([(x-60,800),(x-40,740,x,744),(x+50,744,x+60,800)]),(110,104,110),(70,66,76),k,740,800)) for x in(300,760,1500)];[pez(c,x,790+18*abs(math.sin(t*7+x)),.6,t,CI,k,170+20*math.sin(t*9)) for x in(520,1080,1330)]
        arena(c,lambda x:880+14*math.sin(x*.004),(236,210,154),(180,146,100));palmera(c,150,960,1.6,t);palmera(c,1790,940,1.4,t,-20)
        if t<t2:[persona(c,1180+i*130,1010,1.5,(AM,CI)[i]) for i in(0,1)];nina(c,960,1020,1.15,t,t>=t1);b=A(1,.45);caja(c,640,560,260,130,40,BL,(226,230,240),b);forma(c,[(830,685),(880,685),(925,775)],(226,230,240),None,b);texto(c,"¡CORRAN!",770,640,42,(210,50,60),b,"ExtraBold",sombra=False)
        else:[persona(c,(500+i*130+(t-t2)*160)%2300-200,1000+(i%3)*30,1.2,(CO,CI,AM,VE,VI)[i%5]) for i in range(12)];dato(c,"casi 100","personas a salvo",960,230,A(2,.4),92,VE)
    else:
        c=dia_(m,t);F=lambda x:lerp(640,300,sm(x,1920,700))+24*math.sin(x*.012+t*2)+10*math.sin(x*.03-t*3);agua_(c,F);titulo(c,t,q.f[4]-.2,"Tsunami","el mar que se levanta",150)
def olas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3:
        c=dia_(m,t);F=lambda x:600+70*math.sin(x*.008-t*2.2);agua_(c,F);x=960+40*math.cos(960*.008-t*2.2);pato(c,x,F(x)-26,1.5,18*math.cos(x*.008-t*2.2)) if t>=q(1,.2) else None;linea(c,960,330,960,900,BL,A(1,.6)*.5,4,0,[14,14]);
        [circ(c,320+i*320+46*math.cos(-t*2.2+(320+i*320)*.008),820+46*math.sin(-t*2.2+(320+i*320)*.008),11,CI,A(2,0)) or circ(c,320+i*320,820,46,CI,.5*A(2,0),3) for i in range(5)];f=A(2,.3);flecha(c,560+80*math.sin(t*2),318,1360+80*math.sin(t*2),318,AM,f,22);rot(c,"la energía viaja · el agua se queda",960,190,f,62,AM);rot(c,"¿qué es lo que avanza?",960,240,A(0,.4,1,.1),62,CI)
    elif t<t4:
        c=fondo(m,t,(60,130,90),(20,50,50),0,BL);ex,ey=960,560;c.drawOval(skia.Rect.MakeLTRB(500,400,1420,740),pin((70,170,90)));c.drawOval(skia.Rect.MakeLTRB(500,400,1420,740),pin(BL,.8,6));linea(c,960,400,960,740,BL,.8,5);circ(c,960,570,56,BL,.8,5)
        for f in range(4):
            for i in range(90):z=i/90*2*PI;w=max(0,math.cos(z-t*1.6))**10;rx=560+f*85;ry=250+f*62;X=960+rx*math.cos(z);Y=580+ry*math.sin(z)-40*w;co=(CO,CI,AM,VE,VI)[(i*7+f*3)%5];caja(c,X-11,Y-6,22,26+14*w,8,co);circ(c,X,Y-16,11,PIEL);[linea(c,X+s*8,Y,X+s*14,Y-34,PIEL,w,5) for s in(-1,1) if w>.2]
        rot(c,"la ola da la vuelta; nadie corre",960,110,A(3,.35),56,AM)
    elif t<t5:
        c=dia_(m,t,tormenta=.6) if 0 else dia_(m,t);F=lambda x:330+46*math.sin(x*.014-t*2.6)+18*math.sin(x*.03-t*4);agua_(c,F);[circ(c,200+i*300+r_*math.cos(-t*2.6+(200+i*300)*.014),400+j*80+r_*math.sin(-t*2.6+(200+i*300)*.014),7,CI,.9) or circ(c,200+i*300,400+j*80,r_,CI,.4,3) for i in range(6) for j,r_ in enumerate((36,22,12,5))];[flecha(c,180+i*420+40*math.sin(t*2),150,330+i*420+40*math.sin(t*2),150,BL,.8,9) for i in range(4)];rot(c,"viento",960,80,A(4,.1),46,BL);buzo_(c,960,900,1.5,t);rot(c,"100 m: ni se entera",960,1030,A(4,.6),50,CI)
    else:c=fondo(m,t,(20,50,90),(4,12,30),0,CO);rot(c,"un tsunami es otra cosa",960,560,A(5,0),86,CO,"ExtraBold")
def buzo_(c,x,y,e,t):
    c.save();c.translate(x,y+8*math.sin(t*1.5));c.scale(e,e);c.rotate(-6);caja(c,-60,-20,130,44,22,(40,46,70),(26,30,50));caja(c,-50,-46,90,28,12,AM,(200,130,50));circ(c,92,-6,28,PIEL);caja(c,82,-20,38,24,8,(120,210,240));[(linea(c,-60,s*8,-140,s*8+14*math.sin(t*4+s),(40,46,70),1,16),forma(c,[(-136,s*8+14*math.sin(t*4+s)),(-190,s*8-12+20*math.sin(t*4+s)),(-190,s*8+14+20*math.sin(t*4+s))],CO)) for s in(-1,1)];[circ(c,110+6*math.sin(t*3+i),-40-((t*60+i*40)%160),5+3*(i%3),BL,.6) for i in range(4)];c.restore()
def patada(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t4:
        g=q(2,.15);s=sm(t,g,g+.35);u=max(0,t-g);ten=R(1,.25,2,.1)*(1-s);c=dia_(m,t);sh=8*math.sin(t*50)*s*max(0,1-u*.5);c.save();c.translate(sh,0);d=130*s-46*ten;lv=s*max(0,1-u*.10)
        B=lambda x:760-(d*sm(x,1500,1120)*sm(x,560,900));F=lambda x:330-(110*lv*math.exp(-((x-1000-u*40)/330)**2)+110*lv*math.exp(-((x-1000+u*40)/330)**2))*.5*s+6*math.sin(x*.012+t*2);agua_(c,F)
        relleno(c,ruta([(-10,1090),(-10,800),(400,800,700,880),(1000,960,1300,1090)]),(84,80,96),(54,50,66),1,800,1090);P=[(x,B(x)) for x in range(620,1960,20)];qq=skia.Path();qq.addPoly([skia.Point(560,800)]+[skia.Point(*p) for p in P]+[skia.Point(1940,1090),skia.Point(1300,1090),skia.Point(900,930)],True);p=pin(BL);p.setShader(lin(0,620,0,1090,(170,132,96),(96,70,56),1));c.drawPath(qq,p);poli(c,[(560,800),(900,930),(1300,1090)],CO,.5+.5*s,9,12)
        flecha(c,180,860,420,880,BL,A(1,.2,2,.0),16);[flecha(c,860+i*140,700-d*.7,860+i*140,480-80*s,AM,A(3,.1),18) for i in range(4)];c.restore();dato(c,"varios metros","en segundos",330,190,A(2,.4,3,.1),72,CO);rot(c,"¡toda el agua, no solo la superficie!",960,160,A(3,.3),58,AM);rot(c,"no es el viento: es el fondo",960,160,A(0,.3,1,.1),62,AM);rot(c,"el borde se dobla...",1350,200,A(1,.45,2,0),50,BL)
    elif t<t5:
        c=fondo(m,t,(130,110,90),(54,42,40),0,AM);k=t>q(4,.45);
        for j,x in enumerate((500,1420)):
            v=j and t>q(4,.6);sh=16*math.sin(t*38)*max(0,1-(t-q(4,.6))*.6) if v else 0;caja(c,x-380,760+sh*.4,760,40,8,(150,104,70),(110,74,50));[caja(c,x+s*320-18,800+sh*.4,36,240,6,(130,88,60)) for s in(-1,1)];relleno(c,ruta([(x-210,600+sh),(x-180,750+sh,x,756+sh),(x+180,750+sh,x+210,600+sh)]),BL,(190,196,214),1,600,756)
            amp=6 if not j else 46*abs(sh)/16;P=[(x-200+i*20,612+sh+amp*math.sin(i*.9+t*(5 if not j else 14))) for i in range(21)];qq=skia.Path();qq.addPoly([skia.Point(*p) for p in P]+[skia.Point(x+190,650+sh),skia.Point(x-190,650+sh)],True);c.drawPath(qq,pin((240,150,60)))
            if v:[circ(c,x+(i-6)*30,600-120*abs(math.sin(t*4+i*1.7)),9,(240,150,60)) for i in range(13)]
        circ(c,130,470,80,PIEL);[poli(c,[(230+i*0,500+i*16),(330+30*math.sin(t*5+i),540+i*16)],BL,.7,6) for i in(-1,0,1)];rot(c,"viento: soplar la sopa",500,330,A(4,.2),52,CI);rot(c,"tsunami: patear la mesa",1420,330,A(4,.6),52,CO)
    else:
        c=dia_(m,t);F=lambda x:660-60*math.exp(-((x-1000-(t-t5)*60)/200)**2)+8*math.sin(x*.012+t*2);agua_(c,F);x=420;relleno(c,ruta([(40,1090),(260,700,350,420),(500,420),(600,700,820,1090)]),(92,74,74),(44,38,48),1,420,1090);[bruma(c,425+14*math.sin(t+i),410-((t*70+i*50)%330),36+((t*70+i*50)%330)*.2,(120,114,120),.6*(1-((t*70+i*50)%330)/330)) for i in range(9)];relleno(c,ruta([(1400,1090),(1560,600,1640,330),(1930,300),(1930,1090)]),(130,120,110),(80,72,72),1,300,1090);k=R(5,.4,5,.8);[(c.save(),c.translate(lerp(1610,1330,k)+i*46,lerp(430,740,k*k)+(i%3)*50),c.rotate(k*200+i*50),caja(c,-34,-30,68,60,10,(150,138,124),(100,90,84)),c.restore()) for i in range(6)];rot(c,"volcán",425,250,A(5,.1),50,CO);rot(c,"derrumbe",1660,220,A(5,.3),50,AM)
def avion_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3:
        c=dia_(m,t);v=t*(60 if t<t2 else 190);F=lambda x:640-26*math.sin((x-v)*.0036)+4*math.sin(x*.03+t*3);agua_(c,F,1,(60,160,205),(8,36,80));barquito(c,900,F(900)-26,1.4,-3*math.cos((900-v)*.0036));
        if t<t2:[texto(c,"z",960+i*40,440-i*50+8*math.sin(t*2+i),44+i*14,BL,A(1,.6),"ExtraBold") for i in range(3)];e=A(1,.1);linea(c,560,610,560,664,CO,e,8);linea(c,535,610,585,610,CO,e,8);linea(c,535,664,585,664,CO,e,8);dato(c,"½ metro","de alto",560,440,e,76,CO);rot(c,"casi no se ve",960,170,A(0,.4),60,CI)
        else:avion(c,700+(t-t2)*60,300,1.4,-2,1,t);dato(c,"700 km/h","igual que un avión",1660,190,A(2,.45),84,AM);rot(c,"de cresta a cresta: 100 a 200 km",960,880,A(2,.1),52,CI)
    elif t<t4:
        c=dia_(m,t);F=lambda x:260+5*math.sin(x*.02+t*2);agua_(c,F,1,(60,160,205),(6,26,64));arena(c,lambda x:lerp(980,330,sm(x,500,1800)),(150,122,96),(80,62,54));
        for X,w,s in((330,.95,"700 km/h"),(1050,.62,"300 km/h"),(1600,.2,"40 km/h")):fy=lerp(980,330,sm(X,500,1800));linea(c,X,290,X,fy-14,BL,.6*A(3,.2),5,0,[12,12]);flecha(c,X-150*w,225,X+150*w+20,225,AM,A(3,.25),16);rot(c,s,X,150,A(3,.35),50,AM)
        rot(c,"más hondo = más rápido",700,760,A(3,.5),62,BL)
    elif t<t5:
        c=globo_pac2(m,t);k=R(4,.1,4,1);c.save();p=skia.Path();p.addCircle(960,540,470);c.clipPath(p,True);[c.drawOval(skia.Rect.MakeLTRB(1323-r,836-r,1323+r,836+r),pin(CO if j==0 else BL,.95-.2*j,10-2*j)) for j in range(3) if (r:=k*820-j*60)>0];circ(c,1323,836,14,CO,1,0,30);c.restore();dato(c,"< 1 día","para cruzar el Pacífico",330,270,A(4,.45),84,AM)
    else:c=fondo(m,t,(20,50,90),(4,12,30),0,CI);agua_(c,lambda x:560-20*math.sin((x-t*200)*.0036),.7,(30,90,140),(6,20,50));[rot(c,s,420+i*530,340,A(5,u),58,co) for i,(s,u,co) in enumerate((("silencioso",.02,CI),("invisible",.22,BL),("energía enorme",.45,CO)))]
def freno(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1 or t2<=t<t5:
        c=dia_(m,t);B=lambda x:lerp(980,650,sm(x,300,1650))
        if t<t1:k=.15*R(0,0,0,1)
        else:k=.15+.85*R(2,.1,4,.6)
        X=lerp(500,1350,k);h=lerp(40,360,k**1.6);w=lerp(520,190,k);F=lambda x:620-h*(math.exp(-((x-X)/(w*(1.25 if x<X else .55)))**2))+6*math.sin(x*.02+t*3);agua_(c,F);espuma(c,F,t,sm(k,.6,.95),int(X-60),int(X+80),40,18);arena(c,B);[edificio(c,1660+i*90,672,80,150+60*(i%2),((206,160,140),(170,180,200),(200,190,150))[i]) for i in range(3)];palmera(c,1600,670,.8,t)
        if t2<=t<t3:flecha(c,X+30,F(X)-60,X+160,F(X)-60,CO,A(2,.2),14);rot(c,"40 km/h",X+200,F(X)-130,A(2,.25),52,CO);flecha(c,60,480,420,480,AM,A(2,.55),22);rot(c,"atrás, mucho más rápido",430,390,A(2,.55),48,AM)
        elif t>=t3 and t<t4:flecha(c,X,F(X)-30,X,F(X)-220,AM,A(3,.5),26);rot(c,"hacia arriba",X-260,F(X)-170,A(3,.6),62,AM)
        elif t>=t4:rot(c,"½ m → 5 → 10 → 30 metros",760,170,A(4,.25),68,CO,"ExtraBold")
        else:rot(c,"el fondo sube: la ola frena",960,190,A(0,.5),58,AM)
    elif t<t2:
        c=dia_(m,t,.5);caja(c,-10,700,1940,390,0,(84,88,102),(56,60,74));[caja(c,((i*240-t*300*(1-R(1,.3,1,.7)))%2160)-120,880,120,12,3,BL) for i in range(9)];C=(CO,CI,AM,VE,VI,(230,230,236));k=R(1,.3,1,.95)
        for i in range(7):
            g=.3+.09*i;s=sm(t,q(1,g),q(1,g+.12));x=1500-i*lerp(420,170,k)-(1-s)*0;y=840-(i%2)*8;auto_(c,x,y,1.05,C[i%6],(-12 if i%2 else 7)*s*(i>0)-(18*s if i in(2,4) else 0));circ(c,x-130*1.05,y-30,8,(255,60,60),s,0,16)
        [bruma(c,1300-i*160,800,60,BL,.25*k) for i in range(5)];rot(c,"todo se amontona",960,250,A(1,.6),64,CO)
    else:
        c=dia_(m,t,.6);caja(c,-10,620,1940,480,0,(40,120,170),(14,60,110));u=t>q(5,.8);caja(c,900,700,1100,60,4,(140,100,70),(100,70,50));[caja(c,960+i*180,760,30,200,4,(110,78,54)) for i in range(6)]
        if not u:[casa(c,1080+i*230,704,1.3) for i in range(4)];[barquito(c,1000+i*280,880+8*math.sin(t*2+i),.8,3*math.sin(t+i),(CO,CI,AM)[i]) for i in range(3)]
        else:[(c.save(),c.translate(1000+i*150,820+8*math.sin(t*2+i)),c.rotate(i*37),caja(c,-60,-8,120,16,3,(150,108,74)),c.restore()) for i in range(6)]
        barquito(c,430,830+10*math.sin(t*1.6),1.3,4*math.sin(t*1.6),(70,110,180));persona(c,360,805+10*math.sin(t*1.6),1.,AM);dato(c,"tsu · nami","puerto · ola",960,250,A(5,.25),110,AM)
def ciudad_agua(c,t,F,y=900,a=1.,seco=False):
    [edificio(c,60+i*215,y,150,260+110*((i*3)%4),((190,150,136),(160,170,196),(196,186,150),(150,180,176))[i%4]) for i in range(9)]
def pared(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:
        c=dia_(m,t);agua_(c,lambda x:800+12*math.sin(x*.01+t*2));x=700+30*math.sin(t);relleno(c,ruta([(x-700,840),(x-300,760,x-120,420),(x+40,150,x+330,250),(x+470,320,x+430,470),(x+370,370,x+230,400),(x+80,460,x+150,840)]),(90,200,220),(16,90,140),1,200,840);c.drawPath(ruta([(x-120,420),(x+40,150,x+330,250),(x+470,320,x+430,470)]),pin(BL,1,18,10));espuma(c,lambda X:470,t,1,int(x+360),int(x+470),20,26);persona(c,x+230,690,1.1,CO,1,.6);c.save();c.translate(x+232,694);c.rotate(14);c.drawOval(skia.Rect.MakeLTRB(-110,-12,110,12),pin(AM));c.restore();e=A(0,.6);linea(c,480,200,1440,880,CO,e,34,20);linea(c,1440,200,480,880,CO,e,34,20);rot(c,"como en las películas",1450,180,A(0,.15),50,BL)
    elif t<t2:
        c=fondo(m,t,(60,110,150),(16,40,70),0,CI)
        for j,(ti,co) in enumerate((("ola normal: 10 segundos",CI),("tsunami: 10 a 30 minutos",CO))):
            y=330+j*430;linea(c,150,y+90,1770,y+90,BL,.5,4);k=A(1,.12) if not j else R(1,.35,1,.95);P=[(150+i*13.5,y+80-(90*max(0,math.sin(i*.42-t*4)) if not j else 210*sm(i,8,26)*(1-.1*math.sin(i*.2))*(i<=120*k)*(1 if i<=120*k else 0)*(1-sm(i,120*k-5,120*k)))) for i in range(121)];qq=skia.Path();qq.addPoly([skia.Point(*p) for p in P]+[skia.Point(1770,y+90),skia.Point(150,y+90)],True);c.drawPath(qq,pin(co,.45*(k if not j else 1)));poli(c,P,co,k if not j else 1,6,8);rot(c,ti,960,y-190+j*20,A(1,.12+.3*j),54,co)
    else:
        k=R(2,0,2,.9);c=dia_(m,t,tormenta=.3);ciudad_agua(c,t,None,960);yy=lerp(930,700,k);F=lambda x:yy+16*math.sin(x*.01-t*3)+8*math.sin(x*.027-t*5);agua_(c,F,.94,(96,120,120),(44,52,58),.8)
        if t>=t3:
            for i in range(9):
                x=((i*250+t*230)%2300)-180;y=F(max(-20,min(1940,x)))+6;r=14*math.sin(t*2+i)
                if i%4==0:auto_(c,x,y+10,.9,(CO,CI,AM)[i%3],r)
                elif i%4==1:barquito(c,x,y-10,.9,r)
                elif i%4==2:c.save();c.translate(x,y);c.rotate(r+70);arbol(c,0,60,.9);c.restore()
                else:c.save();c.translate(x,y);c.rotate(r);forma(c,[(-120,0),(0,-70),(120,0)],(180,80,60),(130,50,44));c.restore()
        if t<t3:rot(c,"es el nivel del mar, que subió",960,150,A(2,.55),62,CI)
        elif t<t4:rot(c,"y arrastra todo",960,150,A(3,.15),66,CO)
        if t>=t4:
            caja(c,-10,-10,1940,1110,0,(18,34,56),(8,16,30),.97);caja(c,-10,900,1940,200,0,(90,94,108),(60,64,78));b=A(4,.05);agua_(c,lambda x:830+10*math.sin(x*.02-t*8),.85*b,(110,140,150),(50,70,84),.8,900);u=sm(t,q(4,.2),q(4,.4));c.save();c.translate(560+60*u,900);c.rotate(74*u);persona(c,0,0,2.2,AM);c.restore();dato(c,"50 cm","bastan para tirarte",560,250,A(4,.1),84,AM);caja(c,1200,560,320,320,10,(90,180,220),(30,100,160),.9*A(4,.45));texto(c,"1 m³",1360,700,76,BL,A(4,.45),"ExtraBold");texto(c,"= 1 tonelada",1360,780,46,BL,A(4,.5),"Bold");[auto_(c,1700-i*300-((t*220)%300)*-1,1010,.75,(CO,CI,VE,VI)[i%4]) for i in range(7) if t>q(4,.72)]
def retira(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=dia_(m,t);v=0 if t<t1 else (t-t1)*50;F=lambda x:600-190*math.sin((x-360-v)*.0050)*sm(x,1700,1200);agua_(c,F);arena(c,lambda x:lerp(1060,600,sm(x,1250,1800)));nina(c,1800,604,.9,t);rot(c,"¿por qué se fue antes?",960,150,A(0,.3,1,0),62,AM);
        if t>=t1:cx=(PI/2)/.005+360+v;va=cx+PI/.005;rot(c,"cresta",cx,300,A(1,.25),60,CO);rot(c,"valle",min(va,1400),900,A(1,.3),60,CI);flecha(c,700,190,1180,190,BL,A(1,.6),16);rot(c,"primero llega el valle",960,1020,A(1,.65),54,CI)
    elif t<t4 or t>=t5-99 and t<t4:
        k=R(2,0,2,.5);c=dia_(m,t);H=0 if t<t3 else R(3,.3,3,1);caja(c,-10,560,1940,140,0,(30,110,170),(20,80,130));agua_(c,lambda x:565-70*H+6*math.sin(x*.02+t*2),1,(40,120,170),(20,80,130),.8,y1=640);yb=lerp(900,640,k);arena(c,lambda x:yb+14*math.sin(x*.004),(196,166,120),(150,120,86));espuma(c,lambda x:yb+14*math.sin(x*.004),t,1,n=70)
        [relleno(c,ruta([(x-70*e,y),(x-50*e,y-70*e,x,y-64*e),(x+60*e,y-60*e,x+70*e,y)]),(106,100,108),(66,62,74),k,y-70*e,y) for x,y,e in((280,800,1.),(620,740,.6),(1230,820,1.2),(1620,750,.7))];[pez(c,x,y-26*abs(math.sin(t*7+x)),.7,t,co,k,170+30*math.sin(t*9+x)) for x,y,co in((430,850,CI),(850,800,AM),(1040,880,CI),(1450,860,AM),(760,930,CO))];rot(c,"cientos de metros",960,250,A(2,.15,3,0),62,CI)
        if t>=t3:u=R(3,0,3,1);[persona(c,300+i*330+30*math.sin(i),lerp(1150,900-30*(i%2),u),lerp(1.7,1.2,u),(CO,CI,AM,VE,VI)[i]) for i in range(5)];rot(c,"lo peor: bajar a mirar",960,250,A(3,.35),66,CO)
    elif t<t5:c=fondo(m,t,(130,50,50),(40,16,24),0,CO);reloj(c,960,470,270,0,CO,1);k=R(4,.05,4,1);c.drawArc(skia.Rect.MakeLTRB(730,240,1190,700),-90,30*(1-.75*k),True,pin(CO,.8));dato(c,"%d min"%max(1,round(5-4*k)),"para ponerte a salvo",960,880,1,96,AM)
    else:c=dia_(m,t,sol=(1.3,.8));agua_(c,lambda x:700+10*math.sin(x*.01+t*2));playa(c,t,860);palmera(c,250,960,1.8,t);nina(c,960,1010,2.1,t);[persona(c,1330+i*150,1000,1.7,(AM,CI,VE)[i]) for i in range(3)];dato(c,"Tilly Smith","Tailandia, 2004",960,250,A(5,.05),84,AM);rot(c,"aquí no murió nadie",1450,520,A(5,.5),54,VE)
def globo_pac(m,t):m.cielo(90+t*.2,8,.6,.7);m.esfera(960,540,470,0,rot=.42,T=0,tilt=0.,L=(-.05,.1,1));return m.lienzo(.6)
def chile(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    X=lambda lo,la:(960+470*math.cos(math.radians(la))*math.sin(math.radians(lo-LO)),540-470*math.sin(math.radians(la)));LO=-150
    if t<t2 or t3<=t<t4:
        c=globo_pac2(m,t);P=X(-73,-39);circ(c,*P,15,CO,1,0,30);[circ(c,*P,((t*110+i*60)%180),CO,(1-((t*110+i*60)%180)/180)*(t<t2),6) for i in range(3)]
        if t<t2:dato(c,"1960","Valdivia, Chile",330,260,A(0,.4),92,AM);dato(c,"9,5","el mayor jamás medido",1600,300,A(1,.45),130,CO)
        else:
            k=R(3,.05,3,.95);p=skia.Path();p.addCircle(960,540,470);c.save();c.clipPath(p,True);r=k*980;[circ(c,P[0],P[1],r-j*50,(CI,BL,BL)[j],.9-.25*j,10-2*j,10) for j in range(3) if r-j*50>0];c.restore();H=X(-156,20);J=X(141,38);[(circ(c,*Z,12,AM,1,0,24),rot(c,s,Z[0]+dx,Z[1]-56,A(3,u),46,co)) for Z,s,u,co,dx in((H,"Hawái: 15 h",.45,AM,0),(J,"Japón: 22 h",.78,VE,-60))]
    elif t<t3:
        c=dia_(m,t,tormenta=.4);k=R(2,.25,2,.9);F=lambda x:lerp(800,lerp(830,360,sm(x,1500,500)),k)+14*math.sin(x*.014-t*3);agua_(c,F,1,(80,140,160),(20,50,80));arena(c,lambda x:lerp(1080,770,sm(x,1000,1500)),(130,140,90),(80,80,60));[casa(c,1500+i*160,784,1.) for i in range(3)]
    elif t<t5:c=dia_(m,t,.5);agua_(c,lambda x:lerp(420,760,sm(x,100,900))+12*math.sin(x*.014-t*3));caja(c,860,790,1080,310,0,(150,140,120),(100,92,84));[casa(c,1050+i*210,800,1.3) for i in range(4)];persona(c,960,960,1.7,CI);b=A(4,.25);caja(c,620,190,680,170,34,BL,(226,230,240),b);texto(c,"¿Terremoto? ¿Cuándo?",960,262,46,(30,34,50),b,"Bold",sombra=False);texto(c,"Ayer. A 17.000 km.",960,326,46,(210,50,60),b,"ExtraBold",sombra=False)
    else:
        c=globo_pac2(m,t);Z=[X(*p) for p in((-73,-39),(-156,20),(141,38),(-122,40),(174,-41),(-100,17))];[(poli(c,[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-60*math.sin(PI*u)) for u in np.linspace(0,1,17)],CI,A(5,.2),4,8),flujo(c,[(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-60*math.sin(PI*u)) for u in np.linspace(0,1,17)],t,2,.4,BL,A(5,.3),6,4,14)) for i,a in enumerate(Z) for b in Z[i+1:]];[circ(c,*z,13,AM,1,0,26) for z in Z];rot(c,"avisarse unos a otros",960,1030,A(5,.4),56,AM)
def globo_pac2(m,t):m.cielo(90+t*.2,8,.6,.7);m.esfera(960,540,470,0,rot=ROT,T=t*.2,tilt=0.,L=(-.05,.1,1));return m.lienzo(.6)
ROT=-150/360+.5
def bahia(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t4:
        c=dia_(m,t,1.);g=q(1,.42);k=sm(t,g,g+1.1)**1.5;w=R(2,.0,2,.4) if t>=t2 else 0;w2=w*(1-R(2,.6,3,.05));VER=t>=t3
        relleno(c,ruta([(-10,1090),(-10,200),(300,160,420,300),(560,520,700,860),(700,1090)]),(120,130,130),(70,80,84),1,160,1090);relleno(c,ruta([(1200,1090),(1300,800),(1480,420,1640,180),(1800,60,1930,40),(1930,1090)]),(90,120,90),(56,74,64),1,40,1090)
        [arbol(c,1330+i*44+(i%3)*20,860-(i*44)*1.55+10,.42,1,((44,106,74) if (860-(i*44)*1.55)<330 or w<.5 else (110,170,90) if VER else (110,90,76))) for i in range(14) if (w<.35 or (860-(i*44)*1.55)<330 or VER)]
        c.save();c.translate(330*k,430*k*k+0);c.rotate(26*k);relleno(c,ruta([(250,300),(400,300,480,420),(600,620,560,640),(380,560,250,300)]),(150,140,130),(96,90,88),1-sm(k,.8,1),300,640);c.restore()
        F=lambda x:830-(500*w2*sm(x,900,1560)) -130*sm(t,g+.8,g+1.2)*(1-R(2,0,2,.3))*math.exp(-((x-820)/140)**2)+8*math.sin(x*.015+t*2);agua_(c,F,.95,x0=560);espuma(c,F,t,w2,1200,1640,60,22);reventar(c,820,800,t,g+1.,BL,420,50)
        if t<t2:dato(c,"1958","Alaska, bahía Lituya",960,180,A(0,.35),84,AM)
        elif t<t3:yy=330;linea(c,960,830,960,yy,CO,A(2,.35),6);[linea(c,930,z,990,z,CO,A(2,.35),6) for z in(830,yy)];dato(c,"524 m","más que casi todo rascacielos",860,190,A(2,.4),92,CO)
        else:poli(c,[(1500,330),(1930,330)],AM,A(3,.2),6,8,[20,14]);rot(c,"abajo, árboles más jóvenes",960,200,A(3,.4),54,VE)
    else:
        c=dia_(m,t,.8);k=R(4,.35,4,.75);F=lambda x:lerp(820,560,k)+40*math.sin(x*.008-t*2);agua_(c,F,1,(80,150,170),(16,60,90));[arbol(c,1000+i*120,980+(i%2)*30,1.3) for i in range(9)];agua_(c,lambda x:lerp(900,700,k)+30*math.sin(x*.01-t*2.4),.45*k,(80,150,170),(16,60,90),0) if k>0 else None;x=lerp(420,1250,k);y=F(x)-30;barquito(c,x,y,1.7,-10*math.cos(x*.008-t*2),(70,110,180));persona(c,x+90,y-10,.9,AM);persona(c,x-125,y-6,.6,CI);rot(c,"vivieron para contarlo",960,180,A(4,.8),64,VE)
def meteoro(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=noche_(m,t);agua_(c,lambda x:760+12*math.sin(x*.01+t*2),1,(30,70,110),(8,20,44));rot(c,"hubo uno mucho peor",960,300,A(0,.1),74,CO,"ExtraBold")
    elif t<t3:
        g=q(1,.55);u=t-g;k=min(1,max(0,(t-t1)/(g-t1)));c=dia_(m,t);w=0 if u<0 else sm(u,0,1);cl=R(2,.45,2,.9);h=170*w*(1-cl)
        F=lambda x:760+(h*1.9*math.exp(-((x-1100)/200)**2)-h*2.2*(math.exp(-((x-1100-330-u*8)/90)**2)+math.exp(-((x-1100+330+u*8)/90)**2)) if w>0 else 0)-430*cl*math.exp(-((x-1100)/130)**2)+8*math.sin(x*.012+t*2);agua_(c,F)
        if u<0:X,Y=lerp(200,1100,k**2),lerp(-200,740,k**2);[resplandor(c,X-i*46,Y-i*50,150-i*12,(255,150-i*8,60),.8-.08*i) for i in range(9)];circ(c,X,Y,74,(110,84,70));[circ(c,X+a_,Y+b,r,(84,62,54)) for a_,b,r in((-24,-16,18),(26,10,14),(-4,30,10))]
        else:resplandor(c,1100,700,1300,(255,236,190),max(0,1-u*.8));reventar(c,1100,740,t,g,AM,900,60);[bruma(c,1100+(i%5-2)*50+20*math.sin(t+i),700-((t*160+i*60)%620),90+((t*160+i*60)%620)*.14,(200,190,180),.5*(1-((t*160+i*60)%620)/620)*(1-.5*cl)) for i in range(18)]
        dato(c,"66 millones de años","hoy: México",450,200,A(1,.05,2,0),62,AM);rot(c,"un hueco en el océano",450,240,A(2,.02),58,CI)
    elif t<t4:
        if t<q(3,.62):
            c=dia_(m,t,tormenta=.6);k=R(3,.0,3,.4);F=lambda x:960-820*k*sm(x,1500,500)+14*math.sin(x*.014-t*3);agua_(c,F,1,(70,130,150),(12,40,70));y=960;caja(c,1500,y-110,60,110,3,(190,196,214),(120,126,150));caja(c,1524,y-140,12,34,2,(190,196,214));rot(c,"Torre Eiffel... y cuatro más encima" if 0 else "Torre Eiffel",1530,790,A(3,.25),44,BL);dato(c,"+1 km","de alto",1450,250,A(3,.3),104,CO)
        else:m.cielo(90,8,.6,.7);m.esfera(960,540,430,0,rot=.25,T=t,L=(-.05,.1,1));c=m.lienzo(.6);k=R(3,.62,3,1);c.save();p=skia.Path();p.addCircle(960,540,430);c.clipPath(p,True);[circ(c,960,470,k*900-j*60,BL,.9-.2*j,10,8) for j in range(4) if k*900-j*60>0];c.restore();dato(c,"2 días","la vuelta al mundo",1620,280,A(3,.7),84,AM)
    else:c=fondo(m,t,(20,60,100),(4,14,34),0,CI);[relleno(c,ruta([(-10,1090),(-10,600+i*110),(300,560+i*110+30*(i%2),640,620+i*110),(900,600+i*110)]+([(960,680+i*90,1040,560+i*110),(1120,700+i*90,1220,600+i*110)] if i in(1,2) else [(1220,600+i*110)])+[(1600,560+i*110,1930,610+i*110),(1930,1090)]),co,tuple(v*.7 for v in co),1,560+i*110,1090) for i,co in enumerate(((190,164,120),(120,96,84),(160,134,104),(90,76,74)))];e=A(4,.3);c.drawOval(skia.Rect.MakeLTRB(860,640,1320,900),pin(CO,e,8,12));rot(c,"la cicatriz del fondo",1090,480,e,60,CO);rot(c,"hasta Nueva Zelanda",960,250,A(4,.6),54,AM)
def noche_(m,t):paisaje(m,t,dia=0,ocaso=.5,monte=0,estrellas=1.);return m.lienzo(.6)
def satel(c,x,y,e,a=1.):c.save();c.translate(x,y);c.rotate(-14);c.scale(e,e);caja(c,-34,-34,68,68,8,AM,(160,110,50),a);[caja(c,s*95-52,-20,104,40,3,(70,110,210),(40,60,130),a) for s in(-1,1)];linea(c,0,34,0,64,GR,a,6);c.drawArc(skia.Rect.MakeLTRB(-26,54,26,94),180,180,True,pin(BL,a));c.restore()
def alarma(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=globo_pac2(m,t);P=(1240,690);circ(c,*P,14,CO,1,0,30);c.save();p=skia.Path();p.addCircle(960,540,470);c.clipPath(p,True);k=max(0,t-q(1,.05));[circ(c,*P,k*260-j*50,CO,.8,7) for j in range(3) if k*260-j*50>0];circ(c,*P,k*24,CI,.95,8,8) if k>0 else None;c.restore();rot(c,"vibraciones",1650,300,A(1,.3),54,CO);rot(c,"agua",1650,390,A(1,.45),54,CI);rot(c,"¿se puede avisar? Sí",960,100,A(0,.1,1,0),58,VE)
    elif t<t5:
        c=dia_(m,t);F=lambda x:330+10*math.sin(x*.01+t*2)-16*math.exp(-((x-((t*140)%2600)+300)/260)**2);agua_(c,F,1,(60,160,205),(4,16,44));arena(c,lambda x:1010+10*math.sin(x*.01),(120,104,92),(70,58,54));bx=700;yy=F(bx);linea(c,bx,yy+30,bx-20,1000,(200,200,210),.4,4);caja(c,600,950,150,60,12,CO,(140,50,50));circ(c,675,940,30,AM);relleno(c,ruta([(bx-70,yy),(bx-50,yy+46,bx,yy+46),(bx+50,yy+46,bx+70,yy)]),AM,(200,120,40),1,yy,yy+46);forma(c,[(bx-40,yy),(bx+40,yy),(bx+10,yy-110),(bx-10,yy-110)],(230,90,70),(150,50,50));circ(c,bx,yy-120,10,CI if int(t*3)%2 else BL,1,0,24)
        e=A(2,.35);[flecha(c,560+i*80,640,560+i*80,900,CI,A(3,.02,4,0)*(.6+.4*math.sin(t*3+i)),11) for i in range(4)];dato(c,"5.000 m","de profundidad",1250,640,e,72,CI);dato(c,"± 1 cm","es lo que detecta",1250,840,A(3,.25),84,AM)
        if t>=t4:satel(c,1250,130,1.3);caja(c,1660,250,280,200,0,(150,130,100));edificio(c,1720,260,110,190);[flujo(c,P,t+i*.3,3,.7,VE,A(4,.1+.25*i),11,8,30) for i,P in enumerate((([(675,930),(bx,yy)]),([(bx,yy-120),(1230,170)]),([(1270,170),(1760,120)])))]
    else:
        c=dia_(m,t);caja(c,960,-10,970,1110,0,(236,196,140),(180,130,90),1);caja(c,955,-10,10,1110,0,BL);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,955,1080));agua_(c,lambda x:760+8*math.sin(x*.02+t*2));edificio(c,330,830,150,330);edificio(c,520,830,120,230);reloj(c,480,280,110,t*300,VE,1);c.restore();sh=9*math.sin(t*44)*A(5,.4);c.save();c.clipRect(skia.Rect.MakeXYWH(965,0,960,1080));c.translate(sh,0);caja(c,950,830,1000,270,0,(130,100,80),(90,66,56));edificio(c,1250,834,150,330);edificio(c,1440,834,120,230);persona(c,1680,880,1.7,CO);poli(c,[(1000,900),(1200,920),(1260,890),(1450,940),(1540,900),(1900,930)],(50,34,30),1,9);c.restore();rot(c,"lejos: horas",480,960,A(5,.08),62,VE);rot(c,"cerca: tu alarma es el temblor",1440,990,A(5,.5),50,CO)
def hacer(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(60,80,130),(18,24,50),0,AM);D=((.12,"tiembla","largo o muy fuerte",CO),(.48,"se retira","el mar se va",CI),(.68,"ruge","como un tren",AM))
        def d0(c):s=8*math.sin(t*44);[poli(c,[(-150+i*20,z+s+18*math.sin(i*1.9+z)) for i in range(16)],CO,1,9) for z in(-90,-40,10)]
        def d1(c):agua_(c,lambda x:-60+30*sm(x,-40,-120)*0+90*sm(x,-140,120)+4*math.sin(x*.05+t*3),1,(70,170,210),(20,80,140),1,50,-160,20,10);arena_=ruta([(-160,50),(0,40,160,-60),(160,50)]);relleno(c,arena_,(230,200,146),(180,146,100),1,-60,50);flecha(c,60,-100,-90,-100,BL,1,12)
        def d2(c):[c.drawArc(skia.Rect.MakeLTRB(-60-r,-50-r,-60+r,-50+r),-45,90,False,pin(AM,1-.0*r,10)) for r in(60+((t*50)%40),110+((t*50)%40),160+((t*50)%40))];circ(c,-90,-50,34,AM)
        [ficha(c,400+i*560,480,480,520,ti,su,A(0,u),co,d) for (i,(u,ti,su,co)),d in zip(enumerate(D),(d0,d1,d2))];rot(c,"con una sola, muévete",960,900,A(1,.05),72,VE,"ExtraBold")
    elif t<t4:
        c=dia_(m,t);relleno(c,ruta([(400,1090),(700,900),(1200,820,1500,440),(1700,330,1930,320),(1930,1090)]),(110,160,90),(60,96,60),1,320,1090);agua_(c,lambda x:930+10*math.sin(x*.012+t*2),1,x1=640);edificio(c,760,930,170,360);C=(CO,CI,AM,VE,VI)
        for i in range(6):u=((t*.09+i/6)%1);x=lerp(1010,1800,u);y=lerp(890,325,sm(x,1010,1720)**1.25)+8;persona(c,x,y+6*abs(math.sin(t*9+i))*-1,1.05,C[i%5])
        flecha(c,1080,620,1420,330,AM,A(2,.1),24);dato(c,"30 m","de altura",1500,190,A(2,.35),84,AM);rot(c,"o el 4.º piso",845,500,A(2,.6),50,CI);[circ(c,845,735,40,CI,A(2,.6),7,8)]
        if t>=t3:caja(c,30,120,560,430,26,(20,24,50),None,.85*A(3,.02));e=A(3,.12);[auto_(c,150+i*160,300,.55,C[i]) for i in range(3)] if e>0 else None;linea(c,60,180,560,340,CO,e,14);caja(c,270,390,70,120,12,(190,200,226),None,A(3,.55));caja(c,277,404,56,84,4,(50,110,190),None,A(3,.55));linea(c,190,380,420,520,CO,A(3,.6),14)
    elif t<t5:
        c=fondo(m,t,(30,80,130),(8,26,54),0,CI);H=(170,330,430,250);linea(c,140,820,1780,820,BL,.6,5);
        for i,h in enumerate(H):a=A(4,.18+.13*i);x=380+i*390;P=[(x-170+j*17,820-h*math.exp(-((j-10)/5.)**2)) for j in range(21)];qq=skia.Path();qq.addPoly([skia.Point(*p) for p in P],True);c.drawPath(qq,pin(CO if i in(1,2) else CI,.6*a));poli(c,P,CO if i in(1,2) else CI,a,7,8);texto(c,"%d.ª"%(i+1),x,900,60,BL,a,"ExtraBold")
        rot(c,"no viene una: vienen varias",960,170,A(4,.12),62,AM);rot(c,"baja solo cuando te avisen",960,1000,A(4,.75),54,VE)
    else:c=dia_(m,t,.9);relleno(c,ruta([(-10,1090),(-10,960),(900,900,1930,560),(1930,1090)]),(120,170,96),(64,100,64),1,560,1090);[persona(c,((i*230+t*110)%2200)-140,(lambda x:lerp(980,600,sm(x,200,2000)))(((i*230+t*110)%2200)-140)+20-8*abs(math.sin(t*9+i)),1.3,(CO,CI,AM,VE,VI)[i%5]) for i in range(9)];dato(c,"tendenko","cada uno corre, y todos se salvan",960,250,A(5,.3),100,AM)
def piedra(c,x,y,e,a=1.):c.save();c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-110,0),(-124,-300,-90,-370),(0,-420,86,-374),(124,-300,112,0)]),(150,152,160),(96,98,110),a,-420,0);[[linea(c,X-16,Y,X+16,Y+3*((i*j)%3),(64,66,78),a,6) or linea(c,X-8*((i+j)%2),Y-16,X-8*((i+j)%2)-6*((i*2+j)%3),Y+18,(64,66,78),a,6) or linea(c,X-12,Y+12-24*((i+j)%2),X+14,Y+10-20*((i+j)%2),(64,66,78),a,5) or (linea(c,X+2,Y,X+15,Y+17,(64,66,78),a,5) if (i+2*j)%3 else None) for j,Y in enumerate(range(-320,-50,50))] for i,X in enumerate((-54,0,54))];c.restore()
def piedras(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1 or t>=t5:
        c=dia_(m,t,.8);relleno(c,ruta([(-10,1090),(-10,930),(960,880,1930,940),(1930,1090)]),(110,150,90),(60,90,58),1,880,1090);piedra(c,960,940,1.9)
        if t>=t5:persona(c,520,990,2.,CI);persona(c,1390,990,1.3,AM);rot(c,"alguien lo escribió para ti",960,1020,A(5,.6),56,AM)
        else:arbol(c,350,930,2.2);arbol(c,1600,935,2.4)
    else:
        c=dia_(m,t,1.);G_=lambda x:lerp(960,330,sm(x,500,1850));arena(c,G_,(110,154,92),(58,88,58));w=R(3,.25,3,1);yy=lerp(950,560,w);
        [casa(c,x,G_(x)+8,1.,1) for x in(1560,1690,1820)] if t>=q(2,0)-.3 else None
        V=((560,1),(690,1),(820,1));[casa(c,x,G_(x)+10,.9,1-sm(w,.25,.5)) for x,_ in V if t>=t3]
        piedra(c,1400,G_(1400)+10,.42);
        if w>0:agua_(c,lambda x:max(yy+10*math.sin(x*.014-t*3),-99),.93,(90,130,150),(30,60,84),.9);arena_m=[(x,G_(x)) for x in range(900,1960,20)];qq=skia.Path();qq.addPoly([skia.Point(*p) for p in arena_m if p[1]<yy+6]+[skia.Point(1940,1090),skia.Point(1940,1090)],True)
        if w>0:
            c.save();k=min((x for x in range(500,1900,5) if G_(x)<yy),default=1900);c.clipRect(skia.Rect.MakeLTRB(k,0,1940,1090));arena(c,G_,(110,154,92),(58,88,58));[casa(c,x,G_(x)+8,1.) for x in(1560,1690,1820)];piedra(c,1400,G_(1400)+10,.42);c.restore()
        if t<t2:b=A(1,.45);caja(c,300,180,860,230,20,(150,152,160),(110,112,124),b);texto(c,"No construyan sus casas",730,276,54,(30,32,44),b,"ExtraBold",sombra=False);texto(c,"por debajo de este punto",730,350,54,(30,32,44),b,"ExtraBold",sombra=False)
        elif t<t3:rot(c,"y construyeron arriba",960,170,A(2,.3),60,VE)
        elif t<t4:dato(c,"2011","Japón",330,240,A(3,.05),96,CO)
        else:x0=1250;linea(c,1285,535,1385,G_(1385)-16,AM,A(4,.2),9,8);dato(c,"100 metros","antes de la piedra",760,240,A(4,.25),84,AM)
def cierre(m,t,q):c=dia_(m,t,sol=(1.3,.8));agua_(c,lambda x:760+24*math.sin(x*.008-t*1.6)+8*math.sin(x*.021+t*2));velo(c,.30,(6,20,50));cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    c=dia_(m,3,tormenta=.5);F=lambda x:lerp(250,900,sm(x,1250,700))+20*math.sin(x*.014);c.save();agua_(c,F,1,(70,150,180),(10,46,84));espuma(c,lambda x:F(x)+10,3,1,700,1900,120,34);[edificio(c,1180+i*150,1090,120,300+80*(i%2),((206,160,140),(170,180,200),(200,190,150))[i%3]) for i in range(5)];c.restore();return c
