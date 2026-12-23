from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,monte=0.,**k):paisaje(m,t,dia=1,nubes=.3,monte=monte,**k);return m.lienzo(.4)
def tierra(m,t,x,y,R,vel=1.,L=(-.6,.2,.8),k=.7,rot=None,tilt=.35):m.cielo(90+t*.2,8,.6,k);m.esfera(x,y,R,0,rot=(t*.05*vel if rot is None else rot),T=t,L=L,tilt=tilt);return m.lienzo(.6)
def taza(c,x,y,e,ang=0,inc=0,a=1.):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);circ(c,74,-50,30,BL,a,13);relleno(c,ruta([(-70,-100),(-60,-6,-40,0),(40,0),(60,-6,70,-100)]),BL,(196,202,220),a,-100,0);c.save();c.clipRect(skia.Rect.MakeXYWH(-70,-112,140,40));c.drawOval(skia.Rect.MakeLTRB(-66,-108,66,-88),pin((100,62,40),a));c.restore();c.restore()
def edif(c,x,y,w,h,co=(150,156,178),a=1.):
    caja(c,x,y-h,w,h,4,co,tuple(v*.6 for v in co),a);[caja(c,x+12+j*38,y-h+18+i*44,20,24,2,(255,234,160) if (i*7+j*3+int(w))%4 else (90,100,126),None,a) for i in range(int((h-20)/44)) for j in range(max(1,int((w-10)/38)))]
def auto_(c,x,y,e,co=(230,80,76),r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(e,e);relleno(c,ruta([(-130,0),(-126,-40,-80,-44),(-50,-86,0,-88),(60,-86,86,-44),(130,-40,130,0)]),co,tuple(v*.5 for v in co),1,-88,0);[circ(c,s*74,2,25,(24,26,34)) for s in(-1,1)];c.restore()
def giraflecha(c,x,y,rx,ry,t,vel=1.,co=AM,a=1.):
    n=24;P=[(x+rx*math.cos(z),y+ry*math.sin(z)) for z in np.linspace(.35,PI-.35,n)];P=P[::-1] if vel>=0 else P;poli(c,P,co,a,10,10);d=(P[-1][0]-P[-3][0],P[-1][1]-P[-3][1]);g=math.hypot(*d) or 1;flecha(c,*P[-3],P[-1][0]+d[0]/g*30,P[-1][1]+d[1]/g*30,co,a,10)
def rotado(c,x,y,g):c.save();c.translate(x,y);c.rotate(g)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=dia_(m,t,.7);persona(c,960,980,2.6,CI);dato(c,"+1.000 km/h","ahora mismo",960,230,A(0,.45),110,AM);[linea(c,300-i*40+((t*900+i*330)%2400)-300,460+i*62,((t*900+i*330)%2400)-140,460+i*62,BL,.5*A(0,.5),5) for i in range(7)]
    elif t<t2:c=tierra(m,t,960,540,380,3);giraflecha(c,960,560,470,130,t);rot(c,"y te lleva encima",960,1010,A(1,.3),56,CI)
    elif t<t3:k=1-R(2,.1,2,.6);c=tierra(m,t,960,540,380,rot=t2*.15+.5*(1-(1-min(1,(t-t2)/1.6))**2)*.3);resplandor(c,960,540,700,(255,90,70),.25*(1-k));texto(c,"¿Y SI FRENARA?",960,1000,96,CO,A(2,.35),"ExtraBold");[c.drawArc(skia.Rect.MakeLTRB(960-430-i*30,540-430-i*30,960+430+i*30,540+430+i*30),-20,40,False,pin(CO,(1-k)*(.8-.2*i),10)) for i in range(3)]
    elif t<t4:c=fondo(m,t,(50,50,100),(14,14,34),50,CI);[ficha(c,560+i*800,470,560,440,s,"",A(3,.35+.35*i),co,(lambda i,co:lambda c:(circ(c,0,-20,110,co,1,14),linea(c,0,-20,0,-100,co,1,12),linea(c,0,-20,60 if i else 0,-20 if i else 20,co,1,12)))(i,co)) for i,(s,co) in enumerate((("primero: de golpe",CO),("después: despacito",VE)))]
    else:c=tierra(m,t,960,540,430,1);titulo(c,t,q.f[4]-.2,"Si la Tierra","dejara de girar",140)
def cabina(c,t):
    relleno(c,ruta([(-10,-10),(1930,-10),(1930,1090),(-10,1090)]),(214,220,232),(150,158,180),1,0,1080)
    for i in range(3):caja(c,200+i*600,150,300,390,140,(250,250,254));c.save();p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(225+i*600,175,250,340),120,120);c.clipPath(p,True);caja(c,200+i*600,150,300,400,0,(110,180,240),(190,226,250));[nube(c,((j*420-t*260+i*600)%1300)+100+i*0,300+j*60,.6) for j in range(3)];c.restore()
def sentir(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=dia_(m,t,.7);persona(c,960,980,2.4,CI);[bola(c,960+130*math.cos(t*3+i*1.05),470+34*math.sin(t*3+i*1.05),7,AM,1,16) for i in range(0)];texto(c,"?",1160,560,170,AM,A(0,.35),"ExtraBold");rot(c,"tan rápido... y no se siente",960,190,A(0,.3),60,AM)
    elif t<t3:
        c=fondo(m,t,(90,110,140),(30,40,60),0);cabina(c,t);caja(c,640,790,700,34,8,(236,238,244),(180,186,204));caja(c,960,824,40,280,0,(150,156,176));taza(c,820,790,1.3);u=(t*.55)%1;k=A(1,.6) if t<t2 else 1;circ(c,1130,770-900*u*(1-u),26,AM,k);circ(c,1130,770-900*u*(1-u),18,(220,160,60),k);caja(c,1070,768,120,24,12,PIEL,None,k);dato(c,"900 km/h","y el café, quieto",430,900,A(1,.15),70,CO);rot(c,"todo se mueve junto",1560,900,A(2,.05),56,AM)
    elif t<t4:
        c=fondo(m,t,(50,60,110),(14,18,40),0,CI);panel(c,200,250,1520,470,1);x0,y0=240,660;u=min(1,(t-t3)/max(.1,q(3,.95)-t3));V=lambda s:330*sm(s,.12,.3)*(1-sm(s,.8,.86));S=lambda s:300*(abs(V(s+.008)-V(s-.008))/45)+(70*abs(math.sin(s*160)) if .5<s<.6 else 0);n=int(u*150)+2;poli(c,[(x0+i*9.6,y0-V(i/150)) for i in range(n)],CI,1,7,8);poli(c,[(x0+i*9.6,y0-min(330,S(i/150))) for i in range(n)],CO,1,6,8);texto(c,"velocidad",960,460,44,CI,1,"Bold");texto(c,"lo que sientes",960,520,44,CO,1,"Bold");[rot(c,s,x0+x*1440,790,A(3,a),44,AM) for s,x,a in(("despegue",.21,.45),("turbulencia",.55,.62),("frenazo",.83,.78))]
    elif t<t5:c=tierra(m,t,960,540,380,1);giraflecha(c,960,560,470,120,t);rot(c,"ni un solo frenazo",960,1000,A(4,.4),60,VE)
    else:
        c=tierra(m,t,760,540,420,1,tilt=0.);
        for la,s,u,co in((0,"ecuador: 1.670 km/h",.05,CO),(38,"Madrid: 1.300 km/h",.35,AM),(-35,"Buenos Aires: 1.300 km/h",.42,AM)):
            a=A(5,u);y=540-420*math.sin(math.radians(la));r=420*math.cos(math.radians(la));c.drawArc(skia.Rect.MakeLTRB(760-r,y-r*.13,760+r,y+r*.13),0,180,False,pin(co,a,6,8));z=PI-(t*.9*1)%PI;circ(c,760+r*math.cos(z),y+r*.13*math.sin(z),13,co,a,0,20);rot(c,s,1500,y,a,48,co)
        a=A(5,.7);persona(c,760,124,.55,CI,a);rot(c,"polo: una vuelta al día",1180,90,a,46,CI)
def golpe(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(7)];n=max(0,sum(t>=x for x in T)-1)
    if n<=1:
        c=dia_(m,t);g=T[1]+1.1 if len(q.f)>1 else 0;u=t-q(1,.42);v=1 if u<0 else 0;caja(c,-10,820,1940,280,0,(84,88,102),(56,60,74));off=(min(t,q(1,.42))*500)%240;[caja(c,i*240-off,950,120,14,3,BL) for i in range(10)];[arbol(c,((i*400-min(t,q(1,.42))*500)%2400)-200,820,1.3) for i in range(6)]
        d=0 if u<0 else 14*math.exp(-u*3)*math.cos(u*14);c.save();c.translate(960,0);caja(c,-620,360,1240,500,50,(250,190,70),(210,140,50));caja(c,-580,410,1160,240,20,(170,214,240),(130,180,216));[linea(c,-580+i*232,410,-580+i*232,650,(210,140,50),1,16) for i in range(6)]
        [(rotado(c,-460+i*232,760,0 if u<0 else 38*_sm(u,0,.35)*(1-_sm(u,1.6,2.6))),persona(c,0,0,1.5,(CI,CO,VE,VI)[i]),c.restore()) for i in range(4)];caja(c,-620,660,1240,200,30,(240,170,60),(200,126,44));[(circ(c,X,860,74,(30,32,42)),circ(c,X,860,34,(150,156,176))) for X in(-400,400)];c.restore();[linea(c,330-i*8,900+i*10,130-i*20,900+i*10,(40,40,46),.8,9) for i in range(2) if u>0];rot(c,"él frena... tú no",960,190,A(1,.6),66,CO)
    elif n<=3:
        t0=T[2];u=max(0,t-q(2,.12));k=min(1,u/1.);c=dia_(m,t);caja(c,-10,860,1940,240,0,(110,150,90),(64,90,60));r=np.random.default_rng(4);D=520*u*u if u<2 else 520*4+2080*(u-2)
        for i in range(5):x=130+i*380;rotado(c,x+D*(.35+.1*i),860-min(300,D*.18)*(i%2+.6),D*.09*(1+i%3));edif(c,-70,0,140,300+70*(i%3),((206,160,140),(170,180,200),(200,190,150))[i%3]) if i%2 else casa(c,0,0,1.6);c.restore()
        for i in range(26):x=(r.random()*1920+D*(1+r.random()*.6));x=(x%2300)-190 if u>1.2 else x;y=860-min(700*r.random(),D*.7*r.random());rotado(c,x,y,(D*.3+i*50)%360);(persona(c,0,60,.75,(CO,CI,AM,VE,VI)[i%5]) if i%3==0 else auto_(c,0,20,.55,(CO,CI,AM)[i%3]) if i%3==1 else arbol(c,0,70,.7));c.restore()
        [linea(c,((i*173+t*2600)%2600)-500,130+i*36,((i*173+t*2600)%2600)-200,130+i*36,BL,.5*k,6) for i in range(20)];dato(c,"+1.000 km/h","todo sigue viaje",960,170,A(2,.45,3,0),92,CO);dato(c,"viento","peor que cualquier tornado",960,170,A(3,.2),92,CO)
    elif n==4:
        c=dia_(m,t,tormenta=.5);k=R(4,.1,4,1);F=lambda x:lerp(900,170,sm(x,lerp(200,1700,k),lerp(-700,700,k)))+18*math.sin(x*.012-t*4);[edif(c,1000+i*180,960,140,240+90*(i%3),((206,160,140),(170,180,200),(200,190,150))[i%3]) for i in range(5)];caja(c,-10,950,1940,150,0,(130,120,100),(90,80,70));q_=skia.Path();P=[(x,F(x)) for x in range(-20,1960,16)];q_.addPoly([skia.Point(*p) for p in P]+[skia.Point(1960,1090),skia.Point(-20,1090)],True);p=pin(BL,.95);p.setShader(lin(0,170,0,1090,(70,150,180),(10,40,80),.95));c.drawPath(q_,p);poli(c,P,(230,248,255),1,10,10)
    elif n==5:c=tierra(m,t,960,640,430,.2);persona(c,960,226,1.,CI,1,.6);rot(c,"el polo: apenas un tropezón",960,1000,A(5,.35),60,VE);circ(c,960,150,120,VE,A(5,.15),5,10,[14,10])
    else:c=espacio(m,t);rot(c,"tranquilo: nada puede frenarla así",960,540,A(6,.1),70,VE)
def dia(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=tierra(m,t,960,540,380,rot=.5+.6*(1-math.exp(-(t)*.12)) if 0 else .4+.12*(1-(1-min(1,t/max(.1,t1)))**2));giraflecha(c,960,560,470,120,t,1,VE,1-.7*R(0,.3,0,1));rot(c,"despacito",960,1000,A(0,.4),64,VE)
    elif t<t2:
        u=R(1,.1,1,1);paisaje(m,t,dia=1. if u<.45 else max(0,1-(u-.45)*10),monte=0,nubes=.3,estrellas=1.2,sol=(9.,9.));c=m.lienzo(.5);x,y=960,960;c.drawArc(skia.Rect.MakeLTRB(x-700,y-700,x+700,y+700),180,180,False,pin(BL,.4,5));u=R(1,.1,1,1);z=PI-PI*u*2 if u<.5 else 0;s=math.sin(PI*min(1,u*2));bola(c,x+700*math.cos(z),y-700*math.sin(z),56,(255,220,130),1 if u<.5 else 0,80);caja(c,-10,960,1940,130,0,(70,100,80),(36,54,50));persona(c,960,985,1.4,CI);dato(c,"6 meses de día" if u<.5 else "6 meses de noche","",960,520,A(1,.2),90,AM if u<.5 else CI)
    elif t<t3:
        c=tierra(m,t,960,540,380,rot=.1,L=(-1,.05,.12));resplandor(c,560,540,330,(255,120,50),.55*A(2,.1));resplandor(c,1360,540,330,(120,180,255),.5*A(2,.55));dato(c,"suelo ardiendo","mediodía de semanas",330,250,A(2,.2),58,CO);dato(c,"peor que la Antártida","noche de meses",1540,250,A(2,.65),54,CI)
    else:
        if t<q(4,.1):c=tierra(m,t,960,540,380,rot=.1,L=(-1,.05,.12));c.drawOval(skia.Rect.MakeLTRB(900,160,1020,920),pin(VE,.9*A(3,.15),12,20));rot(c,"la franja del atardecer",960,1000,A(3,.3),60,VE)
        else:
            paisaje(m,t,dia=.12,ocaso=1,monte=.6);c=m.lienzo(.6);relleno(c,ruta([(-10,1090),(-10,930),(1930,930),(1930,1090)]),(70,50,70),(30,22,40),1,930,1090);n=9;[(persona(c,1850-((i*230+t*70)%2300),(yy:=990+(i%2)*30)-6*abs(math.sin(t*7+i)),1.3,(CO,CI,AM,VE,VI)[i%5]),circ(c,1850-((i*230+t*70)%2300)+38,yy-150,30,(150,110,80)) if i%2 else None) for i in range(n)];dato(c,"100 km por día","mudándote siempre",960,220,A(4,.5,5,.1),84,AM);rot(c,"persiguiendo el atardecer",960,220,A(5,.2),64,AM)
def globo_agua(c,x,y,R,k,a=1.):
    """Tierra esquemática: k=0 bulto en el ecuador, 1 agua en los polos."""
    c.drawOval(skia.Rect.MakeLTRB(x-R*lerp(1.22,1.0,k),y-R*lerp(1.0,1.16,k),x+R*lerp(1.22,1.0,k),y+R*lerp(1.0,1.16,k)),pin((60,150,230),.85*a));c.drawOval(skia.Rect.MakeLTRB(x-R*1.02,y-R*.98,x+R*1.02,y+R*.98),pin((150,110,80),a));c.drawOval(skia.Rect.MakeLTRB(x-R*.8,y-R*.8,x+R*.8,y+R*.8),pin((180,90,60),a))
def mares(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=dia_(m,t);k=R(0,.3,0,1);y=lerp(700,1000,k);relleno(c,ruta([(-10,1090),(-10,840),(700,900,1200,980),(1600,1040,1930,1000),(1930,1090)]),(220,190,140),(150,120,90),1,840,1090);caja(c,-10,y,1940,1090-y,0,(60,160,205),(10,50,100),.9);poli(c,[(x,y+8*math.sin(x*.012+t*2)) for x in range(-10,1940,20)],BL,.9,7);barco(c,1100,min(y,940),.9,1,0 if k<.7 else 8*(k-.7)/.3);rot(c,"los mares se mudan",960,190,A(0,.4),66,CI)
    elif t<t2:
        c=fondo(m,t,(70,50,100),(20,14,36),40,VI);w=.5+.5*math.sin(t*1.2);x=1420;e=1+.7*R(1,.45,1,.8);y=700;relleno(c,ruta([(x-34,y-160),(x-60*e,y-40,x-230*e,y+20),(x,y+80,x+230*e,y+20),(x+60*e,y-40,x+34,y-160)]),(255,120,160),(170,50,100),1,y-160,y+60);[linea(c,x+s*24,y+30,x+s*24,y+230,PIEL,1,22) for s in(-1,1)];caja(c,x-38,y-300,76,150,30,(255,120,160),(200,70,120));[linea(c,x+s*30,y-270,x+s*(110+30*math.cos(t*8)),y-390,PIEL,1,18) for s in(-1,1)];circ(c,x,y-350,44,PIEL);c.drawArc(skia.Rect.MakeLTRB(x-46,y-400,x+46,y-320),180,180,True,pin((60,40,36)));giraflecha(c,x,y+250,200,46,t,1,AM,1)
        s=R(1,.1,1,.4);c.drawOval(skia.Rect.MakeLTRB(560-330-60*s,520-330+30*s,560+330+60*s,520+330-30*s),pin((50,130,220)));c.drawOval(skia.Rect.MakeLTRB(560-330-60*s,520-330+30*s,560+330+60*s,520+330-30*s),pin(CI,1,6,10));giraflecha(c,560,540,440,90,t,1,AM,1);rot(c,"más gorda en la cintura",560,960,A(1,.2),52,AM)
    elif t<t4:
        k=0 if t<t3 else R(3,.1,3,.9);c=espacio(m,t,k=.7);globo_agua(c,960,560,330,k);dato(c,"8 km","de agua extra",1600,520,A(2,.45,3,.1),92,CI);giraflecha(c,960,580,500,90,t,1,AM,1-k);[flecha(c,960+s*390,560+d*60,960+s*300,560+d*300,CI,A(3,.2)*(.6+.4*math.sin(t*4)),14) for s in(-1,1) for d in(-1,1)];rot(c,"hacia los polos",960,130,A(3,.4),60,CI)
    else:
        c=tierra(m,t,960,540,440,tilt=0.,rot=.4,L=(-.2,.2,1));k=R(4,.05,4,.5);c.save();p=skia.Path();p.addCircle(960,540,440);c.clipPath(p,True);h=440;[(lambda y0,y1:(lambda pp:(pp.setShader(lin(0,y0,0,y1,(30,110,190),(10,40,110),.93*k)),c.drawRect(skia.Rect.MakeLTRB(500,min(y0,y1),1420,max(y0,y1)),pp)))(pin(BL)))(540+s*170,540+s*460) for s in(-1,1)];caja(c,500,385,920,310,0,(176,140,90),(140,150,80),.72*R(4,.45,4,.75));[poli(c,[(500+i*46,540+s*160+14*math.sin(i*.9+s)) for i in range(21)],(210,240,255),k,8) for s in(-1,1)];c.restore();rot(c,"océano del norte",960,230,A(4,.2),46,BL);rot(c,"océano del sur",960,850,A(4,.3),46,BL);rot(c,"un solo continente",960,540,A(4,.6,5,0),62,AM);
        if t>=t5:u=R(5,.1,5,.8);linea(c,790,570,790+400*u,530,CO,1,9,10,[16,12]);persona(c,790+400*u,570-40*u,.7,CI);rot(c,"Brasil",690,640,1,44,AM);rot(c,"África",1310,640,1,44,AM)
def escudo_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=tierra(m,t,960,540,330,1.5);giraflecha(c,960,560,430,110,t);rot(c,"gracias, giro",960,1000,A(0,.5),64,VE)
    elif t<t2:
        k=1-R(1,.72,1,1);c=espacio(m,t);iman_campo(c,1060,540,190,t,k,CI,11,4);tierra_corte(c,1060,540,190,1,-60,150) if 0 else None;circ(c,1060,540,190,(40,100,180));circ(c,1060,540,120,(220,110,50));[c.drawArc(skia.Rect.MakeLTRB(1060-r,540-r,1060+r,540+r),t*60*(.3+.7*k)+i*90,60,False,pin(LA_,.9,9)) for r,LA_ in((100,(255,200,90)),(72,(255,220,130))) for i in range(4)];circ(c,1060,540,46,(255,230,160));r=np.random.default_rng(4)
        for i in range(40):
            u=((t*.35+r.random())%1);y=120+840*r.random();x=u*2000-60;d=(y-540)/420;x_=x;D=max(0,1-abs(d))*k;xl=1060-430*math.sqrt(max(0,1-d*d));yy=y+(150*(1 if d>0 else -1)*D*_sm(x,xl-260,xl+100));circ(c,x_,yy,6,AM,.9 if not(k>.4 and abs(d)<.12 and x>xl) else 0,0,12)
        rot(c,"viento del Sol",260,90,1,46,AM);rot(c,"el escudo se apaga",1060,1000,A(1,.75),58,CO)
    elif t<t3:c=tierra(m,t,960,540,420,1);[(poli(c,[(960+s*0+(-300+i*30),540-d*(60+i*i*.75)) for i in range(15)],BL,A(2,.1),8,10),flecha(c,960-300+13*30,540-d*(60+13*13*.75),960-300+15*30,540-d*(60+15*15*.75),BL,A(2,.1),9)) for d in(-1,1) for s in(1,)];espiral(c,1130,400,110,t,A(2,.45),.1,-1);espiral(c,800,700,100,t,A(2,.5),.1,1);rot(c,"el giro tuerce los vientos",960,1020,A(2,.2),58,CI)
    elif t<t4:
        c=fondo(m,t,(130,150,170),(60,76,96),0);caja(c,-10,760,1940,330,0,(236,238,244),(190,196,212))
        for j,(x,s) in enumerate(((520,"norte"),(1400,"sur"))):
            c.drawOval(skia.Rect.MakeLTRB(x-330,420,x+330,820),pin(BL));c.drawOval(skia.Rect.MakeLTRB(x-290,450,x+290,800),pin((130,200,235)));circ(c,x,640,26,(40,50,70));[poli(c,[(x+(280-i*9)*math.cos(z0+i*.26+t*3),640+(168-i*5.4)*math.sin(z0+i*.26+t*3)) for i in range(28)],BL,.7,6) for z0 in(0,2.09,4.18)];caja(c,x-20,300,40,120,14,(180,186,204));caja(c,x-20,300,110,34,14,(180,186,204));rot(c,s,x,900,1,50,AM)
        k=A(3,.35);c.save();c.translate(960,220);c.rotate(-8);caja(c,-230,-80,460,150,14,(200,40,50),None,k);texto(c,"MITO",0,32,110,BL,k,"ExtraBold",sombra=False);c.restore();rot(c,"depende del lavabo",960,1000,A(3,.75),54,CI)
    else:c=fondo(m,t,(60,60,90),(20,20,36),30,CO);persona(c,960,960,2.6,CI);rot(c,"era una linda historia",960,260,A(4,.3),64,AM)
def balanza(c,x,y,s,a=1.):caja(c,x-170,y-40,340,50,14,(200,206,222),(140,148,172),a);caja(c,x-90,y+30,180,70,10,(20,26,40),None,a);texto(c,s,x,y+82,50,VE,a,"ExtraBold",sombra=False)
def rapido(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=tierra(m,t,960,540,380,rot=t*.1+(t*t)*.02);giraflecha(c,960,560,480,120,t,1,CO);[giraflecha(c,960,560+s*170,400,90,t,1,CO,.6) for s in(-1,1)];rot(c,"¿y si acelera?",960,110,A(0,.3),64,CO)
    elif t<t2:
        c=fondo(m,t,(60,110,150),(20,40,70),0,CI);caja(c,-10,900,960,200,0,(230,240,250),(180,200,226));caja(c,960,900,970,200,0,(236,206,150),(180,146,100));linea(c,960,0,960,1080,BL,.6,6)
        for x,s,p,u in((480,"polo","100 kg",.3),(1440,"ecuador","99,5 kg",.5)):persona(c,x,780,2.2,CI,1);balanza(c,x,810,p,1);rot(c,s,x,170,1,60,AM)
        rot(c,"la dieta más cara del mundo",960,1010,A(1,.85),54,VE)
    elif t<t3:
        c=dia_(m,t);u=max(0,t-q(2,.35));agua_y=880;caja(c,-10,880,1940,210,0,(60,150,200),(20,70,130));caja(c,500,840,700,60,10,(130,136,152),(80,86,104));[palm(c,x,860,1.2,t) for x in(280,1500)];caja(c,1050,300,50,560,4,(200,90,70));Y=840-160*u*u;c.save();c.translate(900+30*u*u*.6,Y);relleno(c,ruta([(-46,0),(-46,-330),(-46,-420,0,-470),(46,-420,46,-330),(46,0)]),BL,(186,194,214),1,-470,0);[forma(c,[(s*46,-90),(s*100,0),(s*46,0)],CO) for s in(-1,1)];circ(c,0,-320,22,(90,150,210));relleno(c,ruta([(-36,0),(-30,120+30*math.sin(t*30),0,230+40*math.sin(t*24)),(30,120,36,0)]),AM,(255,90,40),1 if u>0 else 0,0,230);c.restore();[bruma(c,900+(i-7)*70,860,80,BL,.6*min(1,u*2)) for i in range(15)];flecha(c,1240,560,1640,560,AM,A(2,.55),24);rot(c,"empujón gratis",1440,470,A(2,.55),54,AM)
    elif t<t4:c=dia_(m,t);caja(c,-10,900,1940,200,0,(236,206,150),(180,146,100));k=R(3,.5,3,.95);[(rotado(c,x,900-k*(260+80*(i%3))-20*math.sin(t+i),k*(30*math.sin(t*.7+i*2))),persona(c,0,60,1.4,(CO,CI,AM,VE,VI)[i],1,.6 if i%2 else 0),c.restore()) for i,x in enumerate((260,560,1000,1380,1700))];dato(c,"17 veces más rápido","el día dura 1 h 24 min",960,200,A(3,.05),74,CO);rot(c,"peso: 0",960,1010,A(3,.6),58,VE)
    else:c=tierra(m,t,960,540,330,rot=t*.9);r=np.random.default_rng(3);[(lambda z,u,h:circ(c,960+(330+500*u)*math.cos(z+u*1.2),540+h*50+(330+500*u)*math.sin(z+u*1.2)*.14,4+5*h,(150,215,255),.9*(1-u),0,8))(r.random()*6.28,(t*.5+r.random())%1,r.random()) for _ in range(260)];rot(c,"adiós, mar",960,1000,A(4,.4),66,CO)
def palm(c,x,y,e,t):
    c.save();c.translate(x,y);c.scale(e,e);c.drawPath(ruta([(0,0),(20,-140,40,-280)]),pin((130,92,60),1,20));[poli(c,[(40+s*u*150*math.cos(z),-280-60*math.sin(u*PI)+u*u*90+u*60*math.sin(z)) for u in np.linspace(0,1,9)],(50,146,78),1,16) for s in(-1,1) for z in(.2,.9,-.7)];c.restore()
def reves(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3
    if t<t2:
        if t<t1:c=tierra(m,t,960,540,380,-3);giraflecha(c,960,560,480,120,t,-1,VI);rot(c,"al revés",960,1000,A(0,.35),66,VI)
        else:paisaje(m,t,dia=.3,ocaso=1,monte=.8,sol=(-1.2,.2+.2*R(1,0,1,1)));c=m.lienzo(.6);yy=lerp(960,560,R(1,0,1,1));c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,1920,790));resplandor(c,620,yy,420,(255,230,160),.9);bola(c,620,yy,62,(255,240,190),1,60);c.restore();caja(c,250,760,150,70,8,(180,130,84),(130,90,60));linea(c,325,830,325,980,(130,90,60),1,14);texto(c,"OESTE",325,808,36,BL,1,"ExtraBold");rot(c,"el Sol sale por el oeste",960,190,A(1,.1),60,AM);[flecha(c,1500-i*60,430+i*110,1160-i*60,430+i*110,BL,A(1,.6),14) for i in range(3)]
    else:
        k=1 if t>=t3 else R(2,.1,2,.5);c=fondo(m,t,(60,90,130),(20,34,60),0,CI);w=k
        for x,ti,(A0,B0),(A1,B1),u in((520,"Sahara",((240,206,140),(200,150,90)),((110,180,90),(50,110,60)),0),(1400,"Brasil",((90,170,90),(40,100,60)),((236,190,130),(190,130,84)),1)):
            kk=k if not u else (1 if t>=t3 else R(2,.5,2,.85));mix=lambda p,r_:tuple(lerp(a_,b_,kk) for a_,b_ in zip(p,r_));c.save();p=skia.Path();p.addRoundRect(skia.Rect.MakeXYWH(x-390,200,780,620),40,40);c.clipPath(p,True);caja(c,x-390,200,780,620,0,(150,200,236),(220,236,246));relleno(c,ruta([(x-390,820),(x-390,600),(x-200,520,x,600),(x+200,680,x+390,560),(x+390,820)]),mix(A0,A1),mix(B0,B1),1,520,820);v=kk if not u else 1-kk;[arbol(c,x-300+i*120,690+(i%2)*50,1.1*max(.01,v)) for i in range(6)];[(linea(c,x-240+i*230,760,x-240+i*230,660,(70,130,80),(1-v),24),linea(c,x-240+i*230,710,x-200+i*230,710,(70,130,80),(1-v),16),linea(c,x-200+i*230,710,x-200+i*230,670,(70,130,80),(1-v),16)) for i in range(3)];c.restore();rot(c,ti,x,900,1,60,AM)
        rot(c,"mismo planeta, otro sentido",960,120,A(3,.2),58,BL)
def pendulo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=tierra(m,t,960,540,380,1);texto(c,"?",960,650,330,AM,A(0,.3),"ExtraBold");dato(c,"1851","Léon Foucault",1600,250,A(0,.55),84,AM)
    else:
        c=fondo(m,t,(150,130,110),(60,48,46),0,AM);[(caja(c,x,140,70,760,8,(226,214,196),(170,154,138)),caja(c,x-16,120,102,36,6,(236,226,210)),caja(c,x-16,880,102,36,6,(216,204,188))) for x in(120,420,1430,1730)];c.drawOval(skia.Rect.MakeLTRB(380,-320,1540,140),pin((200,186,166)));c.drawOval(skia.Rect.MakeLTRB(420,820,1500,1060),pin((236,216,176)));c.drawOval(skia.Rect.MakeLTRB(420,820,1500,1060),pin((130,96,70),1,8))
        g=0 if t<t3 else .06*(t-t3)*2.2;s=math.cos(t*1.7);bx=960+430*s*math.cos(g);by=940+95*s*math.sin(g)-60;
        for i in range(24):
            z=i*2*PI/24;x,y=960+500*math.cos(z),940+110*math.sin(z);d=min((z-0)%PI,PI-(z%PI));caida=(z%PI)<g+.02 and t>=t3
            if caida:rotado(c,x,y,80);caja(c,-10,-40,20,44,5,CO);c.restore()
            else:caja(c,x-10,y-40,20,44,5,CO)
        linea(c,960-430*math.cos(g),940-95*math.sin(g),960+430*math.cos(g),940+95*math.sin(g),(120,90,60),.6,6);linea(c,960,0,bx,by-50,(60,54,60),1,5);circ(c,bx,by+58,46,(80,60,50),.3);bola(c,bx,by,58,(230,180,80),1,14)
        if t<t2:dato(c,"28 kilos","67 metros de cable",330,330,A(1,.2),64,AM)
        elif t<t3:rot(c,"siempre la misma línea",960,300,A(2,.15),58,CI)
        elif t<t4:rot(c,"la línea va girando...",960,300,A(3,.15),58,CO)
        elif t<t5:rot(c,"no giró el péndulo: giró el piso",960,300,A(4,.2),58,AM)
        else:[persona(c,x,1060,1.5,co) for x,co in((260,CI),(420,VE),(1480,CO),(1660,VI))];rot(c,"mirando girar la Tierra",960,300,A(5,.35),62,AM)
def origen(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        k=R(1,.3,1,1);c=espacio(m,t);r=np.random.default_rng(5);w=.25+.0*k;[(lambda z,d,h:bruma(c,960+d*math.cos(z+t*(.12+.5*k)*(300/(d+90))),540+d*lerp(.75,.22,k)*math.sin(z+t*(.12+.5*k)*(300/(d+90)))+h*60*(1-k),70*(1-.45*k),((170,120,90),(120,90,130),(200,150,100))[int(z*10)%3],.35))(r.random()*6.28,lerp(780,430,k)*r.random()**.6,r.random()-.5) for _ in range(120)];resplandor(c,960,540,200+120*k,(255,210,140),.3+.6*k);bola(c,960,540,10+30*k,(255,230,170),k,60);rot(c,"4.600 millones de años atrás",960,950,A(1,.1),54,AM);texto(c,"?",960,300,170,AM,A(0,.3,1,0),"ExtraBold")
    elif t<t3:
        c=fondo(m,t,(150,190,226),(70,110,160),0,BL);c.drawOval(skia.Rect.MakeLTRB(300,840,1620,1060),pin((226,242,252)));k=R(2,.25,2,.5);z=t*2+ (0 if k<=0 else 0)+k*(t-q(2,.25))*9;x=960;w=math.cos(z);relleno(c,ruta([(x-30,560),(x-70-60*k*abs(w),680,x-150-30*k,730),(x,790,x+150+30*k,730),(x+70+60*k*abs(w),680,x+30,560)]),VI,(100,50,160),1,560,770);[linea(c,x+s*20,740,x+s*22,930,PIEL,1,22) for s in(-1,1)];[caja(c,x+s*22-28,926,56,16,4,(200,206,222)) for s in(-1,1)];caja(c,x-36,410,72,170,28,VI,(130,70,200));L=lerp(260,46,k);[linea(c,x+s*30*w,440,x+s*L*w+ (0),lerp(420,520,k),PIEL,1,20) for s in(-1,1)];circ(c,x,350,46,PIEL);c.drawArc(skia.Rect.MakeLTRB(x-50,298,x+50,390),180,180,True,pin((70,44,36)));circ(c,x-46*w,330,20,(70,44,36));giraflecha(c,x,960,330,70,t,1,CO,k);rot(c,"cierra los brazos: acelera",960,170,A(2,.35),62,AM)
    elif t<t4:
        g=q(3,.45);u=t-g;m.cielo(90+t*.3,8,.6,.8);k=min(1,max(0,(t-t3)/(g-t3)));m.esfera(1060,560,270,2,rot=t*.3 if u<0 else t*1.2,T=t*.2,A=(.45,.20,.10),B=(.85,.45,.20),L=(-.4,.3,.8));(m.esfera(lerp(150,860,k),lerp(180,440,k),135,2,rot=t*.2,T=t*.2,A=(.40,.30,.26),B=(.62,.52,.44),L=(-.4,.3,.8)) if u<0 else None);c=m.lienzo(.8)
        if u>0:
            resplandor(c,900,460,900,(255,230,170),max(0,1-u*.7));r=np.random.default_rng(6);[(lambda z,d,s:circ(c,1060+d*math.cos(z+t*.8),560+d*.34*math.sin(z+t*.8),s,((255,170,90),(200,150,130))[int(s)%2],min(1,u)*.9,0,8))(r.random()*6.28,330+230*r.random()*min(1,u*.8),3+6*r.random()) for _ in range(150)];b=_sm(u,2.2,4);bola(c,1060+520*math.cos(t*.5),560+170*math.sin(t*.5),52*b,(200,196,200),b,16) if b>0 else None;dato(c,"5 o 6 horas","duraba un día",330,850,A(3,.75),84,AM)
    else:c=tierra(m,t,960,540,360,2.5);giraflecha(c,960,560,460,120,t);rot(c,"en el espacio, nada roza",960,130,A(4,.2),58,CI);rot(c,"...casi nada",960,1000,A(4,.7),58,CO)
def frena(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:m.cielo(90+t*.3,8,.6,.8);m.esfera(520,560,250,0,rot=t*.08,T=t,L=(-.5,.2,.8));m.esfera(1450,420,150,3,rot=.3,T=t,L=(-.5,.2,.8));c=m.lienzo(.6);rot(c,"el freno: la Luna",1250,900,A(0,.55),66,AM)
    elif t<t2:
        c=espacio(m,t)
        if t<q(1,.52):x,y=640,560;c.save();c.translate(x,y);c.rotate(-10);c.drawOval(skia.Rect.MakeLTRB(-400,-265,400,265),pin((60,150,230),.85));c.restore();circ(c,x,y,250,(80,140,90));circ(c,x,y,250,(150,200,140),1,6);[c.drawArc(skia.Rect.MakeLTRB(x-250,y-250,x+250,y+250),-t*30+i*60,24,False,pin((190,160,110),1,20)) for i in range(6)];bola(c,1600,420,90,(200,200,210),1,24);linea(c,1040,500,1500,430,GR,.6,5,0,[14,14]);giraflecha(c,x,y+30,460,150,t);rot(c,"marea",x,200,A(1,.12),52,CI)
        else:
            x,y=960,560;c=fondo(m,t,(90,110,140),(34,42,62),0,BL);z=t*2.2;circ(c,x,y,360,(30,32,42),1,40);circ(c,x,y,330,(190,196,214),1,10);[linea(c,x,y,x+326*math.cos(z+i*PI/9),y+326*math.sin(z+i*PI/9),(200,206,222),.8,3) for i in range(18)];circ(c,x,y,30,(150,156,176));[caja(c,x+s*330-60,y-430+0,0,0,0,BL) for s in()];caja(c,x-110,y-400-14,220,40,10,CO,(160,40,40));linea(c,x,y-414,x+160,y-500,(60,64,80),1,22);[circ(c,x-110-40*((t*3+i*.3)%1),y-360-30*((t*3+i*.3)%1)*math.sin(i*2),5,AM,1-((t*3+i*.3)%1),0,10) for i in range(4)];rot(c,"un freno apenas apoyado",960,1010,1,56,CO)
    elif t<t3:c=fondo(m,t,(40,50,90),(12,14,34),40,AM);dato(c,"+0,002 s","por siglo",960,460,A(2,.35),170,AM);rot(c,"se alarga el día",960,760,A(2,.2),56,CI)
    elif t<t4 or t<t5:
        c=fondo(m,t,(30,90,120),(8,26,50),0,CI);x,y=560,980;[relleno(c,ruta([(x-90+s*40,y),(x-110+s*150,y-260,x-50+s*230,y-h),(x+10+s*230,y-h-50,x+50+s*230,y-h),(x+90+s*140,y-240,x+90+s*20,y)]),(255,150,130),(190,80,90),1,y-h-40,y) for s,h in((-1,460),(0,600),(1,420))];circ(c,1280,470,280,(250,236,214),1);circ(c,1280,470,280,(120,90,70),1,12);c.save();p=skia.Path();p.addCircle(1280,470,274);c.clipPath(p,True);[poli(c,[(1000+j*28,210+i*19+10*math.sin(j*.5+i*.1)) for j in range(21)],(190,140,110),1,4+3*(i%5==0)) for i in range(30)];c.restore();linea(c,1090,680,960,820,(120,90,70),1,34)
        if t<t4:rot(c,"un anillo por día",1280,830,A(3,.4),54,AM);dato(c,"400 días","en un año",1280,980,A(3,.75),72,AM)
        else:dato(c,"22 horas","duraba cada día",1280,900,A(4,.4),92,AM)
    else:c=dia_(m,t,.8);dino(c,900,980,2.6,t);reloj(c,1690,330,150,0,AM,1);dato(c,"23 h y media","con suerte",1640,620,A(5,.4),62,AM)
def dino(c,x,y,e,t,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);co=(110,170,110);relleno(c,ruta([(-230,-40),(-150,-100,-90,-120),(0,-160,70,-110),(110,-150,120,-250),(130,-290,190,-280),(214,-262,196,-246),(160,-240,160,-200),(150,-90,90,-30),(-60,-10,-120,-50),(-180,-60,-230,-40)]),co,(60,110,80),a,-290,0);[caja(c,X,-60,30,62+3*math.sin(t*4+X),10,(80,136,92),None,a) for X in(-90,-40,20,60)];circ(c,166,-268,5,(20,24,20),a);c.restore()
def estaciones(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    EJ=lambda c,x,y,r,g=23.4,a=1.:linea(c,x-r*math.sin(math.radians(g))*-1,y-r*math.cos(math.radians(g)),x-r*math.sin(math.radians(g)),y+r*math.cos(math.radians(g)),CO,a,8,8)
    if t<t1:
        m.cielo(90+t*.2,8,.6,.7);m.esfera(620,540,320,0,rot=t*.1,T=t,L=(-.6,.2,.8),tilt=.2);c=m.lienzo(.6);EJ(c,620,540,420);dato(c,"23,4°","de inclinación",1010,880,A(0,.45),62,AM);k=A(0,.7);g=18+5*math.sin(t*3);rotado(c,1460,820,g);relleno(c,ruta([(0,0),(-40,-60,-170,-190),(-190,-280,0,-290),(190,-280,170,-190),(40,-60,0,0)]),CO,(130,40,60),k,-290,0);[linea(c,-175+i*2,-210+i*22,175-i*2,-210+i*22,AM,.7*k,8) for i in range(2)];caja(c,-16,-370,32,86,10,(200,150,90),None,k);c.restore()
    elif t<t2:
        m.cielo(90,8,.6,.6);m.esfera(1080,540,120,1,T=t);c=m.lienzo(.6);c.drawOval(skia.Rect.MakeLTRB(260,250,1720,830),pin(BL,.4,4));k=R(1,.35,1,.7);z=lerp(PI,0,k)+0;x,y=990+730*math.cos(z),540+290*math.sin(z);bola(c,x,y,44,(70,150,230),1,20);EJ(c,x,y,74);[rot(c,s,X,Y,a,48,co) for s,X,Y,a,co in(("julio: más lejos",330,700,1,CI),("enero: más cerca",1640,700,A(1,.65),CO))];rot(c,"¿verano = más cerca? No",960,130,A(1,.45),62,AM)
    elif t<t3:
        c=fondo(m,t,(50,46,60),(16,14,24),0,AM);caja(c,-10,860,1940,230,0,(120,86,64),(70,50,40))
        for x,g,rx,al,u,s in((520,0,120,1.,.2,"de frente: fuerte"),(1400,52,300,.45,.55,"de costado: débil")):
            a=A(2,u);d=(math.sin(math.radians(g)),math.cos(math.radians(g)));X,Y=x-d[0]*560,860-d[1]*560+20;c.drawOval(skia.Rect.MakeLTRB(x-rx,880,x+rx,950),pin((255,236,150),al*a,None,14) if 0 else pin((255,236,150),al*a));forma(c,[(X-50*d[1],Y+50*d[0]),(X+50*d[1],Y-50*d[0]),(x+rx,915),(x-rx,915)],(255,240,170),None,.28*al*a);rotado(c,X,Y,-g);caja(c,-60,-60,120,70,10,(200,60,60),None,a);caja(c,-40,-250,80,200,14,(220,70,70),(150,40,44),a);c.restore();rot(c,s,x,1020,a,50,AM if g==0 else CI)
    elif t<t4:
        m.cielo(90,8,.6,.6);m.esfera(100,540,260,1,T=t);m.esfera(1200,540,300,0,rot=t*.08,T=t,L=(-1,.0,.25),tilt=.05);c=m.lienzo(.6);EJ(c,1200,540,400,-23.4);[flujo(c,[(400,540+i*90),(880,540+i*90)],t,3,.5,(255,226,140),1,12,14,40) for i in(-2,-1,0,1,2)];rot(c,"norte: de frente = verano",1500,170,A(3,.2),50,CO);rot(c,"sur: de costado = invierno",1500,960,A(3,.65),50,CI)
    else:
        c=dia_(m,t);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,955,1080));caja(c,-10,700,980,130,0,(60,160,205),(30,110,170));playa(c,t,840);persona(c,560,1000,2.,CO);linea(c,250,960,250,640,(200,206,222),1,10);[c.drawArc(skia.Rect.MakeLTRB(90,540,410,800),180+i*36,36,True,pin((CO,BL)[i%2])) for i in range(5)];c.restore();c.save();c.clipRect(skia.Rect.MakeXYWH(965,0,960,1080));caja(c,960,-10,970,1110,0,(120,140,170),(180,196,214));relleno(c,ruta([(960,1090),(960,900),(1400,860,1930,910),(1930,1090)]),(236,242,250),(180,196,220),1,860,1090);arbol(c,1700,920,2.,1,(120,150,150));persona(c,1350,1000,2.,CI);caja(c,1296,756,108,34,14,AM);caja(c,1370,780,30,110,10,AM);r=np.random.default_rng(2);[circ(c,965+(r.random()*955+30*math.sin(t+i))%955,(t*120*(.6+r.random())+r.random()*1080)%1080,5,BL,.9) for i in range(80)];c.restore();caja(c,955,-10,10,1110,0,BL);rot(c,"España",480,170,1,60,CO);rot(c,"Argentina",1440,170,1,60,CI)
def final(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t3:
        k=R(1,.45,2,.4);m.cielo(90,8,.6,.6);m.esfera(1500+240*k,520,lerp(70,620,k),1,T=t);m.esfera(420,560,150,0,rot=t*.1,T=t,L=(1,.1,.4));c=m.lienzo(.7);resplandor(c,1500+240*k,520,lerp(140,900,k),(255,90,50),.5*k);rot(c,"¿se detendrá?",420,250,A(0,.2,1,0),58,AM);dato(c,"5.000 millones de años","el Sol se hincha",640,220,A(1,.7),62,CO);rot(c,"el Sol se acaba antes que el giro",760,960,A(2,.2),56,AM)
    elif t<t4:
        m.cielo(90,8,.6,.7);z=t*.35;x,y=960+560*math.cos(z),540+230*math.sin(z);m.esfera(960,540,210,0,rot=t*.2,T=t,L=(-.6,.2,.8)) if y<540 or 1 else None;m.esfera(x,y,90,3,rot=.3,T=t,L=(-.6,.2,.8));c=m.lienzo(.6);c.drawOval(skia.Rect.MakeLTRB(400,310,1520,770),pin(BL,.25,3));d=math.hypot(960-x,540-y);ux,uy=(960-x)/d,(540-y)/d;flecha(c,x+ux*96,y+uy*96,x+ux*190,y+uy*190,AM,1,10);rot(c,"siempre la misma cara",960,930,A(3,.35),60,AM);rot(c,"la otra: vista en 1959",960,1020,A(3,.75),46,CI)
    else:c=dia_(m,t,.8);[persona(c,300+i*330,980,(2.,1.3,1.9,1.1,2.1)[i],(CO,VE,CI,AM,VI)[i]) for i in range(5)];rot(c,"hay giro de sobra",960,220,A(4,.45),68,VE)
def cierre(m,t,q):c=tierra(m,t,1500,560,330,1,k=.6);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(90,8,.6,.8);m.esfera(1380,560,430,0,rot=.15,T=3,L=(-.6,.3,.8));c=m.lienzo(.8);[c.drawArc(skia.Rect.MakeLTRB(1380-r,560-r,1380+r,560+r),-60,110,False,pin(CO,1-.22*i,18,24)) for i,r in enumerate((480,530,580))];r=np.random.default_rng(5);[(rotado(c,1040-i*0+90*math.cos(i*1.7)-60+i*70,150+60*math.sin(i*2.),i*47),(casa(c,0,30,.7) if i%3==0 else auto_(c,0,10,.5,(CO,CI,AM)[i%3]) if i%3==1 else arbol(c,0,60,.7)),c.restore()) for i in range(9)];return c
