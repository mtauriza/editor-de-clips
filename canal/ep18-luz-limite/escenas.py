from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
LU=(255,236,150)
def rayo_luz(c,x0,y0,x1,y1,u,a=1.,co=LU,L=260,w=10):
    """Pulso de luz a fracción u del recorrido."""
    d=math.hypot(x1-x0,y1-y0)
    if a<=0 or u<0 or u>1.2:return
    v0=max(0,u-L/d);v1=min(1,u);n=14
    for i in range(n):p=lerp(v0,v1,i/n);r=lerp(v0,v1,(i+1)/n);linea(c,lerp(x0,x1,p),lerp(y0,y1,p),lerp(x0,x1,r),lerp(y0,y1,r),co,a*(i+1)/n,w*(i+1)/n,12)
    if u<=1:circ(c,lerp(x0,x1,v1),lerp(y0,y1,v1),w*.9,BL,a,0,24)
def tren(c,x,y,e,co=(220,80,76)):
    c.save();c.translate(x,y);c.scale(e,e);relleno(c,ruta([(-420,-190),(260,-190),(400,-180,440,-60),(450,-20,430,0),(-420,0)]),co,tuple(v*.5 for v in co),1,-190,0);caja(c,-420,-60,850,16,0,(250,240,220));[caja(c,-390+i*120,-160,90,70,10,(190,224,248)) for i in range(5)];forma(c,[(230,-160),(300,-158),(372,-92),(230,-92)],(190,224,248));[circ(c,-340+i*140,8,26,(36,38,50)) or circ(c,-340+i*140,8,10,GR) for i in range(6)];c.restore()
def rieles(c,y,t,v=300,co=(90,94,116)):linea(c,0,y,1920,y,co,1,8);[caja(c,((i*90-t*v)%2100)-120,y+6,56,16,3,(110,84,64)) for i in range(24)]
def estela(c,t,v=1.,n=60,a=.7):
    """Estrellas que pasan alargadas según v (0..1)."""
    r=np.random.default_rng(3)
    for i in range(n):y=20+1040*r.random();f=.4+r.random();x=((r.random()*2300-t*(120+1500*v)*f)%2300)-150;linea(c,x,y,x+4+220*v*f,y,BL,a*(.3+.7*r.random()),2.5)
def cartel(c,x,y,e,s,sub="",a=1.):circ(c,x,y,190*e,(240,242,248),a);circ(c,x,y,176*e,CO,a,30*e);texto(c,s,x,y+(26 if not sub else 14)*e,92*e,(30,34,60),a,"ExtraBold",sombra=False);texto(c,sub,x,y+76*e,40*e,(30,34,60),a,"Bold",sombra=False) if sub else None
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    espacio(m,t,90,10,.8)
    if t<t1:c=m.lienzo(.6);linea(c,1300,560,1300,1090,GR,1,26);cartel(c,1300,420,1.35,"MÁX","");u=(t*.35)%1;cohete(c,lerp(-200,820,sm(u,0,1)),620,1.1,1,t);rot(c,"nadie se lo saltó",560,930,A(0,.6),58,AM)
    elif t<t2:c=m.lienzo(.6);estela(c,t,.7);cohete(c,760,560,1.7,1,t);rot(c,"y de ahí no se pasa",960,940,A(1,.6),62,CO)
    elif t<t3:c=m.lienzo(.8);[rayo_luz(c,-200,300+i*240,2100,300+i*240,((t*1.1+i*.31)%1.3),1,LU,900,14) for i in range(3)];dato(c,"300.000 km/s","la velocidad de la luz",960,520,A(2,.1),150,AM)
    elif t<t4:c=m.lienzo(.6);k=R(3,.2,3,1);estela(c,t,k);cohete(c,960,540,1.8,1,t);rot(c,"¿y si no paras nunca?",960,940,A(3,.45),62,CO)
    else:c=m.lienzo(.6);c.save();c.translate(960,540);c.scale(1+.18*math.sin(t*1.6),1-.14*math.sin(t*1.6));reloj(c,0,0,360,t*30,(120,150,230));c.restore();caja(c,-10,-10,1940,1100,0,(4,6,16),None,.45*A(4,.3));titulo(c,t,q.f[4]-.2,"Más rápido","que la luz",150)
def rapida(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(960,540,330,0,rot=t*.06,T=t,L=(-.3,.3,.9));c=m.lienzo(.7);av=t>=t1
        z=(t*7.5/3*2*PI) if not av else t*.35
        def orb(z):return 960+430*math.cos(z),540+130*math.sin(z)-60*math.cos(z)
        if not av:
            for j in range(40):
                zz=z-j*.05;x,y=orb(zz)
                if not(math.sin(zz)<0 and abs(x-960)<325):circ(c,x,y,14*(1-j/44),LU,1-j/40,0,18)
            dato(c,"7½ vueltas","en un segundo",960,960,A(0,.5),84,AM)
        else:
            x,y=orb(z+.6);avion(c,x,y,.55,-8,1 if math.sin(z+.6)>0 or abs(x-960)>330 else .0,t,BL);dato(c,"casi 2 semanas","un avión",960,960,A(1,.35),84,CI)
    elif t<t3:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(300,540,190,0,rot=t*.06,T=t,L=(-.3,.3,.9));m.esfera(1640,540,60,3,rot=.3,T=t,L=(-.3,.3,.9));c=m.lienzo(.7);rayo_luz(c,500,500,1570,520,((t-t2)/1.28)%1.7,1);u=R(2,.55,2,1);cohete(c,lerp(520,900,u),640,.6,A(2,.55),t);rot(c,"la luz: 1,3 segundos",1020,400,A(2,.15),52,AM);rot(c,"astronautas: 3 días",1020,770,A(2,.65),52,CI)
    elif t<t4:
        ap=t>=q(3,.32);m.cielo(90+t*.3,8,.6,.8);m.esfera(300,430,250,1,T=t) if not ap else None;c=m.lienzo(.7);circ(c,300,430,250,(40,30,30),1 if ap else 0);ci=1420;caja(c,1000,760,900,60,8,(130,90,64),(90,60,44));persona(c,1660,780,1.6,CI);caja(c,1240,650,130,110,18,BL,(200,206,220));circ(c,1384,702,30,BL,1,12);[poli(c,[(1270+i*36+9*math.sin(j*.7+t*3+i),636-j*13) for j in range(8)],BL,.6,6) for i in range(3)];relleno(c,ruta([(560,430),(1900,300),(1900,1000)]),LU,LU,.10) if False else None;resplandor(c,1500,560,420,LU,.35)
        rot(c,"¡apagado!",300,440,1 if ap else 0,60,CO);dato(c,"8 minutos","para terminar el café",1420,240,A(3,.15),92,AM)
    elif t<t5:m.cielo(90+t*.3,8,.6,1);c=m.lienzo(.7);bola(c,260,560,30,AM,1,30);bola(c,1660,560,34,CO,1,30);linea(c,310,560,1610,560,GR,.4,3,0,(10,14));rayo_luz(c,310,560,1610,560,(t-t4)/max(.1,t5-t4)*.95,1);rot(c,"el Sol",260,660,1,46,AM);rot(c,"la estrella más cercana",1560,660,1,46,CO);dato(c,"4,2 años","",960,330,A(4,.4),110,AM)
    else:
        m.cielo(90+t*.3,8,.6,1);galaxia(m,960,480,560,.8,t*.02,.3,1);c=m.lienzo(.7);x=lerp(300,900,(t*.06)%1);y=830;relleno(c,ruta([(x-90,y),(x-80,y-80,x,y-84),(x+80,y-80,x+90,y)]),(110,170,90),(60,110,60),1,y-84,y);circ(c,x+112,y-24,24,(150,200,120));circ(c,x+120,y-32,5,(20,20,20));[caja(c,x+X,y-6+5*math.sin(t*5+X),26,34,10,(150,200,120)) for X in(-70,40)];resplandor(c,x,y-40,170,LU,.4);rot(c,"una tortuga",960,980,A(5,.6),70,AM,"ExtraBold")
def medir(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    JA,JB=(.80,.62,.46),(.95,.88,.76)
    if t<t1:c=fondo(m,t,(50,60,90),(16,20,34),40,AM);[(bola(c,440+i*1040,560,40,(AM,CI)[i],1,30)) for i in range(2)];p=pin(LU,.6+.4*math.sin(t*6));c.drawRect(skia.Rect.MakeLTRB(480,548,1440,572),p);rot(c,"¿instantánea?",960,360,A(0,.5),76,AM)
    elif t<t2:
        m.cielo(90+t*.3,8,.6,.8);z=t*1.1;x,y=1160+470*math.cos(z),480+60*math.sin(z);det=math.sin(z)<0
        if det:m.esfera(x,y,34,2,T=t*.1,A=(.86,.74,.30),B=(.98,.90,.52),L=(-.3,.3,.9))
        m.esfera(1160,480,250,2,rot=t*.2,T=t*.2,A=JA,B=JB,L=(-.3,.3,.9))
        if not det:m.esfera(x,y,34,2,T=t*.1,A=(.86,.74,.30),B=(.98,.90,.52),L=(-.3,.3,.9))
        c=m.lienzo(.6);cientifico(c,330,1000,1.9,t,(120,60,60),(90,60,40),1,.8);linea(c,430,700,590,600,(200,160,90),1,40);linea(c,590,600,640,568,(230,190,110),1,56);dato(c,"1676","",330,230,A(1,.05),96,AM);rot(c,"puntual como un tren",1160,880,A(1,.7),54,BL)
    elif t<t4:
        m.cielo(90+t*.3,20,.6,.7);sx,sy=700,560;m.esfera(sx,sy,60,1,T=t);far=t>=q(2,.2);k=R(2,.1,2,.5);z=lerp(-.2,PI-.35,k);ex,ey=sx+300*math.cos(z),sy+300*.55*math.sin(z)*-1;m.esfera(1660,sy,100,2,rot=t*.2,T=t*.2,A=JA,B=JB,L=(-1,0,.4));m.esfera(ex,ey,30,0,rot=t,T=t,L=(-.3,.3,.9));c=m.lienzo(.6);c.drawOval(skia.Rect.MakeLTRB(sx-300,sy-165,sx+300,sy+165),pin(CI,.4,3));circ(c,1530,sy-60,14,AM,1,0,12);u=((t*.45)%1.15);rayo_luz(c,1520,sy-60,ex+30,ey,u,1);
        rot(c,"cerca: puntual" if k<.4 else "lejos: llega tarde",960,170,1,58,VE if k<.4 else CO);reloj(c,1640,880,110,60*22*k/1.0,AM) if k>.4 else None;rot(c,"+ varios minutos",1340,890,A(2,.75),46,AM);rot(c,"trecho extra",sx,sy+250,A(3,.45),54,LU);linea(c,sx-300,sy+190,sx+300,sy+190,LU,A(3,.45),6)
    else:c=fondo(m,t,(60,50,80),(18,14,30),50,AM);ficha(c,440,480,440,500,"un telescopio","",A(5,.1) if t>=t5 else .0,AM,lambda c:(c.save(),c.rotate(-30),caja(c,-130,-90,220,70,10,(200,160,90),(130,96,50)),caja(c,80,-100,60,90,10,(230,190,110)),c.restore()));ficha(c,960,480,440,500,"un reloj","",A(5,.35) if t>=t5 else 0,CI,lambda c:reloj(c,0,-50,110,t*20,CI));ficha(c,1480,480,440,500,"paciencia","muchísima",A(5,.6) if t>=t5 else 0,VE,lambda c:persona(c,0,80,1.2,VE));rot(c,"la luz viaja",960,430,A(4,.3,5,0),110,LU,"ExtraBold");rayo_luz(c,200,620,1720,620,(t*.6)%1.2,A(4,.2,5,0));rot(c,"y tarda",960,820,A(4,.75,5,0),76,AM)
def raro(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t5:
        no=t>=t4;paisaje(m,t,dia=0 if t>=t2 else 1,nubes=.3,monte=.6);c=m.lienzo(.5);caja(c,-10,850,1940,250,0,(96,100,116),(56,58,74));x=760;sh=2*math.sin(t*20);[caja(c,((i*520-t*(900 if not no else 5200))%2600)-300,300,16 if not no else 200,560,3,(90,80,80) if not no else (150,170,220),None,1 if not no else .25) for i in range(5)];rieles(c,866,t,900 if not no else 5000);tren(c,x,850+sh,1.35,(220,80,76));persona(c,1560,1030,1.6,CI,1);rot(c,"andén",1720,1040,1,36,GR)
        if t<t2:
            u=(t*.5)%1;bola(c,1350+520*u,700-110*math.sin(u*PI)+60*u,26,AM);rot(c,"tren: 100",620,540,1,50,CO);rot(c,"pelota: +20",1400,540,A(0,.65),50,AM);dato(c,"100 + 20 = 120","",960,240,A(1,.3),110,VE)
        else:
            forma(c,[(1340,700),(1930,590),(1930,840),(1340,740)],LU,None,.30);[rayo_luz(c,1340,720,2000,720,((t*1.4+i*.33)%1.1),1,LU,300,9) for i in range(3)];rot(c,"¿300.000 + 100?",960,240,A(2,.6,3),76,AM);e=1 if t>=t3 else 0
            [rot(c,"300.000 km/s",X,Y,e*A(3,w),54,LU) for X,Y,w in((620,540,.2),(1560,540,.35))];rot(c,"iguales",960,240,A(3,.4,4),84,VE,"ExtraBold");rot(c,"ni aunque el tren vaya rapidísimo",960,240,A(4,.2),58,CO)
    else:
        c=fondo(m,t,(70,50,90),(20,14,34),50,LU);rot(c,"velocidad = distancia ÷ tiempo",960,300,A(5,.15),72,BL,"ExtraBold");s=5*math.sin(t*30)*A(5,.6);caja(c,250,440,440,110,20,(80,76,50),(50,46,30));texto(c,"no cambia",470,512,54,LU,1,"ExtraBold");caja(c,900+s,440,650,110,20,(110,50,60),(70,30,40),A(5,.55));texto(c,"algo tiene que ceder",1225+s,512,54,CO,A(5,.55),"ExtraBold");linea(c,690,360,470,440,LU,1,5);linea(c,1180,360,1225,440,CO,A(5,.55),5);reloj(c,1225,790,140,t*30,CO)
def tiempo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    H=360
    def espejos(c,x,y,a=1.):[caja(c,x-110,Y,220,22,6,(200,214,236),(120,136,170),a) for Y in(y-H/2-22,y+H/2)]
    tri=lambda u:abs(((u+1)%2)-1)
    if t<t1:c=fondo(m,t,(50,60,110),(14,16,38),50,CI);x,y=960,500;espejos(c,x,y);u=t*1.1;yy=y+H/2-H*tri(u);[circ(c,x,y+H/2-H*tri(u-j*.03),13*(1-j/12),LU,1-j/12,0,18) for j in range(12)];n=int(t*1.1);rot(c,("tic","tac")[n%2],1400,520,A(0,.7),110,(AM,CI)[n%2],"ExtraBold");rot(c,"un reloj de luz",960,900,A(0,.35),60,LU)
    else:
        espacio(m,t,90,10,.7);c=m.lienzo(.6);v=430;w=1.1 if t<t2 else .55;X=((t*v)%2500)-280;ph=t
        T0=t-((t*v)%2500)/v;caja(c,X-190,540-H/2-60,380,H+120,60,(70,90,150),(30,40,80),.55);forma(c,[(X+190,360),(X+330,540),(X+190,720)],(90,110,170),(40,50,90),.8);[resplandor(c,X-220-i*30,540,60,(255,170,70),.5-.12*i) for i in range(3)];espejos(c,X,540)
        P=[(lerp(-280,X,k),540+H/2-H*tri((lerp(T0,t,k)-T0)*w*1.)) for k in np.linspace(0,1,160)];poli(c,P,LU,.75,6,12);circ(c,*P[-1],15,LU,1,0,24)
        if t<t2:rot(c,"zigzag",960,170,A(1,.6),80,LU,"ExtraBold")
        elif t<t3:rot(c,"camino más largo → cada tic tarda más",960,170,A(2,.2),58,AM)
        elif t<t4:[(reloj(c,x,830,100,t*z,co),rot(c,s,x,990,1,42,co)) for x,z,s,co in((560,60,"tu reloj",CI),(1360,22,"el de la nave",CO))];rot(c,"todo va más lento",960,170,A(3,.25),66,AM)
        else:rot(c,"para el piloto, todo normal",960,170,A(4,.3,5,0),60,VE);rot(c,"es el tiempo mismo",960,170,A(5,.45),76,AM,"ExtraBold") if len(q.i)>5 else None
def prueba(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    def caja_reloj(c,x,y,s,co,a=1.):caja(c,x-150,y-70,300,140,16,(50,56,76),(26,30,44),a);caja(c,x-130,y-46,260,76,8,(10,20,20),None,a);texto(c,s,x,y+12,56 if len(s)<9 else 42,co,a,"ExtraBold",sombra=False)
    if t<t2:
        m.cielo(90+t*.3,8,.6,.7);m.esfera(960,640,330,0,rot=t*.1,T=t,L=(-.3,.3,.9));c=m.lienzo(.6);z=t*.8;x,y=960+470*math.cos(z),640+170*math.sin(z);s=math.sin(z)>0 or abs(x-960)>335
        if t>=t1:avion(c,x,y-20,.6,-6,1 if s else 0,t,BL);caja_reloj(c,1540,300,"12:00:00" if t<q(1,.62) else "11:59:59,9…",CI,A(1,.35));caja_reloj(c,380,300,"12:00:00",AM,A(1,.35));rot(c,"en tierra",380,420,A(1,.35),42,AM);rot(c,"en el avión",1540,420,A(1,.35),42,CI);dato(c,"1971","",960,170,A(1,.03),84,AM);rot(c,"≠" if False else "no coinciden: milmillonésimas",960,1010,A(1,.65),54,CO)
        else:rot(c,"¿verdad o truco?",960,180,A(0,.2),76,AM)
    else:
        c=fondo(m,t,(40,70,130),(10,20,50),0);p=pin(BL);p.setShader(lin(0,0,0,960,(8,12,36),(120,180,240)));c.drawRect(skia.Rect.MakeLTRB(-10,-10,1930,960),p);caja(c,-10,960,1940,140,0,(90,140,90),(50,90,60));linea(c,180,120,180,960,BL,.7,4);texto(c,"15 km",200,140,44,BL,1,"Bold","l");r=np.random.default_rng(3);ok=t>=t4
        for i in range(26):
            x=420+1240*r.random();u=(t*.7+r.random())%1.2;lim=.18 if not ok else 1;uu=min(u,lim);y=lerp(120,960,uu);co=VI if False else (210,140,255);linea(c,x-40*max(0,uu-.12),lerp(120,960,max(0,uu-.12)),x,y,co,1 if u<lim else max(0,1-(u-lim)*6),6,10);circ(c,x,y,9,co,1 if u<lim else max(0,1-(u-lim)*6),0,16)
            if not ok and u>lim:circ(c,x,y,9+90*(u-lim),co,max(0,1-(u-lim)*5),4)
        rot(c,"nacen los muones",960,70,1,50,(220,160,255));dato(c,"2 millonésimas","de segundo de vida",960,560,A(3,.45,4) if t>=t3 else 0,84,CO)
        if ok:
            [linea(c,960+i*24-60,900,960+i*30-74,790-abs(i-2.5)*-14-40,(226,176,140),1,22) for i in range(5)];caja(c,880,860,140,110,40,(226,176,140));rot(c,"uno por segundo te cruza la mano",960,1020,A(4,.25),48,AM)
            if len(q.i)>5:rot(c,"su reloj va lento: les alcanza",960,560,A(5,.45),64,VE,"ExtraBold")
        rot(c,"te atraviesan ahora mismo",960,1020,A(2,.4,4),50,AM)
def tel(c,x,y,e,a=1.):caja(c,x-150*e,y-290*e,300*e,580*e,34*e,(26,28,40),None,a);caja(c,x-136*e,y-270*e,272*e,540*e,20*e,(214,226,214),(190,210,196),a)
def satel(c,x,y,e,t,a=1.,ang=0):c.save();c.translate(x,y);c.rotate(ang);[caja(c,s*150*e-90*e,-32*e,180*e,64*e,3,(60,100,190),(36,60,130),a) for s in(-1,1)];caja(c,-56*e,-56*e,112*e,112*e,10,(230,200,130),(160,130,76),a);c.restore();reloj(c,x,y,40*e,t*40,AM) if a>.5 else None
def gps(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    def mapa(c,x,y,e,dx=0,dy=0):
        tel(c,x,y,e);c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-136*e,y-270*e,272*e,540*e),20,20),True);[linea(c,x-140*e,y+k*110*e-40*e,x+140*e,y+k*110*e+30*e,BL,1,22*e) for k in(-2,-1,0,1,2)];[linea(c,x+k*95*e,y-280*e,x+k*95*e-20*e,y+280*e,BL,1,18*e) for k in(-1,0,1)];linea(c,x-140*e,y+200*e,x+140*e,y-160*e,(120,180,230),1,34*e);c.restore();X,Y=x+dx*e,y+dy*e;relleno(c,ruta([(X,Y),(X-50*e,Y-60*e,X-40*e,Y-100*e),(X,Y-150*e,X+40*e,Y-100*e),(X+50*e,Y-60*e,X,Y)]),CO,(180,40,50));circ(c,X,Y-84*e,16*e,BL)
    if t<t1:c=fondo(m,t,(50,60,110),(14,16,38),50,CI);mapa(c,960,520,1.5,0,20+8*math.sin(t*4));rot(c,"en tu bolsillo",1500,520,A(0,.4),60,AM)
    elif t<t4:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(960,1500,820,0,rot=t*.04+1,T=t,L=(-.2,.6,.8));c=m.lienzo(.6);S=[(360,300,-10),(960,200,0),(1560,300,10)];mapa(c,960,740,.42);[satel(c,x,y,1.1,t,1,g) for x,y,g in S];[linea(c,x,y+70,960,620,AM,.25,3) or rayo_luz(c,x,y+70,960,620,(t*.8+i*.3)%1.1,1,AM,120,7) for i,(x,y,g) in enumerate(S)]
        rot(c,"relojes finísimos",1500,520,A(1,.5,2),50,AM);rot(c,"velocidad: atrasa",420,560,A(2,.42),50,CI);rot(c,"menos gravedad: adelanta más",1470,560,A(2,.65,3),46,CO);dato(c,"+38 millonésimas","de segundo por día",1470,600,A(3,.2),64,AM)
    elif t<t5:
        c=fondo(m,t,(60,70,90),(20,24,36),0);k=R(4,.15,4,.45);[linea(c,0,y,1920,y,(70,80,104),1,26) for y in range(120,1080,190)];[linea(c,x,0,x,1080,(70,80,104),1,26) for x in range(140,1920,240)];casa(c,420,760,1.3);casa(c,1560,420,1.3);x,y=lerp(420,1560,k),lerp(560,220,k);relleno(c,ruta([(x,y),(x-50,y-60,x-40,y-100),(x,y-150,x+40,y-100),(x+50,y-60,x,y)]),CO,(180,40,50));circ(c,x,y-84,16,BL);linea(c,420,560,x,y,CO,.8,6,0,(18,14));dato(c,"10 km de error","en un día",960,560,A(4,.35),92,CO)
        e=A(4,.65);c.save();c.translate(1560,560);circ(c,0,0,100,(230,170,90),e);circ(c,0,0,84,(250,210,90),e);[circ(c,46*math.cos(z),46*math.sin(z),17,(214,60,50),e) for z in(0,1.3,2.6,3.9,5.2)];c.restore();rot(c,"¡tu pizza!",1560,720,e,46,AM)
    else:c=fondo(m,t,(60,60,100),(18,18,36),50,AM);cientifico(c,760,980,2.6,t,(120,130,150),(236,236,240),1,.5,False,True);mapa(c,1260,520,1.1,0,20);rot(c,"¡gracias, Einstein!",960,150,A(5,.5),72,AM,"ExtraBold")
def acelerar(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    K=[(q(0,.7),0),(q(1,.05),.5),(q(1,.45),.5),(q(1,.6),.9),(q(1,.85),.9),(q(1,.95),.99),(q(2,.55),.99),(q(2,.68),.999),(q(3,0),.9995),(q(5,1),.99999)];v=0
    for (a,b),(d,e) in zip(K,K[1:]):
        if t>=a:v=lerp(b,e,sm(t,a,d))
    if t<t3 or t4<=t:
        espacio(m,t,90,10,.7);c=m.lienzo(.6);estela(c,t,v**3);cohete(c,960,400,1.5,1,t);0
        caja(c,260,700,1400,54,27,(40,46,76));caja(c,260,700,1400*v+4,54,27,CI,VE);linea(c,1660,670,1660,784,CO,1,8);texto(c,"velocidad",260,680,40,BL,1,"Bold","l");s=("0" if v<.01 else f"{v*100:.0f}" if v<.985 else "99" if v<.9905 else "99,9" if v<.9993 else "99,99")+" %";texto(c,s,1660,680,56,CI,1,"ExtraBold","r")
        g=1/math.sqrt(max(1e-9,1-v*v))-1;w=1400*min(1,math.log10(1+g)/1.7);caja(c,260,880,1400,54,27,(40,46,76));caja(c,260,880,w+4,54,27,AM,CO);texto(c,"energía gastada",260,860,40,BL,1,"Bold","l")
        if t>=t4:rot(c,"infinita",1500,1000,A(4,.35,5),64,CO,"ExtraBold");p=R(4,.2,4,.5);caja(c,1660,880,300*p,54,0,CO)
        if t>=t5:rot(c,"la meta se aleja",960,130,A(5,.5),66,AM)
        rot(c,"ganas unas migajas",960,1010,A(2,.7,3),52,AM)
    else:
        paisaje(m,t,dia=1,nubes=.3,monte=.5);c=m.lienzo(.4);caja(c,-10,900,1940,190,0,(90,94,110),(56,58,74));k=R(3,.1,3,1);e=1+.55*k;x=1060+60*math.sin(t*1.5)*(1-k);relleno(c,ruta([(x-300*e,890),(x-296*e,890-104*e,x-190*e,890-110*e),(x-120*e,890-210*e,x,890-214*e),(x+140*e,890-210*e,x+200*e,890-110*e),(x+296*e,890-100*e,x+300*e,890)]),(230,80,76),(130,40,46),1,890-214*e,890);[circ(c,x+s*170*e,894,58*e,(26,28,38)) or circ(c,x+s*170*e,894,26*e,GR) for s in(-1,1)];persona(c,x-420*e,960,1.7,CI,1,.6);s_=3*math.sin(t*26)*k;[linea(c,x-440*e+i*20+s_,700-i*16,x-480*e+i*20+s_,660-i*16,CI,k,5) for i in range(3)];texto(c,f"{int(1+99*k**2)} t",x,850-60*e,70,BL,1,"ExtraBold");rot(c,"cada empujón rinde menos",960,170,A(3,.55),64,AM)
def colisionador(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3 or t4<=t<t5:
        c=fondo(m,t,(30,60,100),(8,14,32),40,CI);x,y=960,520;[c.drawOval(skia.Rect.MakeLTRB(x-w_,y-w_*.55,x+w_,y+w_*.55),pin(co,1,g)) for w_,co,g in((640,(70,84,120),50),(640,(140,170,220),8))]
        for s,co in((1,CI),(-1,CO)):
            for j in range(16):z=s*(t*4-j*.05);circ(c,x+640*math.cos(z),y+352*math.sin(z),16*(1-j/18),co,1-j/16,0,18)
        for i in range(4):z=i*PI/2+.4;X,Y=x+640*math.cos(z),y+352*math.sin(z);resplandor(c,X,Y,90,AM,.7*max(0,math.cos(s*(t*4)-z))**20 if s else 0);caja(c,X-40,Y-40,80,80,14,AM,(180,110,50),A(1,.5))
        rot(c,"empujones",960,340,A(1,.6,2),54,AM);dato(c,"99,9999991 %","de la velocidad de la luz",960,540,A(2,.15,4),104,AM);rot(c,"tan cerca... y nunca llegan",960,540,A(4,.3),64,CO)
    elif t<t4:
        m.cielo(90+t*.3,8,.6,1);c=m.lienzo(.7);u=min(1,(t-t3)/max(.1,(q(3,.75)-t3)));[linea(c,240,y,1640,y,GR,.4,3,0,(10,14)) for y in(400,620)];bola(c,1690,510,60,CO,1,34);rayo_luz(c,240,400,1640,400,u,1,LU);rayo_luz(c,240,620,1640,620,u*.9975,1,CI);rot(c,"luz",160,410,1,46,LU);rot(c,"protón",160,630,1,46,CI);dato(c,"menos de 2 segundos","de diferencia, en 4 años",960,850,A(3,.7),76,AM)
    else:c=fondo(m,t,(60,50,90),(18,14,34),50,LU);linea(c,560,560,1360,560,GR,0,1);y=30;linea(c,520,480-90,1400,480+90,GR,1,18);forma(c,[(900,860),(960,480),(1020,860)],(120,126,150),(70,76,96));caja(c,1280,570-100,170,100,12,CI,(50,100,160));texto(c,"protón",1365,535,42,BL,1,"ExtraBold");[circ(c,520,330+20*math.sin(t*3),r,LU,a,0,20) for r,a in((30,1),(70,.25))];rot(c,"luz: no pesa nada",520,200,A(5,.45),56,LU);rot(c,"sin masa, a tope",960,960,A(5,.7),66,AM)
def vaso(c,x,y,e,ang=0,a=1.):c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);forma(c,[(-50,-130),(50,-130),(38,0),(-38,0)],(170,220,250),(110,170,220),.75*a);forma(c,[(-46,-90),(46,-90),(38,-4),(-38,-4)],(70,150,230),None,.8*a);poli(c,[(-50,-130),(-38,0),(38,0),(50,-130)],BL,a,5);c.restore()
def causa(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        c=fondo(m,t,(60,60,100),(18,18,36),0,AM);caja(c,-10,820,1940,280,0,(130,96,70),(84,60,46));g=(t%6)*3.2-1
        for i in range(15):z=max(0,min(1,g-i*.75))**1.5*62;c.save();c.translate(260+i*100+13,820);c.rotate(z);caja(c,-26,-190,26,190,5,(CO if i==0 else BL if i<14 else VE),(150,150,170));c.restore()
        rot(c,"causa",273,560,A(0,.5),60,CO);rot(c,"efecto",1660,560,A(0,.7),60,VE);rot(c,"la gravedad · las noticias · todo",960,220,A(1,.1),60,AM)
    elif t<q(3,.0)-.3 or t<t4:
        rev=t>=t3;c=fondo(m,t,(80,60,90),(24,16,34),0,AM);caja(c,-10,900,1940,190,0,(110,84,70),(70,50,44));caja(c,200,500,620,34,6,(150,104,70),(100,66,46));[caja(c,X,534,30,366,4,(120,80,56)) for X in(240,750)]
        if not rev:rot(c,"¿respuesta?",620,260,A(2,.65),76,VE);rot(c,"¿pregunta?",1340,260,A(2,.85),76,CO);vaso(c,560,500,1.2)
        else:
            k=1-R(3,.25,3,.95);x=lerp(620,1120,min(1,k*1.4));y=500+400*max(0,k*1.4-.25)**2/1.32
            if k<.8:vaso(c,x,min(900,y),1.2,k*200)
            else:r=np.random.default_rng(2);z=(k-.8)/.2;[(c.save(),c.translate(1120+(r.random()-.5)*520*z,890-120*r.random()*z*(1-z)),c.rotate(360*r.random()),forma(c,[(-24,-14),(22,-20),(10,20)],(180,225,250),None,.9),c.restore()) for _ in range(20)];c.drawOval(skia.Rect.MakeLTRB(1120-260*z,880,1120+260*z,920),pin((70,150,230),.6))
            rot(c,"« al revés",960,220,A(3,.3),72,CO)
    elif t<q(5,0)-.3 if len(q.i)>5 else False:
        c=fondo(m,t,(50,60,110),(14,16,38),40,CI);tel_(c,960,540);e=A(4,.12);caja(c,770,330,380,130,30,CI,(60,130,190),e);texto(c,"No me escribas",960,410,46,BL,e,"ExtraBold");b=A(4,.6);rot(c,"y entonces... no lo escribes",960,650,b,40,AM);rot(c,"¿quién lo escribió?",1500,540,A(4,.75),64,CO)
    else:c=fondo(m,t,(60,60,100),(18,18,36),50,AM);n=5;[(panel(c,150+i*340,420,260,170,A(5,.1+.08*i)),texto(c,("causa","efecto")[i%2] if i<4 else "efecto",280+i*340,522,50,(CO,VE)[i%2] if i<4 else VE,A(5,.1+.08*i),"ExtraBold")) for i in range(5)] if False else None;rot(c,"velocidad de la luz",960,330,A(5,.1),64,GR);linea(c,620,316,1300,316,CO,A(5,.45),9);rot(c,"la velocidad de las causas",960,540,A(5,.5),96,AM,"ExtraBold");flecha(c,560,780,1360,780,CI,A(5,.75),18);rot(c,"primero",460,790,A(5,.75),46,CO);rot(c,"después",1480,790,A(5,.8),46,VE)
def tel_(c,x,y):caja(c,x-240,y-420,480,860,50,(26,28,40));caja(c,x-218,y-390,436,800,30,(16,22,46),(30,40,80))
def azul(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;AZL=(60,150,255)
    if t<t1:c=fondo(m,t,(70,66,60),(26,24,26),0,AM);c.save();c.translate(960,470);c.rotate(-3);caja(c,-560,-250,1120,500,10,(250,246,234),(226,220,204));texto(c,"NADA LE GANA A LA LUZ",0,-60,76,(40,44,70),1,"ExtraBold",sombra=False);texto(c,"* en el vacío",0,130,26+40*R(0,.5,0,.8),(200,50,60),1,"ExtraBold",sombra=False);c.restore();circ(c,960,600,160,GR,A(0,.4),16);linea(c,1075,712,1220,860,(150,100,70),A(0,.4),34)
    elif t<t2:
        c=fondo(m,t,(40,60,90),(12,18,34),0);caja(c,960,-10,970,1110,0,(40,130,200),(16,60,120));[poli(c,[(960+14*math.sin(y*.02+t*2),y) for y in range(0,1100,30)],BL,.7,6)];
        for i,y in enumerate((300,540,780)):u=(t*.6+i*.2)%1;x=lerp(0,960,min(1,u/.4)) if u<.4 else lerp(960,1920,(u-.4)/.6);[circ(c,x-j*(24 if u<.4 else 15),y,13*(1-j/12),LU,1-j/12,0,16) for j in range(12)]
        rot(c,"vacío: 100 %",480,160,1,58,LU);rot(c,"agua: 75 %",1440,160,1,58,BL);rot(c,"aquí sí se la puede pasar",1440,940,A(1,.75),50,AM)
    elif t<t3 or t>=t4:
        c=fondo(m,t,(16,60,130),(2,8,26),0);f=.85+.15*math.sin(t*5);caja(c,250,60,1420,960,20,(20,70,140),(4,20,60));resplandor(c,960,700,760,AZL,.9*f);resplandor(c,960,760,420,(150,210,255),.9*f)
        [caja(c,700+i*66,600,44,330,6,(30,60,110),(10,30,70)) for i in range(8)];[linea(c,722+i*66,600,722+i*66,930,(150,215,255),.8*f,8,24) for i in range(8)];r=np.random.default_rng(3)
        for i in range(24):z=r.random()*6.28;u=(t*.9+r.random())%1;x,y=960+460*u*math.cos(z),740+400*u*math.sin(z);circ(c,x,y,6,BL,1-u,0,12);[linea(c,x,y,x-60*math.cos(z+s*.7),y-60*math.sin(z+s*.7),AZL,.8*(1-u),4,8) for s in(-1,1)]
        c.drawRect(skia.Rect.MakeLTRB(250,60,1670,120),pin((150,200,240),.25));rot(c,"piscina de un reactor",960,150,A(2,.35,3),54,BL);rot(c,"existe de verdad",960,170,A(4,.45),72,(150,215,255),"ExtraBold")
    else:
        paisaje(m,t,dia=1,nubes=.3,monte=.4);c=m.lienzo(.4);x=900;y=430;[ (linea(c,x+130,y,x-900,y+s*620,BL,.75,8,14),linea(c,x-100,y,x-1000,y+s*480,BL,.35,5)) for s in(-1,1)];avion(c,x,y,1.1,0,1,t,BL);rot(c,"¡bum! sonido",1500,300,A(3,.3),60,CO);e=A(3,.6);panel(c,1140,540,660,360,e);resplandor(c,1470,720,240,AZL,e);[linea(c,1600,720,1280,720+s*150,(160,215,255),e,8,16) for s in(-1,1)];circ(c,1600,720,14,BL,e,0,20);rot(c,"¡bum! luz",1470,960,e,60,(130,200,255))
def trampas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        m.cielo(90+t*.3,14,.6,.8);m.esfera(1380,360,250,3,rot=.3,T=t,L=(-.3,.3,.9));c=m.lienzo(.6);relleno(c,ruta([(-10,1090),(-10,900),(700,860,1930,980),(1930,1090)]),(40,70,60),(16,34,34),1,860,1090);u=math.sin(t*2.4);X,Y=1380+225*u,360+40*u;persona(c,420,930,1.8,CI,1,.8)
        if t<t1:linea(c,530,700,X,Y,(255,60,60),.8,5,14);circ(c,X,Y,16,(255,70,70),1,0,30);rot(c,"¡más rápido que la luz!",1380,720,A(0,.6),56,CO)
        else:
            for i in range(26):v=(i/26+t*.25)%1;tt=t-v*1.6;uu=math.sin(tt*2.4);circ(c,lerp(530,1380+225*uu,v),lerp(700,360+40*uu,v),8,(255,80,80),1,0,14)
            rot(c,"cada punto es luz distinta",1380,720,A(1,.3),54,AM);rot(c,"no llevas nada de un lado al otro",960,1010,A(1,.7),50,BL)
    elif t<t3:
        espacio(m,t,80,10,.5);k=1+.8*R(2,.1,2,1);[galaxia(m,960+(i-2)*230*k*(1 if i!=2 else 0),480+(80*math.sin(i*2.1))*k,80,.8,t*.05,i,1) for i in range(5)];c=m.lienzo(.6);[linea(c,960+i*110*k,120,960+i*110*k,840,CI,.28,2.5) for i in range(-9,10)];[linea(c,0,480+j*110*k,1920,480+j*110*k,CI,.28,2.5) for j in range(-4,5)];rot(c,"no corren: se estira el espacio",960,960,A(2,.6),58,AM)
    else:
        espacio(m,t,90,10,.6);c=m.lienzo(.6);b=R(3,.2,3,.7) if t<t4 else 1;x0,y0=960,500
        def f(x,y):
            dx=(x-x0)/300;g=math.exp(-((y-y0)/210)**2);return x-b*g*150*math.tanh(dx*2)*math.exp(-abs(dx))*(1 if dx>0 else -1.0)*1.0,y-b*g*110*(math.exp(-((x-x0-290)/130)**2)*-1+math.exp(-((x-x0+290)/130)**2))
        for j in range(19):poli(c,[f(x,80+j*48) for x in range(-20,1960,30)],CI,.45,2.5)
        for i in range(-2,45):s=(t*60)%48;poli(c,[f(i*48-s,y) for y in range(80,960,24)],CI,.35,2.5)
        circ(c,x0,y0,190,AM,.8*b,5,20);cohete(c,x0,y0,1.2,1,t);rot(c,"encoge",1330,250,A(3,.35),52,CO);rot(c,"estira",590,250,A(3,.65),52,VE)
        if t>=t4:dato(c,"1994","en el papel, funciona",330,880,A(4,.1),72,AM);rot(c,"problemita: energía que nadie vio",1270,980,A(4,.6),52,CO)
def regalo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(70,50,110),(20,14,40),60,AM);k=R(0,.5,0,.8);caja(c,760,460,400,320,14,CO,(150,50,60));caja(c,930,460,60,320,0,AM);c.save();c.translate(960,450-160*k);c.rotate(-14*k);caja(c,-220,-50,440,80,12,CO,(170,60,66));caja(c,-30,-50,60,80,0,AM);[c.drawOval(skia.Rect.MakeLTRB(s*70-60,-110,s*70+60,-50),pin(AM,1,18)) for s in(-1,1)];c.restore();resplandor(c,960,430,300,LU,k);rot(c,"un regalo escondido",960,930,A(0,.6),66,AM)
    elif t<t3:
        espacio(m,t,90,10,.8);c=m.lienzo(.6);estela(c,t,.95);cohete(c,960,430,1.8,1,t);[(reloj(c,x,810,110,t*z,co),rot(c,s,x,980,1,46,co)) for x,z,s,co in((480,300,"en la Tierra: 1.000 años",CO),(1440,8,"en la nave: unos pocos",VE))];rot(c,"cruzar la galaxia en una vida",960,150,A(2,.4),60,AM)
    elif t<t5:
        k=R(3,.3,3,.9) if t<t4 else 1;c=fondo(m,t,(230,150,90) if False else (150,100,90),(50,40,60),0,AM);caja(c,-10,900,1940,190,0,(120,120,130),(70,70,84));r=np.random.default_rng(3);[(lambda x,h,w:(relleno(c,ruta([(x,910),(x+10,910-h),(x+w/2,870-h-40,x+w-10,910-h),(x+w,910)]),(110,170,190),(50,80,110),.9,910-h-40,910),circ(c,x+w/2,850-h,8,AM,.5+.5*math.sin(t*3+x),0,14)))(30+i*170,200+420*r.random(),110+30*r.random()) for i in range(11) if not 3<i<7];[ (lambda x,y:(caja(c,x-40,y-10,80,22,11,CI,(40,80,130)),resplandor(c,x-50,y,26,AM,.8)))(((t*(160+40*i)+i*400)%2200)-140,200+i*90) for i in range(4)];cohete(c,900,800,1.3,1,0,0);persona(c,1230,980,1.7,AM);dato(c,f"{int(2000*k):,}".replace(",",".")+" años después","",960,200,A(3,.35),84,AM)
        if t>=t4:caja(c,1330,600,330,120,30,BL,(214,222,240),A(4,.3));texto(c,"¿zyx lorfa?" if A(4,.5)>.5 else "¿hola?",1495,678,52,(40,50,100),A(4,.3),"ExtraBold",sombra=False);persona(c,1640,980,1.6,VE)
    else:c=fondo(m,t,(60,60,110),(18,18,40),50,AM);c.save();c.translate(960,480);c.rotate(-6);caja(c,-430,-180,860,360,26,(250,224,160),(226,180,100));linea(c,190,-170,190,170,(150,110,60),1,5,0,(14,12));texto(c,"SOLO IDA",-120,-30,110,(110,60,40),1,"ExtraBold",sombra=False);texto(c,"destino: el futuro",-120,80,56,(110,60,40),A(5,.6),"Bold",sombra=False);c.save();c.translate(310,0);c.rotate(90);texto(c,"PASAJERO: TÚ",0,14,38,(110,60,40),1,"Bold",sombra=False);c.restore();c.restore()
def cierre(m,t,q):espacio(m,t,90,10,.8);c=m.lienzo(.7);[rayo_luz(c,-200,150+i*260,2100,150+i*260,((t*.5+i*.31)%1.3),.5,LU,900,10) for i in range(4)];cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):espacio(m,3,90,10,.8);c=m.lienzo(.8);estela(c,3,.9,90);cohete(c,1380,560,2.6,1,2);cartel(c,1690,240,.95,"300.000","km/s");return c
