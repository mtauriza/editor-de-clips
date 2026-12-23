from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
LV=(255,120,40);LA=(255,200,90);PIEL=(226,176,140);CEN=(96,90,98)
def pluma(c,x,y,h,t,a=1.,co=CEN,ancho=1.,luz=.5):
    """Columna de ceniza que sube desde (x,y)."""
    if a<=.004:return
    r=np.random.default_rng(4)
    for i in range(64):
        u=(i/64+t*.05)%1;w=(30+210*u**1.3)*ancho;s=r.random()*2-1;d=1-.45*abs(s)+.12*math.sin(i);k=tuple(v*(1.15-.5*abs(s+.35)) for v in co)
        bruma(c,x+s*w*.85+60*u*u*math.sin(t*.3),y-h*u,(26+92*u)*ancho*d,k,a*.62*min(1,u*8)*min(1,(1-u)*4))
    resplandor(c,x,y-h*.06,170*ancho,(255,130,50),luz*a)
def fuente(c,x,y,h,t,a=1.,n=90,ab=.35,g=1.):
    """Surtidor de lava: partículas balísticas."""
    if a<=.004:return
    r=np.random.default_rng(9)
    for i in range(n):
        u=(t*(.5+.25*r.random())+r.random())%1;z=(r.random()-.5)*2*ab;v=.55+.45*r.random();X=x+z*h*1.9*u*v;Y=y-4*h*v*u*(1-u*g);k=1-u
        circ(c,X,Y,(5+7*r.random())*(.5+.5*k),tuple(lerp(b,a_,k) for a_,b in zip((255,230,140),(255,70,30))),a*min(1,k*3),0,12)
def monte(c,x,y,w,h,A=(92,74,74),B=(44,38,48),cr=.12,nieve=0.,a=1.):
    """Cono volcánico; y = base. Devuelve el cráter."""
    k=w*cr;P=ruta([(x-w,y),(x-w*.55,y-h*.18,x-k*2,y-h*.78),(x-k*1.3,y-h*.95,x-k,y-h),(x-k*.3,y-h+k*.34,x+k*.3,y-h+k*.3),(x+k*.7,y-h+k*.1,x+k,y-h),(x+k*1.3,y-h*.95,x+k*2,y-h*.78),(x+w*.55,y-h*.18,x+w,y)]);relleno(c,P,A,B,a,y-h,y)
    c.save();c.clipPath(P,True);r=np.random.default_rng(6);[linea(c,x+z*k*1.2,y-h*.94,x+z*w*(.9+.2*r.random()),y,(20,18,26),.20*a,5+8*r.random()) for z in np.linspace(-1,1,17)]
    if nieve>0:qq=skia.Path();N=[(x-w,y-h*1.2),(x+w,y-h*1.2)]+[(x+z*w*.6,y-h*(.72+.10*(i%2)*nieve)) for i,z in enumerate(np.linspace(1,-1,15))];qq.addPoly([skia.Point(*p) for p in N],True);c.drawPath(qq,pin((236,242,252),.95*a))
    c.restore();return x,y-h+k*.25
def rio(c,P,t,w=26,a=1.):
    """Río de lava a lo largo de P."""
    if a<=.004:return
    poli(c,P,(255,80,20),.5*a,w*1.7,w);poli(c,P,LV,a,w,8);poli(c,P,LA,.9*a,w*.4,4);flujo(c,P,t,6,.18,BL,.5*a,w*.18,5,14)
def botella(c,x,y,e,k,t,a=1.,tapa=1.,co=(200,90,40)):
    """Botella de gaseosa; k = burbujas 0..1."""
    c.save();c.translate(x,y);c.scale(e,e);b=ruta([(-90,0),(-90,-260),(-86,-340,-34,-390),(-28,-460),(28,-460),(34,-390),(86,-340,90,-260),(90,0)]);b.close();relleno(c,b,(190,225,245),(130,180,220),.35*a,-460,0);c.save();c.clipPath(b,True);caja(c,-100,-330,200,340,0,co,tuple(v*.6 for v in co),.92*a);r=np.random.default_rng(2);[circ(c,(r.random()*2-1)*80,-((t*(.3+.5*k)+r.random())%1)*330,(3+9*k*r.random()),BL,.75*a*k) for _ in range(int(70*k))];c.restore();c.drawPath(b,pin(BL,.6*a,6));caja(c,-90,-220,180,90,0,(230,60,60),(170,30,40),a);texto(c,"FIZZ",0,-158,48,BL,a,"ExtraBold",sombra=False);caja(c,-34,-492,68,38,8,(230,60,60),None,a*tapa) if tapa>0 else None;c.restore()
def suelo(c,y,A=(60,56,60),B=(30,28,36)):relleno(c,ruta([(-10,1090),(-10,y),(600,y-26,1000,y),(1500,y+26,1930,y-10),(1930,1090)]),A,B,1,y-26,1090)
def noche(m,t,fla=0,oc=.0):paisaje(m,t,dia=0,ocaso=oc,monte=.4,estrellas=.7,fla=fla);return m.lienzo(.6)
def dia_(m,t,monte_=.4):paisaje(m,t,dia=1,nubes=.3,monte=monte_);return m.lienzo(.4)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:
        c=fondo(m,t,(90,110,130),(36,46,62),0,BL);g=q(0,.5);u=t-g;caja(c,-10,900,1940,190,0,(190,150,110),(130,96,70));s=26*math.sin(t*26) if u<-.3 else 0;c.save();c.translate(960+s,900);c.rotate(s*.25);botella(c,0,0,1.25,R(0,0,0,.3),t,1,0 if u>0 else 1);c.restore()
        if u>0:
            r=np.random.default_rng(3);[(lambda v,z,w:circ(c,960+z*620*v*w,320-560*w*4*v*(1-v)*.62+v*v*500,10+26*r.random(),(230,170,120),.8*(1-v)*min(1,u*4)))((t*.9+r.random())%1,r.random()*2-1,.5+.5*r.random()) for _ in range(130)];rot(c,"un desastre",1500,300,A(0,.8),64,AM)
    elif t<t3:
        c=noche(m,t);suelo(c,930);k=1 if t>=t2 else R(1,.35,1,.6);x,y=monte(c,960,950,760,520);pluma(c,x,y,560,t,k);fuente(c,x,y,250,t,k);rio(c,[(x,y+10),(x+30,y+120),(x-20,y+240),(x+40,y+380),(x+10,y+490)],t,24,k);dato(c,"1.000 °C","roca derretida",330,280,A(1,.6,2),88,AM)
        if t>=t2:caja(c,1500,540,0,0,0,BL);botella(c,330,960,.95,1,t,1,0);rot(c,"el mismo motivo",330,420,A(2,.3),54,AM)
    elif t<t4:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(960,540,400,0,rot=t*.12+1,T=t,L=(-.2,.2,1));c=m.lienzo(.6);r=np.random.default_rng(12);[(lambda z,d,f:resplandor(c,960+330*d*math.cos(z),540+330*d*math.sin(z),34+12*math.sin(t*5+f*6),(255,100,40),.95))(r.random()*6.28,r.random()**.5,r.random()) for _ in range(18)];dato(c,"1.500","podrían despertar",300,300,A(3,.05),92,AM);dato(c,"unos 20","en erupción ahora",1620,780,A(3,.6),92,CO)
    else:c=noche(m,t);suelo(c,950);x,y=monte(c,960,980,820,430);pluma(c,x,y,620,t,.9,ancho=1.2);fuente(c,x,y,230,t);titulo(c,t,q.f[4]-.2,"Volcanes","lo que hierve abajo",150)
def mito(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=noche(m,t);relleno(c,ruta([(-10,1090),(-10,620),(1930,620),(1930,1090)]),(255,170,60),(230,60,20),1,620,1090);r=np.random.default_rng(3);[resplandor(c,1920*r.random(),660+400*r.random(),60+40*math.sin(t*2+i),(255,240,150),.5) for i in range(26)];relleno(c,ruta([(-10,640),(-10,540),(640,540),(700,380,760,340),(840,340),(900,380,960,540),(1930,540),(1930,640)]),(110,90,76),(70,56,52),1,340,640);fuente(c,800,350,150,t);casa(c,1400,545,.9);persona(c,1600,545,1,CI);e=A(0,.75);linea(c,500,300,1420,900,CO,e,34,20);linea(c,1420,300,500,900,CO,e,34,20)
    elif t<t2:c=fondo(m,t,(40,40,70),(12,12,26),40,CO);tierra_corte(c,960,560,440,1,0,359.9);casa(c,960,124,.5);e=A(1,.35);[linea(c,960,130,960,318,BL,e,7),linea(c,935,130,985,130,BL,e,7),linea(c,935,318,985,318,BL,e,7)];dato(c,"2.900 km","de roca sólida: el manto",1560,300,e,80,AM)
    elif t<t3:
        c=fondo(m,t,(90,40,30),(36,16,20),40,LV);k=R(2,.4,2,.8);caja(c,560,430+20*k,800,340-40*k,20,(200,90,50),(120,46,34));[flecha(c,640+i*160,170,640+i*160,400+20*k,BL,A(2,.42+.04*i),26) for i in range(5)];texto(c,"+1.000 °C",960,625,80,LA,1,"ExtraBold");rot(c,"la presión no la deja derretirse",960,900,A(2,.7),58,AM)
    elif t<t4:
        c=dia_(m,t,1.);relleno(c,ruta([(620,1090),(700,700,840,560),(900,480,880,360),(1040,360),(1080,480,1160,580),(1330,720,1400,1090)]),(226,240,252),(150,190,226),1,360,1090);[poli(c,[(640+k*8+i*2+(150-abs(k-0)*0)*math.sin(k*.0),0) for k in ()] or [(880-(y-360)*.33+24*math.sin(j*1.3)+(x_)*(1+(y-360)*.0026),y+26*math.sin(x_*.02+0)+ (t*22)%60) for x_ in range(20,150,10)],(120,160,204),.7,5) for j,y in enumerate(range(380,1020,60))];rot(c,"sólido, y sin embargo fluye",960,200,A(3,.4),62,CI)
    elif t<t5:c=fondo(m,t,(110,80,80),(40,28,34),0,AM);k=t-t4;[(caja(c,520+i*190,420-(30 if i in(1,2) else 0),130,520,64,PIEL,(180,130,100)),caja(c,536+i*190,(436-(30 if i in(1,2) else 0))-min(60,k*16),98,150+min(60,k*16),46,(250,220,214),(236,190,184))) for i in range(4)];rot(c,"a este ritmo",960,250,A(4,.4),64,AM);[flecha(c,1420,600+s*0,1420,430,CI,A(4,.4),14) for s in(1,)]
    else:c=fondo(m,t,(90,40,30),(30,14,20),60,LV);texto(c,"¿?",960,600,300,LA,R(5,.1,5,.4),"ExtraBold");resplandor(c,960,540,420,LV,.4);rot(c,"si es sólido, ¿de dónde sale la lava?",960,900,A(5,.4),58,BL)
def fabrica(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    man=lambda c,y:caja(c,-10,y,1940,1100-y,0,(150,64,44),(90,34,34))
    if t<t2:
        c=fondo(m,t,(30,90,150),(10,40,80),0);k=20+90*(R(0,.75,0,1) if t<t1 else 1);v=(t*14)%60;man(c,560);
        for s in(-1,1):X=960+s*k;relleno(c,ruta([(X,470),(X+s*120,520),(X+s*1100,520),(X+s*1100,680),(X+s*60,680)]),(96,92,104),(60,56,68),1,470,680);[linea(c,X+s*(80+i*120+v),540,X+s*(110+i*120+v),660,(50,46,58),.6,5) for i in range(9)];flecha(c,960+s*420,430,960+s*640,430,CI,1,18)
        relleno(c,ruta([(960-k,480),(960-k*1.6,700,960-340,980),(960+340,980),(960+k*1.6,700,960+k,480)]),LA,(200,70,30),.95,480,980);[flecha(c,960+d*90,960,960+d*30,720,BL,.8,12) for d in(-1,0,1)];fuente(c,960,490,40,t,1,40);rot(c,"1. quitarle peso",960,170,A(0,.6),72,AM,"ExtraBold");rot(c,"fondo del océano",380,330,A(1,.75),46,CI)
    elif t<t3 or t<t3+0 or (t3<=t<q(3,.42)):
        s=t>=t3
        if s and t<q(3,.42):c=fondo(m,t,(60,80,110),(20,28,42),0,BL);caja(c,-10,800,1940,290,0,(130,134,146),(84,86,100));k=R(3,.05,3,.4);relleno(c,ruta([(500,800),(560,690+80*k,960,680+90*k),(1360,690+80*k,1420,800)]),(210,236,252),(150,196,232),1-.4*k,680,800);c.drawOval(skia.Rect.MakeLTRB(960-560*k,790,960+560*k,840),pin((120,180,230),.7*k));[circ(c,560+(i*97)%800,((t*420+i*83)%520)+170,6,BL) for i in range(40)];caja(c,860,90,200,130,14,(230,80,76));texto(c,"SAL",960,176,64,BL,1,"ExtraBold",sombra=False);rot(c,"como la sal en el hielo",960,960,1,56,AM)
        else:
            c=dia_(m,t,.2);man(c,700);caja(c,-10,560,900,150,0,(40,120,190),(20,70,130));relleno(c,ruta([(820,640),(900,560,980,520),(1930,520),(1930,760),(1050,760),(900,700,820,640)]),(150,120,90),(100,76,62),1,520,760);v=(t*26)%80
            P=[(-60+i*48,690) for i in range(19)]+[(850+i*40,695+i*i*3.4+i*9) for i in range(1,11)];poli(c,P,(84,80,94),1,74);[circ(c,P[int(j)][0],P[int(j)][1]-6,8,CI,A(2,.25)) for j in ((i*2+t*1.6)%28 for i in range(14))];z=A(2,.4);resplandor(c,1200,850,130,LA,z);[circ(c,1200+(i%3-1)*26*math.sin(t+i),850-((t*70+i*40)%330),9+5*(i%2),LV,z,0,12) for i in range(9)];x,y=monte(c,1240,540,190,190);pluma(c,x,y,220,t,.7*z,ancho=.5);rot(c,"2. echarle agua",960,140,A(2,.03),72,CI,"ExtraBold");rot(c,"placa que se hunde",420,860,A(2,.35),46,BL)
    elif t<t4:
        c=noche(m,t);suelo(c,960);D=((330,300,"Andes"),(960,360,"México"),(1590,300,"Japón"))
        for i,(X,h,s) in enumerate(D):a=1;x,y=monte(c,X,970,300,h+90,nieve=1,cr=.1);pluma(c,x,y,240,t+i,.7,ancho=.5);rot(c,s,X,480 if i==1 else 500,A(3,.55+.12*i),54,AM)
    else:
        c=dia_(m,t,0);caja(c,-10,560,1940,540,0,(40,120,190),(16,60,120));man(c,900);v=min(420,(t-t4)*50);caja(c,-10,820,1940,90,0,(96,92,104),(64,60,72));[linea(c,((i*160-v)%2100)-90,826,((i*160-v)%2100)-70,904,(46,42,54),.7,5) for i in range(14)];relleno(c,ruta([(1360,840),(1350,950,1300,1090),(1500,1090),(1450,950,1440,840)]),LA,LV,1,840,1090);resplandor(c,1400,860,130,LA,.8)
        for i in range(5):
            X=1400-i*290;h=[380,330,296,276,262][i];a=A(4,.95-.14*i) if i else 1;
            if a>0:x,y=monte(c,X,824,190-14*i,h*a,(100,80,70) if not i else (90,130,84),(60,48,50) if not i else (70,70,64),.12);pluma(c,x,y,180,t,.7,ancho=.4) if not i else None
        fuente(c,1400,455,60,t,1,50);flecha(c,1000,960,560,960,BL,A(4,.55),14);rot(c,"3. un soplete",960,130,A(4,.03),72,LV,"ExtraBold");rot(c,"Hawái, isla por isla",620,330,A(4,.65),54,BL)
def corte_v(c,t,k=0.,bur=0.,x=960,y0=900):
    """Volcán en corte con cámara y conducto; k = altura del magma 0..1; bur = burbujas."""
    relleno(c,ruta([(-10,1090),(-10,y0-60),(400,y0-90,x-150,300),(x-60,240),(x+60,240),(x+150,300),(1520,y0-90,1930,y0-60),(1930,1090)]),(120,92,80),(56,42,48),1,240,1090)
    c.drawOval(skia.Rect.MakeLTRB(x-380,880,x+380,1120),pin((60,26,24)));c.drawOval(skia.Rect.MakeLTRB(x-360,896,x+360,1110),pin((255,120,40)));resplandor(c,x,1000,420,LA,.45);caja(c,x-46,240,92,680,0,(50,30,32));Y=lerp(900,240,k);caja(c,x-40,Y,80,920-Y,0,LA,LV)
    r=np.random.default_rng(3)
    for i in range(int(90*bur)):
        u=(t*(.16+.12*r.random())+r.random())%1;yy=1040-(1040-Y)*u;w=240 if yy>915 else 32;circ(c,x+(r.random()*2-1)*w*(1 if yy>915 else 1),yy,3+13*u*r.random()+3*u,(255,244,214),.85)
def burbujas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=noche(m,t);corte_v(c,t,.5);rot(c,"magma",1330,990,A(0,.45),64,LA,"ExtraBold");k=A(0,.75);rio(c,[(960,240),(1010,300),(1130,440),(1270,600),(1450,740)],t,30,k);rot(c,"lava",1450,470,k,64,LV,"ExtraBold")
    elif t<t2:
        if t<q(1,.62):c=noche(m,t);corte_v(c,t,R(1,.0,1,.6));flecha(c,1080,820,1080,480,BL,A(1,.2),20);rot(c,"más liviano: sube",1430,560,A(1,.2),56,AM)
        else:c=fondo(m,t,(40,130,200),(14,60,120),0);caja(c,-10,-10,1940,300,0,(150,210,240),(190,230,250));k=R(1,.64,1,.8);y=lerp(900,300,k)+12*math.sin(t*4)*k;relleno(c,ruta([(890,y-90),(1030,y-90),(1010,y+80),(910,y+80)]),(214,160,104),(160,110,70),1,y-90,y+80);[circ(c,930+(i*31)%60,y+100+i*40,8,BL,.6*(1-k)) for i in range(7)];rot(c,"como un corcho",960,960,1,60,AM)
    elif t<t3:c=noche(m,t);corte_v(c,t,.6);e=A(2,.35);circ(c,960,640,200,(255,130,50),e);circ(c,960,640,200,BL,e,8);r=np.random.default_rng(4);[circ(c,960+150*math.cos(i*2.4)*math.sqrt(i/34),640+150*math.sin(i*2.4)*math.sqrt(i/34),7,(200,236,255),e) for i in range(34)];rot(c,"gas escondido: vapor de agua",960,960,A(2,.5),58,(200,236,255))
    elif t<t4:c=fondo(m,t,(90,110,130),(36,46,62),0,BL);caja(c,-10,900,1940,190,0,(190,150,110),(130,96,70));botella(c,560,900,1.3,0,t);k=R(3,.6,3,.9);botella(c,1360,900,1.3,k,t,1,1-A(3,.6));rot(c,"cerrada: presión alta",560,1000,A(3,.15),48,CI);rot(c,"abierta: burbujas",1360,1000,A(3,.62),48,AM)
    elif t<t5:c=noche(m,t);k=R(4,.1,4,1);corte_v(c,t,.55+.43*k,.25+.75*k);[flecha(c,960+s*30,430,960+s*150,430,CO,A(4,.8)*(.6+.4*math.sin(t*8)),16) for s in(-1,1)];rot(c,"nacen · crecen · empujan",1450,250,A(4,.4),54,AM)
    else:c=noche(m,t,fla=0);corte_v(c,t,1,1);pluma(c,960,250,360,t,.9,ancho=.9);fuente(c,960,246,190,t,1,130);rot(c,"la escupe su propia espuma",960,1000,A(5,.4),64,AM,"ExtraBold")
def vaso_s(c,x,y,e,co,t,lento=0,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);P=ruta([(-130,-330),(-104,0),(104,0),(130,-330)]);relleno(c,P,(200,226,244),(150,190,220),.3*a,-330,0);c.save();c.clipPath(P,True);caja(c,-140,-240,280,250,0,co,tuple(v*.6 for v in co),.9*a)
    if not lento:[circ(c,30+26*math.sin(i*2.1+t*3),-((t*260+i*37)%230),7+4*(i%3),BL,.8*a) for i in range(18)]
    else:u=(t*.33)%1;R_=18+66*u;circ(c,20,-60-140*u,R_,(255,246,214),.75*a*(u<.93));circ(c,0,-80-140*u,R_*.25,BL,.8*a*(u<.93))
    c.restore();c.drawPath(P,pin(BL,.7*a,6));linea(c,30,-40,110,-520,(240,90,90),a,20);linea(c,110,-520,190,-540,(240,90,90),a,20)
    if lento and (t*.33)%1>.9:[circ(c,20+140*math.cos(z)*((t*.33)%1-.9)*10,-250-150*abs(math.sin(z))*((t*.33)%1-.9)*10,12,co,a) for z in np.linspace(.2,2.9,9)]
    elif not lento:[circ(c,20+(i-2)*30,-246-10*abs(math.sin(t*9+i)),6,BL,.7*a) for i in range(5)]
    c.restore()
def miel(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=noche(m,t);suelo(c,940);x,y=monte(c,520,960,430,300,(80,70,74));rio(c,[(x,y+6),(x+60,y+100),(x+150,y+190),(x+260,y+270)],t,24);fuente(c,x,y,60,t,1,50);x,y=monte(c,1400,960,430,480,cr=.09);pluma(c,x,y,560,t,1,ancho=1.1);rot(c,"¿tranquilo?",520,520,A(0,.2),54,VE);rot(c,"¿explosivo?",1400,1030,A(0,.45),54,CO)
    elif t<t2:c=fondo(m,t,(90,110,130),(36,46,62),0,BL);caja(c,-10,900,1940,190,0,(190,150,110),(130,96,70));vaso_s(c,560,900,1.25,(90,170,230),t);b=A(1,.45);vaso_s(c,1360,900,1.25,(236,160,40),t,1,b);rot(c,"agua: fácil",560,1000,A(1,.2),52,CI);rot(c,"miel: ¡salpica!",1360,1000,A(1,.75),52,AM)
    elif t<t3:c=noche(m,t,oc=.6);suelo(c,940);x,y=monte(c,620,960,760,300,(86,70,72),cr=.1);rio(c,[(x,y+6),(x+110,y+90),(x+260,y+150),(x+420,y+230),(x+700,y+300),(x+1000,y+350)],t,40);fuente(c,x,y,110,t);[persona(c,1330+i*110,900,1,(CI,AM,VE)[i],A(2,.65)) for i in range(3)];rot(c,"Hawái: fluido, un río",1300,280,A(2,.1),58,VE)
    else:
        k=R(3,.3,4,.55);ex=t>=q(4,.62);c=noche(m,t,fla=.8*max(0,1-abs(t-q(4,.64))*3));sh=(4+8*k)*math.sin(t*46)*k*(0 if ex else 1);c.save();c.translate(sh,0)
        if not ex:corte_v(c,t,.8,.5+.5*k);caja(c,880,214,160,70,16,(80,66,66),(50,42,46));[flecha(c,960,430-i*0,960,300,CO,k,22) for i in(0,)];[flecha(c,960+s*46,520,960+s*(110+60*k),520,CO,k,20) for s in(-1,1)]
        else:u=t-q(4,.62);suelo(c,940);x,y=monte(c,960,980,860,560,cr=.17);pluma(c,x,y,700,t*3,min(1,u*3),ancho=1.7,luz=1);fuente(c,x,y,430,t*1.2,min(1,u*4),170,.7);resplandor(c,x,y,900,(255,220,150),max(0,1-u*1.6))
        c.restore();caja(c,1660,330,60,500,30,(40,44,66));caja(c,1660,830-500*(1 if ex else .15+.8*k),60,500*(1 if ex else .15+.8*k),30,CO,AM);rot(c,"presión",1690,900,1,44,CO);rot(c,"espeso: el gas no sale",480,170,A(3,.1,4,.6),54,AM);rot(c,"¡estalla!",430,200,1 if ex else 0,92,CO,"ExtraBold")
def nube_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t3:
        lv=t<q(0,.55);c=noche(m,t,oc=.3);suelo(c,940);x,y=monte(c,430,960,620,560,cr=.1)
        if lv:rio(c,[(x,y+6),(x+90,y+160),(x+190,y+300),(x+330,y+440),(x+min(640,430+t*22),y+520)],t,34);persona(c,1250+t*34,960,1.6,CI);rot(c,"de la lava te alejas caminando",1230,300,A(0,.2),52,VE)
        else:
            pluma(c,x,y,460,t,1,ancho=.9);k=R(0,.6,1,.5) if t<t2 else 1;r=np.random.default_rng(7)
            for i in range(90):
                u=k*(i/90);w=r.random();X=x+40+u*1500;Y=min(930,y+30+u*1500*.62*(1 if u<.42 else .0)+(0 if u<.42 else 390));Y-=(40+170*u)*w*(.8+.2*math.sin(t*6+i));bruma(c,X+30*math.sin(t*5+i*2),Y,(34+76*u)*(.7+.5*r.random()),tuple(v*(.7+.6*w) for v in (112,98,98)),.7)
            resplandor(c,x+40+k*1400,900,200,(255,120,50),.35);rot(c,"nube ardiente",1300,190,A(0,.75),80,CO,"ExtraBold");dato(c,"cientos de km/h","y cientos de grados",1340,380,A(1,.5),64,AM)
            if t>=t2:X=1500+(t-t2)*70;auto_(c,X,975,1.1);rot(c,"ni en auto",1500,1040,A(2,.4),50,BL)
    elif t<t4:c=noche(m,t,oc=.4);x,y=monte(c,960,860,900,560,cr=.1);pluma(c,x,y,420,t,1,ancho=1.2);[(caja(c,60+i*190,800-(i%3)*30,150,190+(i%3)*30,2,(226,200,160),(170,140,110)),[caja(c,70+i*190+j*34,820-(i%3)*30,14,170,3,(244,226,196)) for j in range(4)],forma(c,[(46+i*190,800-(i%3)*30),(135+i*190,740-(i%3)*30),(224+i*190,800-(i%3)*30)],(196,96,70))) for i in range(10)];k=R(3,.5,3,1);caja(c,-10,1080-330*k,1940,360,0,(120,114,120),(80,76,84),.95);[circ(c,(i*137)%1920,((t*160+i*71)%1080),4,(210,206,210),.7) for i in range(80)];dato(c,"año 79","Pompeya",330,240,A(3,.2),96,AM)
    else:
        c=fondo(m,t,(100,94,96),(40,36,42),0,BL);caja(c,-10,820,1940,280,0,(130,124,128),(86,80,88))
        ficha(c,420,470,460,540,"pan en el horno","quemado hace 1.900 años",A(4,.4),AM,lambda c:(circ(c,0,-50,100,(70,54,48)),[linea(c,0,-50,100*math.cos(z),-50+100*math.sin(z),(36,28,28),1,7) for z in np.linspace(0,5.5,8)],circ(c,0,-50,14,(36,28,28))));ficha(c,960,470,460,540,"un perro","en su casa",A(4,.55),(200,196,204),lambda c:(caja(c,-90,-60,150,60,28,(196,190,196)),circ(c,90,-84,38,(196,190,196)),caja(c,104,-84,52,24,10,(196,190,196)),[caja(c,X,-14,18,54,6,(196,190,196)) for X in(-80,-50,20,44)],linea(c,-86,-40,-130,-90,(196,190,196),1,12)));ficha(c,1500,470,460,540,"campaña","carteles en la pared",A(4,.65),CO,lambda c:(caja(c,-140,-150,280,190,4,(226,200,160)),texto(c,"VOTA",0,-70,64,(170,40,36),1,"ExtraBold",sombra=False),texto(c,"por Marco",0,-10,40,(170,40,36),1,"Bold",sombra=False)))
        rot(c,"todavía aprendemos",960,930,A(5,.3),60,AM) if len(q.i)>5 else None
def auto_(c,x,y,e,co=(230,80,76)):relleno(c,ruta([(x-130*e,y),(x-126*e,y-40*e,x-80*e,y-44*e),(x-50*e,y-86*e,x,y-88*e),(x+60*e,y-86*e,x+86*e,y-44*e),(x+130*e,y-40*e,x+130*e,y)]),co,tuple(v*.5 for v in co),1,y-88*e,y);[circ(c,x+s*74*e,y+2,25*e,(24,26,34)) for s in(-1,1)]
def krakatoa(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:
        g=q(0,.82);u=t-g;agua(m,t,760,16,.4);c=m.lienzo(.5);x,y=monte(c,960,800,420,430);p=pin(BL);p.setShader(lin(0,770,0,1090,(20,90,120),(6,30,60),.95));c.drawRect(skia.Rect.MakeLTRB(-10,775,1930,1090),p);pluma(c,x,y,300 if u<0 else 620,t*(1 if u<0 else 3),.7 if u<0 else 1,ancho=.6 if u<0 else 2.1,luz=.5 if u<0 else 1);resplandor(c,x,y,1500,(255,240,200),max(0,1-u*1.3) if u>0 else 0);fuente(c,x,y,400,t,1 if u>0 else 0,140,.8);dato(c,"1883","Krakatoa, Indonesia",350,260,A(0,.45),92,AM)
    elif t<t2 or t3<=t<t4:
        m.cielo(90+t*.3,8,.6,.7);v=t>=t3;m.esfera(960,540,420,0,rot=.775 if not v else .775+(t-t3)*.06,T=t,L=(-.1,.1,1));c=m.lienzo(.6);[c.drawOval(skia.Rect.MakeLTRB(960-w,540-w*.9,960+w,540+w*.9),pin(BL,.9*(1-w/430),8)) for w in ((t*150+i*110)%430 for i in range(4))];circ(c,960,540,16,CO,1,0,30)
        if not v:dato(c,"5.000 km","y todavía se oyó",360,300,A(1,.1),92,AM);rot(c,"Madrid → el centro de África",1500,960,A(1,.5),46,CI)
        else:rot(c,"varias vueltas al mundo",960,1020,A(3,.2),56,AM);panel(c,1380,140,440,240,A(3,.55));poli(c,[(1400+i*10,260+(70*math.exp(-((i-10)/2.)**2)+44*math.exp(-((i-24)/2.)**2)+24*math.exp(-((i-37)/2.)**2))*(-1)) for i in range(41)],CO,A(3,.55),6,8);rot(c,"barómetros",1600,430,A(3,.55),42,CO)
    elif t<t3:agua(m,t,700,18,.35);c=m.lienzo(.45);barco(c,960,720+8*math.sin(t*2),1.2,1,3*math.sin(t*2)) if False else carab(c,960,730+8*math.sin(t*2),1.7,t);[c.drawArc(skia.Rect.MakeLTRB(-300-d,300-d,-300+d,300+d),-40,80,False,pin(BL,.7*(1-d/2200),10)) for d in ((t*700+i*320)%2200 for i in range(6))];rot(c,"a 60 km: tímpanos rotos",960,170,A(2,.35),64,CO)
    else:
        c=None;paisaje(m,t,dia=0,ocaso=1,nubes=.5,monte=0);c=m.lienzo(.6);caja(c,-10,-10,1940,1100,0,(255,60,20),(255,110,40),.35);r=np.random.default_rng(5);[(caja(c,i*120-10,950-150-280*r.random(),112,900,2,(50,24,36),(26,12,24))) for i in range(17)];x=(t*170)%2400-240;caja(c,x-170,900,330,96,12,CO,(150,40,44));caja(c,x+90,866,84,60,10,(190,220,240));[circ(c,x+s,1000,32,(20,18,26)) for s in(-100,100)];linea(c,x-160,890,x+80,860,(230,230,236),1,12);circ(c,x+120,856,14,CI if int(t*6)%2 else CO,1,0,30);rot(c,"atardeceres rojos en todo el mundo",960,170,A(4,.25),56,AM);rot(c,"Nueva York: «¡fuego!»",960,290,A(4,.65),60,BL)
def carab(c,x,y,e,t):
    c.save();c.translate(x,y);c.rotate(4*math.sin(t*2));c.scale(e,e);relleno(c,ruta([(-190,-50),(-160,40,-110,56),(0,70,110,56),(170,30,200,-50),(-190,-50)]),(110,72,50),(60,40,32),1,-50,66)
    for X,h,w in((-90,230,60),(20,290,78),(120,220,54)):linea(c,X,-40,X,-h,(80,54,38),1,9);[relleno(c,ruta([(X-w*k,yy),(X+w*k,yy),(X+w*k+20,yy+34,X+w*k*1.1,yy+64),(X-w*k*1.1,yy+64)]),(246,240,224),(206,194,170),1,yy,yy+64) for k,yy in((.6,-h+16),(.85,-h+88),(1,-h+160)) if yy+64<-44]
    c.restore()
def verano(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=noche(m,t,oc=.4);suelo(c,950);x,y=monte(c,960,970,900,640,cr=.16);pluma(c,x,y,640,t*1.6,1,ancho=1.9,luz=1);fuente(c,x,y,380,t,1,150,.6);dato(c,"1815","Tambora",330,260,A(0,.5),104,AM)
    elif t<t2:
        m.cielo(90+t*.3,8,.6,.7);m.esfera(210,540,200,1,T=t);m.esfera(1260,540,300,0,rot=t*.08,T=t,L=(-.9,.1,.5));c=m.lienzo(.6);k=R(1,.1,1,.55);circ(c,1260,540,330,(236,220,150),.55*k,34,10);[linea(c,430,540+j*90,lerp(940,900,k),540+j*60,LA,1-.55*k,10,14) for j in(-2,-1,0,1,2)];rot(c,"un velo de azufre",1260,960,k,56,(240,226,160));rot(c,"como una cortina",560,900,A(1,.6),52,BL)
    elif t<t3:
        paisaje(m,t,dia=.75,tormenta=.75,monte=.8);c=m.lienzo(.4);relleno(c,ruta([(-10,1090),(-10,840),(600,810,1200,850),(1600,870,1930,830),(1930,1090)]),(232,240,250),(170,186,214),1,810,1090);casa(c,420,900,1.3);[(linea(c,900+i*70,980,896+i*70+10*math.sin(t+i),900,(150,120,70),1,8),linea(c,896+i*70,910,876+i*70,930,(150,120,70),1,8)) for i in range(12)];r=np.random.default_rng(2);[circ(c,(r.random()*2000+40*math.sin(t+i))%1920,(t*(110+80*r.random())+r.random()*1080)%1080,4+5*r.random(),BL,.9) for i in range(120)];dato(c,"junio de 1816","nieve en pleno verano",960,220,A(2,.25),84,CI);rot(c,"cosechas perdidas",1300,740,A(2,.7),48,AM)
    elif t<t5:
        c=fondo(m,t,(70,46,40),(22,14,20),0,AM);caja(c,-10,900,1940,190,0,(100,70,52),(60,42,36));caja(c,1300,160,420,420,10,(110,80,60));caja(c,1320,180,380,380,4,(30,40,70),(50,66,100));[linea(c,1330+(i*47)%360,190+((t*500+i*73)%340),1326+(i*47)%360,190+((t*500+i*73)%340)+26,(170,200,235),.7,3) for i in range(26)];linea(c,1510,180,1510,560,(110,80,60),1,12);rayo(c,1400,190,1440,400,5,int(t*3),1 if (t%2.4)<.2 else 0,1,2);fogata(c,300,890,1,t);[persona(c,620+i*190,940,1.7,(120,60,80) if i!=1 else (90,60,150),brazo=.5 if i==1 else 0) for i in range(4)]
        if t>=t4:resplandor(c,810,640,240,LA,.4);rot(c,"Mary Shelley, 18 años",810,470,A(4,.05),54,AM);b=A(4,.6);caja(c,1390,620,190,250,8,(70,110,70),(40,66,44),b);texto(c,"FRANKEN",1485,730,32,BL,b,"ExtraBold",sombra=False);texto(c,"STEIN",1485,770,32,BL,b,"ExtraBold",sombra=False)
        else:rot(c,"Suiza, encerrados por la lluvia",700,220,A(3,.3),52,BL)
    else:
        c=fondo(m,t,(50,60,70),(14,16,26),0,VE);x,y=1280,960;caja(c,x-200,520,400,470,40,(50,54,66),(28,30,40));caja(c,x-130,200,260,330,30,(120,170,110),(70,110,70));caja(c,x-140,180,280,80,14,(24,24,30));[caja(c,x+s*60-34,340,68,40,8,(240,240,214)) or circ(c,x+s*60+4*math.sin(t),360,11,(20,20,20)) for s in(-1,1)];linea(c,x-60,460,x+60,460,(40,60,40),1,9);[caja(c,x+s*150-24,410,48,30,6,GR) for s in(-1,1)];[linea(c,x-90+i*22,280,x-90+i*22,304,(40,60,40),1,5) for i in range(5)];rayo(c,300,60,x-150,420,9,int(t*8),.9 if math.sin(t*5)>0 else .2,1,3)
        xx,yy=monte(c,430,960,330,360);pluma(c,xx,yy,300,t,.9,ancho=.8);rot(c,"de un volcán... a un monstruo",960,1030,A(5,.3),58,VE)
def paricutin(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    def maiz(c,x,y,e=1.):linea(c,x,y,x+6*math.sin(t*2+x),y-130*e,(90,150,60),1,8*e);[poli(c,[(x,y-k*e),(x+s*44*e,y-(k+30)*e),(x+s*64*e,y-(k-6)*e)],(110,176,70),1,7*e) for k,s in((30,1),(56,-1),(84,1))];caja(c,x+4,y-104*e,18*e,40*e,8,AM)
    if t<t3:
        c=dia_(m,t,.8);caja(c,-10,840,1940,250,0,(140,100,66),(90,62,46));k=0 if t<t1 else R(1,.42,1,.6);x=1060
        [maiz(c,60+i*118+(i%2)*30,900+(i%3)*40,1.05) for i in range(16) if t<t2 and not (k>.1 and 7<=i<=9)]
        if t<t2:
            if k>0:forma(c,[(x-150*k,905),(x-40,884),(x+60,892),(x+160*k,908),(x+50,922),(x-60,918)],(40,16,14));resplandor(c,x,905,170,LV,.8*k);[bruma(c,x+30*math.sin(t+i)+(i%3-1)*26,880-((t*110+i*70)%560),34+((t*110+i*70)%560)*.16,(150,144,150),.6*k*(1-((t*110+i*70)%560)/560)) for i in range(16)]
            persona(c,640-60*k,990,1.6,(230,220,200),1,.5);c.drawOval(skia.Rect.MakeLTRB(575-60*k,722,705-60*k,752),pin((226,196,130)));caja(c,610-60*k,690,60,46,16,(226,196,130));rot(c,"México, 1943" if t>=t1 else "¿alguien lo vio nacer?",960,190,A(0,.2),62,AM);rot(c,"Dionisio Pulido",560,620,A(1,.2,1,.5),44,BL)
        else:
            z=R(2,.0,2,.35)*.22+R(2,.5,2,.9)*.78;xx,yy=monte(c,x,900,120+430*z,70+380*z,(90,74,70),(50,42,48),.14);pluma(c,xx,yy,380,t,1,ancho=.5+.4*z);fuente(c,xx,yy,90+90*z,t);b=A(2,.6);caja(c,240,900-430,150,430,4,(170,176,196),(110,116,140),b);[caja(c,254+j*32,486+i*27,20,14,2,(255,230,150),None,b) for i in range(15) for j in range(4)];rot(c,"30 pisos",315,440,b,44,BL);rot(c,"una semana",1060,190,A(2,.5),62,AM)
    elif t<t4:c=dia_(m,t,.5);suelo(c,920,(110,84,66),(66,48,44));k=.6+.4*R(3,0,3,.4);xx,yy=monte(c,960,940,640*k,620*k,(84,70,70),(44,38,46),.1);f=1-R(3,.8,3,.97);pluma(c,xx,yy,300,t,f,ancho=.9);fuente(c,xx,yy,120,t,f);dato(c,"+300 metros","en un año",380,260,A(3,.15),84,AM);rot(c,"9 años... y se apagó",1500,260,A(3,.65),54,CI)
    elif t<t5:c=dia_(m,t,.7);monte(c,1480,820,420,330,(96,84,84),(60,54,60));caja(c,800,300,170,640,4,(196,170,146),(140,116,100));forma(c,[(790,300),(885,170),(980,300)],(170,90,70),(120,60,52));caja(c,850,360,70,110,34,(60,44,44));circ(c,885,420,24,AM);linea(c,885,170,885,110,(60,50,50),1,8);linea(c,862,134,908,134,(60,50,50),1,8);r=np.random.default_rng(8);[forma(c,[(X:=1960*r.random()-20,(Y:=700+380*(i/170))),(X+50+60*r.random(),Y-40-50*r.random()),(X+140,Y-20),(X+170,Y+70),(X-10,Y+80)],(44,40,48),(24,22,30)) for i in range(170)];rot(c,"solo quedó la torre",960,1000,A(4,.3),58,AM)
    else:c=dia_(m,t,.6);suelo(c,940,(100,130,80),(60,84,56));monte(c,1200,950,560,440,(110,96,90),(70,62,66),.11);persona(c,420,1000,2.1,(150,110,170));circ(c,420,1000-2.1*186,40,(230,230,236),0);rot(c,"Paricutín",1200,400,A(5,.05),84,AM,"ExtraBold");rot(c,"más joven que muchos abuelos",960,170,A(5,.4),56,BL)
def super_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(90,50,50),(30,16,22),0,AM);c.save();c.translate(960,500);c.rotate(-3);caja(c,-640,-270,1280,540,8,(250,246,236),(222,216,204));caja(c,-600,-240,1200,66,0,(200,40,40));texto(c,"ÚLTIMO MOMENTO",0,-192,44,BL,1,"ExtraBold",sombra=False);texto(c,"¡YELLOWSTONE",0,-50,120,(30,30,40),1,"ExtraBold",sombra=False);texto(c,"ESTÁ POR EXPLOTAR!",0,80,98,(30,30,40),1,"ExtraBold",sombra=False);[caja(c,-600,140+i*32,1200-(i*170),14,4,(170,166,160)) for i in range(3)];c.restore()
    elif t<t2:c=dia_(m,t,.4);r=1;caja(c,-10,560,1940,540,0,(120,96,76),(70,50,48));c.drawOval(skia.Rect.MakeLTRB(330,680,1590,980),pin((255,130,50)));resplandor(c,960,830,560,LA,.45);[bruma(c,960+18*math.sin(t*3+i),560-((t*300+i*40)%340),20+((t*300+i*40)%340)*.14,BL,.8*(1-((t*300+i*40)%340)/340)) for i in range(18)];[arbol(c,x,570,1.2) for x in(200,340,1500,1660,1780)];rot(c,"cámara de magma",960,850,A(1,.12),56,BL);dato(c,"hace 600.000 años","la última enorme",960,170,A(1,.5),70,AM)
    elif t<t3:
        c=fondo(m,t,(70,40,44),(24,14,22),30,LV);r=np.random.default_rng(5);caja(c,460,230,1000,560,60,(150,90,70),(110,62,54));H=[(500+920*r.random(),270+480*r.random(),14+34*r.random()) for _ in range(70)];[(circ(c,x,y,R_,(90,46,42)),circ(c,x,y,R_*.8,LV,.35+.3*math.sin(t*2+x))) for x,y,R_ in H];rot(c,"roca caliente, no líquida",960,170,A(2,.2),58,AM);rot(c,"una esponja: así no explota",960,890,A(2,.5),58,VE)
    elif t<t4:c=fondo(m,t,(50,60,100),(16,18,36),40,AM);r=np.random.default_rng(1);n=0;[circ(c,250+i*30,300+j*30,7,GR,.45) for i in range(48) for j in range(14)];circ(c,250+31*30,300+9*30,10,CO,1,0,30);circ(c,250+31*30,300+9*30,30,CO,A(3,.6),5);dato(c,"1 en 730.000","por año",960,860,A(3,.45),104,AM)
    else:c=fondo(m,t,(40,40,90),(10,10,30),60,BL);caja(c,520,640,880,180,30,(90,110,180),(56,66,120));caja(c,540,560,250,120,50,BL,(214,220,240));circ(c,690,570,64,PIEL);[c.drawArc(skia.Rect.MakeLTRB(655+s*46,560,690+s*46,585),10,160,False,pin((40,30,30),1,5)) for s in(0,1)];[texto(c,"z",820+i*70,480-i*70+10*math.sin(t*2+i),60+i*24,CI,.9,"ExtraBold") for i in range(3)];caja(c,430,820,1060,40,10,(120,84,60));rot(c,"quiere tu clic, no tu seguridad",960,960,A(4,.6),60,AM)
def vida(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=noche(m,t);suelo(c,940);x,y=monte(c,960,960,620,400);pluma(c,x,y,400,t,.8);c.drawArc(skia.Rect.MakeLTRB(700,440,1220,960),0,0,False,pin(BL));rot(c,"¿los malos de la película?",960,170,A(0,.2),66,CO)
    elif t<t2:c=noche(m,t,oc=.5);agua_y=880;suelo(c,860,(70,60,64));[(lambda p,i:(pluma(c,p[0],p[1],320,t+i,.75,(200,206,220),.7,.3)))(monte(c,320+i*640,880,320,260+40*(i%2)),i) for i in range(3)];k=R(1,.4,1,1);caja(c,-10,1090-220*k,1940,300,0,(60,150,210),(20,70,130),.95);[linea(c,(i*83+t*20)%1920,200+(t*700+i*97)%800,(i*83+t*20)%1920-8,240+(t*700+i*97)%800,(170,210,240),.7*k,4) for i in range(60)];rot(c,"aire",620,190,A(1,.15),70,CI);rot(c,"y agua",1300,190,A(1,.3),70,CI)
    elif t<t3:
        c=dia_(m,t,.2);monte(c,1380,900,700,560,(90,130,84),(60,84,60),.09,1);relleno(c,ruta([(-10,1090),(-10,880),(900,850,1930,900),(1930,1090)]),(90,60,46),(50,32,30),1,850,1090);k=R(2,.1,2,.5)
        for i in range(8):x=90+i*150;y=940+(i%2)*50;relleno(c,ruta([(x,y),(x-80*k,y-60*k,x-46*k,y-150*k),(x,y-200*k,x+46*k,y-150*k),(x+80*k,y-60*k,x,y)]),(70,150,70),(36,90,50),1,y-200,y);[circ(c,x+(j%3-1)*34*k,y-(50+j*22)*k,10*k,(220,50,50)) for j in range(5)]
        rot(c,"suelo fértil",520,190,A(2,.25),66,VE);b=A(2,.65);caja(c,1330,560,200,170,24,BL,(210,214,226),b);circ(c,1552,640,40,BL,b,14);[poli(c,[(1380+i*50+10*math.sin(j*.7+t*3+i),545-j*14) for j in range(9)],BL,.7*b,7) for i in range(3)];rot(c,"los mejores cafés",1430,800,b,50,AM)
    elif t<t4:agua(m,t,760,14,.9);c=m.lienzo(.45);[(lambda X,h,s,i:(monte(c,X,790,250*R(3,.1+.15*i,3,.3+.15*i)+20,h*R(3,.1+.15*i,3,.3+.15*i)+4,(100,140,90),(80,70,66),.12),rot(c,s,X,860,A(3,.2+.17*i),56,AM)))(400+i*560,h,s,i) for i,(h,s) in enumerate(((330,"Islandia"),(420,"Hawái"),(280,"Galápagos")))];rot(c,"antes, esto era mar",960,170,A(3,.65),62,CI)
    elif t<t5:c=noche(m,t);relleno(c,ruta([(-10,1090),(-10,860),(1930,860),(1930,1090)]),(226,236,250),(150,170,210),1,860,1090);xx,yy=monte(c,1480,880,460,430,nieve=1);P=[(1480,1020),(1200,1020),(900,1000),(460,1000),(460,900)];poli(c,P,(150,90,70),1,34);flujo(c,P,t,9,.35,LV,1,16,5,16);[(casa(c,300+i*190,890,1.1,1),bruma(c,330+i*190,740-((t*40+i*30)%90),24,BL,.4)) for i in range(3)];resplandor(c,1480,1030,120,LV,.9);rot(c,"Islandia: calefacción de volcán",960,170,A(4,.3),58,AM)
    else:m.cielo(90+t*.3,8,.6,.8);m.esfera(560,520,270,0,rot=t*.1,T=t,L=(-.4,.2,.9));m.esfera(1360,520,240,3,rot=.3,T=t,L=(-.4,.2,.9));c=m.lienzo(.6);rot(c,"con volcanes",560,900,A(5,.15),56,VE);rot(c,"sin volcanes",1360,900,A(5,.55),56,GR)
def aviso(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t4:
        c=noche(m,t,oc=.4);h=0 if t<t2 else 26*R(2,.2,2,.8);corte_v(c,t,.25+.12*(t>=t1)+.1*(t>=t2)+.1*(t>=t3),.3);
        if t<t1:rot(c,"el magma hace ruido",960,140,A(0,.6),64,AM);[c.drawArc(skia.Rect.MakeLTRB(960-d,640-d,960+d,640+d),0,360,False,pin(BL,.6*(1-d/320),6)) for d in ((t*160+i*110)%320 for i in range(3))]
        elif t<t2:
            r=np.random.default_rng(3);k=R(1,.1,1,1);[(lambda y,f:circ(c,960+(r.random()-.5)*340,y,10+26*((t*2+f)%1),CO,(1-((t*2+f)%1))*(1 if y>930-560*k else 0),5))(960-560*r.random(),r.random()) for _ in range(40)];panel(c,1260,130,560,240,1);poli(c,[(1290+i*5,250+(12+70*(max(0,math.sin(i*.13+t*4))**12))*math.sin(i*1.9+t*30)) for i in range(100)],CO,1,4,6);rot(c,"1. temblores cada vez más arriba",560,140,A(1,.35),50,AM)
        elif t<t3:e=A(2,.3);[ (flecha(c,960+s*(260+h),560,960+s*(360+h*2),500,CI,e*(.6+.4*math.sin(t*4)),16)) for s in(-1,1)];x,y=1560,170;caja(c,x-40,y-40,80,80,8,AM,(160,110,50));[caja(c,x+s*110-60,y-22,120,44,3,(60,100,190)) for s in(-1,1)];linea(c,x-40,y+50,1020,300,CI,.5*e,5,12);rot(c,"2. se hincha: centímetros",560,140,A(2,.2),50,AM)
        else:[bruma(c,960+60*math.sin(t+i)+((t*60+i*70)%500)*.5,230-((t*60+i*70)%500)*.35,40+((t*60+i*70)%500)*.12,(214,220,110),.45*(1-((t*60+i*70)%500)/500)) for i in range(12)];e=A(3,.65);circ(c,1500,330,0,BL);relleno(c,ruta([(1400,340),(1400,200,1500,180),(1600,200,1600,340),(1600,430,1500,430),(1400,430,1400,340)]),(214,220,170),(150,160,100),e,180,430);[poli(c,[(1440+i*60+10*math.sin(j*.8+t*3),160-j*12) for j in range(7)],(190,210,90),e,6) for i in range(3)];rot(c,"3. más gas, más azufre",560,140,A(3,.2),50,AM)
    elif t<t5:c=dia_(m,t,.3);suelo(c,900,(110,140,84),(70,90,60));x,y=monte(c,1560,920,420,460,(100,120,84),(70,76,66));pluma(c,x,y,260,t,.7,ancho=.5);[persona(c,((i*150-t*70)%2300)-200,980+(i%2)*40,1.1,(CO,CI,AM,VE,(180,120,200))[i%5]) for i in range(15)];dato(c,"1991","Pinatubo, Filipinas",380,230,A(4,.05),92,AM);rot(c,"decenas de miles, evacuados",960,480,A(4,.65),54,VE)
    else:c=noche(m,t,fla=.6*max(0,1-(t-t5)*2),oc=.3);suelo(c,940);x,y=monte(c,960,960,760,440,cr=.18);pluma(c,x,y,760,t*2,1,ancho=2,luz=1);fuente(c,x,y,330,t,1,120,.6);dato(c,"+5.000 vidas","salvadas por una alarma",960,560,A(5,.6),110,VE)
def otros(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        if t<q(0,.95):m.cielo(90+t*.3,8,.6,.8);m.esfera(960,560,400,2,rot=t*.05,T=t*.1,A=(.62,.22,.10),B=(.80,.38,.20),L=(-.5,.3,.8));c=m.lienzo(.6);xx=800;[c.drawOval(skia.Rect.MakeLTRB(xx-w,430-w*.7,xx+w,430+w*.7),pin(co,.8)) for w,co in((120,(150,72,44)),(90,(186,96,60)),(26,(96,44,34)))];rot(c,"Monte Olimpo",1330,330,A(0,.75),64,AM)
        else:
            c=fondo(m,t,(190,110,80),(110,56,48),0,BL);y=930;caja(c,-10,y,1940,200,0,(150,76,50),(96,46,38));k=R(1,.05,1,.35);monte(c,1200,y,900,640*k+2,(196,104,70),(130,62,48),.08);b=A(1,.3);relleno(c,ruta([(110,y),(200,y-170,250,y-262),(300,y-200,330,y-150),(390,y-60,420,y)]),(226,234,246),(110,120,146),b,y-262,y);rot(c,"Everest: 8,8 km",290,y-320,b,44,BL);rot(c,"Monte Olimpo: 22 km",1200,y-690,A(1,.1),54,AM);rot(c,"ancho como un país",1200,1010,A(1,.75),50,CI);flecha(c,1100,y+30,400,y+30,CI,A(1,.75),8);flecha(c,1300,y+30,1900,y+30,CI,A(1,.75),8)
    elif t<t3:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(340,260,190,2,rot=t*.1,T=t*.1,A=(.80,.62,.46),B=(.95,.88,.76),L=(-.4,.3,.85));m.esfera(1100,620,330,2,rot=t*.06,T=t*.1,A=(.82,.66,.16),B=(.98,.88,.40),L=(-.4,.3,.85));c=m.lienzo(.6);r=np.random.default_rng(6);[resplandor(c,1100+290*d*math.cos(z),620+290*d*math.sin(z),26,LV,.9) for z,d in ((r.random()*6.28,r.random()**.5) for _ in range(22))]
        for z in(-2.0,-.75):
            for i in range(60):u=(t*.45+r.random())%1;s=r.random()*2-1;h=190*4*u*(1-u)*.8;X=1100+math.cos(z)*(330+h)-math.sin(z)*s*130*u;Y=620+math.sin(z)*(330+h)+math.cos(z)*s*130*u;circ(c,X,Y,5,(200,220,255),.8*(1-u)+.2,0,8)
        dato(c,"+300 km","de altura",1650,250,A(2,.55),84,AM);rot(c,"Ío, luna de Júpiter",560,960,A(2,.08),52,BL)
    else:
        m.cielo(90+t*.3,8,.6,.9);m.esfera(1500,220,130,2,rot=t*.1,T=t*.1,A=(.82,.70,.48),B=(.96,.88,.68),L=(-.8,.2,.5));c=m.lienzo(.6);c.save();c.translate(1500,220);c.rotate(-18);[c.drawArc(skia.Rect.MakeLTRB(-w,-w*.22,w,w*.22),0,180,False,pin((226,206,160),.9,12)) for w in(190,222)];c.restore();relleno(c,ruta([(-10,1090),(-10,860),(500,800,960,830),(1500,860,1930,810),(1930,1090)]),(214,232,250),(120,160,210),1,800,1090);[poli(c,[(400+i*220,840+i%2*20),(440+i*220,930),(410+i*220,1010),(450+i*220,1090)],(90,150,220),.8,9) for i in range(6)];r=np.random.default_rng(3)
        for i in range(170):u=(t*.32+r.random())%1;s=(r.random()*2-1);X=860+s*640*u*(.5+.5*r.random());Y=840-560*4*u*(1-u)*(.6+.4*r.random());circ(c,X,Y,3+5*r.random(),(220,240,255),.9*min(1,(1-u)*5),0,8)
        rot(c,"escupen agua: cae nieve",560,190,A(3,.35),56,CI);rot(c,"agua + calor = ¿algo más?",960,1010,A(4,.35),58,VE)
def cierre(m,t,q):c=noche(m,t);suelo(c,950);x,y=monte(c,1480,980,560,520);k=1-.7*sm(t,q(5)-.4,q(5));pluma(c,x,y,420,t,.9*k,ancho=.9);fuente(c,x,y,170,t,k);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):c=noche(m,3,oc=.35);suelo(c,960);x,y=monte(c,1340,990,820,600,cr=.13);pluma(c,x,y,640,3,1,ancho=1.7,luz=1);fuente(c,x,y,380,3,1,170,.55);rio(c,[(x,y+6),(x-60,y+140),(x+20,y+260),(x-80,y+420),(x-40,y+540)],3,46);return c
