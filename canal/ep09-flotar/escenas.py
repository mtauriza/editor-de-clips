from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
_subir=subir
def subir(c,s,x,y,t,a,b,z=60,p="Bold",co=BL):
    """Texto con placa oscura: se lee bien sobre agua y nubes."""
    k=ap(t,a,b)
    if k>.004:w=fuente(z,p).measureText(s)+70;caja(c,x-w/2,y-z*.98,w,z*1.42,z*.4,(8,24,52),None,.62*k)
    _subir(c,s,x,y,t,a,b,z=z,p=p,co=co)
def naranja_(c,x,y,R,pelada,a=1.):
    bola(c,x,y,R*(1-.13*pelada),(255,150,40) if pelada<.5 else (255,190,90),a);r=np.random.default_rng(2)
    if pelada<.5:[circ(c,x+R*.8*(u-.5)*1.5,y+R*.8*(v-.5)*1.5,2.6,(210,100,20),a*.8) for u,v in r.random((40,2))];forma(c,[(x-8,y-R-6),(x+34,y-R-30),(x+52,y-R-8),(x+12,y-R+4)],VE,(50,120,60),a)
    else:[linea(c,x,y-R*.82,x+R*.8*math.sin(k),y+R*.78*math.cos(k)*.98,(255,236,190),a*.8,4) for k in(-1.1,-.55,0,.55,1.1)]
def cuenco_agua(c,niv):
    p=pin(BL);p.setShader(lin(0,0,0,H,(46,60,104),(22,30,60)));c.drawRect(skia.Rect.MakeWH(W,H),p);caja(c,-20,900,1960,220,0,(150,104,74),(100,66,50))
def naranja(m,t,q):
    t4=q(4)-.35;t6=q(6)-.35;t8=q(8)-.35
    if t<t6:
        m.cielo(0,0,.6,0);c=m.lienzo(0);cuenco_agua(c,470);capitulo(c,5,"La naranja con chaleco salvavidas",t);p=pin(BL);p.setShader(lin(0,470,0,890,(130,205,240),(40,110,180),.9));c.drawRect(skia.Rect.MakeLTRB(500,470,1420,890),p)
        s1=q(1,.05);s2=q(2,.45);pel=1. if t>q(2,.12) else 0.;x=960
        if t<s1:y=250
        elif t<q(2,-.0)-.1:e=t-s1;y=lerp(250,440,min(1,(e/.4)**2)) if e<.4 else 440+40*math.exp(-(e-.4)*1.5)*math.sin((e-.4)*7)
        elif t<s2:y=lerp(440,250,sm(t,q(2)-.1,q(2,.1)))
        elif t<q(3,.0)-.1:e=t-s2;y=lerp(250,470,min(1,(e/.4)**2)) if e<.4 else 470+10*math.sin((e-.4)*5)
        else:e=t-q(3)+.1;y=min(790,470+260*e**1.5)
        if t<t4:naranja_(c,x,y,100,pel);[poli(c,[(x+s*(60+u*40)+300*s*sm(t,q(2,.12),q(2,.35)),y+30+u*60+500*sm(t,q(2,.12),q(2,.4))) for u in(0,.4,.8,1.2)],(255,150,40),ap(t,q(2,.12),q(2,.4)),26) for s in(-1,1)]
        else:
            k=sm(t,t4,t4+.6);naranja_(c,720,440,100,0);naranja_(c,1200,790,100,1);circ(c,960,250,190,(255,150,40),k);circ(c,960,250,166,(255,236,200),k);[circ(c,960+130*(a_-.5)*2*.8,250+130*(b_-.5)*2*.8,9+13*r_,(190,225,250),k*.95) for a_,b_,r_ in np.random.default_rng(5).random((34,3))];linea(c,810,360,745,400,BL,k,4);texto(c,"cáscara: llena de aire",1390,240,42,AM,k*ap(t,t4,q(5)),"Bold")
            b=sm(t,q(5)-.2,q(5,.1));panel(c,1250,110,600,250,b,op=.96);texto(c,"pierde peso",1320,190,34,BL,b,"Bold","l");barra(c,1560,165,250,30,.32*sm(t,q(5,.2),q(5,.4)),CO,b);texto(c,"pierde empuje",1290,290,34,BL,b,"Bold","l");barra(c,1560,265,250,30,.95*sm(t,q(5,.55),q(5,.8)),VE,b)
        poli(c,[(500+i*20,470+4*math.sin(i*.6+t*3)) for i in range(47)],BL,.9,5);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(490,390,1430,905),40,40),pin(BL,.8,10))
        subir(c,"con cáscara: flota",960,180,t,q(1,.45),q(2)-.1,z=56,co=VE);subir(c,"¿flotará mejor?",960,140,t,q(2,.7),q(3)-.1,z=60);subir(c,"¡se hunde!",960,180,t,q(3,.2),t4,z=90,p="ExtraBold",co=CO);return
    agua(m,t,430);c=m.lienzo(.4)
    if t<t8:
        g=1.;u=q(6,.62)
        if t<q(7)-.3:g=sm(t,q(6,.2),q(6,.42))*(1-sm(t,u,q(6,.9)));hun=sm(t,u,q.f[6])
        else:g=1.;hun=1-sm(t,q(7)-.3,q(7,.3))
        x,y=960,430+16+230*hun+(0 if hun>.5 else ola(960,t,0,8));c.save();c.translate(x,y);c.scale(3.1,3.1);c.rotate(4*hun);[c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(*r_),12,12),pin(k_)) for r_,k_ in(((-22,-18,64,20),(226,176,140)),((56,-14,150,12),(226,176,140)),((44,-18,88,18),CO))];bola(c,-46,-8,30,(226,176,140));pa=skia.Path();pa.addArc(skia.Rect.MakeLTRB(-80,-40,-14,24),130,170);c.drawPath(pa,pin((52,36,34)));circ(c,-36,-20,3,(40,30,34));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-40,-50,8,-36),7,7),pin((214,164,128),0));R=5+11*g;[c.drawOval(skia.Rect.MakeLTRB(12-R*1.3,k-R*.55,12+R*1.3,k+R*.55),pin((150,215,250),.95)) for k in(-8,9)];c.restore()
        if hun>.05 and t<q(7)-.3:burb(c,x-150,y-60,t,14,1,3,330)
        subir(c,"pulmones llenos: flotas",960,150,t,q(6,.3),u,z=56,co=VE);subir(c,"vacíos: te hundes",960,150,t,u+.2,q(7)-.2,z=56,co=CO)
        for i,(s,k) in enumerate((("respira hondo",.32),("estira el cuerpo",.45),("no te asustes",.55),("con alguien al lado",.8))):a=sm(t,q(7,k),q(7,k+.07));X=270+i*460;caja(c,X-215,860,430,96,30,(8,24,52),None,.75*a);texto(c,s,X,924,38,VE if i==3 else BL,a,"Bold")
        return
    y=ola(960,t,430,9);persona(c,960,700+y-430,2.5,CI,brazo=.4+.3*math.sin(t*2));[caja(c,960+k,y-10-20,66,170,22,(255,130,50),(210,80,30)) for k in(-76,10)];[caja(c,960-76,y+k,152,14,4,(255,240,200)) for k in(20,80)];[flechav(c,960+k,y+440,y+320,VE,.95,18) for k in(-90,90)];subir(c,"más lugar = más empuje",960,150,t,q(8,.4),q.d-.2,z=62,p="ExtraBold",co=VE)
def moneda(c,x,y,e,ang=0.,a=1.):
    if a<=.004:return
    c.save();c.translate(x,y);c.rotate(math.degrees(ang)*.25);k=abs(math.cos(ang))*.85+.15;c.scale(e,e*k);bola(c,0,0,46,(238,190,80),a);circ(c,0,0,36,(170,120,40),a,4);texto(c,"1",0,20,54,(150,100,30),a,"ExtraBold",sombra=False);c.restore()
def burb(c,x,y,t,n,a,s=1,al=240):
    r=np.random.default_rng(s)
    for i in range(n):u=(t*(.35+.3*r.random())+r.random())%1;circ(c,x+(r.random()-.5)*70+12*math.sin(t*3+i),y-u*al,3+7*r.random(),(220,245,255),a*(1-u)*.8,2.5)
def flechav(c,x,y0,y1,co,a,w=12):flecha(c,x,y0,x,y1,co,a,w)
def pelota(c,x,y,R,rot=0.,a=1.):
    bola(c,x,y,R,(255,110,90),a);c.save();c.translate(x,y);c.rotate(rot);[c.drawArc(skia.Rect.MakeLTRB(-R*k,-R*.98,R*k,R*.98),-90,180*s,False,pin((255,240,220),a*.8,R*.06)) for k in(.35,.8) for s in(-1,1)];c.restore()
def persona_ag(c,x,y,e,co,b=0.):persona(c,x,y,e,co,brazo=b)
def gancho(m,t,q):
    t3=q(3)-.3;niv=430
    if t<t3:
        agua(m,t,niv);c=m.lienzo(.4);z=sm(t,q(1)-.3,q(1,.3));y=ola(1080,t,niv,9);barco(c,1120,y+10,lerp(.0,1.4,z)+.001,1.,1.2*math.sin(t*.8)) if z>0 else None
        s=q(0,.12);e=max(0,t-s);my=lerp(120,ola(420,t,niv,9),min(1,(e/.55)**2)) if e<.55 else min(990,niv+(e-.55)*165);moneda(c,380+(40*math.sin(e*3) if e>.55 and my<985 else 0),my,1.5,e*3.4 if my<985 else 1.2)
        if .55<e<5:burb(c,380,my,t,9,1)
        texto(c,"unos gramos",380,240,44,BL,ap(t,q(0,.4),q(1,.9)),"Bold");texto(c,"200.000 toneladas",1120,820,64,BL,ap(t,q(1,.45),q(2)),"ExtraBold");subir(c,"¿no debería ser al revés?",1120,820,t,q(2,.35),t3,z=66,p="ExtraBold",co=AM)
    elif t<q(4)-.2:bano(m,t,q,ap(t,q(3,.5),q(4)+2),"hace más de 2.000 años")
    else:
        agua(m,t,560);c=m.lienzo(.4);iceb(c,430,ola(430,t,560,9),.62);barco(c,1010,ola(1010,t,560,9)+8,.95,1.,math.sin(t));globo(c,1450,190+16*math.sin(t),.62);nadador(c,1690,ola(1500,t,560,9),1.1,t);titulo(c,t,q.f[4]-.2,"¿Por qué flota","un barco de acero?",104)
def iceb(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);forma(c,[(-230,0),(-150,-90),(-90,-70),(-20,-190),(60,-120),(120,-130),(220,0)],(255,255,255),(200,226,244),a);forma(c,[(-230,0),(220,0),(330,110),(300,270),(190,420),(110,600),(10,690),(-90,590),(-220,430),(-330,250),(-320,100)],(150,210,240),(50,120,180),a*.92);poli(c,[(-20,-190),(0,-80),(40,0)],(190,215,235),a,3);poli(c,[(-90,20),(-40,200),(-110,380)],(110,180,220),a,4);poli(c,[(120,30),(70,240),(120,400)],(110,180,220),a,4);c.restore()
def globo(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);p=skia.Path();p.moveTo(-60,190);p.cubicTo(-90,120,-190,60,-190,-50);p.cubicTo(-190,-160,-100,-220,0,-220);p.cubicTo(100,-220,190,-160,190,-50);p.cubicTo(190,60,90,120,60,190);p.close();c.save();c.clipPath(p,True)
    for i,co in enumerate((CO,AM,(255,240,220),AM,CO)):c.drawRect(skia.Rect.MakeXYWH(-190+i*76,-230,77,440),pin(co,a))
    pp=pin(BL);pp.setShader(lin(-190,0,190,0,(255,255,255),(20,10,40),.0));c.drawRect(skia.Rect.MakeLTRB(60,-230,200,200),pin((40,10,40),.22*a,blur=30));c.restore();[linea(c,s*56,190,s*34,260,(120,90,70),a,4) for s in(-1,1)];caja(c,-42,258,84,60,8,(170,116,70),(110,74,46),a);c.restore()
def nadador(c,x,y,e,t,libro=False):
    c.save();c.translate(x,y+6*math.sin(t*1.6));c.scale(e,e);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-20,-14,130,20),17,17),pin((226,176,140)));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(60,-16,116,22),12,12),pin(CO));bola(c,-46,-14,30,(226,176,140));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(-80,-46,-14,18),150,150);c.drawPath(p,pin((52,36,34)));circ(c,-32,-20,3,(40,30,34))
    if libro:linea(c,0,-6,20,-60,(226,176,140),1,12);forma(c,[(0,-108),(36,-92),(36,-50),(0,-64)],AM,(190,120,50));forma(c,[(36,-92),(72,-108),(72,-64),(36,-50)],(255,240,220),(210,190,160))
    c.restore()
def bano(m,t,q,a_,txt,t0=None,cor=0.):
    m.cielo(0,0,.6,0);c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(120,96,96),(66,50,62)));c.drawRect(skia.Rect.MakeWH(W,H),p);[c.drawLine(0,120*i,W,120*i,pin((90,70,76),.6,3)) for i in range(8)];[c.drawLine(120*i+(60 if j%2 else 0),120*j,120*i+(60 if j%2 else 0),120*j+120,pin((90,70,76),.6,3)) for i in range(17) for j in range(8)];caja(c,-20,900,1960,220,0,(150,120,96),(100,76,64))
    d=sm(t,t0,t0+2.4) if t0 is not None else 1.;niv=lerp(640,560,d)
    c.save();cl=skia.Path();cl.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(520,470,1400,890),120,120));c.clipPath(cl,True);c.drawRect(skia.Rect.MakeLTRB(500,niv,1420,900),pin((80,170,220)));poli(c,[(500+i*20,niv+5*math.sin(i*.6+t*3)) for i in range(48)],BL,.9,5);c.restore()
    py=lerp(330,505,d);c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,W,niv+14));c.translate(860,py);bola(c,0,-90,62,(226,176,140));forma(c,[(-56,-80),(-44,0),(0,46),(44,0),(56,-80),(0,-52)],(236,236,240),(190,190,204));circ(c,-20,-98,5,(40,30,34));circ(c,20,-98,5,(40,30,34));forma(c,[(-90,120),(-76,-10),(-30,-24),(30,-24),(76,-10),(90,120)],(226,176,140),(200,150,120));c.restore()
    c.save();c.clipPath(cl,True);c.drawRect(skia.Rect.MakeLTRB(500,niv,1420,900),pin((60,150,210),.55));c.restore();rr=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(500,470,1420,900),130,130);c.drawRRect(rr,pin((240,240,246),1,26));caja(c,470,452,980,40,20,(250,250,255),(200,204,220));[caja(c,x,890,50,50,12,(230,190,110),(160,120,60)) for x in(640,1230)]
    if t0 is not None and t>t0+1.2:
        for s in(500,1420):
            for i in range(9):u=(t*1.1+i/9)%1;circ(c,s+(-1 if s<900 else 1)*(14+30*u),470+u*430,9,(150,215,250),(1-u*.4)*ap(t,t0+1.2,t0+4.5))
    subir(c,txt,960,180,t,t-2 if a_>=1 else t-a_,1e9,z=60,p="Bold",co=AM) if False else texto(c,txt,960,120,60,AM,a_,"Bold");return c
def empuje(m,t,q):
    t3=q(3)-.35;t6=q(6)-.35;niv=400
    if t<t3:
        agua(m,t,niv);c=m.lienzo(.4);capitulo(c,1,"El agua también empuja",t);h=sm(t,q(0,.35),q(0,.75));s=q(1,.62);e=t-s;ys=ola(960,t,niv,9)
        if e<0:y=lerp(ys-60,760,h)+5*math.sin(t*14)*h
        else:
            v=760-e*1500;y=v if e<.25 else (760-375)-(900*(e-.25)-1000*(e-.25)**2);
            if e>1.0:y=ys-50+40*math.exp(-(e-1)*1.6)*math.sin((e-1)*7)
        pelota(c,960,y,110,20*math.sin(t))
        if h>.5 and e<0:[linea(c,x,y-150-40,x,y-100,(226,176,140),1,44) for x in(900,1020)];[linea(c,x,-20,x,y-150,CI,1,50) for x in(900,1020)]
        f=ap(t,q(1,.0),s)+ap(t,q(2,.0),t3);flechav(c,960,min(1040,y+290),y+140,VE,f,20);flechav(c,820,min(1020,y+240),y+120,VE,f*.8,13);flechav(c,1100,min(1020,y+240),y+120,VE,f*.8,13);subir(c,"¿por qué hacia arriba?",960,150,t,q(2,.6),t3,z=62,p="ExtraBold",co=AM);return
    if t<t6:
        agua(m,t,220);c=m.lienzo(.4);y=570;b=sm(t,q(4)-.2,q(4,.2))
        for i in range(6):
            Y=300+i*130;a=ap(t,q(3,.1)+i*.18,q(4)+.2);L=30+i*34
            for s in(-1,1):flecha(c,960+s*(130+L+30),Y,960+s*130,Y,CI,a,8+i*1.3)
        texto(c,"poca presión",1520,310,42,BL,ap(t,q(3,.2),q(4)),"Bold");texto(c,"mucha presión",1520,960,52,BL,ap(t,q(3,.5),q(4)),"ExtraBold");persona(c,960,840,2.0,AM) if b<.02 else None
        if b>0:
            caja(c,960-170,y-170,340,340,20,(236,130,100),(170,70,60),b);k=sm(t,q(4,.2),q(4,.5))
            for x in(-110,0,110):flechav(c,960+x,y-290+30,y-185,CI,b*k,9);flechav(c,960+x,y+185+190,y+185,CI,b*k,20)
            texto(c,"empuja poco",1370,y-215,44,BL,b*k,"Bold");texto(c,"empuja más",1370,y+300,56,BL,b*k,"ExtraBold");z=sm(t,q(5,.05),q(5,.35));flechav(c,480,y+230,y-230,VE,z,34);texto(c,"EMPUJE",480,y+310,64,VE,sm(t,q(5,.45),q(5,.6)),"ExtraBold")
        return
    agua(m,t,560);c=m.lienzo(.4);y=ola(960,t,560,9);persona(c,900,900,2.3,CI,brazo=1.);c.save();c.translate(1065,y-60+8*math.sin(t*2));c.rotate(-86);persona(c,0,160,1.6,AM);c.restore();subir(c,"en el agua, todo pesa menos",960,150,t,q(6,.2),q.d-.2,z=58,p="Bold")
def arquimedes(m,t,q):
    t2=q(2)-.35;t4=q(4)-.35
    if t<t2:c=bano(m,t,q,ap(t,q(0,.35),q(1)),"Arquímedes de Siracusa",q(1,.1));capitulo(c,2,"La bañera más famosa",t);subir(c,"su cuerpo corre el agua de lugar",960,200,t,q(1,.55),t2,z=54,p="Bold",co=CI);return
    if t<t4:
        paisaje(m,t,dia=1,nubes=.5,monte=.8,sol=(1.5,.84));c=m.lienzo(.35);x=lerp(-200,1500,sm(t,t2,q(3,.8))) if False else -200+(t-t2)*190
        for i,(X,w,h) in enumerate(((120,260,300),(470,220,380),(1240,280,330),(1600,240,400))):caja(c,X,900-h,w,h,4,(236,216,184),(196,168,134));forma(c,[(X-20,900-h),(X+w/2,820-h-10),(X+w+20,900-h)],(206,110,76),(150,70,50));[caja(c,X+30+j*80,900-h+60,34,60,4,(90,70,70)) for j in range(int(w/90))]
        x=min(1100,x) if t<q(3) else 1100+(t-q(3))*0;c.save();c.translate(x,985+(-abs(math.sin(t*9))*22 if x<1100 else 0));persona(c,0,0,1.6,(226,176,140),brazo=1.);caja(c,-52,-108,104,62,18,(250,250,255),(200,205,220));c.restore();a=ap(t,q(2,.55),t4);globo_dialogo(c,x+30,560,"¡EUREKA!",a);subir(c,"«lo encontré»",960,150,t,q(2,.75),q(3),z=56,p="Bold");subir(c,"¿leyenda? quizás. la idea, no",960,150,t,q(3,.2),t4,z=54,p="Bold");return
    agua(m,t,430);c=m.lienzo(.4);y0=ola(620,t,430,9);hun=sm(t,q(6,.05),q(6,.9));k=sm(t,q(4,.05),q(4,.3));obj=(236,130,100);dy=0 if hun<=0 else 430*hun;y=430-60+dy;caja(c,480,y,280,240,18,obj if hun<=0 else (120,120,140),(170,70,60) if hun<=0 else (60,60,80));
    ag=lerp(1,.45,sm(t,q(6)-.3,q(6,.05)));caja(c,1120,560-(0),280,int(180*1),14,(90,190,240),(40,110,190),k*.92);[linea(c,1120,560,1400,560,BL,k,4)]
    texto(c,"tú",620,y+140,60,BL,1,"ExtraBold");texto(c,"agua apartada",1260,665,36,BL,k,"Bold");p=c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(476,440,764,620),14,14),pin(CI,k*(1-hun),5,0));flecha(c,790,650,1090,650,BL,k*.8,6)
    b=ap(t,q(4,.45),q.d);f=1.;flechav(c,620,y+250+190*ag,y+255,VE,b,26);texto(c,"empuje",800,y+390,46,VE,b,"ExtraBold");w=sm(t,q(5,.45),q(5,.6));flechav(c,620,y-190,y-10,CO,w,26);texto(c,"peso",500,y-90,46,CO,w,"ExtraBold")
    subir(c,"empuje = peso del agua que apartas",960,110,t,q(4,.45),q(5,.35),z=60,p="ExtraBold",co=VE);subir(c,"agua apartada pesa como tú: FLOTAS",960,110,t,q(5,.45),q(6),z=56,p="ExtraBold",co=VE);subir(c,"pesa menos que tú: TE HUNDES",960,110,t,q(6,.1),q.d-.2,z=56,p="ExtraBold",co=CO)
def globo_dialogo(c,x,y,s,a):
    if a<=.004:return
    w=fuente(64,"ExtraBold").measureText(s)+70;forma(c,[(x-20,y+40),(x+30,y+40),(x-10,y+100)],BL,None,a);caja(c,x-w/2,y-60,w,110,40,BL,None,a);texto(c,s,x,y+18,64,(200,70,50),a,"ExtraBold",sombra=False)
def cuenco(c,x,y,k,co=(150,160,185),a=1.,e=1.):
    """Bloque (k=0) que se aplana hasta ser cuenco (k=1). y = borde superior."""
    c.save();c.translate(x,y);c.scale(e,e);A=lerp(95,300,k);h=lerp(170,170,k);g=lerp(170,26,k);P=[]
    for i in range(31):u=i/30*2-1;P.append((A*u,h*(1-abs(u)**lerp(16,3.2,k))))
    Q_=[(A*(1-2*i/30)*(1-lerp(0,.085,k)),(h-g)*(1-abs(1-2*i/30)**3.2) if k>0 else 0) for i in range(31)];forma(c,Q_,(214,232,244),(170,205,228),a*max(0,min(1,k*2-1)));forma(c,P+Q_,tuple(min(255,v*1.25) for v in co),tuple(v*.55 for v in co),a);c.restore()
def cuencos(m,t,q):
    t2=q(2)-.35;t5=q(5)-.35;t7=q(7)-.35;niv=430
    if t<t2:
        agua(m,t,niv);c=m.lienzo(.4);capitulo(c,3,"El secreto está en la forma",t);k=sm(t,q(1,.0),q.f[1]);y=520+430*k;moneda(c,700,y,2.3,.3 if k<1 else 1.2);a=sm(t,q(0,.35),q(0,.5));flechav(c,700,y+190,y+130,VE,a,18);flechav(c,700,y-330 if k<.3 else y-330,y-125,CO,a,26);texto(c,"empuje",870,y+190,40,VE,a,"Bold");texto(c,"peso",800,y-230,48,CO,a,"ExtraBold")
        b=sm(t,q(0,.6),q(0,.75));panel(c,1180,480,560,330,b,op=.9);texto(c,"moneda: 8",1460,575,48,AM,b,"ExtraBold");barra(c,1240,600,440,34,1,AM,b);texto(c,"agua apartada: 1",1460,705,44,CI,b,"ExtraBold");barra(c,1240,730,440,34,.125,CI,b);return
    if t<t5:
        agua(m,t,niv);k=sm(t,q(2,.35),q(3,.0));c=m.lienzo(.4);f=sm(t,q(3,.55),q(4,.3));yb=ola(960,t,niv,9)
        y=lerp(170,yb-52,f);cuenco(c,960,y,k,e=1.25);texto(c,"mismo acero, mismo peso",960,960,54,BL,ap(t,q(3,.05),q(4)),"Bold")
        a=ap(t,q(3,.6),t5)
        if f>.9:cuenco(c,960,y,k,e=1.25);[flechav(c,960+x,yb+330,yb+190,VE,a,18) for x in(-180,0,180)]
        subir(c,"¡flota!",960,150,t,q(4,.1),t5,z=130,p="ExtraBold",co=VE);
        for i in range(8):z=i*pi/4+t;circ(c,960+0,300,0,AM,0)
        if t<q(3):
            u=ap(t,q(2,.3),q(3),.3);[flechav(c,960+x,60,150,AM,u*(.5+.5*math.sin(t*8)),14) for x in(-60,60)]
        return
    if t<t7:
        agua(m,t,niv);c=m.lienzo(.4);yb=ola(960,t,niv,6);h=lerp(-150,30,sm(t,q(6,.05),q(6,.7)));h=-150 if t<q(6) else h;h=30 if t<q(6)-.2 else h;barco(c,960,yb+h*1.0,2.0,corte=ap(t,q(5,.3),q(6)-.1));texto(c,"casi todo es aire",960,900,58,BL,ap(t,q(5,.55),q(6)-.1),"ExtraBold");s=sm(t,q(6,.05),q(6,.7)) if t>q(6)-.2 else 0
        if t>q(6)-.2:[flechav(c,960+x,yb+260+190*max(.1,s),yb+255,VE,.95,18) for x in(-300,0,300)]
        subir(c,"agua apartada = peso del barco",960,1000,t,q(6,.6),t7,z=54,p="ExtraBold",co=VE);return
    m.cielo(0,0,.6,0);c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(250,206,150),(236,150,120)));c.drawRect(skia.Rect.MakeWH(W,H),p);caja(c,-20,860,1960,260,0,(170,116,80),(120,78,56));caja(c,360,430,1200,440,30,(120,200,240),(50,130,200),.85);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(350,330,1570,875),36,36),pin(BL,.8,9));a=sm(t,q(7,.3),q(7,.55));bola(c,680,lerp(250,815,a**1.5),54,(170,90,220));b=sm(t,q(7,.6),q(7,.8));cuenco(c,1240,lerp(200,400,b)+4*math.sin(t*2.5),1,(170,90,220),1,.62);texto(c,"bolita",680,960,48,BL,1,"Bold");texto(c,"bote",1240,960,48,BL,1,"Bold");marca_(c,840,810,0,sm(t,q(7,.52),q(7,.6)));marca_(c,1500,400,1,sm(t,q(7,.85),q(7,.93)));texto(c,"Haz la prueba con plastilina",960,170,60,(120,50,60),1,"ExtraBold",sombra=False)
def marca_(c,x,y,ok,a):
    if a<=.004:return
    circ(c,x,y,46,VE if ok else CO,a)
    if ok:poli(c,[(x-20,y+2),(x-6,y+18),(x+22,y-16)],(8,30,20),a,11)
    else:[linea(c,x-17,y-17*s,x+17,y+17*s,(40,8,8),a,11) for s in(-1,1)]
def barcos(m,t,q):
    t1=q(1)-.35;t3=q(3)-.35;t5=q(5)-.35;niv=430
    if t<t1:
        agua(m,t,niv);c=m.lienzo(.4);capitulo(c,4,"Cuánto puede cargar un barco",t);n=int(6*sm(t,q(0,.1),q(0,.6)));yb=ola(960,t,niv,7);h=lerp(-10,66,sm(t,q(0,.12),q(0,.75)));barco(c,960,yb+h,1.75,1.,math.sin(t*.8))
        for i in range(3):u=max(0,min(1,(t-q(0,.1)-i*1.1)/1.0));x=760+i*150;y=lerp(-80,yb+h-250,u**2);caja(c,x-60,y,120,70,4,(CO,VE,AM)[i],None,1 if u<1 else ap(t,0,q(0,.8)));linea(c,x,-20,x,y,(60,70,90),1 if u<1 else 0,4)
        [flechav(c,960+x,yb+h+210+110+h,yb+h+215,VE,sm(t,q(0,.5),q(0,.7)),16) for x in(-280,0,280)];return
    if t<t3:
        agua(m,t,560);c=m.lienzo(.4);caja(c,-20,120,1960,980,0,(150,60,60),(96,34,40),1) if False else None;yb=560;d=lerp(0,160,sm(t,q(2,.35),q(2,.8)));forma(c,[(160,150+d),(1960,150+d),(1960,900+d),(420,900+d)],(70,84,120),(36,42,66));forma(c,[(330,650+d),(1960,650+d),(1960,900+d),(420,900+d)],(190,66,60),(120,34,36));[circ(c,520+i*130,240+d,16,(20,24,40)) for i in range(11)]
        x,y=980,480+d;circ(c,x,y+80,96,BL,1,13);linea(c,x-150,y+80,x+150,y+80,BL,1,13);linea(c,x+230,y-40,x+230,y+180,BL,1,10);[linea(c,x+230,y+k,x+310,y+k,BL,1,9) for k in(-40,10,60,120,180)]
        ag=skia.Path();P=[(i*20,yb+6*math.sin(i*.33+t*1.8)) for i in range(98)];forma(c,P+[(1960,1100),(0,1100)],(50,140,200),(8,40,84),.62);poli(c,P,(220,245,255),.8,5);subir(c,"línea de carga",600,420+d,t,q(1,.45),q(2),z=60,p="ExtraBold",co=AM);subir(c,"demasiada carga",960,110,t,q(2,.4),t3,z=64,p="ExtraBold",co=CO);return
    if t<t5:
        agua(m,t,niv);c=m.lienzo(.4);k=sm(t,q(3,.55),q(4,.95));yb=ola(960,t,niv,7);y=yb+30+430*k**1.6;barco(c,960,y,1.6,1.,12*k,corte=1.);c.save();c.translate(960,y);c.rotate(12*k);c.scale(1.6,1.6);L=lerp(0,150,sm(t,q(3,.55),q(4,.5)));cl=skia.Path();cl.addPoly([skia.Point(-300,-100),skia.Point(300,-100),skia.Point(262,76),skia.Point(-254,76)],True);c.clipPath(cl,True);c.rotate(-12*k);c.drawRect(skia.Rect.MakeLTRB(-420,80-L,420,200),pin((60,160,220),.85));c.restore();circ(c,740,y+70,34,(10,20,40),sm(t,q(3,.1),q(3,.2)));circ(c,740,y+70,34,CO,sm(t,q(3,.1),q(3,.2)),6,10)
        for i in range(7):u=(t*1.6+i/7)%1;circ(c,640+100*u,y+70+10*math.sin(i*2),9,(190,235,255),ap(t,q(3,.4),t5)*math.sin(pi*u))
        burb(c,960,y-60,t,26,k,3,420);subir(c,"entra agua, sale aire",960,130,t,q(3,.6),q(4),z=60,p="Bold");subir(c,"ya no es un cuenco",960,130,t,q(4,.3),t5,z=60,p="Bold",co=CO);return
    agua(m,t,170);c=m.lienzo(.4);f=sm(t,q(5,.4),q(5,1))*(1-sm(t,q(6,.15),q(6,.75)));y=lerp(400,760,f)+6*math.sin(t);x=960
    c.save();c.translate(x,y);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-430,-120,430,120),120,120),pin((226,190,80)));c.save();rr=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-410,-100,410,100),100,100);c.clipRRect(rr,True);c.drawRect(skia.Rect.MakeWH(W,H),pin((28,40,66)));c.drawRect(skia.Rect.MakeLTRB(-430,-120,430,120),pin((28,40,66)))
    for s in(-1,1):X0,X1=(-410,-190) if s<0 else (190,410);c.drawRect(skia.Rect.MakeLTRB(X0,-100,X1,100),pin((60,76,110)));c.drawRect(skia.Rect.MakeLTRB(X0,100-200*f,X1,100),pin((70,170,230)))
    c.drawRect(skia.Rect.MakeLTRB(-186,-100,186,100),pin((250,226,170)));[persona(c,k*90,92,.62,(CI,CO,VE)[k+1]) for k in(-1,0,1)];c.restore();caja(c,-70,-210,150,96,18,(226,190,80),(180,140,50));linea(c,20,-205,20,-290,(180,186,200),1,10);linea(c,20,-290,64,-290,(180,186,200),1,10);z=t*14;[linea(c,440,0,480,60*math.sin(z+k*pi),(190,196,210),1,12) for k in(0,1)];c.restore();burb(c,x-300,y-110,t,12,ap(t,q(6,.05),q.d)*.9,2,260);burb(c,x+300,y-110,t,12,ap(t,q(6,.05),q.d)*.9,5,260)
    texto(c,"tanque",x-300,y+190,38,BL,1,"Bold");texto(c,"tanque",x+300,y+190,38,BL,1,"Bold");flechav(c,1560,540,740,CO,ap(t,q(5,.4),q(6)),24);flechav(c,1560,740,540,VE,ap(t,q(6,.1),q.d),24);subir(c,"tanques con agua: baja",960,105,t,q(5,.45),q(6),z=54,p="Bold",co=(220,240,255));subir(c,"tanques con aire: sube",960,105,t,q(6,.15),q.d-.2,z=54,p="Bold",co=VE)
def mas(m,t,q):
    t1=q(1)-.35;t3=q(3)-.35;t4=q(4)-.35;t5=q(5)-.35;t6=q(6)-.35
    if t<t1:agua(m,t,560);c=m.lienzo(.4);capitulo(c,6,"No solo los barcos",t);iceb(c,430,ola(430,t,560,9),.62);barco(c,1010,ola(1010,t,560,9)+8,.95,1.,math.sin(t));globo(c,1450,190+16*math.sin(t),.62);nadador(c,1690,ola(1500,t,560,9),1.1,t);return
    if t<t3:
        agua(m,t,330);c=m.lienzo(.4);iceb(c,960,ola(960,t,330,8),1.0);a=ap(t,q(1,.2),q(2)-.1);panel(c,1380,480,460,360,a,op=.92);caja(c,1440,620,130,130,8,(70,160,230),(40,100,180),a);caja(c,1650,608,142,142,8,(220,240,255),(160,200,230),a);texto(c,"agua",1505,800,34,BL,a,"Bold");texto(c,"hielo",1721,800,34,BL,a,"Bold");texto(c,"se expande 9 %",1610,560,36,AM,a,"Bold");b=sm(t,q(2,.35),q(2,.5));e=sm(t,q(2,.65),q(2,.8));texto(c,"10 %",520,270,64,BL,b,"ExtraBold");texto(c,"90 %",430,720,110,CI,e,"ExtraBold");texto(c,"bajo el agua",430,775,38,BL,e,"Bold");return
    if t<t4:
        agua(m,t,330,1.);c=m.lienzo(.4);k=1;caja(c,-20,300,1960,74,6,(236,246,255),(170,210,236),k);[circ(c,(i*173)%1920,470+(i*97)%420+10*math.sin(t+i),0,BL,0) for i in range(3)];[pez(c,(300+i*330+t*(60+14*i))%2200-140,520+90*(i%3)+12*math.sin(t*2+i),1.,t,(AM,CO,CI,VE,AM)[i]) for i in range(5)] ;nieve(c,t);texto(c,"hielo",960,352,38,(40,90,140),1,"Bold",sombra=False);subir(c,"el hielo arriba protege a los de abajo",960,980,t,q(3,.35),t4,z=52,p="Bold");return
    if t<t5:agua(m,t,520);c=m.lienzo(.4);nadador(c,900,ola(900,t,520,9)-10,2.8,t,True);r=np.random.default_rng(3);[caja(c,r.random()*W,600+r.random()*440,12,12,2,BL,None,.35+.3*math.sin(t*2+i)) for i in range(60)];[flechav(c,900+x,770,650,VE,.95,16) for x in(-90,90,250)];subir(c,"mar Muerto: mucha sal, mucho empuje",960,140,t,q(4,.3),t5,z=54,p="Bold");return
    if t<t6:
        agua(m,t,120);c=m.lienzo(.4);u=math.sin((t-t5)*1.0);y=560-170*u;R=lerp(34,74,.5+.5*math.cos((t-t5)*1.0));c.save();c.translate(960,y);f=skia.Path();f.moveTo(-330,0);f.cubicTo(-200,-190,140,-190,260,-20);f.lineTo(400,-120);f.lineTo(370,0);f.lineTo(400,120);f.lineTo(260,20);f.cubicTo(140,190,-200,190,-330,0);p=pin(AM);p.setShader(lin(0,-170,0,170,(255,196,100),(220,110,60)));c.drawPath(f,p);circ(c,-220,-36,20,BL);circ(c,-226,-36,10,(20,20,30));c.drawOval(skia.Rect.MakeLTRB(-R*1.9,-20-R,R*1.9,-20+R),pin((225,245,255),.9));c.drawOval(skia.Rect.MakeLTRB(-R*1.9,-20-R,R*1.9,-20+R),pin((90,150,200),1,5));c.restore();texto(c,"bolsita de gas",960,1000,54,BL,1,"Bold");flechav(c,1560,y+90,y-90,VE,max(0,math.cos(t-t5)),20);flechav(c,1560,y-90,y+90,CO,max(0,-math.cos(t-t5)),20);return
    paisaje(m,t,dia=1,nubes=.7,monte=.9,sol=(1.55,.84));c=m.lienzo(.35);y=430+20*math.sin(t*.8);k=sm(t,q(7)-.2,q(7,.2));globo(c,1330,lerp(560,280,(t-t6)/(q.d-t6)),.45);globo(c,820,y,1.35);[flechav(c,820+x,y+590,y+470,VE,ap(t,q(6,.2),q.d),16) for x in(-70,70)]
    if k>0:[circ(c,820+(r1-.5)*300,y-40+(r2-.5)*260+8*math.sin(t*3+i),8,(255,120,60),k*.9,glow=8) for i,(r1,r2) in enumerate(np.random.default_rng(4).random((16,2)))];[circ(c,300+(r1)*1300,y-240+(r2)*600+6*math.sin(t*2+i),8,(60,120,220),k*.9) for i,(r1,r2) in enumerate(np.random.default_rng(5).random((90,2))) if abs(300+r1*1300-820)>280];panel(c,1390,560,470,180,k,op=.9);texto(c,"adentro: caliente, liviano",1625,635,32,(255,150,100),k,"Bold");texto(c,"afuera: frío, pesado",1625,695,32,(130,190,255),k,"Bold")
    subir(c,"el aire también empuja",960,1010,t,q(6,.1),q(7),z=54,p="Bold")
def nieve(c,t):
    r=np.random.default_rng(6)
    for i in range(70):circ(c,(r.random()*W+40*math.sin(t+i))%W,(r.random()*300+t*50*(1+r.random()))%296,3.5,BL,.9)
def cierre(m,t,q):
    paisaje(m,t,ocaso=1,nubes=.5,mar=1,monte=0,hor=.36,sol=(1.45,.42));c=m.lienzo(.4);barco(c,1500,760+5*math.sin(t),1.0,1.,.8*math.sin(t*.8)) if t<q(5)-.3 else None;cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    agua(m,3,560);c=m.lienzo(.4);barco(c,1270,560,2.0,1.,-2);moneda(c,420,880,2.6,.3);burb(c,420,820,3,12,1,2,260);return c
# --- ampliación
def _corona(c,x,y,e,a=1.,co=(255,206,80)):
    c.save();c.translate(x,y);c.scale(e,e);forma(c,[(-90,40),(-104,-60),(-52,-14),(0,-86),(52,-14),(104,-60),(90,40)],co,tuple(k*.62 for k in co),a);caja(c,-92,30,184,30,8,co,tuple(k*.55 for k in co),a);[circ(c,x_,y_,10,CO if i==1 else CI,a,glow=6) for i,(x_,y_) in enumerate(((-104,-66),(0,-94),(104,-66)))];[circ(c,i*44,45,8,(CO,CI,VE)[i+1],a) for i in(-1,0,1)];c.restore()
def _lingote(c,x,y,e,a=1.):forma(c,[(x-70*e,y+36*e),(x-48*e,y-36*e),(x+48*e,y-36*e),(x+70*e,y+36*e)],(255,214,90),(190,130,30),a);texto(c,"ORO",x,y+14*e,34*e,(110,70,10),a,"ExtraBold",sombra=False)
def _ladron(c,x,y,e,a=1.):persona(c,x,y,e,(70,70,90),a);caja(c,x-28*e,y-178*e,56*e,18*e,6*e,(20,20,26),None,a);[circ(c,x+s*11*e,y-169*e,4*e,BL,a) for s in(-1,1)]
def _balanza(c,x,y,an,L,a=1.):
    linea(c,x,y,x,y-90,GR,a,10);A_=math.radians(an);P=[(x+s*L*math.cos(A_),y+s*L*math.sin(A_)) for s in(-1,1)];linea(c,*P[0],*P[1],(226,190,110),a,14);circ(c,x,y,18,AM,a);return P
def corona(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3;t7=q(7)-.3
    if t<t2:
        c=fondo(m,t,(96,56,60),(30,14,28),50,AM);caja(c,-10,880,1940,210,0,(120,70,70),(60,34,44));[caja(c,x,120,70,760,10,(190,170,150),(110,92,90)) for x in(180,1670)];caja(c,430,520,260,400,24,(150,40,60),(80,16,34));caja(c,450,860,220,50,8,AM,(150,100,40));persona(c,560,900,1.9,(150,70,160),brazo=.6*R(1,.0,1,.2));_corona(c,560,552,.62);_corona(c,960,560+12*math.sin(t*1.6),1.5,A(1,.02));circ(c,960,560,210,AM,.12*A(1,.02),glow=60);a=A(1,.45);_ladron(c,1400,900,1.9,a);_lingote(c,1530,820,.8,A(1,.7));rot(c,"¿oro puro... o mezclado con plata?",960,200,A(1,.4),54,AM);rot(c,"un crimen",960,200,A(0,.6,1,.1),72,CO,"ExtraBold")
    elif t<t3:
        c=fondo(m,t,(70,56,90),(18,12,34),50,AM);_corona(c,960,500+12*math.sin(t*1.6),2.1);a=A(2,.15);c.save();c.translate(1330,470);c.rotate(-30+20*math.sin(t*5));caja(c,-14,-20,28,240,10,(150,100,60),(90,56,36),a);caja(c,-80,-80,160,80,14,GR,(110,116,136),a);c.restore();k=A(2,.4);linea(c,1180,300,1480,620,CO,k,18,10);linea(c,1480,300,1180,620,CO,k,18,10);rot(c,"sin romperla",960,880,k,64,CO);rot(c,"¿cómo lo harías tú?",960,1000,A(2,.65),52)
    elif t<t4:
        c=fondo(m,t,(40,56,96));[panel(c,x,230,620,620,A(3,w)) for x,w in((250,.0),(1050,.45))];_lingote(c,560,480,1.7,A(3,.05));k=A(3,.45);_corona(c,1360,500,1.55,k,(226,216,170));rot(c,"oro: más compacto",560,760,A(3,.12),44,AM);rot(c,"con plata: más grande",1360,760,k,44,GR);rot(c,"mismo peso",960,1000,A(3,.6),56,CI)
    elif t<t6:
        w=t>=q(5,.32);k=R(5,.55,5,.8);c=fondo(m,t,(40,56,96));an=9*k+.8*math.sin(t*1.7);P=_balanza(c,960,300,an,480);n=R(5,.3,5,.5);dy=n*0;f=570-150*n
        for (x,y),s in zip(P,(0,1)):
            linea(c,x,y,x,y+290,BL,1,4);_lingote(c,x,y+330,1.15) if s else _corona(c,x,y+330,.95,1,(236,220,150))
        for s in(-1,1):
            X=960+s*480;y0=lerp(958,520,n);p=pin(BL);p.setShader(lin(0,y0,0,960,(90,190,240),(20,80,150),.62));c.drawRect(skia.Rect.MakeLTRB(X-230,y0,X+230,960),p);poli(c,[(X-230+i*23,y0+5*math.sin(i+t*3)) for i in range(21)],BL,.9,5);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X-234,470,X+234,964),20,20),pin(BL,.6,6))
        b=A(5,.45)
        flecha(c,P[0][0]-150,880,P[0][0]-150,640,CI,b,14);flecha(c,P[1][0]+150,880,P[1][0]+150,760,CI,b,14);rot(c,"en el aire: parejas",960,150,A(4,.6,5,.3),58,AM);rot(c,"en el agua: ¡se inclina!",960,150,A(5,.62),66,CO,"ExtraBold")
    elif t<t7:
        c=fondo(m,t,(40,40,70),(10,10,24),40,AM);_ladron(c,960,930,2.5);[linea(c,x,170,x,980,GR,A(6,.1),16) for x in range(660,1300,90)];rot(c,"caso resuelto",960,150,A(6,.05),84,VE,"ExtraBold")
    else:
        c=fondo(m,t,(40,90,120))
        for i,(x,s,co) in enumerate(((560,"fresco: se hunde",VE),(1360,"viejo: flota",CO))):
            a=A(7,.4+.2*i);k=sm(t,q(7,.5+.2*i),q(7,.65+.2*i));p=pin(BL);p.setShader(lin(0,380,0,860,(120,206,240),(40,120,190),.7*a));c.drawRect(skia.Rect.MakeLTRB(x-190,380,x+190,860),p);y=lerp(330,800,k) if i==0 else lerp(330,392+7*math.sin(t*2),k);c.save();c.translate(x,y);c.rotate(8 if i==0 else -14);c.drawOval(skia.Rect.MakeLTRB(-50,-66,50,58),pin((244,220,190),a));c.drawOval(skia.Rect.MakeLTRB(-30,-50,2,-4),pin(BL,.5*a));c.restore();c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-196,290,x+196,866),24,24),pin(BL,.8*a,8));rot(c,s,x,980,a,54,co)
def _titanic(c,x,y,e,rot_,k,t,n=0,a=1.):
    """Barco largo en corte con 16 compartimentos; k = cuántos inundados (0..16)."""
    c.save();c.translate(x,y);c.rotate(rot_);c.scale(e,e);forma(c,[(-800,-90),(800,-90),(770,110),(-740,110)],(52,56,72),(26,28,40),a);caja(c,-640,-150,1240,64,6,(240,238,230),(170,166,160),a);[caja(c,-600+i*40,-128,18,18,9,(80,120,160),None,a) for i in range(30)];[(forma(c,[(z-34,-150),(z-22,-300),(z+34,-300),(z+34,-150)],(226,150,70),(150,84,40),a),caja(c,z-24,-306,60,36,4,(26,26,34),None,a)) for z in(-420,-160,100,360)];[linea(c,z,-150,z,-400,GR,a,5) for z in(-690,650)]
    for i in range(16):
        x0=-730+i*92;caja(c,x0,-70,84,160,4,(18,24,44),None,a);f=max(0,min(1,k-i))
        if f>0:caja(c,x0,90-160*f,84,160*f,2,(70,170,230),(30,90,170),a)
        linea(c,x0-4,-56,x0-4,92,GR,a,6)
    c.restore()
def titanic(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3;t6=q(6)-.3;t7=q(7)-.3
    if t<t5:
        k=0
        if q(2)-.2<t<t3:k=4*R(2,.05,2,.6)
        elif t>=t3:k=5*R(3,.45,4,.4)
        agua(m,t,560,7,.35);c=m.lienzo(.4);velo(c,.25,(0,4,30));_titanic(c,960,520+k*5,1.08,-k*.55,k,t);x=lerp(-500,-10,R(3,.0,3,.4)) if t>t3 else -500;iceb_=ruta([(x,560),(x+60,400),(x+130,330),(x+210,420),(x+260,560),(x+300,760),(x+140,960),(x-60,840),(x,560)]);relleno(c,iceb_,(246,252,255),(120,180,220),.96,330,960) if t>t3 else None
        p=pin(BL);p.setShader(lin(0,560,0,H,(20,100,170),(4,20,60),.35));c.drawRect(skia.Rect.MakeLTRB(0,560,W,H),p)
        dato(c,"16 compartimentos","separados por paredes de acero",960,850,A(1,.3,2),84,AM);rot(c,"hasta 4 inundados: flota",960,880,A(2,.15,3),58,VE);rot(c,"5 inundados: demasiados",960,900,A(3,.5,4),58,CO);rot(c,"las paredes no llegaban al techo",960,900,A(4,.3),56,CO);rot(c,"RMS Titanic, 1912",960,860,A(0,.15,1),58,AM)
    elif t<t6:
        c=fondo(m,t,(40,90,130));k=R(5,.1,5,.95)*6;caja(c,420,60,46,170,12,GR,(110,116,136));caja(c,300,60,166,46,16,GR,(110,116,136));linea(c,443,230,443,470,(130,210,250),.85,26,6);c.save();c.translate(960,560);c.rotate(8);caja(c,-640,-70,1280,210,24,(214,226,244),(130,150,180))
        for i in range(6):x=-600+i*204;f=max(0,min(1,k-i));caja(c,x,-50,180,164,14,(70,90,130));caja(c,x,114-150*f,180,150*f,12,(110,200,250),(50,130,210)) if f>.02 else None;(poli(c,[(x+170,-44),(x+196,-60),(x+216,-30)],(130,210,250),1,14) if f>=1 and i<5 else None)
        c.restore();rot(c,"se llena uno... y pasa al siguiente",960,940,A(5,.4),56,CI)
    elif t<t7:
        k=R(6,.0,6,.95);agua(m,t,520,8,.25);c=m.lienzo(.4);velo(c,.3,(0,4,30));_titanic(c,960+90*k,500+620*k**1.6,.92,-8-34*k,5+9*k,t);p=pin(BL);p.setShader(lin(0,520,0,H,(20,90,160),(2,14,50),.45));c.drawRect(skia.Rect.MakeLTRB(0,520,W,H),p);dato(c,"2 h 40 min","",1560,250,A(6,.05),100,CO);r=np.random.default_rng(3);[circ(c,700+500*r.random(),1080-((t*(90+80*r.random())+900*r.random())%560),4+8*r.random(),BL,.4*k) for i in range(60)]
    else:
        paisaje(m,t,dia=1,nubes=.5,mar=1,monte=0,hor=.42,sol=(1.3,.84));c=m.lienzo(.4);barco(c,960,720+5*math.sin(t),1.7,1,.8*math.sin(t*.9));[(caja(c,590+i*160,700+5*math.sin(t),120,34,16,NA,(190,90,30),A(7,.4)),linea(c,596+i*160,702+5*math.sin(t),704+i*160,702+5*math.sin(t),BL,A(7,.4),5)) for i in range(4)];rot(c,"un lugar en los botes para cada persona",960,250,A(7,.45),54,AM)
def lava(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t5=q(5)-.3;t6=q(6)-.3
    if t<t2:
        c=fondo(m,t,(60,66,86),(14,16,28),40,GR);k=t>=t1;co=((210,214,226),(96,100,120)) if k else ((110,200,240),(30,100,180));p=pin(BL);p.setShader(lin(0,520,0,960,*co));c.drawPath(ruta([(420,520+4*math.sin(t*2)),(700,512,960,520+4*math.sin(t*2+1)),(1220,528,1500,520),(1500,960),(420,960)]),p);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(410,340,1510,970),30,30),pin(BL,.75,10))
        if k:
            u=t-t1;y=530+(-400*max(0,1-u*1.4)**2 if u<.72 else 40*math.exp(-(u-.72)*2)*math.sin((u-.72)*9));bola(c,960,y-50,110,(70,72,84));c.save();c.clipRect(skia.Rect.MakeLTRB(420,522,1500,960));c.drawCircle(960,y-50,111,pin((170,174,190),.72));c.restore();rot(c,"mercurio: metal líquido",960,820,A(1,.05),54,(40,44,60) if False else BL);rot(c,"¡la bala de cañón flota!",960,230,A(1,.4),66,AM,"ExtraBold")
        else:texto(c,"agua",960,780,70,BL,1-A(0,.6),"ExtraBold");texto(c,"¿otro líquido?",960,780,70,BL,A(0,.6),"ExtraBold")
    elif t<t5:
        c=fondo(m,t,(90,70,60),(26,18,30),40,AM);caja(c,-10,960,1940,130,0,(130,90,70),(70,46,40));L=((R(2,.40,2,.55),700,940,(240,160,40),(180,96,16),"miel"),(R(2,.58,2,.7),470,700,(120,200,240),(50,140,210),"agua"),(R(2,.72,2,.85),280,470,(250,226,110),(226,190,60),"aceite"))
        for k,y0,y1,A_,B_,s in L:
            if k>0:p=pin(BL);p.setShader(lin(0,y0,0,y1,A_,B_,.88));c.drawRect(skia.Rect.MakeLTRB(700,y1-(y1-y0)*k,1220,y1),p);rot(c,s,1420,(y0+y1)/2+18,k,56,A_)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(690,170,1230,950),34,34),pin(BL,.8,10))
        for i,(x,yf,w) in enumerate(((820,680,.12),(960,455,.28),(1090,268,.42))):
            u=max(0,t-q(4,w));y=min(yf,90+520*u*u+60*u) if u>0 else -80;y+=5*math.sin(t*2+i)*(y>=yf)
            if i==0:c.drawOval(skia.Rect.MakeLTRB(x-32,y-42,x+32,y+42),pin((150,60,150)));circ(c,x-10,y-14,9,BL,.5)
            elif i==1:caja(c,x-42,y-22,84,44,8,CO,(170,50,50))
            else:caja(c,x-40,y-34,80,68,14,(214,170,110),(150,106,62))
            etiqueta_=("uva","tapón","corcho")[i];rot(c,etiqueta_,500,yf+16,sm(t,q(4,w)+.9,q(4,w)+1.3),48)
        rot(c,"se ordenan solos",960,110,A(3,.2,4),58,AM);rot(c,"cada cosa encuentra su piso",960,110,A(4,.55),58,AM)
    elif t<t6:
        k=R(5,.35,5,.6);h=R(5,.6,5,.95);agua(m,t,470+30*k,7+10*k,.9);c=m.lienzo(.4);barco(c,960,470+30*k+460*h,1.3,1,6*h*math.sin(t*2)+12*h);r=np.random.default_rng(5)
        for i in range(260):v=120+180*r.random();x=300+1320*r.random();y=1080-((t*v+900*r.random())%590);circ(c,x+7*math.sin(t*4+i),y,4+11*r.random(),BL,.5*k)
        rot(c,"agua con burbujas: sostiene menos",960,200,A(5,.3),60,CI)
    else:
        c=fondo(m,t,(40,90,140));an=6*math.sin(t*1.1);P=_balanza(c,960,430,an,420)
        for (x,y),s in zip(P,(0,1)):
            linea(c,x,y,x,y+170,BL,1,4);caja(c,x-170,y+330,340,18,9,GR);[linea(c,x,y+170,x+z*160,y+332,BL,.8,3) for z in(-1,1)]
            if s==0:persona(c,x,y+332,.95,CI)
            else:relleno(c,ruta([(x,y+180),(x+90,y+280,x,y+328),(x-90,y+280,x,y+180)]),(110,200,250),(40,120,210),1,y+180,y+328)
        rot(c,"tú",P[0][0],880,1,60,CI);rot(c,"lo que te rodea",P[1][0],880,1,60,AM);rot(c,"flotar es una comparación",960,190,A(6,.45),70,AM,"ExtraBold")
# --- escena extra
def ludion(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t6=q(6)-.3
    def tapa(c,x,y,e,k,a=1.):
        c.save();c.translate(x,y);c.scale(e,e);caja(c,-26,-100,52,170,22,(150,210,255),(70,130,210),.55*a);h=96-44*k;caja(c,-18,-92,36,h,16,BL,None,.85*a);caja(c,-18,-92+h,36,156-h,10,(40,110,200),None,.6*a);linea(c,30,-90,30,0,(70,130,210),a,9);bola(c,0,76,26,CO,a);c.restore()
    if q(1)-.3<=t<q(2)-.3:
        c=fondo(m,t,(60,90,120));ficha(c,440,520,440,460,"tapa","de un bolígrafo",A(1,.05),CI,lambda c:(caja(c,-22,-120,44,190,18,(110,180,250),(50,100,190)),linea(c,28,-104,28,10,(50,100,190),1,9)));ficha(c,960,520,440,460,"plastilina","en la punta",A(1,.25),CO,lambda c:bola(c,0,-20,64,CO));ficha(c,1480,520,440,460,"una burbuja","de aire adentro",A(1,.65),AM,lambda c:tapa(c,0,-20,1.2,0));return
    if t<t6:
        cic=lambda z:.5-.5*math.cos(z)
        if t<q(2,.75):k=0
        elif t<q(3,.25):k=sm(t,q(2,.78),q(3,.08))
        elif t<q(4)-.3:k=1-sm(t,q(3,.25),q(3,.45))
        elif t<q(5)-.3:k=R(4,.05,4,.5)
        else:k=1-R(5,.05,5,.5)
        c=fondo(m,t,(50,100,130),(16,34,52),50);x=700 if t>=q(4)-.3 else 960;s=26*k;b=ruta([(x-150,960),(x-156+s*.3,760),(x-156+s*1.6,560,x-150,380),(x-150,300,x-50,230),(x-50,170),(x+50,170),(x+50,230),(x+150,300,x+150,380),(x+156-s*1.6,560,x+156-s*.3,760),(x+150,960)]);b.close();relleno(c,b,(150,220,250),(50,130,200),.55,170,960);c.drawPath(b,pin(BL,.8,7));caja(c,x-60,130,120,50,12,CO);tapa(c,x,lerp(350,850,k**1.4)+5*math.sin(t*2),.95,k)
        g=A(2,.7)
        for d in(-1,1):X=x+d*(150-s*.9);[caja(c,X if d>0 else X-150,560+j*46,150,40,20,(232,182,146),(196,140,108),g) for j in range(4 if d<0 else 1)]
        if t>=q(4)-.3:a=A(4,.05);panel(c,1130,200,560,700,a);tapa(c,1410,540,2.7,k,a);texto(c,"burbuja chica: baja" if k>.5 else "burbuja grande: sube",1410,850,42,CO if k>.5 else VE,a,"ExtraBold")
        rot(c,"¡baja!",1420,760,A(3,.0,3,.25),84,CO,"ExtraBold");rot(c,"¡sube!",1420,360,A(3,.32,4),84,VE,"ExtraBold");rot(c,"tu propio submarino",1500,500,A(0,.5,1),58,AM)
        return
    agua(m,t,240,8,1);c=m.lienzo(.4);y=560+130*math.sin(t*.7);relleno(c,ruta([(560,y),(560,y-90,740,y-94),(1260,y-94),(1400,y-90,1420,y),(1400,y+90,1260,y+94),(740,y+94),(560,y+90,560,y)]),(250,190,70),(170,100,30),1,y-94,y+94);caja(c,900,y-180,170,100,18,(250,190,70),(200,130,40));[circ(c,760+i*140,y,34,(120,200,240)) or circ(c,760+i*140,y,34,BL,1,7) for i in range(4)];tapa(c,1640,y,1.2,.5+.5*math.sin(t*.7));rot(c,"la misma idea",960,970,A(6,.2),64,AM)
