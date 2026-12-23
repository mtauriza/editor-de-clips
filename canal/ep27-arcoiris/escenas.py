from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140);AG=(150,205,250)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
AI=[(255,70,60),(255,150,50),(255,228,80),(100,220,110),(70,190,250),(80,100,240),(165,80,235)]
def mezcla(u):k=min(.9999,max(0,u))*6;i=int(k);return tuple(int(lerp(a,b,k-i)) for a,b in zip(AI[i],AI[i+1]))
def dia_(m,t,**k):k={**dict(dia=1,nubes=.3,monte=0,sol=(9.,9.)),**k};paisaje(m,t,**k);return m.lienzo(.4)
def lluvioso(m,t,**k):k={**dict(dia=.75,tormenta=.45,nubes=.7,monte=.5,sol=(9.,9.)),**k};paisaje(m,t,**k);return m.lienzo(.4)
def arco(c,x,y,R,w,a=1.,inv=False,g0=180,g1=180,blanco=False):
    """Arcoíris continuo; inv = colores al revés."""
    if a<=.004 or R<=w:return
    C=[(235,238,245)]*7 if blanco else AI[:];C=C if inv else C[::-1];r0,r1=R-w/2,R+w/2;p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w)
    cs=[skia.Color(*C[0],0)]+[skia.Color(*v,int(255*a)) for v in C]+[skia.Color(*C[-1],0)];ps=[r0/r1]+[(r0+w*(.12+.76*i/6))/r1 for i in range(7)]+[1.]
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r1,cs,ps));c.drawArc(skia.Rect.MakeLTRB(x-R,y-R,x+R,y+R),g0,g1,False,p)
def lluvia(c,t,a=1.,n=90,x0=0,x1=1920,y1=1080):
    r=np.random.default_rng(5);[(lambda x,y:linea(c,x,y,x-6,y+34,AG,.5*a,3))(x0+(x1-x0)*r.random(),((r.random()*y1+t*900*(.8+.4*r.random()))%(y1+60))-40) for _ in range(n)]
def gota_(c,x,y,r,a=1.,co=AG):circ(c,x,y,r,co,.20*a);circ(c,x,y,r,BL,.85*a,max(3,r*.02),8);c.drawArc(skia.Rect.MakeLTRB(x-r*.82,y-r*.82,x+r*.82,y+r*.82),200,50,False,pin(BL,.7*a,max(3,r*.03)))
def traza(n,x,y,R,b=.86,L=1500):
    i=math.asin(b);r=math.asin(b/n);th=[PI-i,PI-i-(PI-2*r),PI-i-2*(PI-2*r)];P=[(x+R*math.cos(q),y-R*math.sin(q)) for q in th];d=-(PI+2*i-4*r);return [(x-1400,P[0][1])]+P+[(P[2][0]+L*math.cos(d),P[2][1]-L*math.sin(d))]
def tramo(c,P,k,co,a=1.,w=8,g=12):
    D=[math.dist(P[j],P[j+1]) for j in range(len(P)-1)];L=sum(D)*k
    for j,d in enumerate(D):
        if L<=0:break
        u=min(1,L/d);linea(c,*P[j],lerp(P[j][0],P[j+1][0],u),lerp(P[j][1],P[j+1][1],u),co,a,w,g);L-=d
def ojo(c,x,y,e,a=1.):relleno(c,ruta([(x-90*e,y),(x,y-80*e,x+90*e,y),(x,y+80*e,x-90*e,y)]),BL,(214,220,234),a);circ(c,x,y,36*e,(70,130,190),a);circ(c,x,y,17*e,(16,18,28),a);circ(c,x-10*e,y-12*e,8*e,BL,a)
def sol_(c,x,y,r=70,a=1.):resplandor(c,x,y,r*3.4,(255,220,120),.8*a);circ(c,x,y,r,(255,232,150),a)
def espect(c,x,y,w,h,a=1.):
    p=skia.Paint(AntiAlias=True);p.setShader(skia.GradientShader.MakeLinear([skia.Point(x,0),skia.Point(x+w,0)],[skia.Color(*v,int(255*a)) for v in AI]));c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),p)
def gancho(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=lluvioso(m,t);X=lerp(300,900,min(1,t/max(.1,T[1])));arco(c,X+800,1000,640,110,.8);persona(c,X,980-16*abs(math.sin(t*9)),1.6,CO,1,.7*abs(math.sin(t*4)));rot(c,"nadie llegó",560,220,A(0,.5),70,AM)
    elif n==1:c=lluvioso(m,t);k=1-R(1,.15,1,.55);arco(c,960,1000,720,120,.85*k);[rot(c,s,960,y,A(1,u),60,CO) for s,y,u in(("no tiene peso",430,.4),("no tiene lugar",550,.52),("no hay nada que tocar",670,.66))]
    elif n==2:c=lluvioso(m,t);arco(c,900,1000,660,100,.75);arco(c,1090,1000,660,100,.75*A(2,.7));persona(c,800,990,1.9,CO);persona(c,1160,990,1.9,CI);rot(c,"el tuyo",470,270,A(2,.5),52,CO);rot(c,"el suyo",1530,270,A(2,.8),52,CI)
    elif n==3:c=lluvioso(m,t);arco(c,960,1000,720,120,.85);texto(c,"?",960,760,300,BL,A(3,.1),"ExtraBold")
    else:c=fondo(m,t,(60,90,140),(14,20,44),30,CI);gota_(c,960,380,250);tramo(c,traza(1.33,960,380,250),1,BL,.8,6);[tramo(c,traza(v,960,380,250)[1:],1,mezcla(u),.9,6) for v,u in((1.30,0),(1.32,.3),(1.345,.6),(1.37,1))];titulo(c,t,q.f[4]-.2,"El arcoíris","no está ahí",150)
def receta(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=lluvioso(m,t,tormenta=.2,nubes=.4);caja(c,-10,860,1940,230,0,(110,160,100),(60,96,60));sol_(c,200,230,70);lluvia(c,t,A(0,.5) if n==0 else 1,70,1250,1920,870);[nube(c,x,150,1.5,1,(170,178,200),(96,104,130)) for x in(1420,1740)];persona(c,800,960,1.9,CO)
        if n==0:[rot(c,s,x,y,A(0,u),52,co) for s,x,y,u,co in(("1. Sol",200,400,.42,AM),("2. gotas",1580,330,.52,CI),("3. tú",800,520,.62,CO))]
        else:arco(c,1450,960,460,80,.7*A(1,.1,1,.42));[linea(c,290,270+i*60,700,480+i*60,AM,.6,6,10) for i in range(3)];rot(c,"Sol atrás, lluvia delante",800,120,A(1,.05),56,AM)
    elif n==2:
        c=dia_(m,t);caja(c,-10,860,1940,230,0,(110,160,100),(60,96,60));persona(c,520,980,2.1,CI,1,.6);linea(c,640,748,740,700,(60,140,90),1,26);r=np.random.default_rng(6);[(lambda u,v:circ(c,740+u*760,700-u*330+u*u*480+(v-.5)*320*u,5,AG,.85))((t*.8+r.random())%1,r.random()) for _ in range(170)];c.save();c.clipRect(skia.Rect.MakeXYWH(820,300,700,560));arco(c,1090,980,380,80,.7*A(2,.5));c.restore();rot(c,"tuyo",1480,280,A(2,.75),70,AM)
    else:
        c=lluvioso(m,t,tormenta=.2);caja(c,-10,760,1940,330,0,(120,164,106),(64,100,62));arco(c,960,820,640,100,.8);c.save();c.translate(960,1080);c.scale(1,.55);persona(c,0,0,2.,(20,34,26),.0);c.drawOval(skia.Rect.MakeLTRB(-56,-470,56,-350),pin((20,34,26),.6));relleno(c,ruta([(-90,0),(-80,-330,0,-350),(80,-330,90,0)]),(20,34,26),(20,34,26),.6);c.restore();P=(960,855);z=A(3,.35);circ(c,*P,44,AM,z,7,14);[linea(c,P[0],P[1],P[0]+640*math.cos(g),P[1]-35-600*math.sin(g),AM,.6*A(3,.5),4,6,[12,10]) for g in(.35,.95,PI/2,PI-.95,PI-.35)];rot(c,"el centro: la sombra de tu cabeza",960,110,A(3,.4),56,AM)
def gota(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n==1 and t>q(1,.55):
        c=fondo(m,t,(120,100,90),(50,38,40),0,AM);caja(c,-10,900,1940,190,0,(150,110,80),(100,70,54));x,y=960,890;relleno(c,ruta([(x-190,y-440),(x-170,y),(x+170,y),(x+190,y-440)]),AG,(90,160,220),.5,y-440,y);poli(c,[(x-215,y-620),(x-180,y),(x+180,y),(x+215,y-620)],BL,.9,10);linea(c,x+180,y-760,x+40,y-440,(200,206,222),1,20);linea(c,x-20,y-440,x-110,y-120,(200,206,222),.9,20);c.drawOval(skia.Rect.MakeLTRB(x-156,y-190,x-76,y-60),pin((200,206,222),.9));rot(c,"parece quebrada",960,130,1,62,AM);return c
    c=fondo(m,t,(60,90,140),(14,20,44),0,CI);x,y,Rr=1020,470,330;sol_(c,60,190 if 0 else 186,60);gota_(c,x,y,Rr);S_=[(1.29,0),(1.31,.2),(1.33,.4),(1.35,.6),(1.37,.8),(1.40,1)];W=traza(1.33,x,y,Rr)
    k0=R(0,.4,1,.12) if n==0 else 1;tramo(c,W[:2],k0,BL,1,12,16)
    if n>=1:
        k=R(1,.05,1,.4) if n==1 else 1
        for v,u in S_:P=traza(v,x,y,Rr);tramo(c,P[1:3],k*(.5 if n<2 else 1) if n<2 else 1,mezcla(u) if n>=2 else BL,1 if n>=2 else .5,8);n>=3 and tramo(c,P[2:4],R(3,.15,3,.9),mezcla(u),1,8);n>=4 and tramo(c,P[3:],R(4,.05,4,.6),mezcla(u),1,12)
    if n==1:rot(c,"se tuerce",760,90,A(1,.1),56,AM)
    if n==2:rot(c,"rojo: poco",1560,220,A(2,.45),52,AI[0]);rot(c,"violeta: más",1560,480,A(2,.3),52,AI[6])
    if n==3:rot(c,"rebota",1560,480,A(3,.4),60,AM)
    if n==4:rot(c,"blanca",420,90,A(4,.35),56,BL);rot(c,"abanico",1200,960,A(4,.65),64,AM)
    return c
def antes(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=lluvioso(m,t,monte=.9)
        if t<q(0,.7):arco(c,960,1050,760,150,.9);[ (persona(c,960+760*math.cos(g),1050-760*math.sin(g)-60,1.,co),forma(c,[(960+760*math.cos(g)-34+(0),1050-760*math.sin(g)-60-190),(960+760*math.cos(g)-54,1050-760*math.sin(g)-60-226),(960+760*math.cos(g)-20,1050-760*math.sin(g)-60-200)],BL),forma(c,[(960+760*math.cos(g)+34,1050-760*math.sin(g)-60-190),(960+760*math.cos(g)+54,1050-760*math.sin(g)-60-226),(960+760*math.cos(g)+20,1050-760*math.sin(g)-60-200)],BL)) for g,co in((PI-.75-(t%30)*.03,(150,100,70)),(PI-.5-(t%30)*.03,(110,120,150)))];rot(c,"puente de los dioses",960,960,A(0,.35),58,AM)
        else:P=[(200+i*42,430-260*math.sin(i/36*PI)+18*math.sin(i*.6+t*3)) for i in range(37)];[linea(c,*P[i],*P[i+1],mezcla((i%12)/11),1,70) for i in range(36)];hx,hy=P[-1];circ(c,hx+10,hy+20,60,AI[3]);circ(c,hx+30,hy+4,12,(20,20,30));c.drawPath(ruta([(hx+40,hy+66),(hx+60,hy+130,hx+50,hy+190)]),pin(CO,1,8));caja(c,1500,840,430,60,30,AG);rot(c,"una serpiente bebiendo",960,960,1,58,AM)
    elif n<=2:
        c=fondo(m,t,(110,90,66),(40,30,28),20,AM);caja(c,-10,900,1940,190,0,(130,94,66),(84,60,44));cientifico(c,430,1000,2.3,t,(96,70,50),(110,80,60),1,.6);k=1 if n==2 else A(1,.55);x,y,Rr=1180,470,280;caja(c,x-90,y+260,180,180,12,(140,104,74),(100,74,54),k);gota_(c,x,y,Rr,k)
        if n==2:W=traza(1.33,x,y,Rr);tramo(c,W[:2],R(2,.15,2,.4),(255,240,180),1,10);[tramo(c,traza(v,x,y,Rr,L=700)[1:],R(2,.4,2,.95),mezcla(u),1,8) for v,u in((1.30,0),(1.32,.3),(1.345,.6),(1.38,1))];sol_(c,700 if 0 else 120,150,50);[rot(c,s,xx,yy,A(2,u),50,AM) for s,xx,yy,u in(("entra",880,110,.42),("rebota",1600,560,.58),("sale",760,840,.74))]
        else:rot(c,"Teodorico de Friburgo, 1304",440,300,A(1,.15),42,AM)
    elif n==3:
        c=fondo(m,t,(80,90,110),(26,30,46),0,AM);caja(c,955,0,10,1090,0,BL,None,.7);[(cientifico(c,x-170,980,2.,t,co,pe,1,.7,False,b),gota_(c,x+150,560,150),rot(c,s,x,200,1,54,co2)) for x,co,pe,b,s,co2 in((480,(96,70,50),(110,80,60),False,"Alemania",AM),(1440,(60,110,120),(30,26,30),True,"Persia",CI))];rot(c,"sin conocerse",960,960,A(3,.35),62,VE)
    else:c=fondo(m,t,(110,120,140),(40,46,64),0,AM);caja(c,-10,880,1940,210,0,(170,130,96),(120,88,64));gota_(c,960,560,320);c.save();p=skia.Path();p.addCircle(960,560,312);c.clipPath(p,True);caja(c,600,430,720,500,0,(120,190,235),(50,120,190),.6);pez(c,960+150*math.sin(t*.7),600,1.4,t,CO,1,0);c.restore();sol_(c,220,180,60);[tramo(c,traza(v,960,560,320)[:],1,mezcla(u),.7*A(4,.4),7) for v,u in((1.30,0),(1.33,.4),(1.37,1))]
def angulo(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=lluvioso(m,t);k=R(0,.45,0,.75);arco(c,960,1000,700,120,.85*A(0,.05,0,.5));[bruma(c,(i*367)%1920,120+(i*211)%600,150,mezcla((i%9)/8),.35*k) for i in range(20)];rot(c,"¿arco... o mancha?",960,960,A(0,.4),62,AM)
    elif n==1:
        c=fondo(m,t,(60,80,130),(14,18,40),30,AM);x,y=560,840;linea(c,x,y,x+1100,y,BL,.6,6,0,[16,12]);k=R(1,.4,1,.85);z=math.radians(42)*k;linea(c,x,y,x+980*math.cos(z),y-980*math.sin(z),AM,1,10,14);c.drawArc(skia.Rect.MakeLTRB(x-300,y-300,x+300,y+300),-42*k,42*k,True,pin(AM,.25));dato(c,f"{42*k:.0f}°","el ángulo favorito",1300 if 0 else 640,330,1,170,AM);gota_(c,x+980*math.cos(z)+44,y-980*math.sin(z)-34,46);persona(c,x-40,y+180,1.5,CO)
    elif n==2:
        c=fondo(m,t,(70,80,110),(24,28,46),0,BL)
        if t<q(2,.45):x,y=1380,340;gota_(c,x,y,190);N=26;[tramo(c,traza(1.33,x,y,190,.04+.94*i/(N-1),1300)[:],R(2,.02,2,.35),(255,240,190),.45,4,6) for i in range(N)];rot(c,"casi toda se amontona",500,170,A(2,.2),56,AM)
        else:
            caja(c,620,90,900,280,60,(150,158,180),(100,108,130));c.drawOval(skia.Rect.MakeLTRB(720,130,1420,320),pin((90,170,100)));[linea(c,x0,370,960,900,(120,128,150),1,54) for x0 in(700,880,1060,1240,1440)];r=np.random.default_rng(7);[(lambda u,j:circ(c,lerp((700,880,1060,1240,1440)[j],960,u)+8*math.sin(i),lerp(370,900,u),13,(CO,CI,AM,VE,VI)[i%5]))((t*.22+r.random())%1,i%5) for i in range(70)];[circ(c,960+70*math.cos(i*2.4)*(i/26)**.5*1.8,930+50*math.sin(i*2.4)*(i/26)**.5*1.6,14,(CO,CI,AM,VE,VI)[i%5]) for i in range(40)];rot(c,"todos en la misma esquina",1450,900,1,54,AM)
    elif n==3:
        c=lluvioso(m,t);x,y=420,800;caja(c,-10,900,1940,190,0,(110,160,100),(60,96,60));persona(c,330,990,1.9,CO);lluvia(c,t,.7,60,1000,1920,900);H=(1700,y);linea(c,x,y-125,1800,y+60,BL,.5,5,0,[14,12]);z=math.radians(42)
        for d,co in((-9,GR),(0,AM),(9,GR)):a_=z+math.radians(d)-.13;ok=d==0;linea(c,1000 if 0 else x-60,y-150,x-60+1000*math.cos(a_),y-150-1000*math.sin(a_)*.8,co,1 if ok else .4,9 if ok else 4,12 if ok else 0);gota_(c,x-60+1030*math.cos(a_),y-150-1030*math.sin(a_)*.8,30);not ok and rot(c,"no",x+30+1060*math.cos(a_),y-150-1060*math.sin(a_)*.8,A(3,.75),40,CO)
        rot(c,"solo estas gotas",1560,560,A(3,.35),50,AM)
    else:
        c=fondo(m,t,(230,226,214),(196,190,176),0,BL);k=R(4,.4,4,.95);x,y=960,640;c.drawArc(skia.Rect.MakeLTRB(x-270,y-270,x+270,y+270),-90,360*k,False,pin((60,70,110),1,10));z=-PI/2+2*PI*k;px,py=x+270*math.cos(z),y+270*math.sin(z);hx,hy=(x+px)/2,(y+py)/2-400;linea(c,hx,hy,x,y,(120,128,150),1,18);linea(c,hx,hy,px,py,(120,128,150),1,18);circ(c,hx,hy,26,(90,96,120));circ(c,x,y,8,CO);rot(c,"mismo ángulo = círculo",960,990,A(4,.45),58,AM)
def uno(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=fondo(m,t,(70,90,130),(20,26,50),0,CI);ex,ey=360,820;persona(c,300,1060,2.,CO);D=((1380,240,AI[0],"rojo",.12),(1420,430,AI[2],"amarillo",.6),(1460,620,AI[6],"violeta",.78))
        for i,(x,y,co,s,u) in enumerate(D):
            a=A(1,u) if n==1 else A(0,.2+.1*i);gota_(c,x,y,70,a);n==1 and (tramo(c,[(x-60,y+20),(ex,ey-140)],sm(t,q(1,u),q(1,u)+.6),co,1,9),rot(c,s,x+240,y,a,50,co),i==0 and [linea(c,x-60,y+20,(ex-60,ex+30,ex+90)[j],(140,1080,1080)[j] if j else 420,cc,.5*A(1,.3),4) for j,cc in enumerate((AI[6],AI[3]))])
        n==0 and rot(c,"una gota, un solo color",960,960,A(0,.5),64,AM)
    elif n==2:
        c=fondo(m,t,(70,90,130),(20,26,50),0,CI);persona(c,300,1060,2.,CO);k=R(2,.12,2,.85);y=lerp(120,900,k);v=(y-220)/500;co=mezcla(v);on=0<=v<=1;[(gota_(c,1300+dx,((y+dy)%1100),44,.5)) for dx,dy in((-160,300),(170,520),(330,150),(-300,700))];gota_(c,1300,y,90);on and (circ(c,1300,y,84,co,.6,0,20),linea(c,1220,y+10,360,680,co,1,10,14));[linea(c,1480,220+500*i/40,1500,220+500*i/40,mezcla(i/40),1,14) for i in range(41)];rot(c,"la misma gota",1300,1010,A(2,.1),52,AM)
    else:
        c=fondo(m,t,(40,50,80),(10,12,26),0,CI);S_=30;cx,cy=960,960
        for i in range(56):
            for j in range(28):
                x,y=130+i*S_,120+j*S_;d=math.hypot(x-cx,y-cy);u=(780-d)/200;f=.65+.35*math.sin(t*9+i*3.7+j*5.1);caja(c,x,y,24,24,6,mezcla(u) if 0<=u<=1 else (30,38,60),None,f if 0<=u<=1 else .7)
        rot(c,"los puntos cambian, la imagen no",960,1010,A(3,.45),56,AM)
def tuyo(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:c=lluvioso(m,t);X=960+(320*math.sin((t-T[1])*1.1) if n==1 else 0);arco(c,X,980,700,120,.85);persona(c,X,990-(10*abs(math.sin(t*8)) if n==1 else 0),1.9,CO);n==1 and rot(c,"te mueves tú, se mueve él",960,150,A(1,.3),60,AM)
    elif n==2:c=lluvioso(m,t);arco(c,800,980,600,90,.75);arco(c,1130,980,600,90,.75);persona(c,800,990,1.9,CO);persona(c,1130,990,1.9,CI);[linea(c,x,680,x+600*math.cos(g),980-600*math.sin(g),co,.7,5,8,[14,10]) for x,co in((800,CO),(1130,CI)) for g in(1.0,PI-1.0)];rot(c,"otro ojo, otras gotas",960,140,A(2,.3),60,AM)
    elif n==3:c=fondo(m,t,(70,90,130),(20,26,50),0,CI);ojo(c,640,800,2.2);ojo(c,1280,800,2.2);arco(c,640,640,360,80,.9*A(3,.6));arco(c,1280,640,360,80,.9*A(3,.75));rot(c,"uno para cada ojo",960,1020,A(3,.7),62,AM)
    else:
        c=dia_(m,t,monte=.8);caja(c,-10,700,1940,390,0,(110,180,215),(40,96,150));X=lerp(500,1400,R(4,.2,4,1));persona(c,X,720,1.7,CO);c.save();c.translate(0,1440);c.scale(1,-1);persona(c,X+5*math.sin(t*3),720,1.7,CO,.45);c.restore();[linea(c,200+i*230+30*math.sin(t+i),800+(i%4)*60,360+i*230+30*math.sin(t+i),800+(i%4)*60,BL,.35,4) for i in range(8)];rot(c,"camina contigo",960,190,A(4,.3),62,AM)
def circulo(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=lluvioso(m,t,monte=0);arco(c,960,700,420,90,.9,False,0,360) if n==0 else (arco(c,960,700,420,90,.9),);k=0 if n==0 else 1;r_=R(0,.4,0,.8) if n==0 else 1
        caja(c,-10,lerp(1090,700,k),1940,400,0,(110,160,100),(60,96,60));n==1 and arco(c,960,700,420,90,.25*A(1,.5),False,0,180);n==1 and rot(c,"la mitad que falta",960,930,A(1,.6),56,AM);n==0 and rot(c,"un círculo completo",960,700,A(0,.35),60,AM)
    elif n==2:
        paisaje(m,t,dia=1,nubes=1.,monte=0,hor=-.3,sol=(9.,9.));c=m.lienzo(.4);arco(c,960,560,360,90,.8,False,0,360);avion(c,960,560,.5,0,.35,t,(40,50,70));c.save();P=skia.Path();P.addRect(skia.Rect.MakeWH(1920,1080));W=skia.Path();W.addRoundRect(skia.Rect.MakeXYWH(300,60,1320,960),420,420);P.addPath(W);P.setFillType(skia.PathFillType.kEvenOdd);p=pin((226,230,240));c.drawPath(P,p);c.drawRoundRect(skia.Rect.MakeXYWH(300,60,1320,960),420,420,pin((180,188,206),1,18));c.restore()
    elif n==3:
        c=dia_(m,t,sol=(9.,9.),tormenta=.15);k=R(3,.08,3,.8);caja(c,-10,820,1940,270,0,(110,160,100),(60,96,60));g=lerp(4,50,k);z=math.radians(g);sol_(c,240,820-700*math.sin(z)-20,60);cy=820+900*math.tan(z)*.75;c.save();c.clipRect(skia.Rect.MakeXYWH(700,0,1220,820));arco(c,1300,cy,600,90,.9);c.restore();persona(c,640,960,1.6,CO);rot(c,("Sol bajo: arco enorme" if k<.35 else "Sol alto: se hunde" if k<.85 else "mediodía: ninguno"),960,970,1,56,AM)
    else:
        c=lluvioso(m,t,ocaso=.6,tormenta=.2);arco(c,960,1000,760,120,.9);hora(c,560,560,120,8,AM,A(4,.2));hora(c,1360,560,120,18.5,AM,A(4,.5));rot(c,"temprano",560,750,A(4,.2),50,AM);rot(c,"al final de la tarde",1360,750,A(4,.5),50,AM)
def doble(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n==1:
        c=fondo(m,t,(60,90,140),(14,20,44),0,CI)
        for j,(x,s,co) in enumerate(((520,"un rebote",AM),(1420,"dos rebotes",CI))):
            y,Rr=480,250;gota_(c,x,y,Rr)
            if j==0:tramo(c,[(x-500,traza(1.33,x,y,Rr)[0][1])]+traza(1.33,x,y,Rr,L=420)[1:],1,(255,240,190),1,9)
            else:
                i_=math.asin(.95);r_=math.asin(.95/1.33);th=[PI+i_-0]+[PI+i_+(PI-2*r_)*(v+1) for v in range(3)];P=[(x+Rr*math.cos(v),y-Rr*math.sin(v)) for v in th];d=(2*(i_-r_)+2*(PI-2*r_));tramo(c,[(x-440,P[0][1])]+P+[(P[3][0]+380*math.cos(d),P[3][1]-380*math.sin(d))],R(1,.2,1,.7),(255,240,190),.8,8)
            rot(c,s,x,950,1,54,co)
        rot(c,"en cada rebote se pierde luz",960,90,A(1,.7),54,AM);return c
    c=lluvioso(m,t);z=A(3,.05) if n==3 else 0;z and c.drawArc(skia.Rect.MakeLTRB(960-735,1000-735,960+735,1000+735),180,180,False,pin((30,38,60),.55*z,130));arco(c,960,1000,600,110,.95);arco(c,960,1000,860,110,.55*(R(0,.3,0,.7) if n==0 else 1),True);persona(c,960,1000,1.6,CO)
    if n==2:
        for x,y,s,co,u in((960,430,"rojo afuera",AI[0],.35),(960,240,"rojo adentro",AI[0],.6)):rot(c,s,x,y+ (90 if y>400 else -130),A(2,u),50,co)
        flecha(c,1210,470 if 0 else 500,1250,455,CO,A(2,.35),8)
    if n==3:rot(c,"más oscuro",960,265,A(3,.12),54,BL);rot(c,"banda de Alejandro",960,1010,A(3,.7),50,AM)
    if n==4:rot(c,"tú, ya no",960,620,A(4,.65),76,VE)
    return c
def invisible(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(40,44,70),(8,10,22),0);k=R(0,.3,0,.8);espect(c,460,340,1000,360);[(caja(c,460-(i+1)*24,340,24,360,0,(150,20,20),None,k*(1-i/18)*.7),caja(c,1460+i*24,340,24,360,0,(120,60,210),None,k*(1-i/18)*.7)) for i in range(18)];[flecha(c,960+s*560,840,960+s*860,840,BL,k,16) for s in(-1,1)];rot(c,"sigue, y no lo ves",960,840,A(0,.4),60,AM)
    elif n<=3 and not(n==3 and t>q(3,.35)):
        c=fondo(m,t,(90,76,62),(32,24,26),0,AM);caja(c,-10,900,1940,190,0,(130,94,66),(84,60,44));espect(c,700,820,1000,70);k=R(1,.45,1,.8) if n==1 else 1;[(termometro(c,x,790,430,h*k,1)) for x,h in((820,.42),(1200,.32),(1580,.22))];k2=A(1,.8) if n==1 else 1;termometro(c,560,790,430,(.3 if n==1 else lerp(.3,.85,R(2,0,2,.7) if n==2 else 1)),k2);n>=2 and resplandor(c,560,600,300,(255,80,50),.5);cientifico(c,250,1000,1.9,t,(70,76,100),(180,180,190),1,.6);rot(c,"William Herschel, 1800",380,110,A(1,.05),44,AM);n>=2 and rot(c,"aquí no hay nada... y es el que más sube",1130,190,1,48,CO) if n==2 else (n==3 and rot(c,"INFRARROJO",1130,190,1,72,CO))
    elif n==3:
        c=fondo(m,t,(70,50,50),(24,16,20),0,CO)
        if t<q(3,.72):caja(c,1150,220,640,400,16,(24,26,38));caja(c,1170,240,600,360,6,(70,140,210),(40,80,150));c.save();c.translate(480,680);c.rotate(-20);caja(c,-60,-180,120,360,30,(50,54,74),(26,28,42));[circ(c,-28+28*(i%3),-110+44*(i//3),10,(CO,VE,AM,BL)[i%4]) for i in range(12)];c.restore();[c.drawArc(skia.Rect.MakeLTRB(560-r_,480-r_,560+r_,480+r_),-60,70,False,pin(CO,.9*(1-r_/620),9)) for r_ in[((t*260)%120)+120*i+40 for i in range(5)]];rot(c,"infrarrojo",820,760,1,56,CO)
        else:fogata(c,1240,900,2.2,t,1.);persona(c,640,980,2.4,CI,1,.5);[linea(c,1080-((t*160+i*60)%300),600+i*50,1040-((t*160+i*60)%300),600+i*50,CO,.8,7,12) for i in range(5)]
    else:
        if t<q(4,.5):c=dia_(m,t);playa(c,t,860);sol_(c,500,220,80);persona(c,960,1000,2.1,(230,120,110));[linea(c,580+i*24,300+i*22+((t*220+i*50)%240),600+i*24,340+i*22+((t*220+i*50)%240),VI,.9,8,10) for i in range(8)];rot(c,"ultravioleta",1420,260,1,64,VI)
        else:
            c=dia_(m,t);arco(c,960,1150,760,170,.9);arco(c,960,1150,650,60,.0);c.drawArc(skia.Rect.MakeLTRB(960-655,1150-655,960+655,1150+655),180,180,False,pin((190,120,255),.4+.2*math.sin(t*4),50,30));x,y=960,760+14*math.sin(t*3);[c.drawOval(skia.Rect.MakeLTRB(x-50+s*30-40,y-170-20*math.sin(t*40),x-50+s*30+60,y-50),pin((230,240,255),.75)) for s in(0,1)];c.drawOval(skia.Rect.MakeLTRB(x-130,y-75,x+90,y+75),pin(AM));c.save();p=skia.Path();p.addOval(skia.Rect.MakeLTRB(x-130,y-75,x+90,y+75));c.clipPath(p,True);[caja(c,x-90+i*56,y-80,24,160,0,(40,32,30)) for i in range(3)];c.restore();circ(c,x+110,y-6,54,(50,40,36));circ(c,x+130,y-16,16,BL);[poli(c,[(x+120,y-54),(x+150+s*20,y-120)],(50,40,36),1,7) for s in(-1,1)];rot(c,"su arcoíris es otro",960,980,A(4,.75),60,AM)
def faltan(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=fondo(m,t,(60,60,90),(18,18,34),0);espect(c,360,330,1200,260);x=960+520*math.sin(t*1.6) if n==0 else 960;[(circ(c,xx,800,80,co,A(0,u) if n==0 else 1),rot(c,s,xx,940,A(0,u) if n==0 else 1,50,co)) for xx,s,co,u in((720,"rosa",(255,150,190),.4),(1200,"marrón",(150,96,56),.55))];n==0 and (circ(c,x,460,110,BL,.25),circ(c,x,460,110,BL,1,12),linea(c,x+80,540,x+170,640,BL,1,22));n==0 and rot(c,"no están",960,170,A(0,.8),66,CO);n==1 and rot(c,"solo existen como mezcla",960,170,A(1,.55),60,AM)
    elif n==2:
        c=fondo(m,t,(40,40,60),(10,10,22),0);k=R(2,.62,2,.95);x,y=960,500;N=80
        for i in range(N):
            g0=-90+20+320*i/N;c.drawArc(skia.Rect.MakeLTRB(x-300,y-300,x+300,y+300),g0,320/N+1,False,pin(mezcla(i/(N-1)),1,110))
        [c.drawArc(skia.Rect.MakeLTRB(x-300,y-300,x+300,y+300),-110+40*i/20,3,False,pin(tuple(int(lerp(a_,b_,i/20)) for a_,b_ in zip((200,50,220),(255,40,130))),k,110)) for i in range(21)];rot(c,"fucsia: lo pone tu cerebro",960,960,A(2,.6),62,(255,110,200));circ(c,x,y,60,(230,40,170),A(2,.05))
    elif n==3:
        c=fondo(m,t,(20,20,26),(6,6,10),0);k=1-R(3,.6,3,.9);caja(c,460,160,1000,640,20,(240,240,244),None,k);circ(c,960,480,190,tuple(int(lerp(a_,b_,k)) for a_,b_ in zip((214,120,40),(140,80,30))));rot(c,"marrón" if k>.5 else "naranja",960,930,1,70,(214,130,60))
    else:
        c=fondo(m,t,(90,80,110),(30,26,46),0,VI);persona(c,960,1120,3.6,CI);Cs=[(255,150,190),(150,96,56),(230,40,170),(240,220,190),(120,120,130),(180,140,110),(255,200,210),(90,60,50)];[(lambda z:circ(c,960+560*math.cos(z),430+280*math.sin(z),58,co))(i*PI/4+t*.3) for i,co in enumerate(Cs)];rot(c,"están en tu cabeza",960,1010,A(4,.6),64,AM)
def siete(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(40,80,70),(16,40,36),0);k=1;[caja(c,360+i*172,280,160,360,10,co,None,A(0,.1+.08*i)) for i,co in enumerate(AI)];[texto(c,str(i+1),440+i*172,740,70,BL,A(0,.1+.08*i),"ExtraBold") for i in range(7)]
    elif n==1:
        c=fondo(m,t,(40,44,70),(8,10,22),0);k=R(1,.3,1,.9);N=int(7*(1200/7)**k);[caja(c,360+1200*i/N,280,1200/N+1,360,0,mezcla(i/(N-1)) ) for i in range(N)];rot(c,f"{N} colores" if k<.97 else "sin ninguna división",960,780,1,70,AM)
    elif n==2:
        c=fondo(m,t,(90,76,62),(32,24,26),0,AM);cientifico(c,360,1000,2.4,t,(110,60,60),(200,196,190),1,.5);rot(c,"Isaac Newton",360,340,A(2,.05),48,AM);N=5 if t<q(2,.4) else 7;[caja(c,720+i*150,240,140,300,10,co,None,1 if (i not in(1,5) or N==7) else .08) for i,co in enumerate(AI)];a=A(2,.65);[caja(c,720+i*150,640,140,260,8,BL,(214,220,234),a) for i in range(7)];[caja(c,720+i*150+100,640,80,150,6,(24,26,36),None,a) for i in(0,1,3,4,5)];[texto(c,s,790+i*150,870,40,(40,44,70),a,"Bold","c",False) for i,s in enumerate(("do","re","mi","fa","sol","la","si"))]
    elif n==3:
        c=fondo(m,t,(60,60,90),(18,18,34),0)
        for x,N,C_ in((420,7,AI),(960,6,[AI[i] for i in(0,1,2,3,4,6)]),(1500,3,[AI[0],AI[2],AI[4]])):[c.drawArc(skia.Rect.MakeLTRB(x-230+i*22,640-230+i*22-0,x+230-i*22,640+230-i*22),180,180,False,pin(C_[min(N-1,int(i*N/7))],A(3,(.02,.1,.5)[(x-420)//540]),23)) for i in range(7)];texto(c,str(N),x,780,110,BL,A(3,(.02,.1,.5)[(x-420)//540]),"ExtraBold")
    else:c=lluvioso(m,t);arco(c,960,1000,720,130,.9);[persona(c,500+i*230,1000,1.5,(CO,CI,AM,VE,VI)[i],1,.7) for i in range(5)];rot(c,"cambia quién lo cuenta",960,560,A(4,.2),62,AM)
def raros(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(60,60,100),(16,16,36),40,VI);[(arco(c,x,680,170,44,1,False,180,180,b),circ(c,x,560,0,BL)) for x,b in((480,False),(960,True),(1440,False))];texto(c,"?",960,900,120,AM,1,"ExtraBold")
    elif n==1:
        paisaje(m,t,dia=0,monte=.8,estrellas=1.,sol=(9.,9.));k=R(1,.68,1,.9);m.esfera(1720,170,60,3,rot=.3,T=t,L=(0,0,1)) if 0 else None;c=m.lienzo(.6);circ(c,1700,180,60,(236,236,226));resplandor(c,1700,180,260,(200,210,240),.6);arco(c,860,960,620,90,.35*(1-k),blanco=True);arco(c,860,960,620,90,.75*k);persona(c,860,1000,1.6,CI);rot(c,"arcoíris de luna",860,150,A(1,.1),60,AM);k>.05 and rot(c,"con cámara y paciencia",860,1010 if 0 else 640,k,48,BL)
    elif n==2:c=lluvioso(m,t,tormenta=.1,nubes=1.,monte=.3);[bruma(c,(i*311+t*20)%2100-90,560+(i*97)%420,200,(220,226,236),.45) for i in range(16)];arco(c,960,1000,680,120,.85,blanco=True);persona(c,960,1000,1.6,(90,100,130));rot(c,"arco de niebla",960,130,A(2,.05),60,BL)
    elif n==3:
        paisaje(m,t,dia=1,nubes=.6,monte=.6,sol=(9.,9.));c=m.lienzo(.4);sol_(c,960,430,54);arco(c,960,430,310,50,.6,True,0,360);circ(c,960,430,300,BL,.5,16,10);[resplandor(c,960+s*310,430,80,(255,230,190),.8) for s in(-1,1)];k=A(3,.55);[(lambda x,y,z:poli(c,[(x+34*math.cos(z+g),y+34*math.sin(z+g)) for g in np.linspace(0,2*PI,7)],BL,.9*k,5))(300+i*260,200+(i%2)*90+20*math.sin(t+i),t*.5+i) for i in range(6)];rot(c,"halo: cristales de hielo",960,960,A(3,.15),60,CI)
    else:
        paisaje(m,t,dia=.4,ocaso=1.,nubes=.6,monte=1.,sol=(9.,9.));c=m.lienzo(.6);caja(c,-10,-10,1940,1100,0,(230,140,40),(160,90,30),.45);circ(c,1500,220,110,(240,210,150),.8);c.drawOval(skia.Rect.MakeLTRB(1500-210,196,1500+210,244),pin((240,220,170),.8,12));lluvia(c,t*.25,.8,70);arco(c,860,1000,740,110,.7);dato(c,"49°","lluvia de metano",860,560,A(4,.35),90,AM);rot(c,"Titán",240,130,A(4,.12),60,AM)
def cazar(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=dia_(m,t,ocaso=.3,sol=(9.,9.));caja(c,-10,820,1940,270,0,(120,164,106),(64,100,62));k=0 if n==0 else 1-R(1,.55,1,.8);L=0 if n==0 else lerp(130,760,k);persona(c,700,900,2.,CO);n==1 and (relleno(c,ruta([(660,890),(660+L*.9,870+0,740+L,872),(740+L,900),(660,912)]),(20,34,26),(20,34,26),.5),sol_(c,lerp(560,120,k),lerp(120,560,k),56),rot(c,"sombra larga: ¡busca!" if k>.5 else "sombra corta: ni lo intentes",1200,980,1,52,VE if k>.5 else CO));n==0 and rot(c,"manual de caza",960,200,1,72,AM)
    elif n==2:c=lluvioso(m,t);sol_(c,130,240,60);arco(c,1250,1000,620,100,.85*A(2,.55));persona(c,640,990,1.9,CO,1,.6);[rot(c,s,420 if 0 else 480,y,A(2,u),48,AM) for s,y,u in(("lluvia con sol",420,.05),("espalda a la luz",520,.3),("mira lo más oscuro",620,.6))]
    elif n==3:
        c=lluvioso(m,t);k=.5+.5*math.cos((t-T[3])*1.6);arco(c,960,900,640,110,.9*k);g=60*(1-k);c.save();c.translate(960,760);c.rotate(g);[(caja(c,s*190-150,-90,300,180,70,(30,40,60),None,.72),c.drawRoundRect(skia.Rect.MakeXYWH(s*190-150,-90,300,180),70,70,pin((20,22,30),1,12))) for s in(-1,1)];linea(c,-46,-20,46,-20,(20,22,30),1,14);c.restore();rot(c,"borrado" if k<.3 else "gafas polarizadas",960,1010,1,58,CO if k<.3 else AM)
    else:
        c=lluvioso(m,t,monte=.4);arco(c,960,640,470,90,.9);caja(c,-10,640,1940,450,0,(100,150,185),(40,80,130));c.save();c.clipRect(skia.Rect.MakeXYWH(0,640,1920,440));arco(c,960+5*math.sin(t*2),660,450,90,.5,False,0,180);[linea(c,(i*331)%1800+30*math.sin(t+i),700+(i*61)%340,(i*331)%1800+160+30*math.sin(t+i),700+(i*61)%340,BL,.25,4) for i in range(16)];c.restore();rot(c,"este es otro",960,860,A(4,.35),62,AM);rot(c,"otras gotas",960,960,A(4,.55),48,CI)
def cierre(m,t,q):c=lluvioso(m,t);arco(c,1400,1080,620,120,.85);persona(c,1400,1010,1.5,CO);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    c=lluvioso(m,3.,tormenta=.6);arco(c,1330,1010,560,150,1);persona(c,1330,1040,2.6,CO,1,.8);return c
