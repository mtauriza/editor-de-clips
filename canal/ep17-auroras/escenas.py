from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
VD=(80,255,150);RJ=(255,70,90);VI=(200,90,255)
def cielo_(m,t,dia=0.,mar=0.,monte=.8,bloom=.6,ocaso=0.):paisaje(m,t,dia=dia,ocaso=ocaso,nubes=0,monte=monte,mar=mar,estrellas=.9);return m.lienzo(bloom)
def campo(c,x,y,R,t,a=1.,cola=1.,empuje=0.,co=CI):
    """Magnetosfera con el Sol a la izquierda: lado de día comprimido, cola a la derecha."""
    if a<=.004:return
    for i in range(6):
        L=R*(1.7+i*.62)
        for s in(-1,1):
            P=[]
            for z in np.linspace(.12,PI-.12,60):
                r=L*math.sin(z)**2
                if r<R*.97:continue
                px=s*r*math.sin(z);py=-r*math.cos(z)
                if s<0:px*=.82-.05*i
                else:px*=1+cola*(.35+.62*i*.55);py*=1-cola*.05*i
                P.append((x+px,y+py))
            if len(P)>3:poli(c,P,co,a*(.8-.09*i),4,8)
def sol_v(m,x,y,R,t):m.esfera(x,y,R,1,T=t)
def viento_(c,t,x0,x1,y0,y1,n,desv=None,a=1.,co=(255,214,130),v=420):
    """Partículas del viento solar hacia la derecha; desv=(x,y,r): obstáculo que rodean."""
    r=np.random.default_rng(8);L=x1-x0
    for i in range(n):
        yy=y0+(y1-y0)*r.random();f=r.random();X=x0+(t*v*(.8+.4*r.random())+f*L)%L;Y=yy
        if desv:
            dx,dy,R=desv;h=yy-dy;q=1/(1+math.exp(-(X-(dx-R*.9))/(R*.22)));s=1 if h>=0 else -1;mn=R*(1.02+.35*max(0,(X-dx)/R)**.5) if X>dx-R*1.2 else 0;Y=dy+s*max(abs(h),lerp(abs(h),mn+abs(h)*.35,q))
        k=min(1,(X-x0)/80,(x1-X)/80);circ(c,X,Y,4.5,co,a*max(0,k)*.9,0,8);linea(c,X-26,Y,X,Y,co,a*max(0,k)*.35,3)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        c=cielo_(m,t);aurora(c,t*1.4,R(0,.25,0,.55),600,470,n=3,fuerza=1.3);arbol(c,220,930,2.4);arbol(c,420,960,1.7);arbol(c,1700,940,2.6);persona(c,960,980,1.4,CO);e=1 if t>=t1 else 0
        if e:
            b=A(1,.25)*.95;[poli(c,[(x+120*math.cos(z+.3*math.sin(t+i))*(.6 if z<PI else 1)+0,300+i*40+70*math.sin(z)) for z in np.linspace(0,5.4,30)],VD,b*.7,9,20) for i,x in enumerate((420,))];P=[(1000+k*24,300+60*math.sin(k*.5+t*2)) for k in range(24)];poli(c,P,(170,255,200),A(1,.42),16,24);circ(c,P[0][0],P[0][1],34,(170,255,200),A(1,.42),0,24);[linea(c,P[0][0]-6,P[0][1]-20,P[0][0]+s,P[0][1]-70,(170,255,200),A(1,.42),7,16) for s in(4,34)];circ(c,P[0][0]-10,P[0][1]-8,6,(10,40,30),A(1,.42))
            rot(c,"¿espíritus?",420,180,A(1,.22),50,VD);rot(c,"¿dragones?",1290,180,A(1,.42),50,VD)
    elif t<t3:
        m.cielo(90+t*.3,8,.6,.8);sol_v(m,330,540,330,t);m.esfera(1640,540,60,0,rot=t*.1,T=t,L=(-.9,.1,.4));c=m.lienzo(.7);viento_(c,t,640,1580,430,650,70,a=A(2,.35),v=900);dato(c,"150 millones de km","",1130,300,A(2,.45),76,AM);rot(c,"empezó aquí",330,960,A(2,.72),60,AM)
    elif t<t4:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(1160,540,150,0,rot=t*.1,T=t,L=(-.9,.1,.5));c=m.lienzo(.6);campo(c,1160,540,150,t,1,.9);viento_(c,t,-60,1980,40,1040,150,(1160,540,360));rot(c,"tormenta del espacio",420,130,A(3,.2),56,AM);rot(c,"tu escudo invisible",1200,980,A(3,.5),56,CI)
    else:c=cielo_(m,t);aurora(c,t*1.5,1,640,520,fuerza=1.4);titulo(c,t,q.f[4]-.2,"Auroras","el cielo que baila",150)
def viento(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        m.cielo(90+t*.3,8,.6,.8);sol_v(m,960,540,300,t);c=m.lienzo(.8);e=A(1,.1)
        if e:
            r=np.random.default_rng(4)
            for i in range(170):z=r.random()*6.283;d=320+((t*260*(.8+.4*r.random())+r.random()*800)%800);circ(c,960+d*math.cos(z),540+d*math.sin(z),5,(255,220,150),e*(1-(d-320)/800),0,8)
        rot(c,"una olla hirviendo",960,980,A(0,.6,1),62,AM);rot(c,"viento solar",960,980,A(1,.75),76,AM,"ExtraBold")
    elif t<t3:
        if t<q(2,.42):
            paisaje(m,t,dia=1,nubes=.3,monte=.4);c=m.lienzo(.4);caja(c,-10,860,1940,230,0,(110,180,90),(60,120,60));w=t*4;x,y=960,760;linea(c,x,y,x,900,GR,1,22);[linea(c,x,y,x+90*math.cos(w+s*PI),y+22*math.sin(w+s*PI),(230,90,80),1,16) for s in(0,1)]
            for s in(0,1):
                for i in range(46):u=i/46;z=w+s*PI-u*3.4;d=90+700*u;h=-260*u*(1-u)*1.6;circ(c,x+d*math.cos(z),y+22*math.sin(z)+d*.12*math.sin(z)+h+110*u,7,(190,232,255),.95*(1-u*.6))
        else:
            m.cielo(90+t*.3,12,.6,.9);sol_v(m,960,540,90,t);c=m.lienzo(.7)
            for s in range(4):[circ(c,960+(100+900*u)*math.cos(s*PI/2-u*4.4+t*.8),540+(100+900*u)*.62*math.sin(s*PI/2-u*4.4+t*.8),4+5*u,(255,214,130),.85*(1-u*.7),0,10) for u in ((i/60+t*.12)%1 for i in range(60))]
            z=-.4;[c.drawOval(skia.Rect.MakeLTRB(960-d,540-d*.62,960+d,540+d*.62),pin(BL,.2,2)) for d in(300,480,700)];bola(c,960+480*math.cos(z),540+480*.62*math.sin(z),16,CI,1,10);rot(c,"la Tierra",1530,330,1,42,CI);rot(c,"gira y salpica",960,980,A(2,.5),60,AM)
    elif t<t4:
        m.cielo(90,8,.6,.7);c=m.lienzo(.5);panel(c,260,330,1400,420,1);[(circ(c,X,560,16,CO),texto(c,s,X,640,40,BL,1,"Bold")) for X,s in((420,"una ciudad"),(1500,"otra lejana"))];linea(c,420,560,1500,560,GR,.5,4,0,(12,12));u=(t%1.1)/.35;[circ(c,lerp(420,1500,u-j*.05),560,11-j,AM,(1-j*.12) if 0<=u-j*.05<=1 else 0,0,20) for j in range(8)];dato(c,"400 km por segundo","",960,190,A(3,.2),96,AM);rot(c,"un pestañeo",960,850,A(3,.7),56,CI)
    elif t<t5:
        m.cielo(90+t*.3,8,.6,.8);sol_v(m,430,540,300,t);c=m.lienzo(.7);viento_(c,t,740,1960,240,840,90,v=600);dato(c,"+1.000.000 t","cada segundo",1300,420,A(4,.2),110,AM);rot(c,"y le sobra",1300,700,A(4,.6),58,VE)
    else:
        k=R(5,.0,5,.9);m.cielo(90+t*.3,8,.6,.8);m.esfera(1300,540,lerp(120,330,k),0,rot=t*.08+1,T=t,L=(-.8,.2,.5));c=m.lienzo(.6);viento_(c,t,-60,1060,150,930,120,v=700);rot(c,"¿por qué no lo sientes?",960,1000,A(5,.6),64,AM)
def escudo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t5=q(4)-.3
    if t<t1:
        c=fondo(m,t,(30,50,100),(8,12,30),70,CI);k=R(0,.3,0,.7);x,y,R_=960,560,250;iman_campo(c,x,y,R_,t,k,CI,0,4);circ(c,x,y,R_,(50,110,200));tierra_corte(c,x,y,R_,1,0,359.9)
        for i in range(5):z=t*1.4+i*1.256;c.drawArc(skia.Rect.MakeLTRB(x+88*math.cos(z)-24,y+88*math.sin(z)-24,x+88*math.cos(z)+24,y+88*math.sin(z)+24),t*200%360,250,False,pin((255,240,180),.9,6))
        rot(c,"hierro derretido",1500,560,A(0,.75),50,(255,190,90));linea(c,1300,560,x+100,y,(255,190,90),A(0,.75),4);rot(c,"campo magnético",960,130,A(0,.35),58,CI)
    elif t<t2:
        if t<q(1,.38):c=fondo(m,t,(120,90,60),(40,28,24),0,AM);circ(c,960,500,330,(180,140,80));circ(c,960,500,290,(248,242,226));[linea(c,960+(250 if i%6 else 225)*math.cos(i*PI/12),500+(250 if i%6 else 225)*math.sin(i*PI/12),960+278*math.cos(i*PI/12),500+278*math.sin(i*PI/12),(60,60,80),1,6) for i in range(24)];c.save();c.translate(960,500);c.rotate(14*math.sin(t*2.2)*math.exp(-t*.0+0)*.6);forma(c,[(-28,0),(0,-215),(28,0)],CO);forma(c,[(-28,0),(0,215),(28,0)],(200,208,226));circ(c,0,0,20,AM);c.restore();texto(c,"N",960,222+10,52,(60,60,80),0)
        else:m.cielo(90+t*.3,8,.6,.8);m.esfera(860,540,110,0,rot=t*.1,T=t,L=(-.9,.1,.5));c=m.lienzo(.6);campo(c,860,540,110,t,R(1,.38,1,.7));rot(c,"decenas de miles de kilómetros",960,980,A(1,.7),56,CI)
    elif t<t3:
        if t<q(2,.55):m.cielo(90+t*.3,8,.6,.8);m.esfera(1060,540,130,0,rot=t*.1,T=t,L=(-.9,.1,.5));c=m.lienzo(.6);campo(c,1060,540,130,t,1,.9);viento_(c,t,-60,1980,60,1020,190,(1060,540,320),v=560);rot(c,"se desvía",420,160,A(2,.35),60,AM)
        else:c=fondo(m,t,(40,140,190),(16,70,120),0);relleno(c,ruta([(820,430),(860,340,980,350),(1110,360,1130,480),(1140,620,1000,640),(850,650,810,560),(800,480,820,430)]),(170,174,186),(96,100,116),1,340,640);[poli(c,[(X,500+s*(60+i*60)+s*150*math.exp(-((X-970)/230)**2)*(1.05-i*.17)) for X in range(-20,1960,30)],BL,.35,5) for s in(-1,1) for i in range(5)];[flujo(c,[(X,500+s*(60+i*60)+s*150*math.exp(-((X-970)/230)**2)*(1.05-i*.17)) for X in range(-20,1960,30)],t+i*.2,8,.35,BL,.9,6,4) for s in(-1,1) for i in range(5)];rot(c,"como el agua y la piedra",960,960,1,58,BL)
    else:
        m.cielo(90+t*.3,8,.6,.8)
        if t<t5:m.esfera(960,540,250,2,rot=t*.1,T=t*.1,A=(.62,.22,.10),B=(.80,.38,.20),L=(-.8,.1,.6))
        else:m.esfera(560,520,260,0,rot=t*.1,T=t,L=(-.5,.2,.8));m.esfera(1360,520,230,2,rot=t*.1,T=t*.1,A=(.62,.22,.10),B=(.80,.38,.20),L=(-.5,.2,.8))
        c=m.lienzo(.6)
        if t<t5:
            viento_(c,t,-60,720,260,820,90,v=620);r=np.random.default_rng(3);e=A(3,.6);[circ(c,960+d*math.cos(z),540+(150*math.sin(z*3)+(j-.5)*420)*(1-.2*u),6,(150,210,255),e*(1-u)*.9,0,8) for z,j,u,d in ((r.random()*.6-.3,r.random(),(t*.5+r.random())%1,0) for _ in range(0))];[(lambda u,h:circ(c,960+(200+760*u),540+h*(200+160*u),6,(160,214,255),e*(1-u)*.9,0,8))((t*.4+r.random())%1,r.random()*2-1) for _ in range(90)]
            rot(c,"Marte, sin escudo",960,150,A(3,.15),62,CO);dato(c,"4.000 millones","de años sin paraguas",420,900,A(3,.4),64,AM);rot(c,"su aire se fue",1500,900,A(3,.75),54,(160,214,255))
        else:
            for i in range(3):c.drawArc(skia.Rect.MakeLTRB(560-310-i*22,520-310-i*22,560+310+i*22,520+310+i*22),130,100,False,pin(CI,.8-.2*i,8))
            rot(c,"vivo",560,900,1,66,VE,"ExtraBold");rot(c,"seco",1360,900,1,66,CO,"ExtraBold")
def honda(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    def esc(k,a=1):
        m.cielo(90+t*.3,8,.6,.8);m.esfera(620,540,110,0,rot=t*.1,T=t,L=(-.9,.1,.5));c=m.lienzo(.6);campo(c,620,540,110,t,a,k);return c
    if t<t1:c=esc(.8);viento_(c,t,-60,1980,60,1020,120,(620,540,280),v=520);e=A(0,.55);[(flecha(c,330,540+s*430,560,540+s*150,(255,214,130),e,16),linea(c,390,540+s*290-46,500,540+s*290+46,CO,A(0,.88),14,10),linea(c,500,540+s*290-46,390,540+s*290+46,CO,A(0,.88),14,10)) for s in(-1,1)];rot(c,"¿entran por los polos? No",1250,150,A(0,.88),58,CO)
    elif t<t2:k=R(1,.1,1,.95);c=esc(.7+1.1*k);viento_(c,t,-60,1980,60,1020,150,(620,540,280),v=760);rot(c,"el viento estira la cola",1250,980,A(1,.3),58,AM)
    elif t<t4:
        g=q(3,.33)
        if t<q(2,.75):
            c=fondo(m,t,(110,90,60),(36,28,24),0,AM);k=R(2,.1,2,.7);x=lerp(700,1420,k);[linea(c,X,Y,X2,Y2,(140,90,56),1,44) for X,Y,X2,Y2 in((420,1000,420,680),(420,690,300,420),(420,690,540,420))];[linea(c,X,430,x,560,(210,70,60),1,lerp(20,9,k)) for X in(300,540)];caja(c,x-24,520,48,84,10,(120,80,50));bola(c,x-14,560,34,GR);caja(c,x+10,524,130,70,34,PI_:=(226,176,140));rot(c,"se carga de energía",1300,300,A(2,.55),60,AM);caja(c,1000,380,600*k+2,30,15,AM,CO)
        else:
            k=1.8 if t<g else lerp(1.8,.55,sm(t,g,g+.35));c=esc(k);u=t-g
            if t<g:circ(c,1500,540,60+20*math.sin(t*14),CO,.9,8,24)
            else:
                fl_=max(0,1-u/.5);resplandor(c,1500,540,700,(255,240,200),fl_);r=np.random.default_rng(5);[(lambda v,h:circ(c,lerp(1500,740,v),540+h*(26+90*math.sin(v*PI)),8,VD,1 if 0<v<1 else 0,0,14))(((u*.8+r.random()*.9)%1.3),r.random()*2-1) for _ in range(70)];rot(c,"¡pum!",1500,300,1-sm(u,1.2,1.6),110,CO,"ExtraBold");rot(c,"hacia el lado de la noche",1250,960,A(3,.7),56,VD)
    elif t<t5:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(760,560,260,0,rot=t*.1+2,T=t,L=(-.9,.2,.3));c=m.lienzo(.6)
        for i in range(6):
            for s in(-1,1):
                P=[(760+(700+i*110)*math.sin(z)**3,560-s*abs((700+i*110)*math.sin(z)**2*math.cos(z))) for z in np.linspace(PI/2,.62-.02*i,40)];P=[p for p in P if math.hypot(p[0]-760,p[1]-560)>262];poli(c,P,CI,.55,4,6);flujo(c,P,t*1.5+i*.21,5,.5,VD,1,9,3,14)
        e=A(4,.6);[c.drawArc(skia.Rect.MakeLTRB(760-150,560-s*236-30,760+150,560-s*236+30),0,360,False,pin(VD,e*(.7+.3*math.sin(t*5)),14)) for s in(-1,1)];rot(c,"como cuentas en un hilo",1420,140,A(4,.3),52,CI);rot(c,"a los polos",1240,1010,e,60,VD)
    else:c=cielo_(m,t);aurora(c,t*1.8,1,620,500,fuerza=1.5);rot(c,"la Tierra devuelve el golpe",960,930,A(5,.45),68,VD,"ExtraBold")
def oxi(c,x,y,r,co,k,a=1.):
    """Átomo que brilla con intensidad k."""
    resplandor(c,x,y,r*3.4,co,k*.9*a);bola(c,x,y,r,tuple(lerp(90,v,.25+.75*k) for v in co),a,20*k)
def neon(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        m.cielo(90,8,.6,.8);c=m.lienzo(.6);y0=700;relleno(c,ruta([(-10,1090),(-10,960),(960,860,1930,960),(1930,1090)]),(60,130,220),(20,50,110),1,860,1090);resplandor(c,960,1000,900,(90,160,255),.45);linea(c,0,620,1920,620,VD,A(0,.4),4,8,(20,14));rot(c,"100 km de altura",1560,570,A(0,.4),50,VD);r=np.random.default_rng(3)
        for i in range(46):u=(t*.9+r.random())%1;x=200+1500*r.random();yy=lerp(-40,620+60*r.random(),u);linea(c,x-20,yy-70,x,yy,(255,240,190),.9,5,10);z=max(0,1-abs(u-.98)/.1);resplandor(c,x,650,60,VD,z)
    elif t<t2:c=fondo(m,t,(110,80,50),(36,26,24),0,AM);h=(t-t1)%1.5;z=8*math.sin(t*30)*math.exp(-h*3);c.save();c.translate(960,250);c.rotate(z*.6);relleno(c,ruta([(-60,0),(-90,250,-150,330),(-190,390,-210,410),(210,410),(190,390,150,330),(90,250,60,0)]),(255,206,110),(180,110,40),1,0,410);circ(c,0,430,40,(150,90,40));c.restore();k=min(1,h/.12);linea(c,1560-60*k,820,1240-70*k,540,(140,90,60),1,26);circ(c,1220-70*k,520,54,GR);[c.drawArc(skia.Rect.MakeLTRB(960-d,460-d,960+d,460+d),150,60,False,pin(AM,max(0,.9-(d-260)/420),10)) for d in (260+h*400+i*60 for i in range(3))];rot(c,"golpe → sonido",960,930,A(1,.4),64,AM)
    elif t<t4:
        c=fondo(m,t,(30,50,60),(8,14,24),50,CI)
        if t<t3:h=((t-t2)%2.2);x,y=1060,480;u=min(1,h/.6);linea(c,lerp(100,980,u)-90,lerp(330,470,u)-14,lerp(100,980,u),lerp(330,470,u),(255,240,190),1 if h<.65 else 0,10,20);k=sm(h,.6,.7)*(1-sm(h,1.3,1.6));oxi(c,x+(8*math.sin(t*40)*k),y,120,VD,k);z=sm(h,1.2,2.2);foton(c,x+130,y,520*z+1,0,VD,1 if h>1.25 else 0) if False else ([circ(c,x+150+520*z-j*14,y+26*math.sin((z*520-j*14)*.05),9,VD,(1-j*.05) if h>1.25 and z*520-j*14>0 else 0,0,14) for j in range(18)]);rot(c,"golpe → luz",960,880,A(2,.45),70,VD)
        else:
            n=int(4+500*R(3,.2,3,.9)**2);r=np.random.default_rng(2);[(lambda x,y,f:(resplandor(c,x,y,46,VD,.85*max(0,math.sin(t*f+x))**3),circ(c,x,y,7,VD,.4+.6*max(0,math.sin(t*f+x)))))(120+1680*r.random(),100+820*r.random(),2+4*r.random()) for _ in range(min(n,420))];rot(c,"un golpe, una lucecita",960,980,A(3,.05,3,.4),56,BL);rot(c,"× millones de millones de millones",960,980,A(3,.45),60,VD)
    elif t<t5:
        c=fondo(m,t,(60,40,60),(18,12,24),0);[linea(c,0,y,1920,y,(90,56,56),.35,4) for y in range(0,1080,90)];f=.85+.15*math.sin(t*23) if t%3>.2 else .3;resplandor(c,960,460,760,(255,80,160),.5*f)
        for w,co,a in((44,(255,60,150),.28),(20,(255,90,170),1),(7,BL,1)):c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(460,250,1000,420),80,80),pin(co,a*f,w))
        texto(c,"ABIERTO",960,520,190,(140,240,255),f,"ExtraBold");rot(c,"electricidad + gas = luz",960,880,A(4,.4),64,BL)
    else:c=cielo_(m,t);aurora(c,t*1.4,1,600,480,fuerza=1.2);persona(c,700,980,1.5,CO);persona(c,840,980,1.3,AM);dato(c,"factura: $0","",1420,850,A(5,.65),76,VD);rot(c,"el cartel más grande del mundo",960,130,A(5,.35),58,BL)
def colores(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        c=fondo(m,t,(60,60,90),(18,20,34),0)
        for i,(co,s) in enumerate(((VD,"oxígeno"),(RJ,"oxígeno, alto"),(VI,"nitrógeno"))):x=400+i*560;h=(t+i*.5)%1.5;z=8*math.sin(t*28)*math.exp(-h*3);c.save();c.translate(x,300);c.rotate(z);relleno(c,ruta([(-40,0),(-60,170,-110,230),(-140,270),(140,270),(110,230,60,170,40,0)][:4]+[(110,230),(60,170,40,0)]),co,tuple(v*.5 for v in co),1,0,270);circ(c,0,284,26,(90,80,90));c.restore();rot(c,s,x,720,A(0,.35+.12*i),50,co);resplandor(c,x,440,260,co,.5*math.exp(-h*2))
        rot(c,"cada gas, su color",960,930,A(0,.4),62,BL)
    elif t<t2 or t4<=t<t5 or t2<=t<t3 and t<q(2,.35):
        m.cielo(90,8,.6,.7);c=m.lienzo(.6);Y=lambda km:940-km*2.1;v=t>=t2;w=t>=t4
        for i in range(120):
            x=560+i*8;f=.6+.4*math.sin(i*.35+t*1.6)*math.sin(i*.11-t);
            for k0,k1,co,a in((250,400,RJ,1 if v else 0),(100,250,VD,1),(84,102,VI,1 if w else 0)):p=pin(BL);p.setShader(lin(0,Y(k1),0,Y(k0),co,co,.0 if k0!=84 else .7*f*a)) if False else p.setShader(skia.GradientShader.MakeLinear([skia.Point(x,Y(k1)),skia.Point(x,Y(k0))],[col(co,.1*a*f),col(co,.75*f*a)]));c.drawRect(skia.Rect.MakeLTRB(x,Y(k1),x+8.5,Y(k0)),p)
        linea(c,480,Y(0),480,Y(410),BL,.8,5);[(linea(c,464,Y(k),496,Y(k),BL,1,5),texto(c,f"{k} km",440,Y(k)+14,40,BL,1,"Bold","r")) for k in(0,100,250,400)];rot(c,"verde: oxígeno",1700,Y(180),A(1,.5),36,VD) ;rot(c,"rojo: oxígeno",1700,Y(330),1 if v else 0,36,RJ);rot(c,"violeta: nitrógeno",1700,Y(80),A(4,.4),36,VI);casa(c,1100,Y(0)+10,.5)
    elif t<t4:
        c=fondo(m,t,(70,30,50),(22,10,24),40,RJ)
        if t<t3:oxi(c,620,460,130,RJ,.35+.2*math.sin(t*3));k=R(2,.35,2,.95);reloj(c,1320,460,190,115*k,AM);dato(c,"2 minutos","de tranquilidad",1320,820,A(2,.5),84,AM);rot(c,"cargado, esperando...",620,720,1,50,RJ)
        else:
            u=R(3,.0,3,.25);k=1-R(3,.22,3,.32);oxi(c,560+30*(1-k),440,110,RJ,.6*k);bola(c,lerp(100,400,u)-30*R(3,.25,3,.5),440,70,GR);rot(c,"si lo empujan, la pierde",560,720,A(3,.2),50,GR);b=A(3,.5);panel(c,1000,200,700,560,b);oxi(c,1350,430,80,RJ,(.6+.4*math.sin(t*3))*b,b);rot(c,"arriba, casi vacío: brilla",1350,680,b,46,RJ)
    else:
        c=fondo(m,t,(20,70,60),(6,20,22),0);x,y=960,440;q_=ruta([(420,440),(700,130,960,130),(1220,130,1500,440),(1220,750,960,750),(700,750,420,440)]);relleno(c,q_,(246,246,252),(196,204,222),1,130,750);circ(c,x,y,200,(70,150,120));[linea(c,x+80*math.cos(z),y+80*math.sin(z),x+190*math.cos(z),y+190*math.sin(z),(120,210,170),.6,5) for z in np.linspace(0,6.28,40)];circ(c,x,y,100+8*math.sin(t*2),(8,10,18));circ(c,x-50,y-60,28,BL,.9);resplandor(c,x+20,y+10,90,VD,.8);rot(c,"verde: gana dos veces",960,900,A(5,.6),70,VD,"ExtraBold")
def cortinas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3
    if t<t1:c=cielo_(m,t);aurora(c,t*1.2,1,680,560,n=2,fuerza=1.2);e=A(0,.45);[linea(c,X,60,X+26,860,CI,.6*e,4,8,(16,12)) for X in range(180,1800,180)];[flujo(c,[(X,60),(X+26,860)],t+X*.01,4,.6,BL,e,8,4) for X in range(180,1800,180)];rot(c,"líneas del campo magnético",960,960,e,56,CI)
    elif t<t2:c=cielo_(m,t);aurora(c,t*1.2,1,640,560,fuerza=1.3);rot(c,"lo invisible, dibujado con luz",960,950,A(1,.45),64,VD)
    elif t<t3:
        c=cielo_(m,t);aurora(c,t,1,700,470,x0=300,x1=1640,n=1,fuerza=1.4);e=A(2,.15);flecha(c,230,480,230,250,BL,e,9);flecha(c,230,480,230,720,BL,e,9);rot(c,"cientos de km",230,190,e,44,BL);e=A(2,.5);flecha(c,960,860,1620,860,BL,e,9);flecha(c,960,860,310,860,BL,e,9);rot(c,"miles de km",960,930,e,44,BL);rot(c,"grosor: menos de 1 km",1480,180,A(2,.75),48,AM)
    else:
        m.cielo(90+t*.3,14,.6,.9);m.esfera(960,1560,1050,0,rot=t*.04+2,T=t,L=(-.3,.2,-.5));c=m.lienzo(.7);c.save();aurora(c,t*1.2,1,700,240,n=2,fuerza=1.2,rosa=.2);c.restore();x=lerp(200,1700,(t-t3)/max(1,q.f[3]-t3));y=330+20*math.sin(t);c.save();c.translate(x,y);c.rotate(-6);linea(c,-230,0,230,0,GR,1,12);[(caja(c,X-26,-120,52,104,3,(200,150,70),(140,96,40)),caja(c,X-26,16,52,104,3,(200,150,70),(140,96,40))) for X in(-210,-140,140,210)];caja(c,-80,-28,160,56,20,(236,238,246),(150,156,176));caja(c,-24,-70,48,140,16,(226,228,238),(150,156,176));c.restore();rot(c,"un mar de luz",960,960,A(3,.75),68,VD)
def tel(c,x,y,t,a=1.,ch=0.):
    """Telégrafo sobre una mesa con chispas."""
    caja(c,x-190,y-30,380,40,8,(150,96,56),(100,62,36),a);k=6*abs(math.sin(t*9));linea(c,x-120,y-60,x+110,y-74+k,AM,a,14);caja(c,x-134,y-80,30,52,4,GR,None,a);caja(c,x+60,y-52,28,24,4,GR,None,a);circ(c,x+118,y-86+k,22,(40,40,54),a);[rayo(c,x+74,y-60,x+74+130*math.cos(z),y-60+130*math.sin(z),5,int(t*14)+i,ch,1,1) for i,z in enumerate((-2.2,-1.2,-.4))] if ch>0 else None
def carrington(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        m.cielo(90+t*.3,8,.6,.8);sol_v(m,360,540,320,t);m.esfera(1700,540,50,0,rot=t*.1,T=t,L=(-.9,.1,.4));c=m.lienzo(.8);k=R(0,.4,0,.98);r=np.random.default_rng(6);[(lambda z,d:(resplandor(c,620+980*k*d+30*math.sin(t+z*5),540+z*(60+260*k),40+40*k,(255,130,60),.35),circ(c,620+980*k*d,540+z*(60+260*k),6,(255,220,150),k>0,0,8)))(r.random()*2-1,.6+.4*r.random()) for _ in range(80)] if k>0 else None;dato(c,"1859","septiembre",1100,190,A(0,.1),110,AM)
    elif t<t2:
        paisaje(m,t,dia=0,monte=.3,mar=1,estrellas=.6);c=m.lienzo(.6);aurora(c,t,1,640,560,cols=((255,70,90),(255,60,100),(160,40,160)),rosa=.1,fuerza=1);relleno(c,ruta([(-10,1090),(-10,930),(700,860,1930,960),(1930,1090)]),(60,50,60),(24,20,30),1,860,1090)
        for x,s in((190,1),(1720,-1)):poli(c,[(x,960),(x+18*s,780),(x+54*s,620)],(60,44,40),1,24);[poli(c,[(x+54*s,620),(x+54*s+110*math.cos(z),620+90*math.sin(z)-30),(x+54*s+190*math.cos(z),620+150*math.sin(z)+40)],(30,90,60),1,20) for z in(-2.8,-2.2,-1.5,-.8,-.2)]
        persona(c,960,980,1.7,CI,1,.5);caja(c,1010,760,150,110,4,(246,240,222),(214,204,180));[linea(c,1022,780+i*16,1146,780+i*16,(80,76,80),1,4) for i in range(5)];rot(c,"Cuba · Panamá · Colombia",960,140,A(1,.15),56,AM);rot(c,"leyendo a medianoche",960,560,A(1,.6),50,BL)
    elif t<t3:
        paisaje(m,t,dia=0,monte=.8,estrellas=.5);c=m.lienzo(.6);aurora(c,t,1,520,460,cols=((255,90,90),(255,120,90),(160,40,160)),rosa=.1);linea(c,140,420,760,390,(110,76,54),1,26);[(circ(c,X,Y-34,30,co),circ(c,X+22,Y-62,20,co),forma(c,[(X+38,Y-66),(X+64,Y-60+6*abs(math.sin(t*9+X))),(X+38,Y-52)],AM),circ(c,X+28,Y-66,4,(20,20,26)),forma(c,[(X-20,Y-40),(X-70,Y-20),(X-16,Y-18)],co)) for X,Y,co in((300,414,(90,150,220)),(470,406,(230,120,90)),(630,398,(120,190,120)))];[corchea(c,360+i*150,300-((t*60+i*40)%130),1,BL,1-((t*60+i*40)%130)/130) for i in range(3)];e=A(2,.45);casa(c,1240,960,1.3,1);persona(c,1500,970,1.4,(150,120,80),e);fogata(c,1700,970,.7,t,.7,e);caja(c,1660,880,80,40,8,GR,(90,96,110),e);rot(c,"¡desayuno... de noche!",1440,620,A(2,.6),50,AM)
    elif t<t5:
        c=fondo(m,t,(90,66,46),(30,20,22),0,AM);caja(c,-10,800,1940,290,0,(130,86,56),(80,52,38));persona(c,470,820,2.6,(120,130,160),1,.5);z=1 if t<t4 else 0;tel(c,980,800,t,1,(1 if math.sin(t*6)>0 else .2)*(A(3,.6) if z else 0));caja(c,1300,770,240,24,3,(250,244,226),None);fogata(c,1420,772,.55,t,.8,A(3,.8) if z else 0)
        linea(c,-10,230,1930,200,(40,36,44),1,8)
        if t>=t4:caja(c,1330,580,200,190,12,(70,80,110),(40,46,70));texto(c,"batería",1430,690,40,BL,1,"Bold");linea(c,1310,560,1550,790,CO,A(4,.25),16,12);linea(c,1550,560,1310,790,CO,A(4,.25),16,12);flujo(c,[(0,230),(980,214),(980,720)],t,7,.6,VD,A(4,.6),14,6,18);rot(c,"energía: la aurora",960,110,A(4,.7),60,VD)
        else:rot(c,"el internet de 1859",960,110,A(3,.25),58,AM)
    else:c=fondo(m,t,(70,60,60),(24,20,26),0,AM);sx,sy=1290,430;circ(c,sx,sy,280,(255,236,190));[circ(c,sx+x_,sy+y_,r_,(90,60,50),.8) for x_,y_,r_ in((-60,-20,34),(-10,-50,22),(40,-10,40),(90,30,18),(-20,30,14))];e=.6+.4*math.sin(t*6);[circ(c,sx+x_,sy+y_,14,BL,e*A(5,.55),0,24) for x_,y_ in((-34,-46),(14,-22))];cientifico(c,560,960,2.1,t,(60,60,80),(110,76,50),1,.7,False,True);rot(c,"Richard Carrington",1290,820,A(5,.2),56,AM)
def corchea(c,x,y,e,co,a=1.):linea(c,x+14*e,y,x+14*e,y-70*e,co,a,6*e,8);c.save();c.translate(x,y);c.rotate(-20);c.drawOval(skia.Rect.MakeLTRB(-18*e,-12*e,18*e,12*e),pin(co,a));c.restore();poli(c,[(x+14*e,y-70*e),(x+34*e,y-54*e),(x+36*e,y-34*e)],co,a,7*e)
def torre(c,x,y,e,co=(120,126,146)):
    [linea(c,x+s*70*e,y,x+s*16*e,y-330*e,co,1,7*e) for s in(-1,1)];[(linea(c,x-(70-i*13)*e,y-i*80*e,x+(57-i*13)*e,y-(i+1)*80*e,co,1,4*e),linea(c,x+(70-i*13)*e,y-i*80*e,x-(57-i*13)*e,y-(i+1)*80*e,co,1,4*e)) for i in range(4)];[linea(c,x-w*e,y-h*e,x+w*e,y-h*e,co,1,8*e) for w,h in((120,330),(90,270))]
def satel(c,x,y,e,a=1.,ang=0):c.save();c.translate(x,y);c.rotate(ang);[caja(c,s*105*e-70*e,-28*e,140*e,56*e,3,(60,100,190),(36,60,130),a) for s in(-1,1)];caja(c,-34*e,-40*e,68*e,80*e,8,(230,200,130),(160,130,76),a);c.restore()
def hoy(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(50,60,90),(16,18,32),0,AM);panel(c,160,220,720,560,1);panel(c,1040,220,720,560,1);tel(c,520,600,t);[(circ(c,1400+230*math.cos(z+t*.3),490+190*math.sin(z+t*.3),20,CI,1,10),linea(c,1400,490,1400+230*math.cos(z+t*.3),490+190*math.sin(z+t*.3),CI,.5,4)) for z in np.linspace(0,6.283,10)[:-1]];bola(c,1400,490,70,CI,1,20);rot(c,"1859",520,860,1,60,AM);rot(c,"hoy",1400,860,A(0,.5),60,CI)
    elif t<t2:
        k=R(1,.55,1,.98);c=cielo_(m,t,monte=.3);aurora(c,t,1,420,360,fuerza=1.3);ciudad_(c,1000,t,1,1-k,3) if False else None
        r=np.random.default_rng(4)
        for i in range(15):
            x=20+i*128;h=200+260*r.random();caja(c,x,980-h,112,h+120,4,(46,52,80),(26,30,50));on=(i/15)>k
            [caja(c,x+16+a_*32,1000-h+b*46,18,26,2,(255,220,130) if on and r.random()<.75 else (30,34,52)) for a_ in range(3) for b in range(int(h//46))]
        dato(c,"6 millones","sin luz · Canadá, 1989",960,250,A(1,.45),96,AM);rot(c,"90 segundos",960,470,A(1,.8),56,CO)
    elif t<t3:
        c=cielo_(m,t,monte=.4);aurora(c,t*1.6,1,430,380,fuerza=1.5);X=(180,700,1220,1740);[torre(c,x,960,1.3) for x in X]
        for j,h in((-1,330),(1,330)):
            for i in range(3):
                P=[(lerp(X[i]+j*150,X[i+1]+j*150,u),960-h*1.3+90*4*u*(1-u)*.8) for u in np.linspace(0,1,20)];poli(c,P,(40,40,54),1,5);flujo(c,P,t*1.3+i*.3,3,.8,AM,A(2,.35),12,5,18)
        rot(c,"cable largo = electricidad empujada",960,1020,A(2,.45),50,AM)
    elif t<t4:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(960,560,270,0,rot=t*.08+.6,T=t,L=(-.3,.2,.95));c=m.lienzo(.6);[(lambda z:(satel(c,960+520*math.cos(z),560+300*math.sin(z),.7,1,20*i),circ(c,960+520*math.cos(z),560+300*math.sin(z),76,CO,A(3,.45)*(.6+.4*math.sin(t*8+i)),7,14)))(t*.25+i*1.571) for i in range(4)];[rot(c,s,x,y,A(3,.62+.12*i),50,CO) for i,(s,x,y) in enumerate((("adiós mapas",330,960),("adiós pagos",960,1000),("adiós pronóstico",1560,960)))]
    elif t<t5:m.cielo(90+t*.3,8,.6,.8);sol_v(m,240,540,300,t);m.esfera(1700,540,90,0,rot=t*.1,T=t,L=(-.9,.1,.4));c=m.lienzo(.7);satel(c,1240,540,1.2,1,8*math.sin(t));u=(t*.7)%1;flecha(c,1330,540,1330+240*u,540,VE,1-u*.4,10);[circ(c,1240,540,90+40*((t+i*.5)%1),VE,1-((t+i*.5)%1),5) for i in range(2)];dato(c,"15 min a varios días","de aviso",1000,230,A(4,.45),80,VE)
    else:
        paisaje(m,t,dia=.8,tormenta=.6,monte=.5);c=m.lienzo(.4);linea(c,420,480,1500,480,BL,1,6);[linea(c,X,460,X,960,(120,84,60),1,20) for X in(420,1500)];k=R(5,.45,5,.9)
        for i in range(5):a=1-sm(k,i*.18,i*.18+.12);x=560+i*190;z=8*math.sin(t*5+i);forma(c,[(x-60,482),(x+60,482),(x+92+z,540),(x+58+z,560),(x+56+z,680),(x-56+z,680),(x-58+z,560),(x-92+z,540)],(CO,CI,AM,VE,(230,230,240))[i],None,a)
        persona(c,lerp(480,1420,k),970,1.6,(150,110,190),1,.9);rot(c,"aviso = tiempo para guardar",960,200,A(5,.2),58,BL)
def leyendas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    c=cielo_(m,t,monte=.7);aurora(c,t*1.2,1,560,440,fuerza=1.1);relleno(c,ruta([(-10,1090),(-10,900),(600,850,960,890),(1400,930,1930,870),(1930,1090)]),(210,226,250),(120,144,196),1,850,1090)
    if t<t1:[persona(c,700+i*170,980,1.4-.1*(i%2),(CO,AM,CI,VE)[i]) for i in range(4)];fogata(c,1500,1000,.9,t);rot(c,"otras explicaciones",960,170,A(0,.4),58,VD)
    elif t<t2:
        x=(t-t1)*150-60;y=900+12*math.sin(t*7);x=min(x,1500);NAR=(240,120,50);[poli(c,[(x+X,y),(x+X+34*math.sin(t*12+f),y+76)],(70,40,40),1,15) for X,f in((-70,0),(-50,2),(60,1),(80,3))];relleno(c,ruta([(x-110,y-40),(x-60,y-90,x+40,y-76),(x+110,y-66,x+100,y-10),(x+80,y+22,x-30,y+14),(x-110,y+16,x-110,y-40)]),NAR,(180,76,36),1,y-90,y+20);forma(c,[(x+70,y-60),(x+100,y-140),(x+124,y-104),(x+150,y-146),(x+164,y-90),(x+214,y-52),(x+140,y-24)],NAR,(200,90,40));forma(c,[(x+160,y-40),(x+214,y-52),(x+176,y-66)],BL);circ(c,x+148,y-76,7,(20,20,26));circ(c,x+214,y-52,8,(20,20,26));w=20*math.sin(t*9);relleno(c,ruta([(x-90,y-40),(x-170,y-130+w,x-280,y-90+w),(x-330,y-60+w,x-300,y-20+w),(x-200,y-10,x-90,y-10)]),NAR,(250,230,210),1,y-120,y);r=np.random.default_rng(1)
        for i in range(60):u=(t*.6+r.random())%1;X=x-290-380*u*r.random()-40*u;circ(c,X,y-60-620*u*(.4+.6*r.random()),4+4*r.random(),(VD,AM,BL)[i%3],1-u,0,10)
        rot(c,"fuegos del zorro",960,170,A(1,.75),72,AM,"ExtraBold")
    elif t<t3:[(lambda x,y:(persona(c,x,y,1.7,(150,255,200),.55,.8)))(560+i*260,520+30*math.sin(t*2+i)) for i in range(4)];u=(t*.5)%1;x=lerp(560,1340,.5-.5*math.cos(u*6.283));circ(c,x,340-150*abs(math.sin(u*12.56)),36,BL,1,0,26);rot(c,"espíritus jugando a la pelota",960,980,A(2,.4),56,(150,255,200))
    elif t<t4:
        P=[(1500-k*30,420+110*math.sin(k*.33+t*2)*(.4+.6*k/36)) for k in range(38)];[linea(c,*P[i],*P[i+1],(60,220,130),1,64*(1-i/42)+6,16) for i in range(37)];[forma(c,[(P[i][0]-14,P[i][1]-30*(1-i/42)),(P[i][0]+4,P[i][1]-66*(1-i/50)),(P[i][0]+18,P[i][1]-30*(1-i/42))],AM) for i in range(2,36,2)];x,y=P[0];relleno(c,ruta([(x-40,y-50),(x+60,y-70,x+150,y-10),(x+160,y+16),(x+60,y+20),(x+130,y+44),(x+20,y+60,x-40,y+40)]),(70,230,140),(30,140,80),1,y-60,y+60);circ(c,x+50,y-24,13,BL);circ(c,x+54,y-24,6,(200,30,30));[poli(c,[(x+10,y-50),(x-30,y-110),(x-10+s,y-150)],AM,1,11) for s in(0,40)];[poli(c,[(x+150,y+4),(x+210,y+30*s+20*math.sin(t*3)),(x+250,y+20*s)],AM,1,5) for s in(-1,1)];[resplandor(c,x+190+i*46,y+30,60+i*16,(255,150,60),.5*(.5+.5*math.sin(t*9+i))) for i in range(4)];rot(c,"¿dragones?",960,170,A(3,.4),70,AM,"ExtraBold")
    else:persona(c,700,980,1.8,(150,120,90));persona(c,1200,980,1.8,CI);rot(c,"hace 2.000 años",700,620,A(4,.1),46,GR);rot(c,"tú, hoy",1200,620,A(4,.35),46,CI);rot(c,"la misma pregunta: ¿por qué?",960,170,A(4,.65),64,VD)
def sonido(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:c=cielo_(m,t);aurora(c,t*1.2,1,560,460,fuerza=1.2);persona(c,960,980,1.9,CO,1);[c.drawArc(skia.Rect.MakeLTRB(960-d,730-d,960+d,730+d),s-30,60,False,pin(BL,.8*(1-(d-80)/200),7)) for d in (80+((t*90+i*70)%200) for i in range(3)) for s in(0,180)];rot(c,"¿suenan?",960,200,A(0,.55,1),90,VD,"ExtraBold");rot(c,"crrrr... crac",1360+4*math.sin(t*30),620,A(1,.45,2),60,BL);rot(c,"la ciencia no les creía",960,200,A(1,.8,2),56,CO)
    elif t<t3:
        c=fondo(m,t,(20,30,60),(4,6,16),0);p=pin(BL);p.setShader(lin(0,100,0,960,(6,8,24),(120,180,250)));c.drawRect(skia.Rect.MakeLTRB(200,90,1100,960),p);r=np.random.default_rng(1);[circ(c,200+900*r.random(),960-870*(r.random()**4),5,BL,.8) for _ in range(420)];aurora(c,t,1,300,190,x0=200,x1=1090,n=1);casa(c,650,960,.7);dato(c,"100 km","casi sin aire",1460,260,A(2,.2),84,VD);rot(c,"sin aire, no hay sonido",1460,560,A(2,.6),50,CO);rot(c,"aquí abajo, mucho aire",1460,880,1,44,CI)
    elif t<t4:
        c=cielo_(m,t,monte=.4);aurora(c,t,1,500,400);[(linea(c,x,960,x-60,1040,GR,1,8),linea(c,x,960,x+60,1040,GR,1,8),linea(c,x,960,x,720,GR,1,10),c.save(),c.translate(x,700),c.rotate(-30),caja(c,-30,-90,60,130,30,(60,64,84),(30,32,46)),c.restore()) for x in(420,760,1100)];panel(c,1260,560,560,260,1);[linea(c,1290+i*13,690-h,1290+i*13,690+h,VD,1,7) for i,h in enumerate((8+80*(max(0,math.sin(i*.9+t*5))**8 if (i*7+int(t*3))%11<3 else .05)) for i in range(39))];rot(c,"Finlandia: chasquidos grabados",960,140,A(3,.5),58,VD)
    else:
        c=cielo_(m,t,monte=.3);aurora(c,t*1.2,1,320,280);y=640;k=A(5,.1) if t>=t5 else 0;p=pin(BL);p.setShader(lin(0,y-60,0,y+60,(120,190,255),(120,190,255),.35*k));c.drawRect(skia.Rect.MakeLTRB(0,y-40,1920,y+40),p);[(texto(c,"+",80+i*150,y-6,46,AM,k,"ExtraBold"),texto(c,"–",140+i*150,y+34,46,CI,k,"ExtraBold")) for i in range(13)];[rayo(c,x,y-40,x+30,y+50,5,int(t*9)+i,(1 if math.sin(t*7+i*2)>.3 else 0)*A(5,.6),1,1) for i,x in enumerate((330,760,1180,1600))];casa(c,500,980,.9);persona(c,900,980,1.,CO);e=A(4,.5);flecha(c,1500,960,1500,y+50,AM,e,10);dato(c,"70 metros","del suelo",1660,810,e,64,AM);rot(c,"capa fría y quieta, cargada",960,520,A(5,.25),50,CI);rot(c,"todavía se discute",420,130,A(5,.85),46,GR)
def ovalo(c,x,y,rx,ry,t,a,co=VD):
    p=pin(co);p.setBlendMode(skia.BlendMode.kPlus)
    for i in range(90):z=i/90*2*PI;f=.6+.4*math.sin(i*.7+t*3)*math.sin(i*.23-t);h=ry*1.1*f;p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,y+ry*math.sin(z)),skia.Point(0,y+ry*math.sin(z)-h)],[col(co,.75*a*f),col(co,0)]));X=x+rx*math.cos(z);c.drawRect(skia.Rect.MakeLTRB(X-rx*.045,y+ry*math.sin(z)-h,X+rx*.045,y+ry*math.sin(z)),p)
def otros(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    m.cielo(90+t*.3,8,.6,.9)
    if t<t2:
        m.esfera(820,580,390,2,rot=t*.1,T=t*.2,A=(.80,.62,.46),B=(.95,.88,.76),L=(-.4,.3,.85))
        if t<t1:m.esfera(1560,470,72,0,rot=t*.1,T=t,L=(-.4,.3,.85))
        else:m.esfera(1560,470,72,2,rot=t*.2,T=t*.1,A=(.86,.74,.30),B=(.98,.90,.52),L=(-.4,.3,.85))
        c=m.lienzo(.7);ovalo(c,820,250,170,34,t,1,(140,110,255));ovalo(c,820,925,150,26,t,1,(140,110,255));rot(c,"Júpiter: nunca se apagan",820,90,A(0,.35),54,(180,160,255))
        if t<t1:rot(c,"la Tierra",1560,600,A(0,.6),46,CI)
        else:r=np.random.default_rng(2);[(lambda u,h:circ(c,1600+h*60*u,410-150*4*u*(1-u)*.8-10,5,(255,190,90),1-u,0,8))((t*.6+r.random())%1,r.random()*2-1) for _ in range(40)];poli(c,[(1500+(-680)*u,470-(330*math.sin(u*PI*.62))) for u in np.linspace(0,1,30)],AM,.5,4,8);flujo(c,[(1500+(-680)*u,470-(330*math.sin(u*PI*.62))) for u in np.linspace(0,1,30)],t,6,.5,AM,1,9,4,14);rot(c,"Ío: 1 tonelada por segundo",1500,640,A(1,.35),48,AM)
    elif t<t3:
        for i,(A_,B_,s) in enumerate((((.82,.70,.48),(.96,.88,.68),"Saturno"),((.50,.80,.84),(.72,.92,.94),"Urano"),((.16,.32,.82),(.36,.60,.98),"Neptuno"))):m.esfera(400+i*560,520,150,2,rot=t*.1,T=t*.1,A=A_,B=B_,L=(-.4,.3,.85))
        c=m.lienzo(.6)
        for i,s in enumerate(("Saturno","Urano","Neptuno")):x=400+i*560;a=A(2,.05+.25*i);(c.save(),c.translate(x,520),c.rotate(-14),[c.drawArc(skia.Rect.MakeLTRB(-r_,-r_*.24,r_,r_*.24),0 if r_ else 0,180,False,pin((230,208,160),.9,14)) for r_ in(215,250)],c.restore()) if i==0 else None;ovalo(c,x,396,74,15,t+i,a,(VD,VI,CI)[i]);rot(c,s,x,800,a,54,BL)
    elif t<t4:m.esfera(960,540,340,2,rot=t*.1,T=t*.1,A=(.62,.22,.10),B=(.80,.38,.20),L=(-.8,.1,.6));c=m.lienzo(.7);r=np.random.default_rng(4);[resplandor(c,960+300*d*math.cos(z),540+300*d*math.sin(z),70,VD,.4*(.5+.5*math.sin(t*2+z*5))) for z,d in ((r.random()*6.28,r.random()**.5) for _ in range(26))];circ(c,960,540,352,VD,.5+.2*math.sin(t*2),12,24);rot(c,"Marte: todo el cielo, un poquito verde",960,980,A(3,.55),54,VD)
    elif t<t5:c=m.lienzo(.5);[ (panel(c,300+i*700-10,360,620,280,A(4,.1+.35*i)),rot(c,s,600+i*700,515,A(4,.1+.35*i),70,co)) for i,(s,co) in enumerate((("planeta con aire",CI),("estrella cerca",AM)))];texto(c,"+",960,520,90,BL,A(4,.45),"ExtraBold");rot(c,"= aurora",960,820,A(4,.8),90,VD,"ExtraBold")
    else:
        r=np.random.default_rng(9);W=[(120+1680*r.random(),110+780*r.random(),26+60*r.random(),r.random(3)) for _ in range(13)]
        for x,y,R_,z in W:m.esfera(x,y,R_,2,rot=t*.1,T=t*.1,A=tuple(.2+.6*z),B=tuple(.4+.6*z),L=(-.4,.3,.85))
        c=m.lienzo(.7);[ovalo(c,x,y-R_*.82,R_*.5,R_*.11,t+x,1,(VD,VI,CI,RJ)[i%4]) for i,(x,y,R_,_) in enumerate(W)];rot(c,"y nadie lo mira",960,980,A(5,.75),66,VD)
def verla(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(2)-.3;t4=q(3)-.3;t5=q(4)-.3
    if t<t1:c=fondo(m,t,(30,60,70),(8,16,26),40,VD);[ficha(c,400+i*560,500,460,520,s,u,A(0,.45+.17*i),co,ic) for i,(s,u,co,ic) in enumerate((("noche oscura","lejos de la ciudad",AM,lambda c:(circ(c,0,-50,90,(250,240,200)),circ(c,40,-70,80,(16,20,40)))),("cielo despejado","sin nubes",CI,lambda c:[circ(c,-110+(k*53)%220,-140+(k*37)%190,4+k%3*2,BL,1,0,10) for k in range(16)]),("cerca de los polos","norte o sur",VD,lambda c:(circ(c,0,-50,96,(60,120,210)),[c.drawArc(skia.Rect.MakeLTRB(-60,-50+s*78-14,60,-50+s*78+14),0,360,False,pin(VD,1,9)) for s in(-1,1)]))))]
    elif t<t3:
        s=t>=q(1,.42);m.cielo(90+t*.3,8,.6,.8);m.esfera(760,560,390,0,rot=t*.05+(1.0 if not s else 1.7),T=t,L=(-.1,.2,1));c=m.lienzo(.6);ovalo(c,760,230 if not s else 930,190,34,t,1);P=("Islandia","Noruega","Finlandia","Alaska","Canadá") if not s else ("Antártida","Tasmania","Ushuaia");w=(.06,.13,.19,.26,.33) if not s else (.62,.8,.9);rot(c,"norte: boreales" if not s else "sur: australes",1480,190,1,60,VD);[rot(c,n,1480,340+i*120,A(1,w[i]),54,BL) for i,n in enumerate(P)]
    elif t<t4:
        c=fondo(m,t,(40,60,90),(12,18,34),0,AM);s=t>=q(2,.42);b=[.5+.5*math.cos((i-20)*2*PI/110) for i in range(6)]
        if not s:
            M="EFMAMJJASOND"
            for i in range(12):h=120+380*(.5+.5*math.cos((i-2)*2*PI/6))**1.4;caja(c,300+i*112,780-h,84,h,10,VD if i in(2,8) else (70,110,130),(30,90,80) if i in(2,8) else (36,56,76));texto(c,M[i],342+i*112,850,46,BL,1,"Bold")
            rot(c,"marzo y septiembre",960,180,A(2,.2),62,VD)
        else:P=[(220+u*1480,640-300*(.5-.5*math.cos(u*3*2*PI))) for u in np.linspace(0,R(2,.42,2,.95),160)];poli(c,P,AM,1,10,16);[(linea(c,220+i*1480/3+1480/6,340,220+i*1480/3+1480/6,300,CO,1,5),) for i in range(3)];flecha(c,960,760,1220,760,BL,1,6);flecha(c,960,760,700,760,BL,1,6);rot(c,"11 años",960,850,1,60,AM);rot(c,"el Sol más bravo",960,180,A(2,.6),58,CO)
    elif t<t5:c=cielo_(m,t);aurora(c,t,.28,560,440,cols=((170,190,185),(150,165,170),(140,140,150)),rosa=0);k=A(3,.25);caja(c,1110,230,420,760,46,(24,26,36),None,k);c.save();c.clipRect(skia.Rect.MakeXYWH(1130,260,380,700));caja(c,1130,260,380,700,0,(8,12,30),(20,50,60),k);aurora(c,t,k*A(3,.45),720,420,x0=1090,x1=1540,n=2,fuerza=1.4);c.restore();rot(c,"tu ojo",560,860,1,52,GR);rot(c,"tu teléfono",1320,180,k,52,VD);persona(c,930,990,1.5,CO,1,.8)
    else:c=cielo_(m,t);k=R(4,.55,4,.9);[bruma(c,500+i*120+20*math.sin(t+i),380+40*math.sin(i*1.7),100,(150,160,170),.35*(1-k)) for i in range(9)];aurora(c,t*1.2,k,600,460,fuerza=1.3);persona(c,960,980,1.6,CO,1,.8);rot(c,"¿una nube gris?",960,170,A(4,.1,4,.55),58,GR);rot(c,"quizás no",960,170,A(4,.65),74,VD,"ExtraBold")
def cierre(m,t,q):c=cielo_(m,t);aurora(c,t*1.1,1-.6*sm(t,q(5)-.4,q(5)),640,520,fuerza=1.2);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):c=cielo_(m,3,monte=.8);aurora(c,3,1,640,600,n=3,fuerza=1.6);persona(c,1480,1000,2.2,CO);arbol(c,1770,1000,3);return c
