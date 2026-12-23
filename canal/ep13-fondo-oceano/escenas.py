from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
def mar(m,t,prof,nieve=True,rayos=True):
    """Agua a una profundidad en metros: color, haces de luz, nieve marina."""
    k=min(1,prof/1000)**.45;m.cielo(0,0,.6,0);c=m.lienzo(.45);T=lambda a,b:tuple(lerp(u,v,k) for u,v in zip(a,b));p=pin(BL);p.setShader(lin(0,0,0,H,T((70,190,235),(5,12,30)),T((14,80,150),(1,3,10))));c.drawRect(skia.Rect.MakeWH(W,H),p)
    if rayos and k<.75:
        for i in range(7):x=140+i*280+60*math.sin(t*.35+i*2);a=(.13+.05*math.sin(t*.8+i))*(1-k/.75);pp=pin(BL);pp.setShader(lin(0,0,0,1000,(220,250,255),(160,230,255),a));pp2=pin(BL);pp2.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,950)],[col((225,250,255),a),col((160,230,255),0)]));q_=skia.Path();q_.addPoly([skia.Point(x,-10),skia.Point(x+90,-10),skia.Point(x+10,960),skia.Point(x-230,960)],True);c.drawPath(q_,pp2)
    if nieve:
        r=np.random.default_rng(4)
        for i in range(90):a,b,d=r.random(3);circ(c,(a*W+20*math.sin(t*.4+i))%W,(b*H+t*(14+26*d))%H,1.2+2.4*d,(200,220,240),.18+.3*d)
    return c
def regla(c,t,prof,maxi,marcas,a=1.):
    """Profundímetro lateral."""
    x=1790;caja(c,x-7,130,14,820,7,(20,34,66),None,.85*a);k=min(1,prof/maxi);caja(c,x-7,130,14,820*k+2,7,CI,None,a);circ(c,x,130+820*k,15,AM,a,glow=16)
    for v,s in marcas:y=130+820*v/maxi;linea(c,x-22,y,x-10,y,GR,a,4)
    texto(c,f"{int(prof):,} m".replace(",","."),x-46,130+820*k+20,56,BL,a,"ExtraBold","r")
def buzo(c,x,y,e,t,ang=70,a=1.,tanque=True):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e)
    for s in(-1,1):z=16*math.sin(t*4+(s>0)*PI);poli(c,[(s*8,60),(s*10+z*.5,120),(s*10+z,176)],(28,34,52),a,20);forma(c,[(s*10+z-12,170),(s*10+z+12,170),(s*10+z*1.7+18,236),(s*10+z*1.7-18,236)],AM,(180,110,40),a)
    if tanque:caja(c,-46,-34,30,100,14,(236,190,70),(170,110,30),a)
    caja(c,-24,-44,50,116,24,(40,50,78),(20,26,44),a);[linea(c,s*20,-26,s*44,40,(40,50,78),a,16) for s in(-1,1)];bola(c,0,-66,25,(226,176,140),a);caja(c,-20,-80,42,22,9,(120,200,240),(40,90,140),a);c.restore()
    if a>.1:[circ(c,x+30+18*math.sin(t*3+i),y-40-((t*90+i*46)%280),5+i%4*3,(210,240,255),.5*a,3) for i in range(7)]
def esfera_sub(c,x,y,e,t,a=1.,luz=1.):
    """Sumergible con cabina esférica."""
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e)
    if luz>0:q_=skia.Path();q_.addPoly([skia.Point(110,30),skia.Point(900,-120),skia.Point(900,300)],True);p=pin(BL);p.setShader(skia.GradientShader.MakeLinear([skia.Point(110,30),skia.Point(880,60)],[col((255,244,200),.5*luz),col((255,244,200),0)]));c.drawPath(q_,p)
    caja(c,-170,-100,240,110,34,(250,180,60),(180,100,30));caja(c,-150,30,220,40,16,(70,80,104),(36,42,58));bola(c,50,10,92,(214,222,238));circ(c,84,10,44,(24,50,90));circ(c,84,10,44,GR,1,7);circ(c,74,-4,12,BL,.7);persona(c,78,54,.32,CI);caja(c,96,-86,30,22,8,(255,250,220));w=40*math.cos(t*22);linea(c,-190,-46-w,-190,-46+w,BL,.8,9);c.restore()
def rape(c,x,y,e,t,a=1.,cer=0.):
    """Rape abisal mirando a la izquierda."""
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);f=8*math.sin(t*3);b=26+16*(.5+.5*math.sin(t*1.3))*(1-cer)
    forma(c,[(210,-20),(330,-90+f),(300,0),(330,90+f),(210,30)],(70,56,64),(30,24,34));relleno(c,ruta([(-190,-10),(-150,-150,60,-170),(230,-120,236,0),(220,150,20,150),(-120,140,-190,b+20),(-90,60,-10,30),(-90,0,-190,-10)]),(104,84,90),(36,28,40),1,-160,150);relleno(c,ruta([(-184,-4),(-90,2,-14,30),(-90,60,-184,b+16)]),(30,8,14),None,1)
    [forma(c,[(-176+i*25,-2+i*3),(-166+i*25,30+i*1),(-156+i*25,0+i*4)],BL) for i in range(6)];[forma(c,[(-170+i*25,b+8-i*3),(-160+i*25,b-22-i*2),(-150+i*25,b+4-i*4)],BL) for i in range(6)]
    circ(c,-70,-62,21,(236,240,220));circ(c,-76,-62,9,(10,10,14));forma(c,[(60,-150),(110,-216+f),(150,-140)],(70,56,64),(40,30,40));forma(c,[(40,40),(110,110+f),(60,10)],(130,104,110),(60,48,60));P=[(-50,-140),(-80,-250),(-190,-280+f),(-262,-190+f)];q_=ruta([P[0],(*P[1],*P[2],*P[3])]);c.drawPath(q_,pin((120,96,104),1,7));g=.7+.3*math.sin(t*4);circ(c,P[3][0],P[3][1]+10,20,(170,255,230),1,glow=70*g);circ(c,P[3][0],P[3][1]+10,60*g+40,(130,255,220),.18,glow=30);c.restore()
def medusa(c,x,y,e,t,co=(120,200,255),a=1.):
    p=.85+.15*math.sin(t*2.2+x);c.save();c.translate(x,y);c.scale(e,e);[poli(c,[(-44+i*22+9*math.sin(j*.7+t*2+i),8+j*13) for j in range(11)],co,.5*a,4,6) for i in range(5)];relleno(c,ruta([(-70*p,14),(-72*p,-74,0,-78),(72*p,-74,70*p,14),(0,30,-70*p,14)]),co,tuple(v*.5 for v in co),.7*a,-78,24);[circ(c,-40+20*i,0,5,BL,a*(.5+.5*math.sin(t*5+i)),glow=10) for i in range(5)];c.restore()
def titan_(c,x,y,e,a=1.):
    """Proa del Titanic hundida."""
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);forma(c,[(-560,-40),(-180,-190),(520,-120),(560,200),(-420,200)],(96,84,76),(34,34,44));poli(c,[(-560,-40),(-180,-190),(520,-120)],(150,120,96),1,9);[linea(c,-520+i*62,-52-i*(23 if i<6 else 6)+(0 if i<6 else -96),-520+i*62,-96-i*(23 if i<6 else 6)+(0 if i<6 else -96),(150,120,96),.9,4) for i in range(6)];poli(c,[(-530,-90),(-186,-236)],(150,120,96),.9,5);r=np.random.default_rng(2)
    for i in range(46):X=-430+930*r.random();Y=-60+220*r.random();linea(c,X,Y,X+4*r.normal(),Y+30+60*r.random(),(170,96,50),.55,7)
    [circ(c,-150+i*70,20,13,(12,16,26)) for i in range(9)];linea(c,40,-150,170,-440,(110,96,88),1,18);caja(c,300,-250,180,120,8,(110,98,92),(50,46,52));c.restore()
def suelo_(c,y=930,co=((90,84,92),(24,24,34))):relleno(c,ruta([(0,y+10),(400,y-46,900,y),(1400,y+44,1920,y-20),(1920,1090),(0,1090)]),*co,1,y-20,1080)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3
    if t<t1:m.cielo(60+t*.6,8,.6,.7);m.esfera(1180,520,320,2,rot=t*.05,T=t,A=(.75,.32,.18),B=(.9,.55,.35),L=(-.5,.3,.7));c=m.lienzo(.5);rot(c,"conocemos mejor Marte",620,960,A(0,.4),60,CO);return
    if t<q(1,.5):paisaje(m,t,dia=1,nubes=.5,mar=1,monte=0,hor=.45,sol=(1.2,.84));c=m.lienzo(.4);dato(c,"2/3","de la Tierra",960,300,A(1,.1),130,CI);return
    d=1000*R(1,.5,2,.7);c=mar(m,t,d);regla(c,t,d*11,11000,[(i*1000,"") for i in range(12)],1)
    if t<q(3)-.3:
        a=A(2,.5);k=R(2,.62,2,.85);c.save();c.translate(860,560);c.scale(1-.12*k,1-.62*k);r=np.random.default_rng(3);relleno(c,ruta([(-330,40),(-320,-40,-190,-50),(-130,-160,20,-160),(170,-160,220,-50),(330,-40,330,40),(330,80,300,84),(-300,84,-330,40)]),(214,70,66),(110,24,34),a,-160,84);forma(c,[(-150,-52),(-96,-136),(10,-140),(10,-52)],(150,200,230),(60,100,140),a);forma(c,[(26,-52),(26,-140),(110,-134),(180,-52)],(150,200,230),(60,100,140),a);[circ(c,s*190,84,54,(20,22,30),a) or circ(c,s*190,84,26,GR,a) for s in(-1,1)];[linea(c,-280+560*r.random(),-20+70*r.random(),-280+560*r.random(),-20+70*r.random(),(70,14,24),k*a,5) for _ in range(9)];c.restore();[flecha(c,860+s*0+dx,560-300,860+dx,560-190+90*k,CI,a,12) for dx in(-200,0,200) for s in(1,)]
    elif t<q(4)-.3:rape(c,1180,560,1.0,t,A(3,.1));[medusa(c,260+i*240,300+i*190+30*math.sin(t+i),.9,t+i,((120,200,255),(255,150,220),(150,255,200))[i],A(3,.05)) for i in range(3)]
    else:esfera_sub(c,560+20*math.sin(t*.5),430+16*math.sin(t*.8),1.1,t);titulo(c,t,q.f[4]-.2,"¿Qué hay en el fondo","del océano?",104)
def presion(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3
    if t<t3:
        paisaje(m,t,dia=1,nubes=.6,monte=.8);c=m.lienzo(.4);k=R(1,.0,1,.4);p=pin(BL);p.setShader(lin(0,0,0,900,(180,225,255),(120,190,250),.5*k));c.drawRect(skia.Rect.MakeLTRB(830,-10,1090,980),p);persona(c,960,1000,1.7,CI);r=np.random.default_rng(3);[circ(c,836+248*r.random(),(r.random()*980+t*30*r.random())%980,5,BL,k*(.3+.5*r.random())) for i in range(130)];rot(c,"100 km de aire",1330,300,A(1,.1,2),56,CI);b=A(1,.5,2);caja(c,1240,640,120,120,18,GR,(100,110,134),b);texto(c,"1 kg",1300,716,44,BL,b,"ExtraBold");rot(c,"en cada centímetro",1400,850,b,46,AM)
        e=A(2,.2);[flecha(c,960+s*330,y,960+s*170,y,CI,e,11) for s in(-1,1) for y in(760,860)];[flecha(c,960+s*70,y+44,960+s*160,y+44,AM,e,9) for s in(-1,1) for y in(760,860)];rot(c,"en equilibrio",960,250,A(2,.6),64,VE)
    else:
        pr=10*R(3,.35,3,.8)+10*R(4,.0,4,.2)+60*R(4,.3,4,.9)-(77 if t>=q(5)-.3 else 0)*sm(t,q(5)-.3,q(5));c=mar(m,t,pr*1.2);caja(c,0,0,0,0,0,BL);n=1+pr/10;buzo(c,860,560,1.7,t,80);[flecha(c,860+(330+0)*math.cos(z),540+270*math.sin(z),860+(330-22*min(n,8))*math.cos(z),540+(270-18*min(n,8))*math.sin(z),CO,A(3,.4,5),8+1.3*n) for z in np.linspace(0,2*PI,11)[:-1]];dato(c,f"×{n:.0f}","la presión de la superficie",330,230,A(3,.45,5),130,AM);regla(c,t,pr,80,[(i*10,"") for i in range(9)],A(3,.2,5))
        rot(c,"agua: 800 veces más pesada que el aire",960,960,A(3,.05,3,.55),50,CI);e=A(5,.05)
        if e>0:[circ(c,900+0,430,30+i*26+12*math.sin(t*5),CO,e*(.8-.2*i),6) for i in range(3)];rot(c,"lo de los oídos... × 1.000",960,900,A(5,.5),66,CO,"ExtraBold")
def ballena(c,x,y,e,t,a=1.):
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.rotate(24);c.scale(e,e);f=20*math.sin(t*1.6);relleno(c,ruta([(330,10),(320,-110,120,-116),(-120,-110,-320,-10+f*.4),(-420,-60+f,-430,-70+f),(-410,-10+f,-440,50+f),(-380,30+f,-310,30+f*.4),(-60,110,160,104),(320,96,330,10)]),(84,104,136),(36,46,70),1,-116,104);relleno(c,ruta([(326,24),(200,90,20,92),(160,120,300,70),(330,40,326,24)]),(200,210,226),(130,144,170),1,20,110);relleno(c,ruta([(120,70),(60,170,0,190),(20,110,60,74)]),(70,88,118),(36,46,70),1,70,190);circ(c,236,10,8,(10,12,20));c.restore()
def luz(m,t,q):
    A,R=fases(t,q);pr=40*R(0,.2,0,.6)+60*R(1,0,1,.3)+100*R(2,0,2,.25)+53*R(3,0,3,.35)+747*R(5,0,5,.35);c=mar(m,t,pr)
    if pr>0 or True:regla(c,t,pr,1000,[(i*100,"") for i in range(11)])
    buzo(c,760,540,1.5,t,100,A(0,.05,1));rot(c,"límite aficionado",760,820,A(0,.6,1),52,AM);b=A(1,.0,2);[pez(c,(300+i*330-t*50)%1900-100,360+i*110+20*math.sin(t+i),.9,t+i,((255,120,90),(255,200,90),(120,220,150),(230,120,220))[i%4],b*.95) for i in range(5)];velo(c,.4*b,(20,70,150));rot(c,"todo es azul",800,880,b,56,CI)
    e=A(2,.05,3)
    if e>0:[poli(c,[(420+i*150+26*math.sin(j*.5+t*1.2+i),1080-j*34) for j in range(13)],(50,130,90),e*.9,16) for i in range(6)];rot(c,"las plantas no pasan de aquí",830,300,A(2,.3,3),54,VE)
    g=A(3,.0,5)
    if g>0:
        linea(c,820,-10,820,1090,BL,.5*g,5);buzo(c,820,500+20*math.sin(t),1.5,t,180,g,False);rot(c,"253 m con una sola bocanada",820,900,A(3,.35,4),54,AM);h=A(4,.05,5);k=R(4,.1,4,.6);panel(c,190,300,440,470,h);[relleno(c,ruta([(410+s*14,400),(410+s*(130),390,410+s*130,620),(410+s*60,650,410+s*18,600),(410+s*10,480,410+s*14,400)]),(255,150,160),(190,70,90),h*(1-k)+0,390,650) for s in(-1,1)] if k<.98 else None;[c.save(),c.translate(410,540),c.scale(.42,.42),c.translate(-410,-540),[relleno(c,ruta([(410+s*14,400),(410+s*130,390,410+s*130,620),(410+s*60,650,410+s*18,600),(410+s*10,480,410+s*14,400)]),(255,150,160),(190,70,90),h*k,390,650) for s in(-1,1)],c.restore()];texto(c,"pulmones: un puño",410,730,38,BL,h,"Bold")
    i_=A(5,.3)
    if i_>0:ballena(c,860,470,.95,t,i_*(1-R(5,.6,5,.8)*.6));rot(c,"noche desde siempre",860,900,A(5,.55),64,CI,"ExtraBold")
def vasito(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);forma(c,[(-90,-120),(90,-120),(64,130),(-64,130)],(250,250,252),(206,210,222),a);c.drawOval(skia.Rect.MakeLTRB(-92,-136,92,-104),pin((230,234,242),a));circ(c,0,0,36,AM,a);[circ(c,s*13,-8,5,(60,40,20),a) for s in(-1,1)];c.drawArc(skia.Rect.MakeLTRB(-18,-12,18,20),20,140,False,pin((60,40,20),a,5));texto(c,"HOLA",0,84,34,CO,a,"ExtraBold",sombra=False);c.restore()
def vaso(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        k=R(0,.5,1,.05);z=R(1,.05,1,.3);pr=4000*k*(1-z);c=mar(m,t,min(1000,pr));esfera_sub(c,520,400+14*math.sin(t),1.0,t,1,k*(1-z));e=1.5-1.05*k;linea(c,560,480,1080,560,BL,.7,4);vasito(c,1140,640,e);bb=A(1,.35)
        if bb>0:vasito(c,1460,560,1.5,bb*.4);rot(c,"antes",1460,810,bb,46,GR);rot(c,"después",1140,810,bb,46,AM);regla(c,t,0,4000,[],0)
        else:regla(c,t,pr,4000,[(i*500,"") for i in range(9)])
    elif t<t3:
        k=R(2,.45,2,.9);c=mar(m,t,300);r=np.random.default_rng(3);S_=300*(1-.55*k);c.save();c.translate(960,520);caja(c,-S_,-S_,2*S_,2*S_,40,(250,250,252),(206,210,222))
        for i in range(90):x,y=(r.random(2)*2-1)*S_*.86;circ(c,x,y,(17+15*r.random())*(1-.96*k),(120,180,220),.55)
        c.restore();[flecha(c,960+math.cos(z)*(S_*1.5+150),520+math.sin(z)*(S_*1.3+120),960+math.cos(z)*(S_*1.4+20),520+math.sin(z)*(S_*1.3+10),CO,A(2,.35),13) for z in np.linspace(0,2*PI,9)[:-1]];rot(c,"espuma = burbujas de aire",960,1000,A(2,.1,2,.6),54,CI);rot(c,"sin aire, se encoge",960,1000,A(2,.65),58,AM)
    elif t<t4:
        c=mar(m,t,700)
        for i,(s,w) in enumerate((("hueco",.15),("lleno",.5))):
            a=A(3,w);x=560+i*800;panel(c,x-300,230,600,560,a);k=R(3,.25,3,.42) if i==0 else 0
            if i==0:c.save();c.translate(x,500);c.scale(1-.5*k,1-.18*k);caja(c,-90,-170,180,340,26,(220,70,70),(120,24,34),a);[linea(c,-80,-90+i_*70,80,-120+i_*80,(90,16,26),a*k,7) for i_ in range(4)];caja(c,-80,-186,160,24,8,GR,None,a);c.restore()
            else:c.save();c.translate(x-90,520);relleno(c,ruta([(-110,0),(-120,-90,-10,-90),(110,-96,110,10),(100,90,-20,84),(-110,80,-110,0)]),(206,160,100),(130,90,50),a,-90,90);[circ(c,-60+i_*38,-20+30*math.sin(i_*2),6,(110,76,44),a) for i_ in range(5)];c.restore();pez(c,x+150,520+10*math.sin(t*2),1.7,t,CI,a)
            texto(c,s+(": aplastado" if i==0 else ": ni se entera"),x,740,42,CO if i==0 else VE,a,"ExtraBold")
    else:
        pr=500*R(4,.1,5,.95);c=mar(m,t,pr+60);x,y=900,520+10*math.sin(t*.7);sh=3*math.sin(t*41)*A(5,.65);relleno(c,ruta([(x-470+sh,y),(x-460+sh,y-100,x-300+sh,y-104),(x+330,y-104,x+330,y-104),(x+480,y-96,x+500,y),(x+480,y+96,x+330,y+104),(x-300,y+104,x-300,y+104),(x-460,y+100,x-470+sh,y)]),(74,92,124),(26,34,54),1,y-104,y+104);caja(c,x-60,y-190,150,100,16,(74,92,124),(40,52,78));linea(c,x+30,y-190,x+30,y-270,GR,1,8);forma(c,[(x-470,y),(x-560,y-90),(x-530,y),(x-560,y+90)],(60,76,104),(26,34,54));caja(c,x-280,y-56,560,112,30,(255,226,160),(220,170,90),.55);[persona(c,x-200+i*130,y+54,.42,(CI,AM,CO,VE)[i]) for i in range(4)];regla(c,t,pr,1000,[(i*100,"") for i in range(11)]);rot(c,"un hueco lleno de aire",860,840,A(4,.35,5),56,AM);e=A(5,.6);[poli(c,[(x-240+i*170,y-104),(x-225+i*170,y-70),(x-246+i*170,y-40)],CO,e,6) for i in range(4)];rot(c,"el casco cruje",860,840,e,62,CO);[flecha(c,x-300+i*200,y-330,x-300+i*200,y-210,CI,A(4,.3)*.8,10) for i in range(4) if i!=1]
def burbujas(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(100,60,60),(28,14,24),40,AM);g=q(1,.72);u=max(0,t-g);c.save();c.translate(960,600);b=ruta([(-120,380),(-126,-60),(-120,-180,-44,-240),(-44,-330),(44,-330),(44,-240),(120,-180,126,-60),(120,380)]);b.close();relleno(c,b,(190,230,220),(110,170,170),.35,-330,380);c.save();c.clipPath(b,True);caja(c,-140,-150,280,560,0,(150,70,30),(70,26,14),.95);r=np.random.default_rng(3)
        if u>0:[circ(c,-116+232*r.random(),380-((t*(220+260*r.random())+600*r.random())%560),4+9*r.random(),(255,230,200),.8) for i in range(150)]
        c.restore();c.drawPath(b,pin(BL,.7,6));caja(c,-126,30,252,150,0,CO,(170,30,40));texto(c,"GASEOSA",0,122,46,BL,1,"ExtraBold");cy=-352-(900*u if u<1.2 else 2000);caja(c,-52,cy,104,40,8,AM,(170,110,40));c.restore()
        if u>0:[circ(c,960+(r.random()-.5)*(80+300*((u*.9+i*.013)%1)),270-300*((u*.9+i*.013)%1)*(.6+.6*r.random()),8+14*r.random(),(255,240,220),.7*(1-((u*.9+i*.013)%1))) for i in range(110)]
        rot(c,"el gas está escondido",1430,560,A(1,.1,1,.7),48,CI);rot(c,"¡burbujas!",1450,360,A(1,.75),84,AM,"ExtraBold")
    elif t<t4:
        s=t>=q(3)-.3;pr=60*(1-(R(2,.6,2,.95) if not s else (.35*R(3,.0,3,.25)+.3*R(3,.4,3,.6)+.35*R(3,.75,3,1.))));c=mar(m,t,pr*2);buzo(c,560,lerp(280,820,pr/60),1.3,t,10);r=np.random.default_rng(2);panel(c,980,250,640,560,1,op=.8);texto(c,"su sangre",1300,320,40,BL,1,"Bold");caja(c,1010,400,580,300,150,(200,50,60),(120,20,34));n=R(2,.62,2,.9) if not s else .04
        for i in range(26):x=1020+((t*110+i*47)%560);y=440+220*r.random();c.drawOval(skia.Rect.MakeXYWH(x-22,y-12,44,24),pin((240,96,100)))
        for i in range(34):x=1030+((t*110+i*61)%540);circ(c,x,430+240*r.random(),(8+22*r.random())*n,(230,244,255),.9 if n>.05 else 0)
        rot(c,"sube rápido: burbujas" if not s else "con paradas: sin burbujas",1300,770,A(2,.6) if not s else A(3,.2),44,CO if not s else VE)
        if s:[linea(c,340,y,430,y,AM,A(3,.1),6) or texto(c,"parada",330,y+10,32,AM,A(3,.1),"Bold","r") for y in(630,470)]
    elif t<t5:
        c=fondo(m,t,(60,66,84),(18,20,32),30,AM);caja(c,240,300,1440,520,250,(120,132,160),(60,68,92));caja(c,300,350,1320,420,200,(255,226,170),(210,160,90));[persona(c,560+i*300,740,1.4,(CI,CO,VE)[i],brazo=.3+.2*math.sin(t+i)) for i in range(3)];caja(c,380,600,90,140,10,(120,90,70));[circ(c,x,560,54,(40,70,110)) or circ(c,x,560,54,GR,1,9) for x in(1490,)];d=int(1+5*R(4,.2,4,.9));dato(c,f"día {d}","esperando para salir",960,200,A(4,.2),92,AM)
    else:c=mar(m,t,150+500*R(5,.0,5,.6)*(1-R(5,.7,5,1.)));ballena(c,860,480+120*math.sin((t-t5)*.7),1.35,t);rot(c,"pliega los pulmones",860,900,A(5,.5),56,CI)
def titanic(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=mar(m,t,1000);suelo_(c);k=R(0,.3,0,.8) if t<t1 else 1;titan_(c,1120,760,1.05,.25+.75*k);esfera_sub(c,lerp(100,360,k),440+190*sm(t,t1-.3,t1+.9)+12*math.sin(t),.75,t,1,k)
        dato(c,"3.800 m","",420,220,A(0,.0,1),110,CI);b=A(1,.15);panel(c,150,150,740,300,b,op=.9);texto(c,"380 kilos",520,250,76,AM,b,"ExtraBold");texto(c,"en cada centímetro cuadrado",520,310,36,BL,b,"Bold");texto(c,"(un caballo en la uña del pulgar)",520,390,34,CI,A(1,.5),"Bold")
    elif t<t4:
        g=q(3,.35);u=t-g;c=mar(m,t,1000)
        if t<g:x,y=960,500+20*math.sin(t)+40*R(2,0,2,1);caja(c,x-300,y-90,560,180,80,BL,(170,178,200));circ(c,x+260,y,90,(210,216,230));circ(c,x+280,y,46,(30,50,80));caja(c,x-260,y+90,480,26,10,GR);linea(c,x-120,y-88,x-120,y+88,GR,.6,4);rot(c,"cabina en forma de tubo",960,800,A(2,.4,3),54,AM)
        else:
            r=np.random.default_rng(2);velo(c,max(0,.8-u*3),BL);[circ(c,960+(60+420*r.random()*(1-math.exp(-u*2)))*math.cos(z),520+(40+320*r.random()*(1-math.exp(-u*2)))*math.sin(z),4+16*r.random(),(200,225,245),max(.0,.7-u*.09),3) for z in r.random(120)*6.28];dato(c,"milésimas de segundo","",960,540,A(3,.45),84,CO)
    elif t<t5:c=mar(m,t,1000);esfera_sub(c,820,520+12*math.sin(t),2.0,t);circ(c,920,540,204,AM,A(4,.4),7,14,(18,14));rot(c,"esfera de titanio",920,860,A(4,.4),60,AM)
    else:
        c=fondo(m,t,(40,60,96));a=1;x=600;c.drawOval(skia.Rect.MakeLTRB(x-150,330,x+150,730),pin((248,226,196)));c.drawOval(skia.Rect.MakeLTRB(x-90,380,x-10,520),pin(BL,.5));P=5*math.sin(t*5);[flecha(c,x+(330)*math.cos(z),530+360*math.sin(z),x+(200+P)*math.cos(z),530+(236+P)*math.sin(z),CI,A(5,.3),13) for z in np.linspace(0,2*PI,11)[:-1]];rot(c,"reparte la fuerza por igual",600,1000,A(5,.6),48,VE);b=A(5,.72);k=R(5,.78,5,.9);X=1380
        relleno(c,ruta([(X-230,400),(X+230,400),(X+230-90*k,530,X+230,680),(X-230,680),(X-230+90*k,530,X-230,400)]) if k<.5 else ruta([(X-230,400),(X,400+120*k,X+230,400),(X+230,680),(X,680-120*k,X-230,680),(X-230,400)]),(170,180,206),(90,100,128),b,400,680);[flecha(c,X,540+s*300,X,540+s*(170-100*k),CO,b,13) for s in(-1,1)];rot(c,"aquí cede",X,1000,b,48,CO)
def bichos(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3;c=mar(m,t,1000)
    if t<t1 or t2<=t<t3:
        r=np.random.default_rng(5);[medusa(c,180+i*260,320+(i*173)%430+26*math.sin(t*.8+i),.8+.5*((i*7)%5)/5,t+i,((120,200,255),(255,150,220),(150,255,200),(190,160,255),(255,210,130))[i%5]) for i in range(7)]
        for i in range(60):x,y=r.random(2)*(W,900);f=max(0,math.sin(t*(1+2*r.random())+i*2.4))**8;circ(c,x,y,4+7*r.random(),((120,240,255),(150,255,190),(255,170,240))[i%3],f,glow=26)
        rot(c,"la mayoría fabrica luz",960,960,A(0,.6,1),58,CI);[rot(c,s,480+i*480,960,A(2,.1+.2*i,3),50,(CI,CO,AM)[i]) for i,s in enumerate(("confundir","buscar pareja","pedir ayuda"))]
    elif t<t2:
        g=q(1,.78);k=sm(t,q(1,.35),g);ab=1 if t>g+.35 else 0;rape(c,1240-90*sm(t,g,g+.25),560+10*math.sin(t),1.45,t,1,ab)
        if t<g+.25:pez(c,lerp(200,1150-300,k),lerp(420,330,k)+10*math.sin(t*3),1.1,t,(150,190,230),A(1,.3),0)
        rot(c,"rape abisal",1240,960,A(1,.1),56,(150,255,220));rot(c,"¡ñam!",620,400,A(1,.84),110,CO,"ExtraBold")
    elif t<t4:
        r=np.random.default_rng(6)
        for i in range(260):a,b,d=r.random(3);circ(c,(a*W+40*math.sin(t*.5+i))%W,(b*H+t*(40+60*d))%H,2+4.5*d,(220,232,245),.35+.5*d)
        suelo_(c,960,((150,156,176),(50,54,74)));[pez(c,(400+i*470-t*36)%2000-60,640+i*70,.9,t+i,(130,150,190)) for i in range(4)];rot(c,"nieve marina",960,300,A(3,.65),84,BL,"ExtraBold")
    elif t<t5:
        x,y=960,520;pez(c,x,y+10*math.sin(t*1.5),4.2,t,(120,160,220));[flecha(c,x+470*math.cos(z),y+320*math.sin(z),x+350*math.cos(z),y+215*math.sin(z),CO,A(4,.1),13) for z in np.linspace(0,2*PI,11)[:-1]];[flecha(c,x+(140)*math.cos(z),y+90*math.sin(z),x+260*math.cos(z),y+150*math.sin(z),AM,A(4,.35),10) for z in np.linspace(.3,2*PI+.3,7)[:-1]];rot(c,"la lleva por dentro",960,990,A(4,.4),60,AM)
    else:
        k=R(5,.55,5,.9)
        for i,(x,s,w) in enumerate(((560,"abajo",.6),(1360,"arriba",.05))):
            a=A(5,w);panel(c,x-330,230,660,560,a)
            if i==0:c.save();c.translate(x,520);relleno(c,ruta([(-190,0),(-170,-110,-20,-110),(120,-90,180,-14),(260,-80,270,-70),(250,0,270,80),(200,40,180,16),(120,90,-20,96),(-170,90,-190,0)]),(196,150,160),(110,80,100),a,-110,96);circ(c,-110,-34,16,BL,a);circ(c,-114,-34,7,(10,10,14),a);poli(c,[(-186,20),(-140,34),(-110,26)],(80,50,60),a,6);c.restore()
            else:c.save();c.translate(x,540);w_=6*math.sin(t*3);relleno(c,ruta([(-210,120),(-240,-60+w_,-90,-110),(20,-150,120,-90),(240,-30,220,120),(0,170,-210,120)]),(250,190,196),(200,130,146),a,-140,150);[circ(c,-20+s_*76,-46,15,BL,a) or circ(c,-20+s_*76,-46,8,(20,14,20),a) for s_ in(-1,1)];relleno(c,ruta([(-60,-20),(-64,40+w_,-16,44),(32,40,24,-20)]),(255,206,210),(226,150,164),a,-20,44);c.drawPath(ruta([(-110,84),(-20,50,80,84)]),pin((150,80,100),a,9));c.restore()
            texto(c,s,x,745,44,CI if i==0 else CO,a,"ExtraBold")
        rot(c,"el mismo pez",960,930,A(5,.72),62,AM)
def chimenea(c,x,y,e,t,sem=1):
    r=np.random.default_rng(sem)
    for i in range(90):u=(t*(.16+.1*r.random())+r.random())%1;circ(c,x+(r.random()-.5)*(30+230*u)*e+30*math.sin(t*.6+u*5)*u*e,y-(330+760*u)*e,(16+74*u)*e,(int(40+36*u),int(42+36*u),int(56+38*u)),.55*(1-u),glow=6)
    forma(c,[(x-130*e,y),(x-84*e,y-140*e),(x-70*e,y-250*e),(x-36*e,y-340*e),(x+34*e,y-336*e),(x+60*e,y-220*e),(x+96*e,y-120*e),(x+140*e,y)],(130,100,90),(40,32,40));circ(c,x,y-338*e,26*e,(255,150,70),.8,glow=26)
def gusanos(c,x,y,e,t,n=9,sem=1):
    r=np.random.default_rng(sem)
    for i in range(n):X=x+(i-n/2)*46*e;h=(150+150*r.random())*e;s=12*math.sin(t*1.3+i);poli(c,[(X,y),(X+s*.4,y-h*.5),(X+s,y-h)],(240,236,226),1,20*e);relleno(c,ruta([(X+s-10*e,y-h),(X+s-26*e,y-h-60*e,X+s,y-h-80*e),(X+s+26*e,y-h-60*e,X+s+10*e,y-h)]),(255,70,70),(160,20,30),1,y-h-80*e,y-h)
def chimeneas(m,t,q):
    A,R=fases(t,q);t6=q(6)-.3
    if t<t6:
        c=mar(m,t,1000);k=R(1,.0,1,.3);suelo_(c,930,((110,90,90),(30,26,36)));[chimenea(c,x,960,e*(.3+.7*k),t,i) for i,(x,e) in enumerate(((1180,1.15),(1560,.8)))] if k>0 else [circ(c,900+400*r_,900-((t*60+i*37)%300),8,(255,190,130),.4,3) for i,r_ in enumerate(np.random.default_rng(1).random(30))];esfera_sub(c,360+20*math.sin(t*.4),360+14*math.sin(t*.7),.9,t);dato(c,"1977","islas Galápagos",420,720,A(0,.1,1),100,AM)
        dato(c,"más de 350 °C","y no hierve",560,720,A(1,.55,3),88,CO)
        g=A(3,.0)
        if g>0:gusanos(c,760,975,1.0*g+.01,t,8,2);gusanos(c,1400,985,.8*g+.01,t,5,4);[(c.save(),c.translate(420+i*150+12*math.sin(t+i),985),c.drawOval(skia.Rect.MakeLTRB(-40,-34,40,8),pin((240,120,90),g)),[linea(c,s*34,-10,s*(56+j*8),-30+j*18+4*math.sin(t*6+j),(240,120,90),g,6) for s in(-1,1) for j in range(3)],[circ(c,s*12,-40,6,BL,g) for s in(-1,1)],c.restore()) for i in range(2)]
        b=A(4,.1);r=np.random.default_rng(8);[c.drawOval(skia.Rect.MakeXYWH(1000+420*r.random()+10*math.sin(t*2+i),560+300*r.random(),18,9),pin((150,255,190),b*(.5+.5*math.sin(t*3+i)))) for i in range(70)];rot(c,"bacterias que comen química",460,620,A(4,.2,5),50,VE);rot(c,"¿aquí empezó la vida?",620,720,A(5,.4),62,AM,"ExtraBold")
    else:
        m.cielo(80+t*.4,8,.6,.8);m.esfera(1500,330,190,2,rot=t*.05,T=t,A=(.8,.6,.42),B=(.95,.85,.7),L=(-.5,.3,.7));c=m.lienzo(.5);x,y,R_=640,560,330;circ(c,x,y,R_,(214,226,240));circ(c,x,y,R_*.88,(30,90,170));circ(c,x,y,R_*.62,(90,76,80));r=np.random.default_rng(3);[linea(c,x+R_*.95*math.cos(z),y+R_*.95*math.sin(z),x+R_*.95*math.cos(z+.5),y+R_*.95*math.sin(z+.5),(180,120,90),.7,4) for z in r.random(12)*6.28]
        for z in(-1.2,-2.2,-.3):X,Y=x+R_*.62*math.cos(z),y+R_*.62*math.sin(z);circ(c,X,Y,14,(255,150,70),1,glow=26);[circ(c,X+(20+18*j)*math.cos(z),Y+(12+15*j)*math.sin(z),10+4*j,(200,220,240),.3) for j in range(3)]
        rot(c,"hielo",x,y-R_-30,1,42,BL);rot(c,"océano escondido",x+80,y+R_+80,A(6,.5),54,CI)
def cables(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1 or t3<=t<t4:
        c=mar(m,t,1000);suelo_(c,860);P=[(-20,880),(400,836),(900,866),(1400,900),(1940,846)];P=[(x,np.interp(x,[z[0] for z in P],[z[1] for z in P])) for x in range(-20,1950,30)];poli(c,P,(24,26,36),1,34);poli(c,[(x,y-8) for x,y in P],(80,86,110),1,8);flujo(c,P,t,14,.5,CI,1,10,9,16);pez(c,900+40*math.sin(t*.6),660+20*math.sin(t),2.1,t,(160,180,220));a=A(0,.65) if t<t1 else 1;rot(c,"internet" if t<t1 else "este video pasó por aquí",960,320,a if t<t1 else A(3,.2),88 if t<t1 else 64,CI,"ExtraBold")
    elif t<t2:
        m.cielo(100+t*.4,8,.6,.6);m.esfera(960,560,330,0,rot=2.4+t*.03,T=t,L=(-.2,.3,.95));c=m.lienzo(.5);s=A(1,.0);caja(c,1420,170,70,50,8,GR,(110,120,140),s);[caja(c,1455+d*90-40,180,80,30,4,(70,110,190),None,s) for d in(-1,1)];b=s;linea(c,1390,140,1520,250,CO,b,12);linea(c,1520,140,1390,250,CO,b,12)
        for i in range(8):z0,z1=-2.6+i*.31,-.4+i*.23;P=[(960+300*math.cos(lerp(z0,z1,u))*(.5+.5*abs(math.cos(u*3+i))),560+230*math.sin(lerp(z0,z1,u))*(1-.3*i/8)+i*32) for u in np.linspace(0,1,30)];poli(c,P,CI,.8*A(1,.5),4,8);flujo(c,P,t+i*.13,4,.4,BL,A(1,.5),6,5)
        rot(c,"casi todo va por cable",960,980,A(1,.6),58,CI)
    elif t<t3:
        k=R(2,.1,2,.5);m.cielo(100+t*.4,8,.6,.6);m.esfera(700,520,230,0,rot=t*.1,T=t,L=(-.4,.3,.85));c=m.lienzo(.5);[c.drawArc(skia.Rect.MakeLTRB(700-250-i*4,520-(40+i*13),700+250+i*4,520+(40+i*13)),t*60+i*30,360*k,False,pin(CI,.7,3)) for i in range(18)];dato(c,"30 vueltas al mundo","más de 1.000.000 de km",700,900,A(2,.25),76,AM);b=A(2,.62);X,Y=1460,480;circ(c,X,Y,170,(30,32,44),b);circ(c,X,Y,150,(70,76,98),b);circ(c,X,Y,110,(200,130,70),b);circ(c,X,Y,80,(236,240,248),b);[circ(c,X+42*math.cos(z),Y+42*math.sin(z),13,CI,b,glow=16) for z in np.linspace(0,2*PI,7)[:-1]];rot(c,"como una manguera",X,740,b,48,CI)
    else:
        c=mar(m,t,900);k=R(4,.35,4,.9);r=np.random.default_rng(4);P=[(x,900-230*abs(math.sin(x*.0043+1))*(.6+.4*math.sin(x*.021))-60*abs(math.sin(x*.031))) for x in range(-20,1960,24)];relleno(c,ruta(P+[(1940,1090),(-20,1090)]),(120,96,104),(28,26,40),1,600,1080);[(circ(c,x,np.interp(x,[a for a,b in P],[b for a,b in P])-4,13,(255,140,60),.9,glow=30),[circ(c,x+10*math.sin(t+j),np.interp(x,[a for a,b in P],[b for a,b in P])-40-j*36,14+j*7,(120,130,150),.3) for j in range(4)]) for x in(240,700,1190,1640)];dato(c,f"{int(round(65000*k,-2)):,} km".replace(",","."),"la cordillera más larga del mundo",960,330,A(4,.3),110,AM)
def fosa(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    if t<t3:
        c=mar(m,t,250,True);Y=lambda pr:110+pr*.082;p=ruta([(-10,Y(4000)),(500,Y(4200),760,Y(4600)),(860,Y(6500),940,Y(10935)),(1010,Y(10935)),(1090,Y(7000),1200,Y(4700)),(1500,Y(4000),1930,Y(4100)),(1930,1090),(-10,1090)]);relleno(c,p,(104,88,100),(28,24,38),1,Y(4000),1080);linea(c,0,Y(0)-10,1920,Y(0)-10,BL,.8,5);linea(c,120,Y(0),120,Y(4000),CI,1,6);texto(c,"4.000 m",150,Y(2200),50,CI,1,"ExtraBold","l")
        e=A(1,.3);y0=Y(10935);h=8849*.082
        if e>0:forma(c,[(700,y0),(830,y0-h*.45),(870,y0-h*.40),(975,y0-h),(1060,y0-h*.55),(1110,y0-h*.6),(1250,y0)],(180,190,214),(96,104,134),.88*e);forma(c,[(930,y0-h*.79),(975,y0-h),(1015,y0-h*.78),(990,y0-h*.83)],BL,None,e);rot(c,"Everest",975,y0-h*.28,e,48,BL);f=A(1,.7);linea(c,975,Y(0),975,y0-h-8,AM,f,6);rot(c,"faltan 2 km",1160,Y(1100),f,46,AM)
        linea(c,1690,Y(0),1690,y0,CO,A(1,.05),6);rot(c,"10.935 m",1690,1010,A(1,.05),52,CO);b=A(2,.0);dato(c,"×1.000","un auto en la uña de cada dedo",1390,560,b,110,CO)
    elif t<t5:
        g=q(3,.62);sh=16*math.sin(t*55)*math.exp(-max(0,t-g)*3)*(t>g);c=mar(m,t,1000);c.translate(sh,0);d=R(3,.1,4,.2);suelo_(c,lerp(1200,900,d));x,y=960,lerp(330,560,d);relleno(c,ruta([(x-330,y-260),(x+330,y-260),(x+360,y-180,x+330,y-60),(x-330,y-60),(x-360,y-180,x-330,y-260)]),BL,(160,170,196),1,y-260,y-60);caja(c,x-330,y-170,660,34,0,CO);texto(c,"TRIESTE",x,y-94,40,(60,70,100),1,"ExtraBold",sombra=False);caja(c,x-40,y-62,80,40,6,GR);bola(c,x,y+60,104,(200,206,222));circ(c,x+40,y+60,46,(255,220,140));persona(c,x+26,y+100,.4,CI);persona(c,x+58,y+100,.4,AM);k=sm(t,g,g+.2);[poli(c,[(x+40,y+60),(x+40+24*math.cos(z),y+60+20*math.sin(z)),(x+40+46*math.cos(z+.3),y+60+46*math.sin(z+.3))],(20,30,50),k,4) for z in(.3,1.5,2.7,4.1,5.2)];q_=skia.Path();q_.addPoly([skia.Point(x,y+160),skia.Point(x-260,y+520),skia.Point(x+260,y+520)],True);c.drawPath(q_,pin((255,244,200),.13*d))
        rot(c,"¡crac!",1420,640,A(3,.62,4),110,CO,"ExtraBold");dato(c,"1960","dos personas a bordo",380,640,A(3,.05,4),96);dato(c,"20 minutos","y nadie volvió en 50 años",380,640,A(4,.05),84,AM)
    else:
        c=mar(m,t,1000);suelo_(c,900);[(c.save(),c.translate(x,y+4*math.sin(t*2+x)),c.scale(1.3,1.3),relleno(c,ruta([(-50,0),(-40,-34,10,-30),(50,-22,56,20),(20,10,-50,0)]),(255,190,160),(210,120,100),1,-34,20),[linea(c,-20+i*14,2,-24+i*14,22,(255,190,160),1,3) for i in range(5)],circ(c,-38,-12,4,(20,10,10)),c.restore()) for x,y in((360,850),(560,880),(250,900))];b=A(5,.25);[c.drawOval(skia.Rect.MakeXYWH(700+i*170,890+i*12,120,46),pin((190,90,120),b)) for i in range(2)];e=A(5,.42);X,Y=1370,720+16*math.sin(t*.9);relleno(c,ruta([(X-130,Y-120),(X-160,Y+60,X-110,Y+150),(X,Y+190,X+120,Y+140),(X+160,Y+30,X+120,Y-120),(X+70,Y-90,X+60,Y-20),(X,Y+10,X-60,Y-20),(X-70,Y-90,X-130,Y-120)]),(255,255,255),(170,190,220),.85*e,Y-120,Y+190);texto(c,"GRACIAS",X,Y+80,42,(200,40,50),e,"ExtraBold",sombra=False);rot(c,"una bolsa de plástico",1370,420,e,56,CO)
def mapa(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3
    if t<q(1)-.3 or t2>t>=q(1)-.3:
        s=t>=q(1)-.3;agua(m,t,330,8,1);c=m.lienzo(.4);suelo_(c,930);
        if not s:
            X=1450;caja(c,X-35,110,70,50,8,GR,(110,120,140));[caja(c,X+d*90-40,120,80,30,4,(70,110,190)) for d in(-1,1)];u=(t*.8)%1;[circ(c,X,140+190*((u+i/3)%1),14,AM,1-((u+i/3)%1),5) for i in range(3)];[flecha(c,X,330,X+d*170,200,CO,A(0,.4),8) for d in(-1,1)];rot(c,"las ondas rebotan en la superficie",860,640,A(0,.35),52,CO)
        else:
            barco(c,960,330+4*math.sin(t),.9);[c.drawArc(skia.Rect.MakeLTRB(960-r,400-r*.4,960+r,400+r),50,80,False,pin(CI,(1-u)*.9,7)) for u,r in(((t*.55+i/4)%1,40+540*((t*.55+i/4)%1)) for i in range(4))];[c.drawArc(skia.Rect.MakeLTRB(960-r,930-r,960+r,930+r*.4),230,80,False,pin(AM,(1-u)*.8,6)) for u,r in(((t*.55+i/4+.5)%1,40+500*((t*.55+i/4+.5)%1)) for i in range(4))];rot(c,"sonido hacia abajo, eco hacia arriba",960,100,A(1,.3),52,CI);b=A(1,.75);poli(c,[(1500,600),(1450,560),(1400,590),(1370,560),(1340,590),(1290,560),(1240,600),(1310,600),(1370,650),(1430,600),(1500,600)],(60,40,70),b,18)
    elif t<q(4)-.3:
        c=fondo(m,t,(14,50,100),(3,10,26));r=np.random.default_rng(6);k=R(2,.3,2,.8);z=R(3,.1,3,.6);N=0
        for j in range(12):
            for i in range(24):
                v=r.random();on=v<.27*k;h=.5+.5*math.sin(i*.7+j*1.1)*math.cos(j*.6);caja(c,300+i*55,170+j*55,51,51,4,tuple(lerp(a,b,h) for a,b in zip((20,70,150),(120,220,230))) if on else (10,16,32),None,(1-.75*z) if on else 1)
        dato(c,"27 %","cartografiado en detalle",960,960,A(2,.4,3),84,CI);e=A(3,.3);circ(c,1012,472,6,AM,e,glow=30);circ(c,1012,472,60+8*math.sin(t*4),AM,e,5,10);dato(c,"0,001 %","visto con cámaras",960,960,A(3,.35),84,AM)
    else:c=mar(m,t,1000);suelo_(c);esfera_sub(c,460,470+12*math.sin(t),1.1,t);k=A(4,.2);medusa(c,1250,440,1.6,t,(255,150,220),k);medusa(c,1560,620,1.1,t+1,(150,255,200),k);circ(c,1330,500,330,AM,k*.8,6,10,(20,16));rot(c,"un planeta por descubrir: el nuestro",960,960,A(4,.55),60,AM,"ExtraBold")
def cierre(m,t,q):c=mar(m,t,700);suelo_(c,980);esfera_sub(c,1350,560+14*math.sin(t*.7),1.0,t,1-sm(t,q(5)-.4,q(5)),.8);[medusa(c,1200+i*230,260+40*math.sin(t+i),.7,t+i,((120,200,255),(255,150,220),(150,255,200))[i],1-sm(t,q(5)-.4,q(5))) for i in range(3)];cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):c=mar(m,3,800);rape(c,1330,600,2.0,3);return c
# --- escena extra
def banquete(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t6=q(6)-.3
    if t<t2:
        k=R(1,.0,1,.7);c=mar(m,t,150+850*k) if t>=q(1)-.3 else mar(m,t,900);suelo_(c,lerp(1500,930,R(1,.4,1,.8))) if t>=q(1)-.3 else None
        ballena(c,900,(480 if t>=q(1)-.3 else lerp(-300,480,R(0,.3,0,1)))+10*math.sin(t),1.4,0);[circ(c,900+500*(((i*37)%50)/50-.5),(1000-((t*160+i*83)%1100)),5+i%4*2,(210,230,250),.4,3) for i in range(26)];dato(c,"30 toneladas","de comida, de golpe",1480,240,A(1,.45),84,AM)
    elif t<t6:
        c=mar(m,t,1000);suelo_(c,930);h=R(2,.55,3,.1);c.save();c.translate(0,120);ballena(c,960,640,1.25,0,1-h) if h<.99 else None;c.restore();b=max(h,0)
        if b>0:
            P=[(560,800),(760,740),(1000,770),(1240,850)];poli(c,P,(226,220,204),b,22);[c.drawPath(ruta([(700+i*56,760+i*3-8*abs(i-3)),(660+i*56,840,700+i*56,930)]),pin((226,220,204),b,13)) for i in range(8)];relleno(c,ruta([(1230,830),(1330,780,1480,880),(1500,930),(1240,920)]),(226,220,204),(160,150,140),b,780,930);circ(c,1300,876,15,(40,36,40),b)
        s=A(2,.1,3)
        for i in range(2):
            x,y,d=lerp(-300,500,R(2,.05,2,.35)) if i==0 else lerp(2200,1420,R(2,.1,2,.4)),560-60*i+12*math.sin(t+i),1 if i==0 else -1;c.save();c.translate(x,y);c.scale(d*1.2,1.2);relleno(c,ruta([(180,10),(120,-60,-20,-54),(-140,-30,-200,-4),(-250,-60),(-236,0),(-250,50),(-200,10),(-60,60,180,10)]),(110,116,130),(60,64,80),s,-60,60);forma(c,[(-10,-52),(-40,-96),(-60,-46)],(90,96,112),None,s);circ(c,130,-14,7,(10,10,14),s);c.restore()
        [poli(c,[(760+i*150+j*12,600-i*24+14*math.sin(j*.6+t*4+i)) for j in range(12)],(210,150,160),s,16) for i in range(3)]
        e=A(3,.1);[(c.save(),c.translate(480+i*190+14*math.sin(t+i),960+(i%2)*16),c.drawOval(skia.Rect.MakeLTRB(-34,-28,34,8),pin((240,120,90),e)),[linea(c,z*28,-8,z*(48+j*7),-24+j*16+4*math.sin(t*6+j),(240,120,90),e,5) for z in(-1,1) for j in range(3)],[circ(c,z*10,-34,5,BL,e) for z in(-1,1)],c.restore()) for i in range(6)]
        g=A(4,.1);r=np.random.default_rng(5)
        for i in range(34):u=r.random();x=560+680*u;y=np.interp(x,[560,760,1000,1240],[800,740,770,850])-8;l=46+40*r.random();w=8*math.sin(t*2+i);poli(c,[(x,y),(x+w*.4,y-l*.6),(x+w,y-l)],(255,110,150),g*(1-0),7);[linea(c,x+w,y-l,x+w+z*12,y-l-18,(255,170,190),g,5) for z in(-1,0,1)]
        rot(c,"tiburones dormilones",960,250,A(2,.12,2,.6),54,CI);rot(c,"los pequeños",960,250,A(3,.1,4),54,CO);rot(c,"gusanos sin boca ni estómago",960,250,A(4,.1,5),54,(255,150,180));dato(c,"décadas","de comida",960,230,A(5,.3),110,AM)
    else:
        c=fondo(m,t,(90,120,180),(230,170,130),0,BL);ciudad_(c,960,t,.6,1,6,0,1920,.8);caja(c,-10,950,1940,140,0,(80,84,100),(44,46,58));caja(c,420,400,1080,560,16,(240,240,246),(180,186,204));caja(c,400,360,1120,150,16,VE,(40,130,80));texto(c,"SUPERMERCADO GRATIS",960,456,76,BL,1,"ExtraBold");[caja(c,470+i*260,580,210,220,10,(255,236,180)) for i in range(4)];[circ(c,500+i*42+(i//5)*50,760-(i%3)*34,15,(CO,AM,VE,(230,130,60))[i%4]) for i in range(20)];[persona(c,x,1010,e,co,brazo=.3) for x,e,co in((560,1.3,GR),(720,1.1,CI),(850,.8,AM),(950,.7,CO))]
