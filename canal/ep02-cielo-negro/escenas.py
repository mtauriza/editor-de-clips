from comunes import *
from piezas import *
import guion as G
_r=np.random.default_rng(3)
_E=_r.random((2600,3));_E[:,2]=_r.pareto(1.6,2600)
def estrellas_llenas(c,k,a=1.):
    """Llena el cielo de estrellas hasta cegar; k 0..1."""
    n=int(2600*k**1.6)
    for i in range(n):circ(c,_E[i,0]*W,_E[i,1]*H*.82,2+4*min(_E[i,2],4)+16*k**3,(255,246,224),a*(.45+.5*k))
def gancho(m,t,q):
    k=sm(t,q(4,0),q(4,.55))*(1-sm(t,q(5,.02),q(5,.2)));paisaje(m,t,monte=.8);c=m.lienzo(.5);estrellas_llenas(c,sm(t,q(3,.3),q(4,.5))*(1-sm(t,q(5,.02),q(5,.2))));velo(c,k*.92,(255,248,232))
    persona(c,960,985,1.35,(40,60,110) if k>.4 else CI,brazo=sm(t,q(0,.4),q(0,.8))*(1-sm(t,q(1),q(1,.5))))
    subir(c,"¿Qué color ves?",960,250,t,q(0,.6),q(1),z=70,p="Bold");subir(c,"Negro",960,260,t,q(1,.0),q(2),z=110,p="ExtraBold",co=GR)
    subir(c,"¿Dónde están todas?",960,250,t,q(3,.2),q(4),z=64,p="Bold",co=AM);titulo(c,t,q.f[5]-.2,"¿Por qué el cielo","de noche es negro?")
def obvio(m,t,q):
    a3=q(2)-.3;a4=q(3)-.3;a5=q(5)-.3
    if t<a3:
        m.cielo(100+t*.4,6,.6,.6);m.esfera(1180,540,330,0,rot=.30+t*.02,T=t,L=(-1,.12,.12));m.esfera(150,540,150,1,T=t,luz=.9);c=m.lienzo(.5);capitulo(c,1,"La respuesta fácil no alcanza",t)
        texto(c,"día",960,190,46,AM,ap(t,q(1,.3),a3),"Bold");texto(c,"noche",1420,190,46,CI,ap(t,q(1,.5),a3),"Bold");linea(c,1180,150,1180,930,BL,ap(t,q(1,.3),a3)*.5,2,dash=(12,12))
        for i in range(5):u=(t*.35+i*.2)%1;flecha(c,330+u*420,360+i*90,420+u*420,360+i*90,AM,.7*math.sin(pi*u),6)
    elif t<a4:
        paisaje(m,t,dia=1,nubes=.7,sol=(.45,.80));c=m.lienzo(.4);persona(c,1250,960,1.4)
        r=np.random.default_rng(2)
        for i in range(26):
            u=(t*.45+r.random())%1;x,y=520+r.random()*1000,160+r.random()*520;z=r.random()*6.28
            if u<.5:v=u*2;linea(c,480+(x-480)*max(0,v-.15),215+(y-215)*max(0,v-.15),480+(x-480)*v,215+(y-215)*v,(255,246,200),.8,4,6)
            else:v=(u-.5)*2;linea(c,x+260*v*math.cos(z),y+260*v*math.sin(z),x+260*(v+.12)*math.cos(z),y+260*(v+.12)*math.sin(z),(190,225,255),.9*(1-v),4,6)
        subir(c,"El aire reparte la luz",960,120,t,q(2,.2),a4,z=56,p="Bold")
    elif t<a5:
        m.cielo(100+t*.4,6,.6,.9);m.esfera(960,2330,1560,3,L=(-.5,.8,.35),rot=.1);m.esfera(1500,230,85,0,rot=.4+t*.01,L=(-.9,.3,.4),T=t);m.esfera(330,220,62,1,T=t);c=m.lienzo(.5);astronauta(c,960,690,.95,saludo=.5+.5*math.sin(t*2))
        subir(c,"Mediodía en la Luna",960,130,t,q(3,.2),q(4),z=56,p="Bold");subir(c,"Sin aire, el cielo es negro",960,130,t,q(4,.1),a5,z=56,p="Bold",co=CI)
    else:
        paisaje(m,t,monte=.8);c=m.lienzo(.5);r=np.random.default_rng(8)
        for i in range(34):
            k=sm(t,q(6,.02)+i*.06,q(6,.02)+i*.06+.6);x,y=100+r.random()*1720,80+r.random()*560;circ(c,x,y,4+17*k,AM,.9*k,glow=26);circ(c,x,y,2+9*k,(255,250,230),k)
        persona(c,960,985,1.35,CI);subir(c,"Cada una es un sol",960,120,t,q(6,.05),q(6,.45),z=56,p="Bold",co=AM);subir(c,"¿Dónde está toda esa luz?",960,120,t,q(6,.5),q.d-.2,z=58,p="Bold")
def bosque(m,t,q):
    t3=q(3)-.4;inf=sm(t,q(1,.1),q(2,.1))
    if t<t3:
        paisaje(m,t,dia=1,nubes=.6,hor=.36,monte=.25);c=m.lienzo(.3);capitulo(c,2,"Un bosque sin fin",t);r=np.random.default_rng(6);c.drawRect(skia.Rect.MakeLTRB(0,0,W,720),pin((26,17,13),sm(inf,.55,1)))
        for cap in range(13,-1,-1):  # de lejos a cerca
            n=5+cap*4;z=1+cap*.62;vis=1 if cap<2 else sm(inf,(cap-2)/14,(cap-2)/14+.12);br=max(.16,1-cap*.065)
            for i in range(n):
                x=((i+.5+r.random()*.75)/n-.5)*2700+960;x+=math.sin(t*.25)*60/z;w=(105/z)*(.7+.6*r.random());yb=690+390/z;s=r.random()
                if vis>0 and not(cap<2 and abs(x-960)<330):caja(c,x-w/2,-30,w,yb+30,4,tuple(v*br*(.85+.3*s) for v in (118,82,58)),tuple(v*br*.6 for v in (96,64,46)),vis)
        velo(c,.12*inf,(20,14,10));persona(c,960,1040,1.7,CI,mira=math.sin(t*.8))
        subir(c,"Bosque pequeño: ves el campo",960,140,t,q(0,.4),q(1),z=52,p="Bold");subir(c,"Bosque infinito: solo troncos",960,140,t,q(2,.0),t3,z=52,p="Bold",co=AM)
        return
    m.cielo(60+t*.3,-5,.6,.35);c=m.lienzo(.4);cx,cy=960,560;fin=sm(t,q(6,.05),q(6,.6))*(1-sm(t,q(7,0),q(7,.15)))
    r=np.random.default_rng(12);K=sm(t,q(3,.1),q(3,.9))
    for i in range(7):
        R=120+i*78;k=sm(t,q(4)+i*(q.f[4]-q.i[4])*.12,q(4)+i*(q.f[4]-q.i[4])*.12+.7);circ(c,cx,cy,R,CI,.35*k,2,dash=(10,10))
        for j in range(4+i*i+2*i):
            z=r.random()*2*pi;b=max(k,.0);e=max(3.2,15-1.9*i);circ(c,cx+R*math.cos(z),cy+R*math.sin(z),e,AM,b*.95,glow=e*1.3);circ(c,cx+R*math.cos(z),cy+R*math.sin(z),e*.5,(255,252,238),b)
    for i in range(28):
        z=i*2*pi/28+.1;L=600*K;linea(c,cx,cy,cx+L*math.cos(z),cy+L*math.sin(z),BL,.35*(1-sm(t,q(4),q(4,.5)))*K,2)
        if K>.98:circ(c,cx+600*math.cos(z),cy+600*math.sin(z),10,AM,1-sm(t,q(4),q(4,.4)),glow=12)
    bola(c,cx,cy,30,(70,140,230))
    a=ap(t,q(5,.05),q(6,.2));panel(c,60,150,470,330,a,op=.9);texto(c,"cerca: pocas y brillantes",295,215,31,BL,a,"Bold");texto(c,"lejos: muchas y débiles",295,275,31,BL,a,"Bold");linea(c,110,310,480,310,GR,a,2);texto(c,"misma luz",295,385,58,AM,a*sm(t,q(5,.3),q(5,.5)),"ExtraBold");texto(c,"por capa",295,435,34,GR,a*sm(t,q(5,.3),q(5,.5)),"Medium")
    velo(c,fin*.95,(255,248,230));subir(c,"Paradoja de Olbers",960,130,t,q(7,.1),q.d-.2,z=66,p="ExtraBold",co=AM)
def polvo(m,t,q):
    t3=q(3)-.35;t4=q(4)-.35;m.cielo(260+t*.3,2,.5,1.);cal=sm(t,q(4,.2),q(5,.5))
    c=m.lienzo(.5);capitulo(c,3,"¿Y si algo tapa la luz?",t)
    if t3<t<t4:
        velo(c,.8);c.save();c.translate(960,720);c.scale(1.5,1.5);c.translate(-960,-740);k=sm(t,q(3,.35),q(3,1));r=np.random.default_rng(1)
        for i in range(70):u=(t*(.6+.5*r.random())+r.random())%1;x=700+(r.random()-.5)*190*(1-u*.7);circ(c,x,760-u*330,(34*(1-u)+4),(255,int(200-130*u),int(90*(1-u))),.55*(1-u),glow=12)
        for s in(-1,1):c.save();c.translate(700,775);c.rotate(s*14);caja(c,-140,-16,280,32,14,(112,72,48),(62,38,28));c.restore()
        A=tuple(lerp(a,b,k) for a,b in zip((110,114,126),(255,110,50)));forma(c,[(1060,790),(1080,690),(1160,640),(1270,650),(1330,720),(1340,790)],A,tuple(v*.45 for v in A));circ(c,1200,730,90,(255,120,50),.35*k,glow=50)
        texto(c,"fría",1200,880,46,CI,ap(t,q(3,.1),q(3,.6)),"Bold");texto(c,"cada vez más caliente",1200,880,46,CO,sm(t,q(3,.62),q(3,.8)),"Bold");c.restore();return
    r=np.random.default_rng(14);a=sm(t,q(0,.45),q(0,.8))*(1-sm(t,q(6,.02),q(6,.2)));fr=(30,24,28);ca=(255,196,120)
    for i in range(150):
        z=r.random()*2*pi;R=r.random()**.6;x=960+R*640*math.cos(z)+12*math.sin(t*.4+i);y=520+R*270*math.sin(z);s=60+90*r.random();c.drawCircle(x,y,s,pin(tuple(lerp(u,v,cal) for u,v in zip(fr,ca)),a*(.16+.06*cal),blur=s*.45))
    for i in range(16):
        z=i*2*pi/16;u=(t*.5+i*.31)%1;b=ap(t,q(4,.0),q(5,.6))*math.sin(pi*u);R=880-330*u;flecha(c,960+R*math.cos(z),520+R*.6*math.sin(z),960+(R-70)*math.cos(z),520+(R-70)*.6*math.sin(z),AM,b,6)
    subir(c,"¿Polvo que tapa la luz?",960,140,t,q(0,.6),q(2),z=56,p="Bold");subir(c,"Existe: son las manchas oscuras de la Vía Láctea",960,140,t,q(2,.1),t3,z=46,p="Bold",co=CI)
    subir(c,"El polvo se calienta…",960,140,t,q(4,.1),q(5),z=56,p="Bold",co=AM);subir(c,"…y termina brillando igual",960,140,t,q(5,.1),q(6),z=56,p="Bold",co=CO)
    for i,s in enumerate(("Universo infinito","Universo eterno","Lleno de estrellas")):
        b=sm(t,q(6,.35)+i*.35,q(6,.35)+i*.35+.5);panel(c,190+i*530,440,480,150,b);texto(c,s,430+i*530,530,40,BL,b,"Bold")
    texto(c,"¿Cuál está equivocada?",960,730,54,CO,sm(t,q(6,.72),q(6,.85)),"ExtraBold")
def viaje(m,t,q):
    t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t2:
        m.cielo(20+t*.3,4,.6,.7);ap2=sm(t,q(1,.55),q(1,.65));m.esfera(260,540,150,1,T=t,luz=1.-.97*ap2);m.esfera(1620,540,95,0,rot=t*.02+.3,T=t,L=(-1,.1,.25),luz=1.);c=m.lienzo(.5);capitulo(c,4,"La luz llega tarde",t)
        if t<q(1):u=((t-.8)/3.2)%1
        else:u=min(1,(t-q(1))/((q.f[1]-q.i[1])*.42))
        X=430+u*1080;linea(c,430,540,X,540,AM,.55,4,8);circ(c,X,540,13,(255,250,220),1,glow=20);linea(c,430,640,1510,640,GR,.5,2,dash=(8,10));texto(c,"8 minutos",970,710,58,AM,ap(t,q(1,.05),t2),"ExtraBold")
        texto(c,"rapidísima, pero no instantánea",970,400,44,BL,ap(t,q(0,.45),q(1)),"Bold");texto(c,"8 minutos más de luz",970,400,46,CO,ap(t,q(1,.62),t2),"Bold")
    elif t<t3:
        m.cielo(60+t*.3,4,.6,.9);m.esfera(260,540,60,1,T=t);m.esfera(1660,480,34,1,T=t,luz=.8);c=m.lienzo(.5);u=sm(t,q(2,.05),q(2,.95));linea(c,1600,484,1600-1250*u,484+50*u,AM,.6,4,8);circ(c,1600-1250*u,484+50*u,12,(255,250,220),1,glow=20)
        texto(c,"4,2 años",960,400,80,AM,ap(t,q(2,.2),t3),"ExtraBold");texto(c,"Sol",260,670,34,GR,.9,"Bold");texto(c,"Próxima Centauri",1640,600,34,GR,.9,"Bold")
    elif t<t5:
        z=sm(t,t3,t5);m.cielo(90+t*.2,14,.6,.8);galaxia(m,1330,430,lerp(430,560,z),.33,.5,rot=t*.01,tin=(.6,.65,1.));c=m.lienzo(.5);u=sm(t,q(3,.1),q(4,.8));linea(c,1120,520,1120-840*u,520+330*u,AM,.6,4,8);circ(c,1120-840*u,520+330*u,12,(255,250,220),1,glow=20);bola(c,240,880,46,(70,140,230),1,20)
        texto(c,"Andrómeda",1330,160,46,BL,ap(t,q(3,.1),t5),"Bold");texto(c,"2.500.000 años",520,400,74,AM,ap(t,q(3,.55),t5),"ExtraBold");texto(c,"nuestra especie aún no existía",520,465,34,BL,ap(t,q(4,.4),t5),"Medium")
    else:
        m.cielo(130+t*.3,0,.6,.6);c=m.lienzo(.4);L=[("8 min","el Sol"),("4 años","Próxima"),("2,5 millones","Andrómeda"),("¿?","aún en camino")]
        for i,(a_,b_) in enumerate(L):
            a=sm(t,q(5,.1+.15*i) if i<3 else q(6,.2),(q(5,.1+.15*i) if i<3 else q(6,.2))+.6);x=120+i*430;c.save();c.translate(x+190,520);c.rotate((-3,2,-2,3)[i]);panel(c,-190,-230,380,460,a,op=.95,borde=(BL if i<3 else CO))
            if i==0:circ(c,0,-50,80,AM,a,glow=30)
            elif i==1:circ(c,0,-50,20,(255,170,120),a,glow=30)
            elif i==2:
                for j in range(5):elipse_(c,0,-50,120-j*22,42-j*7,-25,(190,205,255),a*(.25+.15*j))
            else:texto(c,"?",0,0,170,CO,a*(.6+.4*math.sin(t*4)),"ExtraBold")
            texto(c,a_,0,130,46,(AM,AM,AM,CO)[i],a,"ExtraBold");texto(c,b_,0,180,30,BL,a,"Medium");c.restore()
        subir(c,"Mirar lejos es mirar el pasado",960,170,t,q(5,.05),q(6),z=58,p="Bold");subir(c,"¿Y si la luz aún no llegó?",960,170,t,q(6,.2),q.d-.2,z=58,p="Bold",co=CO)
def elipse_(c,x,y,a,b,r,co,al,w=0):
    c.save();c.translate(x,y);c.rotate(r);c.drawOval(skia.Rect.MakeLTRB(-a,-b,a,b),pin(co,al,w,6));c.restore()
def edad(m,t,q):
    t3=q(3)-.35;t4=q(4)-.35;t6=q(6)-.35
    if t3<=t<t4:
        paisaje(m,t,ocaso=.0,dia=.35,monte=0,mar=1,hor=.42,estrellas=.2);c=m.lienzo(.3)
        forma(c,[(620,900),(760,830),(960,800),(1160,830),(1300,900),(1150,940),(780,940)],(214,186,130),(140,112,74));arbol(c,830,850,.9);persona(c,980,850,1.05,AM,mira=5*math.sin(t))
        for i in range(60):r=np.random.default_rng(i);x=r.random()*2300-200+30*math.sin(t*.3+i);y=430+r.random()*200;c.drawCircle(x,y,120,pin((196,206,222),.12,blur=50))
        subir(c,"El mar sigue, pero no lo ves",960,170,t,q(3,.35),t4,z=56,p="Bold");return
    if t>=t6:
        paisaje(m,t,monte=.5,estrellas=1.);c=m.lienzo(.4);a=sm(t,q(6,.05),q(6,.2));panel(c,230,230,900,440,a,op=.86);texto(c,"1848",300,350,96,AM,a,"ExtraBold","l");texto(c,"Edgar Allan Poe",300,430,54,BL,a,"Bold","l");texto(c,"la luz más lejana",300,520,42,CI,sm(t,q(6,.6),q(6,.75)),"SemiBold","l");texto(c,"aún no nos ha alcanzado",300,575,42,CI,sm(t,q(6,.6),q(6,.75)),"SemiBold","l")
        # cuervo sobre una rama
        x,y=1480,560;c.drawLine(1230,650,1920,600,pin((40,34,44),1,20));forma(c,[(x-150,y+110),(x-60,y-20),(x+10,y-110),(x+70,y-120),(x+130,y-92),(x+72,y-70),(x+60,y+20),(x+20,y+75)],(24,26,44),(8,9,18),borde=(90,104,160));circ(c,x+52,y-98,6,AM,1,glow=8);[linea(c,x+k,y+70,x+k+4,y+78,(60,60,80),1,5) for k in(0,24)];return
    m.cielo(150+t*.3,6,.6,.25);c=m.lienzo(.4);capitulo(c,5,"El universo tuvo un comienzo",t);cx,cy=960,540;R=lerp(60,400,sm(t,q(1,.2),q(2,.4)));r=np.random.default_rng(21);n=520
    for i in range(n):
        d=(r.random()**.5)*1150;z=r.random()*2*pi;x,y=cx+d*math.cos(z),cy+d*.8*math.sin(z);dd=math.hypot(x-cx,y-cy);den=dd<R;ap_=1.
        if t>q(4):ap_=.5+.5*math.sin(t*(.5+r.random())+i) if den else 1
        else:r.random()
        if den:circ(c,x,y,3+4*r.random(),AM if i%3 else CI,.95*max(.06,ap_),glow=7)
        else:
            r.random();c.drawCircle(x,y,2.4,pin((90,100,130),.55))
            if i%6==0:u=(t*.3+i*.13)%1;L=min(130,dd-R)*u;linea(c,x-(x-cx)/dd*L*.7,y-(y-cy)/dd*L*.7,x-(x-cx)/dd*L,y-(y-cy)/dd*L,AM,.5*math.sin(pi*u),2)
    circ(c,cx,cy,R,CI,.8,4,14);bola(c,cx,cy,20,(70,140,230),1,14);texto(c,"tú",cx,cy+56,30,BL,1,"Bold")
    texto(c,"13.800 millones de años",960,110,62,AM,ap(t,q(1,.45),q(4)),"ExtraBold");texto(c,"lo que podemos ver",960,cy+R+44 if R<430 else 1000,34,CI,ap(t,q(2,.1),q(4)),"Bold");texto(c,"luz en camino",300,300,40,GR,ap(t,q(2,.6),t3),"Bold")
    subir(c,"Las estrellas se encienden y se apagan",960,110,t,q(4,.1),q(5),z=52,p="Bold");subir(c,"Al bosque le faltan árboles",960,110,t,q(5,.05),t6,z=56,p="Bold",co=AM)
def brillo(m,t,q):
    t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t3:
        m.cielo(200+t*.3,4,.6,.45);c=m.lienzo(.4);capitulo(c,6,"El cielo no es negro del todo",t);k=sm(t,q(1,.1),q(2,.95));lam=lerp(70,760,k);x0,x1=lerp(560,90,sm(t,q(1),q(1,.9))),lerp(1360,1830,sm(t,q(1),q(1,.9)))
        co=CI if k<.15 else tuple(lerp(a,b,sm(k,.12,.45)) for a,b in zip(CI,(255,80,60)));co=tuple(lerp(a,b,sm(k,.5,.9)) for a,b in zip(co,(120,60,90)))
        for i in range(13):x=lerp(x0,x1,i/12);linea(c,x,330,x,770,GR,.3,2)
        for y in(330,550,770):linea(c,x0,y,x1,y,GR,.3,2)
        onda(c,x0,x1,550,120,lam,t*5,co,1,9,16);fila(c,[("visible",430,CI,q(1,.3),t3),("infrarrojo",960,CO,q(2,.3),t3),("microondas",1490,(200,130,170),q(2,.6),t3)],900,t)
        subir(c,"El espacio se estira… y la luz también",960,190,t,q(1,.3),t3,z=52,p="Bold")
    elif t<t4:
        m.cielo(0,0,.6,0.);c=m.lienzo(0);k=sm(t,q(3,.45),q(3,.95));velo(c,1,tuple(lerp(a,b,k) for a,b in zip((255,176,92),(40,12,20))));r=np.random.default_rng(5)
        for i in range(120):x=r.random()*W+60*math.sin(t*.5+i);y=r.random()*H+50*math.cos(t*.6+i);c.drawCircle(x,y,90+110*r.random(),pin((255,236,190) if i%2 else (255,120,50),.16*(1-.75*k),blur=55))
        globo_texto(c,"Una sopa caliente y luminosa",520,t,q(3,.1),q(3,.6),z=72);globo_texto(c,"Su luz, estirada 1.100 veces",520,t,q(3,.62),t4,z=66,co=AM)
    elif t<t6:
        paisaje(m,t,monte=.5);c=m.lienzo(.4);x,y=1100,800;caja(c,x-40,y-60,170,150,6,(150,156,170),(84,90,110));forma(c,[(x-20,y-40),(x-330,y-330),(x-120,y-430),(x+70,y-60)],(212,218,230),(120,128,150),borde=(80,88,110));forma(c,[(x-330,y-330),(x-300,y-350),(x-130,y-440),(x-120,y-430)],(60,66,86))
        for i in range(6):u=(t*.45+i/6)%1;c.save();c.translate(x-230,y-385);c.rotate(-128);c.drawArc(skia.Rect.MakeLTRB(-(520-430*u)+0,-(520-430*u),520-430*u,520-430*u),-24,48,False,pin(CI,.8*math.sin(pi*u),5));c.restore()
        a=ap(t,q(5,.2),t6)
        for i in range(3):X=x-30+i*52;Y=y-78-abs(math.sin(t*3+i))*8;bola(c,X,Y,16,(176,182,200),a);bola(c,X+13,Y-15,9,(150,158,186),a);forma(c,[(X+20,Y-16),(X+32,Y-12),(X+20,Y-9)],AM,None,a)
        persona(c,1390,930,1.2,CI);persona(c,1500,930,1.2,VE,brazo=.5+.5*math.sin(t*2));subir(c,"1965",420,300,t,q(4,.05),t6,z=110,p="ExtraBold",co=AM);subir(c,"un zumbido de todas partes",420,365,t,q(4,.5),t6,z=36,p="Medium")
    else:
        m.cielo(0,0,.6,0.);c=m.lienzo(0);a=sm(t,t6,t6+.8);k=mapa_cmb();r=skia.Rect.MakeLTRB(230,170,1690,900);p=skia.Path();p.addOval(r);c.save();c.clipPath(p,True);c.drawImageRect(k,skia.Rect.MakeXYWH(200*math.sin(t*.05)+200,0,1024,512),r,skia.SamplingOptions(skia.FilterMode.kLinear),pin(BL,a));c.restore();c.drawOval(r,pin(CI,.7*a,4,10))
        subir(c,"La luz más antigua que existe",960,110,t,q(6,.1),q(7),z=56,p="Bold",co=AM);subir(c,"El cielo sí brilla: en un color invisible",960,110,t,q(7,.1),q.d-.2,z=54,p="Bold");texto(c,"Mapa ilustrativo del fondo cósmico de microondas",960,985,28,GR,a,"Medium")
_K={}
def mapa_cmb():
    if "k" not in _K:
        from motor import ruido
        n=.62*ruido(1024,1.25,31)+.38*ruido(1024,.85,32);n=np.clip((n-n.min())/(n.max()-n.min()),0,1)[:512];x=np.array([0,.3,.45,.55,.7,1]);C=np.array([(10,30,120),(40,110,210),(130,200,230),(250,220,130),(240,130,50),(150,20,20)])
        im=np.dstack([np.interp(np.tile(n,(1,2)),x,C[:,j]) for j in range(3)]+[np.full((512,2048),255.)]).astype("u1").copy();_K["k"]=skia.Image.fromarray(im,skia.kRGBA_8888_ColorType)
    return _K["k"]
def cierre(m,t,q):
    paisaje(m,t,monte=.9,aurora=.0,estrellas=1.1,mar=1);c=m.lienzo(.5);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    paisaje(m,5,monte=.7,estrellas=1.2,az=235);c=m.lienzo(.7,1.2);persona(c,1500,1040,2.6,CI,brazo=1);r=np.random.default_rng(3)
    for i in range(26):x,y=1050+r.random()*820,60+r.random()*420;circ(c,x,y,6+10*r.random(),AM,.9,glow=22)
    return c
# --- ampliación
_C=np.random.default_rng(21).random((900,3))
def cuantas(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t3:
        k=sm(t,t2,q(2,.45));m.cielo(140+t*.5,16,.6,1.-.9*k);c=m.lienzo(.5);n=int(4500*R(0,.5,1,.75))
        for i in range(420):
            x,y,z=_C[i];b=(.35+.65*z)*(1-k*(z<.93));circ(c,x*W,y*760,1.6+2.6*z**3,BL,b*(.7+.3*math.sin(t*2+i)),glow=4)
        if k>0:velo(c,.34*k,(255,170,90))
        ciudad_(c,1090,t,k,1.);persona(c,960,1010,1.2,CI,1-k,brazo=.9*R(0,.2,0,.5))
        dato(c,f"{n:,}".replace(",","."),"estrellas a simple vista",960,330,A(1,.1,2),130);rot(c,"en la ciudad: unas pocas decenas",960,250,A(2,.35,3),62,AM)
    elif t<t4:
        m.cielo(60,8,.6,.5);galaxia(m,960,470,560,.5,.25,t*.05);c=m.lienzo(.6);u=t-q(3);dato(c,"100.000.000.000","de estrellas en nuestra galaxia, como mínimo",960,240,A(3,.02,3,.55),100)
        a=A(3,.5,4);reloj(c,960,560,150,u*60,AM,a);dato(c,f"{int(3100*R(3,.6,3,.95)):,} años".replace(",","."),"contando una por segundo",960,850,a,96,CI)
    else:
        m.cielo(20+t*.6,6,.6,.8);r=np.random.default_rng(8);K=R(4,.0,4,.8)
        for i in range(26):
            x,y,z,g=r.random(4)
            if i/26<K:galaxia(m,90+x*1740,90+y*760,40+120*z*z,.25+.6*g,g*6,t*.04,.9)
        c=m.lienzo(.5);rot(c,"cientos de miles de millones de galaxias",960,960,A(4,.25,5),58,CI);rot(c,"¿y toda esa luz?",960,960,A(5,.3),72,AM,"ExtraBold")
def hubble_(c,x,y,e,ang=0.,a=1.):
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.rotate(ang);c.scale(e,e)
    for s in(-1,1):caja(c,-70,s*150-46,150,92,4,(70,104,180),(34,54,110));[linea(c,-70+30*i,s*150-46,-70+30*i,s*150+46,(150,180,240),.5,2) for i in range(6)];linea(c,0,s*50,0,s*104,GR,1,7)
    caja(c,-150,-52,190,104,12,(244,246,252),(120,130,156));caja(c,36,-46,130,92,8,(214,220,234),(100,110,138));caja(c,158,-46,12,92,4,(40,50,80));forma(c,[(168,-46),(236,-86),(244,-78),(170,-38)],(200,208,226),(110,120,150));[linea(c,-150+38*i,-52,-150+38*i,52,(150,160,186),.7,3) for i in range(1,5)];c.restore()
def profundo(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3,.48);t6=q(6)-.3
    if t<t2:
        m.cielo(80+t*.6,-6,.6,.9);m.esfera(960,1900,1200,0,rot=t*.03,L=(-.6,.7,.4),T=t);c=m.lienzo(.5);a=R(1,.0,1,.35);hubble_(c,760,560+10*math.sin(t*.8),1.6,-24*a);X,Y=1520,210;circ(c,X,Y,120,CI,A(1,.3),4,10,(14,12));circ(c,X,Y,116,(2,3,8),.8*A(1,.35));linea(c,1010,440,X-90,Y+50,CI,.5*A(1,.35),3,6,(16,14))
        dato(c,"1995","telescopio espacial Hubble",400,230,A(0,.5,1,.5),110);rot(c,"aquí no hay nada",X-40,Y+210,A(1,.55),50)
    elif t<t3:
        m.cielo(80+t*.6,20,.6,.8);c=m.lienzo(.5);x,y=1240,330;persona(c,440,1010,2.3,CI,brazo=0);linea(c,492,742,820,548,CI,1,34);linea(c,820,548,x-10,y+14,(226,176,140),1,26);bola(c,x,y,30,(226,176,140));bola(c,x+22,y-30,10,(255,226,160),1,16);z=A(2,.3);circ(c,x+22,y-30,50+10*math.sin(t*3),AM,z,4,8);rot(c,"un grano de arena",x+22,y-130,z,52,AM);dato(c,f"{max(1,int(10*R(3,.0,3,.42)))} días","mirando el mismo punto",1500,760,A(3,.02,3,.46),110,CI)
    elif t<t6:
        k=sm(t,t3,t3+2.2);z=1+.10*(t-t3)/8;m.cielo(0,0,.6,.0);r=np.random.default_rng(5)
        for i in range(46):
            x,y,s,g,h=r.random(5);b=sm(k,h*.6,h*.6+.4)
            if b>.02:galaxia(m,960+(x-.5)*1900*z,540+(y-.5)*1060*z,(20+90*s**3)*z,.2+.75*g,g*6,.2,b,((.6,.7,1.),(1.,.6,.3),(1.,.8,.6))[i%3])
        c=m.lienzo(.5);[circ(c,960+(x-.5)*1900*z,540+(y-.5)*1060*z,1.2+2*s,((255,220,180),(190,210,255),(255,150,120))[i%3],k*.9) for i,(x,y,s) in enumerate(r.random((260,3)))]
        dato(c,f"{int(3000*sm(t,q(4),q(4,.4))):,}".replace(",","."),"galaxias en un puntito negro",960,480,A(4,.05,5),150);b=A(5,.3)
        for x,y in((600,330),(1180,600),(1500,250)):circ(c,x,y,66,CI,b,4,8,(10,10))
        rot(c,"entre ellas, sigue habiendo negro",960,930,b,58,CI)
    else:
        c=espacio(m,t,150,k=.5);rot(c,"Mirar lejos es mirar atrás",960,190,A(6,.05),62,CI);linea_tiempo(c,[(.02,"Big Bang",""),(.16,"primeras estrellas","unos 200 millones de años"),(.30,"lo que ve el Webb","300 millones"),(.66,"nace el Sol","9.200 millones"),(.98,"hoy","13.800 millones")],560,1-.70*R(6,.2,6,.8)-.24*R(7,.1,7,.6),A(6,.05),230,1690)
        b=R(7,.45,7,.8);velo(c,.5*b,(0,0,0));rot(c,"antes, ni una sola estrella",960,900,A(7,.4),62,AM)
def gracias(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3;t6=q(6)-.3
    if t<t3:
        k=R(0,.35,0,.95);m.cielo(30,8,.6,1);h=R(1,.3,2,.9);m.esfera(960,560,330,0,rot=t*.05,T=t,L=(-.5,.4,.75),luz=1+.8*k);c=m.lienzo(.5+.4*k);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,560),1150,[col((255,244,214),0),col((255,244,214),0),col((255,244,214),.95*k)],[0,.29,.46]));c.drawRect(skia.Rect.MakeWH(W,H),p);circ(c,960,560,331,(255,90,30),.62*h,glow=40);r=np.random.default_rng(3)
        for i in range(60):u=(t*(.4+.4*r.random())+r.random())%1;z=r.random()*6.28;circ(c,960+(335+170*u)*math.cos(z),560+(335+170*u)*math.sin(z),5+16*u,(255,255,255),h*(1-u)*.5,glow=8)
        dato(c,"más de 5.000 °C","en todas partes, siempre",960,560,A(1,.45,2,.4),110,CO);rot(c,"nunca habríamos existido",960,980,A(2,.5),58)
    elif t<t4:
        m.cielo(90+t*.4,6,.6,.8);m.esfera(960,560,250,0,rot=.3+t*.05,T=t,L=(-1,.15,.2));m.esfera(120,560,120,1,T=t);c=m.lienzo(.5)
        for i in range(6):y=400+i*64;flujo(c,[(270,y),(720,lerp(y,560,.3))],t+i*.13,4,.5,AM,.9,6,5)
        for i in range(7):z=math.radians(-60+20*i);flujo(c,[(960+270*math.cos(z),560+270*math.sin(z)),(960+720*math.cos(z),560+720*math.sin(z))],t+i*.2,4,.35,CO,.9*A(3,.5),6,5)
        rot(c,"entra calor del Sol",420,250,A(3,.35),48,AM);rot(c,"sale calor hacia el cielo negro",1420,190,A(3,.6),48,CO)
    elif t<t5:
        m.cielo(120,14,.6,1);c=m.lienzo(.3);p=pin(BL);p.setShader(lin(0,0,0,H,(120,84,76),(70,46,52)));a=R(4,.6,4,.85);q_=skia.Path();q_.addRect(skia.Rect.MakeWH(W,H));v=skia.Path();v.addRect(skia.Rect.MakeLTRB(1160,180,1680,680));q_=skia.Op(q_,v,skia.PathOp.kDifference_PathOp);c.drawPath(q_,p);velo(c,.38*a,(255,60,20));caja(c,-20,900,1960,220,0,(110,76,60),(66,44,40))
        c.drawRect(skia.Rect.MakeLTRB(1160,180,1680,680),pin((236,226,210),1,20));[caja(c,1160+(-0 if s<0 else 520-260*a)-(0),180,260*a,500,2,(180,140,110),(130,96,76)) for s in(-1,1)];caja(c,300,640,300,270,20,(70,74,90),(36,38,50));[caja(c,340+i*48,690,28,170,8,(255,int(120+50*math.sin(t*4+i)),50)) for i in range(5)];persona(c,860,960,2.1,CI,brazo=.8*a)
        for i in range(5):flujo(c,[(620,740-i*20),(900,620-i*60),(1160+90*(1-a),470-i*40)]+([(1420,430-i*50)] if a<.5 else []),t+i*.2,4,.4,CO,.8,6)
        termometro(c,1800,760,460,lerp(.45,.97,a))
    elif t<t6:
        k=R(5,.5,5,.7);paisaje(m,t,monte=.9,nubes=0);c=m.lienzo(.4);casa(c,560,960,1.7);casa(c,1360,960,1.7)
        for i in range(4):flujo(c,[(480+60*i,760),(480+60*i,120)],t+i*.23,4,.4,CO,.9,6)
        for i in range(4):flujo(c,[(1270+60*i,770),(1270+60*i,440),(1230+90*i,560)],t+i*.23,4,.3,CO,.9*k,6)
        [nube(c,1210+i*150,360+14*math.sin(t+i),1.05,k) for i in range(3)];rot(c,"cielo limpio: el calor se va",560,1040,A(5,.1),42,CI);rot(c,"nubes: hacen de manta",1360,1040,A(5,.5),42,AM);termometro(c,900,800,360,.25);termometro(c,1700,800,360,.25+.4*k)
    else:paisaje(m,t,monte=.8,aurora=.35);c=m.lienzo(.5);persona(c,960,985,1.5,AM,brazo=R(6,.1,6,.3));rot(c,"por eso estás aquí",960,250,A(6,.5),74,AM,"ExtraBold")
# --- escena extra
def perdida2(m,t,q):
    A,R=fases(t,q);t4=q(4)-.3;t5=q(5)-.3
    if t<t4:
        o=R(2,.2,2,.45);paisaje(m,t,monte=.5,estrellas=.15+.85*o);c=m.lienzo(.6);a=o*(.7+.3*A(3,0));r=np.random.default_rng(7)
        for i in range(420):x=r.random()*2200-140;d=r.normal()*85;circ(c,x,640-x*.27+d,1.5+3*r.random()**3,(230,232,255),a*.8*r.random())
        for i in range(34):x=i*64-60;resplandor(c,x,640-x*.27+18*math.sin(i*1.7),190,(180,180,240),.17*a)
        p=pin(BL);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,250),skia.Point(0,1000)],[col((255,190,110),0),col((255,190,110),.55*(1-o))]));c.drawRect(skia.Rect.MakeWH(W,H),p);ciudad_(c,1090,t,1,1-o,5,0,1920,1.0)
        dato(c,"8 de cada 10","viven bajo un cielo manchado",960,260,A(1,.0,1,.5),92,AM);rot(c,"1 de cada 3 no ve la Vía Láctea",960,260,A(1,.55,2),60,CO);dato(c,"Los Ángeles, 1994","",960,170,A(2,.05,2,.8),70,CI);rot(c,"nuestra galaxia",960,170,A(3,.35),70,CI,"ExtraBold")
    elif t<t5:
        c=fondo(m,t,(16,26,60),(6,10,26),60);relleno(c,ruta([(0,700),(700,690,1300,640),(1600,620,1920,600),(1920,1090),(0,1090)]),(170,150,120),(90,76,70),1,600,1080);caja(c,-10,690,520,400,0,(40,90,140),(16,40,80));[linea(c,30+i*110,740+i%3*60,110+i*110,740+i%3*60,BL,.3,4) for i in range(4)];caja(c,1500,330,330,330,10,(120,110,130),(60,56,80));[caja(c,1530+i*95,360+j*95,64,64,6,(255,226,140)) for i in range(3) for j in range(3)];resplandor(c,1660,480,460,(255,210,120),.5);k=R(4,.4,4,1.)
        for i in range(5):
            x=lerp(640,1240,k)+i*70-(i%2)*30;y=800+i*40;c.save();c.translate(x,y);c.scale(.9,.9);[linea(c,dx,0,dx+s*22,26+6*math.sin(t*9+i+dx),(80,130,90),1,12) for dx in(-26,26) for s in(1,)];relleno(c,ruta([(-46,6),(-40,-44,0,-46),(40,-44,46,6)]),(90,120,80),(44,66,48),1,-46,6);bola(c,60,-6,15,(110,150,100));c.restore()
        rot(c,"el mar",240,620,A(4,.2),50,CI);rot(c,"van hacia el hotel",1000,560,A(4,.6),54,CO)
    else:
        z=R(5,.35,5,.6);paisaje(m,t,monte=.6,estrellas=.2+.8*z);c=m.lienzo(.5);persona(c,1300,1000,1.5,CI,brazo=.8*A(6,.6))
        if t<q(6)-.3:
            caja(c,690,420,20,600,8,(90,96,120));
            for s in((-1,1) if True else ()):
                q_=skia.Path();L=430;sp=.45;u=[(700,410),(700+s*L*lerp(1,.35,z),lerp(130,1010,z)),(700+s*L*lerp(.35,.02,z),lerp(10,1010,z))];q_.addPoly([skia.Point(*v) for v in u],True);c.drawPath(q_,pin((255,226,150),.35))
            bola(c,700,412,26,(255,236,170),1,40);caja(c,650,372,100,26,12,(60,66,90),None,z);rot(c,"luz hacia abajo",700,250,A(5,.45),52,VE)
        else:dato(c,"20 minutos","para que tus ojos se acostumbren",620,420,A(6,.4),92,AM)
