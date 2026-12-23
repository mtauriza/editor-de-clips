from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
def liso(c,t):
    """Fondo liso con trazos de sismógrafo que se deslizan: nunca queda del todo quieto."""
    velo(c,1,(16,24,48));r=np.random.default_rng(12)
    for j,(y,v,A) in enumerate(((170,70,34),(540,110,60),(920,85,40))):
        P=[]
        for i in range(0,W+16,8):u=(i+t*v)/260+j*3.1;e=.12+max(0,math.sin(u*.9))**6+.5*max(0,math.sin(u*.37+1))**8;P.append((i,y+A*e*math.sin(u*17+2*math.sin(u*5))))
        poli(c,P,CI,.085,3)
    for i in range(46):a,b,d,f=r.random(4);circ(c,(a*W+t*(6+16*d))%W,(b*H-t*(5+12*f))%H,1.6+2.2*d,BL,.10+.12*(.5+.5*math.sin(t*1.3+i)))
def edif(c,x,y,w,h,k=0.,co=(92,102,140),luz=1.,s=1):
    """Edificio que se inclina k (cizalla)."""
    c.save();c.translate(x,y);c.skew(-k,0);caja(c,-w/2,-h,w,h,4,co,tuple(v*.45 for v in co));r=np.random.default_rng(s);nx=max(2,int(w/34));ny=int(h/44)
    for i in range(nx):
        for j in range(ny):caja(c,-w/2+(i+.5)*w/nx-8,-h+20+j*44,16,22,2,(255,218,140) if r.random()<.6*luz else (40,48,74))
    c.restore()
def ciudad(c,t,f,y=930):
    r=np.random.default_rng(5)
    for i in range(13):w=95+60*r.random();h=170+330*r.random()*(1-.5*abs(i-6)/6);co=(70+30*r.random(),82,120+30*r.random());edif(c,70+i*150,y+12*r.random(),w,h,f*.09*math.sin(t*(7+3*r.random())+i)*(h/350),co,1,i)
def gancho(m,t,q):
    f=sm(t,q(1,.75),q(2,.1))*(1-sm(t,q(3,.0),q(3,.5)));b=sm(t,q(4)-.3,q(4,.8));paisaje(m,t,ocaso=1,nubes=.5,monte=.8,sol=(1.45,.40),hor=.2);c=m.lienzo(.4);c.save();c.translate(16*f*math.sin(t*31),12*f*math.sin(t*37)-b*900)
    ciudad(c,t,f);c.drawRect(skia.Rect.MakeLTRB(-60,930,1980,3000),pin((70,52,44)));capas(c,930,1);c.restore()
    r=np.random.default_rng(3)
    if f>0:[c.drawCircle(r.random()*W,930-60*r.random(),60+90*r.random(),pin((190,170,150),.16*f,blur=40)) for _ in range(26)]
    subir(c,"¿firme?",960,230,t,q(1,.55),q(2),z=96,p="ExtraBold");subir(c,"¿De dónde sale esa fuerza?",960,230,t,q(3,.05),q(3,.6),z=64,p="Bold");subir(c,"¿Y por qué nadie avisa?",960,230,t,q(3,.62),q(4),z=64,p="Bold");titulo(c,t,q.f[4]-.2,"¿Qué provoca","un terremoto?",120)
def capas(c,y0,a=1.):
    r=np.random.default_rng(9)
    for j,(co,h) in enumerate((((112,82,62),0),((92,66,54),170),((74,52,48),380),((58,40,44),620),((46,30,38),900))):
        P=[(-60,y0+h+(0 if j==0 else 26*math.sin(x*.004+j*2))) for x in range(1)]+[(x,y0+h+(0 if j==0 else 26*math.sin(x*.004+j*2))) for x in range(-60,2000,40)]+[(1980,y0+2100),(-60,y0+2100)];forma(c,P,co,tuple(v*.7 for v in co),a)
        for _ in range(16):x,y=r.random()*W,y0+h+40+130*r.random();circ(c,x,y,4+9*r.random(),tuple(v*1.25 for v in co),.6*a)
AF=[(0,0),(60,-30),(130,-26),(190,10),(196,60),(240,80),(290,74),(250,150),(214,210),(212,290),(170,370),(120,400),(88,360),(74,280),(60,200),(40,150),(-30,140),(-70,90),(-50,40)]
SA=[(-30,140),(-62,92),(-120,60),(-190,20),(-240,30),(-262,90),(-250,150),(-206,230),(-196,320),(-204,420),(-190,500),(-168,496),(-150,420),(-110,370),(-70,320),(-34,250),(-6,190)]
def cont(c,P,x,y,e,co,a=1.,rot=0.):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(e,e);q=skia.Path();q.moveTo(*P[0]);n=len(P)
    for i in range(n):A,B=P[i],P[(i+1)%n];q.quadTo(*A,(A[0]+B[0])/2,(A[1]+B[1])/2)
    q.close();c.drawPath(q,pin(co,a));c.drawPath(q,pin(tuple(min(255,v*1.35) for v in co),a,5));c.restore()
def placas(m,t,q):
    t1=q(1)-.35;t3=q(3)-.35;t4=q(4)-.35;t5=q(5)-.35
    if t<t1:
        paisaje(m,t,dia=1,nubes=.5,monte=.6,sol=(1.5,.82));c=m.lienzo(.35);capitulo(c,1,"Vives sobre una balsa",t);x=lerp(0,70,sm(t,.5,t1));persona(c,900+x,970,1.6,CI);casa(c,560+x,960,1.5);arbol(c,1300+x,965,1.6);flecha(c,840,1035,1100,1035,AM,sm(t,q(0,.5),q(0,.7)),10);return
    if t<t3:
        m.cielo(40+t*.3,8,.6,.6);k=sm(t,q(1,.35),q(1,.8));m.esfera(960,540,370,0,rot=.42+t*.012,T=t,L=(-.35,.35,.85));c=m.lienzo(.45);rr=.42+t*.012;[borde_globo(c,L,rr,.35,960,540,370,(255,120,60),.95,k,7) for L in BD+[FD]]
        subir(c,"partida en trozos",960,1010,t,q(1,.35),q(2),z=54,p="Bold",co=(255,160,110));subir(c,"Placas tectónicas",960,1015,t,q(2,.1),t3,z=70,p="ExtraBold",co=AM);return
    if t<t4:
        paisaje(m,t,dia=1,nubes=.4,monte=.0,hor=.55,sol=(1.5,.86));c=m.lienzo(.35);c.drawRect(skia.Rect.MakeLTRB(0,560,W,H),pin((190,64,26)));p=pin(BL);p.setShader(lin(0,560,0,H,(226,96,36),(120,28,16)));c.drawRect(skia.Rect.MakeLTRB(0,560,W,H),p)
        for s in(-1,1):
            for j in range(3):
                for i in range(18):z=i/18*2*pi+t*.35*s;R=70+j*48;circ(c,960+s*440+R*2.1*math.cos(z),810+R*math.sin(z),7,(255,190,90),.35+.3*math.sin(i+t))
                c.drawOval(skia.Rect.MakeLTRB(960+s*440-(70+j*48)*2.1,810-(70+j*48),960+s*440+(70+j*48)*2.1,810+70+j*48),pin((255,170,80),.30,5))
        d=lerp(0,34,sm(t,t3,t4))
        for s,co in((-1,(120,96,74)),(1,(104,84,70))):caja(c,960+s*(490+d)-485,440,970,130,18,co,tuple(v*.55 for v in co));caja(c,960+s*(490+d)-485,424,970,26,12,(88,150,90))
        casa(c,430-d,428,1.0);arbol(c,1500+d,428,1.1);arbol(c,640-d,428,.8);texto(c,"placa",470-d,520,40,BL,1,"Bold");texto(c,"placa",1450+d,520,40,BL,1,"Bold");texto(c,"roca sólida, pero blanda y caliente",960,1010,48,BL,ap(t,q(3,.2),t4),"Bold");return
    if t<t5:
        m.cielo(0,0,.6,0);c=m.lienzo(0);liso(c,t);k=sm(t,q(4,.35),q(4,.95));forma(c,[(500,1080),(520,520),(620,380),(800,340),(980,380),(1080,520),(1100,1080)],(238,190,156),(190,132,104));L=lerp(0,70,k);caja(c,610,330-L,380,360+L,150,(255,236,228),(240,190,176));c.drawArc(skia.Rect.MakeLTRB(640,560,960,720),200,140,False,pin((255,255,255),.7,8))
        linea(c,1160,330-L,1160,330,AM,1,6);linea(c,1130,330-L,1190,330-L,AM,1,6);linea(c,1130,330,1190,330,AM,1,6);texto(c,"unos centímetros",1480,300,56,AM,sm(t,q(4,.2),q(4,.4)),"ExtraBold");texto(c,"por año",1480,360,44,BL,sm(t,q(4,.2),q(4,.4)),"Bold");return
    m.cielo(0,0,.6,0);c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(14,60,110),(8,34,72)));c.drawRect(skia.Rect.MakeWH(W,H),p);r=np.random.default_rng(2)
    for i in range(40):x,y=r.random()*W,r.random()*H;onda(c,x,x+90,y,4,45,t*2+i,(120,190,230),.25,3)
    ab=sm(t,q(5,.2),q(5,.95));ju=ap(t,q(6,.35),q.d+1);d=lerp(0,330,ab)*(1-.86*ju);cont(c,SA,960-d*.9+30,250,1.45,(110,170,110),1,-ab*6*(1-ju));cont(c,AF,960+d*.6,250,1.45,(206,170,100),1,ab*5*(1-ju))
    if ab>0:texto(c,f"{100*ab:.0f} millones de años",960,150,64,AM,ap(t,q(5,.2),q(6)),"ExtraBold")
    texto(c,"Sudamérica",960-d*.9-240,560,36,BL,1,"Bold");texto(c,"África",960+d*.6+210,470,36,BL,1,"Bold");subir(c,"todavía encajan",960,150,t,q(6,.5),q.d-.2,z=64,p="ExtraBold",co=AM)
BORDES=[[(-18,66),(-35,55),(-30,45),(-28,38),(-42,28),(-46,20),(-44,10),(-25,1),(-14,-8),(-13,-20),(-14,-35),(-10,-45),(0,-54),(28,-50),(50,-35),(70,-25),(66,-10),(66,5),(58,13),(45,12),(40,18),(35,28),(36,37)],
[(70,-25),(80,-40),(100,-49),(130,-50),(160,-58)],[(-30,38),(-10,36),(5,37),(14,38),(22,35),(30,35),(36,37),(45,35),(55,27),(65,26),(70,33),(80,30),(90,27),(96,22),(94,12),(100,-2),(106,-8),(118,-11),(130,-7)],
[(140,34),(143,25),(147,15),(140,9),(132,5)],[(-107,20),(-104,10),(-103,0),(-110,-20),(-112,-35),(-130,-55),(-170,-64)],[(40,12),(37,3),(30,-5),(34,-15),(36,-22)],[(-103,0),(-90,1),(-80,1)],[(-112,-35),(-95,-37),(-76,-45)]]
FUEGO=[(-75,-45),(-73,-33),(-71,-22),(-76,-15),(-82,-6),(-80,0),(-82,7),(-87,11),(-95,15),(-105,19),(-108,22),(-115,31),(-122,36),(-125,42),(-130,50),(-135,57),(-145,60),(-155,56),(-170,52),(-188,52),(-200,53),(-210,45),(-217,40),(-220,34),(-229,30),(-235,20),(-233,10),(-230,-3),(-215,-4),(-205,-6),(-195,-12),(-188,-20),(-175,-16),(-175,-28),(-182,-38),(-192,-45)]
def denso(L,n=8):
    r=np.random.default_rng(len(L));o=[]
    for (a,b),(d,e) in zip(L,L[1:]):
        for i in range(n):u=i/n;o.append((lerp(a,d,u)+1.6*(r.random()-.5),lerp(b,e,u)+1.6*(r.random()-.5)))
    return o+[L[-1]]
BD=[denso(L) for L in BORDES];FD=denso(FUEGO)
def proy(lon,lat,rot,tilt,cx,cy,R):
    """Misma proyección que esfera(): devuelve x, y, profundidad."""
    f=2*pi*(lon/360+.5-rot);la=math.radians(lat);kx,ky,kz=math.cos(la)*math.sin(f),math.sin(la),math.cos(la)*math.cos(f);ct,st=math.cos(tilt),math.sin(tilt);return cx+R*kx,cy-R*(ct*ky-st*kz),st*ky+ct*kz
def borde_globo(c,L,rot,tilt,cx,cy,R,co,a,k=1.,w=6):
    P=[]
    for lon,lat in L[:max(2,int(len(L)*k))]+[None] if False else L[:max(2,int(len(L)*k))]:
        x,y,z=proy(lon,lat,rot,tilt,cx,cy,R)
        if z>.03:P.append((x,y))
        else:
            if len(P)>1:poli(c,P,co,a,w,12)
            P=[]
    if len(P)>1:poli(c,P,co,a,w,12)
def anillo(m,t,q):
    t2=q(2)-.35;t4=q(4)-.35;t7=q(7)-.35
    if t<t4 or t>=t7:
        r0=.42+.02*(t-0) if t<t2 else lerp(.42+.02*t2,.04,sm(t,t2,q(2,.35))) if t<t4 else .1+.03*(t-t7);m.cielo(70,8,.6,.6);R=400;m.esfera(960,540,R,0,rot=r0,tilt=.12,T=t,L=(-.25,.3,.92));c=m.lienzo(.45);pr=lambda L,i=0:proy(*L,r0,.12,960,540,R)
        if t<t4:
            capitulo(c,5,"¿Dónde tiembla más?",t);r=np.random.default_rng(8);k=sm(t,q(0,.35),q(1,.3))
            for L in BD+[FD]:
                for P in L[::2]:
                    x,y,z=pr(P);u=r.random();dx,dy=26*(r.random()-.5),26*(r.random()-.5);s=5+8*r.random()
                    if z>.05:circ(c,x+dx,y+dy,s,(255,120,90),.85*sm(k,u*.8,u*.8+.2)*(1 if t<t2 else .35),glow=8)
            for L in BD:borde_globo(c,L,r0,.12,960,540,R,AM,ap(t,q(1,.3),t2+1)*.9)
            b=sm(t,q(2,.2),q(2,.9));borde_globo(c,FD,r0,.12,960,540,R,(255,80,40),sm(t,q(2,.1),q(2,.2)),b,12)
            for n,P,u in(("Chile",(-71,-33),.42),("Alaska",(-150,61),.55),("Japón",(138,37),.72),("Nueva Zelanda",(174,-41),.92)):
                x,y,z=pr(P);a=sm(t,q(2,u),q(2,u)+.4);circ(c,x,y,9,BL,a,glow=12);d=1 if x>960 else -1;texto(c,n,960+d*(R+60),y+10,40,BL,a,"Bold",al="l" if d>0 else "r");linea(c,x,y,960+d*(R+46),y,BL,a*.6,2)
            subir(c,"los bordes de las placas",960,75,t,q(1,.35),t2,z=50,p="Bold",co=AM);subir(c,"Cinturón de fuego",960,80,t,q(3,.05),t4,z=66,p="ExtraBold",co=(255,130,80));subir(c,"4 de cada 5 de los más grandes",960,1030,t,q(3,.45),t4,z=50,p="Bold")
        else:
            r=np.random.default_rng(3);T_=[L for L in BD+[FD] for L in L]
            for i in range(46):
                P=T_[int(r.random()*len(T_))];e=(t*.5+r.random())%1;x,y,z=pr(P)
                if z>.05:circ(c,x,y,4+30*e,CI,(1-e)*.9,3,6)
            subir(c,"cientos de temblores pequeños por día",960,80,t,q(7,.4),q.d-.2,z=50,p="Bold")
        return
    paisaje(m,t,dia=1,nubes=.5,monte=0,hor=.62,sol=(.5,.87));c=m.lienzo(.35);s=q(4,.45);e=t-s;v=sm(t,q(5)-.2,q(5,.2));w=sm(t,q(6)-.35,q(6,.1));lev=sm(e,0,.35)
    fondo=lambda x:930-120*lev*math.exp(-((x-520)/230)**2)-(max(0,x-1150)/690)**1.5*440
    def sup(x):
        if e<=0:return 470+4*math.sin(x*.02+t*2)
        d=e*150 if w<=0 else 0;h=100*math.exp(-e*1.1)*math.exp(-((x-520)/230)**2);
        if v>0 or e>1:
            pos=520+(t-s)*105;h+=26*math.exp(-((x-pos)/190)**2)*(1-w)*min(1,e)
        if w>0:
            u=sm(t,q(6)-.35,q(6,.9));pos=lerp(1080,1520,u);h=lerp(26,235,u**1.6)*math.exp(-((x-pos)/(lerp(190,95,u) if x<pos else lerp(190,55,u)))**2)
        return 470-h+4*math.sin(x*.02+t*2)
    X=range(-20,1961,20);A=[(x,min(sup(x),fondo(x)+2)) for x in X];forma(c,A+[(1960,1100),(-20,1100)],(40,130,190),(8,40,84));poli(c,A,(220,245,255),.8,5);F=[(x,fondo(x)) for x in X];forma(c,F+[(1960,1100),(-20,1100)],(150,116,84),(70,48,40));poli(c,[(440,1090),(490,1000),(520,fondo(520))],(30,10,10),1,12)
    sh=6*max(0,1-e/2)*math.sin(t*40) if e>0 else 0;circ(c,480+sh,1010,20,CO,1,glow=34);flecha(c,640,1010,640,880,CO,ap(t,s,q(5)),14);casa(c,1800,fondo(1800)+6,1.1);barco(c,900,sup(900)+4,.55) if w<=0 else None
    subir(c,"el fondo se levanta y empuja el agua",960,110,t,q(4,.45),q(5)-.2,z=52,p="Bold");subir(c,"mar abierto: casi no se nota",960,110,t,q(5,.3),q(5,.7),z=52,p="Bold");subir(c,"rápido como un avión",960,110,t,q(5,.72),q(6)-.2,z=56,p="Bold",co=BL);subir(c,"cerca de la costa: se frena y crece",960,110,t,q(6,.1),t7,z=52,p="Bold")
def bloque(c,s,des,dob,y0=360,y1=860):
    """Bloque a un lado de la falla vista en perspectiva simple (planta)."""
    xs=[960+s*i*24 for i in range(0,41)];f=lambda x:-s*(des+dob*(1-math.exp(-abs(x-960)/260)));co=(126,104,78) if s<0 else (108,90,72);P=[(x,y0+f(x)) for x in xs]+[(x,y1+f(x)) for x in xs[::-1]];forma(c,P,co,tuple(v*.6 for v in co))
    for k in range(1,6):y=y0+(y1-y0)*k/6;poli(c,[(x,y+f(x)) for x in xs],(236,216,170) if k==3 else (70,54,44),.95 if k==3 else .6,14 if k==3 else 4)
def traba(m,t,q):
    t3=q(3)-.35;t5=q(5)-.35;m.cielo(0,0,.6,0);c=m.lienzo(0);liso(c,t)
    if t3<=t<t5:
        s=q(4,.8);k=sm(t,q(3,.35),s)*(1 if t<s else 0);e=t-s;v=0 if e<0 else 90*math.exp(-e*2.5)*math.sin(e*38);h=330*k;P=[(420+1080*i/40,640-h*math.sin(pi*i/40)-v*math.sin(pi*i/40)) for i in range(41)] if e<0 or True else []
        if e>0:
            P=[(420+560*i/40+0,640+v*(i/40)**2-60*(i/40)) for i in range(41)];poli(c,[(1010+500*i/40,600-v*(1-i/40)**2) for i in range(41)],(255,206,90),.0,60)
        poli(c,P,(250,204,90),1,58);[linea(c,P[i][0],P[i][1]-26,P[i][0],P[i][1]-(4 if i%4 else -6),(90,60,20),.9,4) for i in range(2,39)]
        for x,s_ in((400,-1),(1520 if e<0 else 1520,1)):
            if s_<0 or e<0:caja(c,x-70,560,140,150,50,(226,176,140),(180,126,98))
        if e<0:
            r=k;barra(c,560,860,800,46,r,tuple(lerp(a,b,r) for a,b in zip(CI,CO)));texto(c,"energía guardada",960,840,44,BL,1,"Bold")
        else:
            for i in range(14):z=i*2*pi/14;u=min(1,e*1.6);linea(c,980+(80+260*u)*math.cos(z),600+(80+260*u)*math.sin(z),980+(130+330*u)*math.cos(z),600+(130+330*u)*math.sin(z),CO,1-u,8,10)
            texto(c,"¡se suelta!",960,300,100,CO,sm(e,0,.2),"ExtraBold")
        return
    if t<t3:
        capitulo(c,2,"La regla que se dobla",t);d=90*sm(t,q(2,.05),q(2,1));bloque(c,-1,0,-d*-1 if False else d);bloque(c,1,0,d)
        a=1;jag(c,a);flecha(c,330,330-0,330,190,AM,ap(t,q(0,.4),t3)*1,14) if False else None;flecha(c,300,300+d,300,440+d,AM,1,14);flecha(c,1620,930-d,1620,790-d,CI,1,14)
        subir(c,"falla",960,300,t,q(1,.1),q(2),z=70,p="ExtraBold",co=CO);subir(c,"ásperas: se traban",960,970,t,q(1,.6),q(2),z=50,p="Bold");subir(c,"el borde no se mueve… la roca se dobla",960,970,t,q(2,.35),t3,z=50,p="Bold",co=AM);circ(c,960,610,70+8*math.sin(t*5),CO,ap(t,q(1,.7),t3),6,12);return
    s=q(5,.35);e=t-s;k=0 if e<0 else 1-math.exp(-e*6);sh=0 if e<0 else 16*math.exp(-e*.7);c.save();c.translate(sh*math.sin(t*37),sh*math.sin(t*43));d=90*(1-k);bloque(c,-1,90*k,d);bloque(c,1,90*k,d);jag(c,1)
    if e>0:
        for i in range(5):u=(e*.45-i*.17);circ(c,960,610,max(1,u)*1 if u<=0 else u*900,(255,150,110),max(0,1-u)*.8*(u>0),8,10)
    c.restore();subir(c,"Eso es un terremoto",960,230,t,q(5,.05),q(6),z=80,p="ExtraBold",co=CO);subir(c,"siglos de empuje, en segundos",960,985,t,q(5,.5),q(6,.1),z=50,p="Bold");subir(c,"llevaba mucho tiempo aguantando",960,985,t,q(6,.35),q.d-.2,z=50,p="Bold")
def jag(c,a):
    P=[(960+(14 if i%2 else -14),240+i*24) for i in range(32)];poli(c,P,(30,12,10),a,16);poli(c,P,(255,110,70),a*.8,4,8)
def corte(c,y0=430):
    capas(c,y0);c.drawRect(skia.Rect.MakeLTRB(-20,y0-14,W+20,y0+8),pin((84,140,84)))
def ondas(m,t,q):
    t4=q(4)-.35;t5=q(5)-.35;paisaje(m,t,dia=1,nubes=.45,monte=.8,hor=.60,sol=(1.55,.88));c=m.lienzo(.35);hx,hy=520,850
    if t<t5:
        s=q(3,.1);sac=ap(t,q(3,.3),t4,1.);xs=9*sac*math.sin(t*26);corte(c);casa(c,1480+xs,426,1.5);arbol(c,1650+xs*1.3,426,1.3,mece=8*sac*math.sin(t*20));casa(c,1300+xs*.8,426,1.1)
        r=np.random.default_rng(4);poli(c,[(hx-140,H+10),(hx-60,960),(hx,hy),(hx+50,740),(hx+120,600)],(24,10,10),1,12);circ(c,hx,hy,24+5*math.sin(t*8),CO,1,glow=36)
        etiqueta(c,"hipocentro",hx,hy,820,960,t,q(0,.35),q(2),CO,46);a=ap(t,q(0,.6),q(2));linea(c,hx,hy,hx,430,BL,a,4,0,dash=(14,12));circ(c,hx,428,16,AM,a,glow=20);texto(c,"epicentro",hx,370,46,AM,a,"Bold")
        cl=skia.Path();cl.addRect(skia.Rect.MakeLTRB(0,430,W,H));c.save();c.clipPath(cl)
        if t<q(2)-.2:
            for i in range(6):u=((t-q(1))*.28-i*.16);circ(c,hx,hy,1500*(u%1),(255,220,190),.75*(1-u%1),6) if u>0 else None
        p=ap(t,q(2)-.2,t5)
        for i in range(5):u=((t-q(2))*.32-i*.05);circ(c,hx,hy,1500*(u%1.25),CI,p*(.85 if i%2==0 else .4)*(1-sm(u%1.25,.8,1.2)),9) if u>0 else None
        if t>s:
            for i in range(4):u=((t-s)*.19-i*.05);R=1500*(u%1.25);circ(c,hx,hy,R,CO,(1-sm(u%1.25,.8,1.2)),13) if u>0 else None
        c.restore();capitulo(c,3,"Un aviso escondido",t);subir(c,"ondas P: rápidas, un golpe seco",1000,120,t,q(2,.1),q(3),z=52,p="Bold",co=BL);subir(c,"ondas S: más lentas y más dañinas",1000,120,t,q(3,.05),t4,z=52,p="Bold",co=BL)
        a=ap(t,t4,t5);panel(c,700,560,1130,370,a,op=.95)
        if a>0:
            n=300;k=sm(t,q(4)-.3,q(4,.7));P=[]
            for i in range(int(n*k)+2):u=i/n;am=8+70*math.exp(-((u-.24)/.05)**2)*(u>.18)+12*(u>.3)+145*math.exp(-((u-.66)/.10)**2)*(u>.55);P.append((740+1050*u,760+am*math.sin(i*1.15)*(.7+.3*math.sin(i*.37))))
            poli(c,P,BL,a,3);texto(c,"P",990,640,50,CI,a*(k>.25),"ExtraBold");texto(c,"S",1420,615,50,CO,a*(k>.6),"ExtraBold");b=a*sm(t,q(4,.55),q(4,.75));flecha(c,1080,890,1310,890,AM,b,6);flecha(c,1310,890,1080,890,AM,b,6);texto(c,"segundos de ventaja",1195,860,36,AM,b,"Bold")
        return
    corte(c);tm=(t-t5);ciu=1540;casa(c,ciu-120,426,1.3);edif(c,ciu+90,428,130,260,0,s=3);persona(c,ciu-300,428,.9,AM,brazo=.5+.5*math.sin(t*6) if t>q(5,.6) else 0);cl=skia.Path();cl.addRect(skia.Rect.MakeLTRB(0,430,W,H));c.save();c.clipPath(cl);R=min(1500,130+(t-t5)*52);[circ(c,340,820,max(1,R-i*24),CO,.95-.2*i,12) for i in range(4)];c.restore();circ(c,340,820,22,CO,1,glow=36)
    for i,x in enumerate((330,560,790)):linea(c,x,426,x,350,(60,66,90),1,8);circ(c,x,340,18,VE if t>q(5,.15+.1*i) else (90,96,120),1,glow=20 if t>q(5,.15+.1*i) else 0)
    a=ap(t,q(5,.4),q.d);[c.drawArc(skia.Rect.MakeLTRB(560-r_,330-r_,560+r_,330+r_),-60,60,False,pin((20,110,70),a*(1-r_/1100),7)) for r_ in[(t*420+i*220)%1100 for i in range(5)]]
    g=ap(t,q(5,.55),q.d);panel(c,1180,40,650,110,g,op=.95,borde=CO);texto(c,"ALERTA SÍSMICA",1505,115,58,CO,g*(.6+.4*math.sin(t*9)),"ExtraBold");texto(c,"sensores",560,290,36,(20,40,90),1,"Bold",sombra=False)
    subir(c,"hasta 1 minuto para ponerte a salvo",1080,960,t,q(6,.35),q.d-.2,z=54,p="Bold",co=AM)
def magnitud(m,t,q):
    t3=q(3)-.35;t5=q(5)-.35
    if t<t3:
        m.cielo(0,0,.6,0);c=m.lienzo(0);liso(c,t);capitulo(c,4,"Un número que engaña",t);z=sm(t,q(2)-.2,q(2,.5));e=lerp(1,.105,z);r6=46;r7=r6*32**(1/2)*1.0;r8=r6*1000**.5
        for x,R,n,co,a in((420,r6,"6",CI,1),(1050,r7,"7",AM,sm(t,q(1,.0),q(1,.5))),(1180,r8,"8",CO,z)):
            X=lerp(x,{"6":150,"7":300,"8":1180}[n],z);R=R*lerp(1,.32,z)*(a if n!="6" else 1);circ(c,X,540,R,co,.92*min(1,a*2),glow=24);texto(c,n,X,540+(R*.16 if n=="8" else max(R,20)+80 if n=="6" or z>.5 else 40),90 if n!="8" else 190,BL if n!="7" or z>.5 else (40,24,8),min(1,a*2),"ExtraBold")
        texto(c,"¿un poquito más?",960,180,60,BL,ap(t,q(0,.4),q(1,.2)),"Bold");texto(c,"32 veces más energía",960,1000,72,AM,ap(t,q(1,.45),q(2)),"ExtraBold");texto(c,"unas 1.000 veces más",430,1000,60,CO,sm(t,q(2,.5),q(2,.7)),"ExtraBold");return
    if t<t5:
        m.cielo(0,0,.6,0);c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(12,50,96),(8,30,66)));c.drawRect(skia.Rect.MakeWH(W,H),p);s=q(3,.3);cont(c,SA,1800,60,1.7,(110,150,110));cont(c,[(0,0),(26,40),(20,90),(-14,130),(-50,160),(-70,150),(-30,110),(-16,60),(-20,10)],250,170,1.5,(196,160,110));texto(c,"Japón",330,270,42,BL,1,"Bold");px,py=1452,735;texto(c,"Valdivia",px-30,py+100,46,BL,1,"Bold",al="r")
        for i in range(8):e=(t-s)*.17-i*.085;circ(c,px,py,1500*(e%1.0),CI,.85*(1-(e%1.0)*.75),8,6) if 0<e<2 else None
        circ(c,px,py,24+6*math.sin(t*7),CO,1,glow=40);texto(c,"9,5",820,300,190,CO,sm(t,q(3,.72),q(3,.85)),"ExtraBold");texto(c,"1960",820,395,56,BL,sm(t,q(3,.5),q(3,.6)),"Bold");a=sm(t,q(4,.1),q(4,.3));linea(c,px+20,py-130*a,px+36,py+230*a,CO,a,14,14);etiqueta(c,"casi 1.000 km de rotura",px+30,py+120,1210,985,t,q(4,.15),t5,CO,44);texto(c,"Mapa esquemático",1720,1050,24,BL,.8,"Medium");return
    g=sm(t,q(6)-.2,q(6,.15));paisaje(m,t,dia=1,nubes=.4,monte=.7,hor=.45,sol=(1.55,.88));c=m.lienzo(.35);y=600;capas(c,y);w=t*9
    f=lambda x:(8+38*g)*math.sin(x*.012-w)*(x>960)+8*math.sin(x*.012-w)*(x<=960);X=range(960,1960,20);forma(c,[(x,y-4+f(x)) for x in X]+[(1940,900),(960,900)],(216,150,190) if g>.5 else (150,120,90),(150,90,130) if g>.5 else (110,84,66),.96)
    edif(c,520,y+4+f(520),190,360,.012*math.sin(w),s=4);edif(c,1420,y+6+f(1420),190,360,(.02+.13*g)*math.sin(w*.9),s=4);texto(c,"roca firme",500,800,48,BL,1,"Bold");texto(c,"suelo blando",1440,800,48,BL,1,"Bold");subir(c,"también importan: profundidad, distancia y suelo",960,130,t,q(5,.3),q(6),z=48,p="Bold",co=BL);subir(c,"como gelatina",1420,960,t,q(6,.6),q.d-.2,z=64,p="ExtraBold",co=AM)
def predecir(m,t,q):
    t2=q(2)-.35;t3=q(3)-.35;t4=q(4)-.35;t6=q(6)-.35;t7=q(7)-.35
    if t<t2:
        m.cielo(0,0,.6,0);c=m.lienzo(0);liso(c,t);capitulo(c,6,"¿Se puede predecir?",t);k=sm(t,q(0,.8),q(0,.95))
        for i,(n,s) in enumerate((("¿DÍA?","??"),("¿HORA?","--:--"),("¿LUGAR?","¿?"))):x=230+i*500;panel(c,x,320,460,380,1,op=1,borde=CO if k>.5 else BL);caja(c,x,320,460,92,24,CO);texto(c,n,x+230,385,48,BL,1,"ExtraBold");texto(c,s,x+230,600,120,GR,1,"ExtraBold");[linea(c,x+60,470+0,x+60+340*k,470+200*k,CO,k,16),linea(c,x+400,470,x+400-340*k,470+200*k,CO,k,16)] if k>0 else None
        subir(c,"No.",960,220,t,q(0,.85),q(1),z=120,p="ExtraBold",co=CO);subir(c,"si alguien lo asegura, desconfía",960,850,t,q(1,.65),t2,z=56,p="Bold",co=AM);return
    if t<t3:
        rr=lerp(.14,.22,sm(t,t2,t3));m.cielo(60,8,.6,.6);m.esfera(960,540,400,0,rot=rr,tilt=.1,T=t,L=(-.2,.2,.95));c=m.lienzo(.45);k=sm(t,q(2,.08),q(2,.45))
        for L in BD+[FD]:borde_globo(c,L,rr,.1,960,540,400,CO,.35*k,1,34);borde_globo(c,L,rr,.1,960,540,400,(255,190,120),.9*k,1,6)
        subir(c,"dónde: sí lo sabemos",960,90,t,q(2,.15),q(2,.6),z=52,p="Bold");subir(c,"la clave: construir bien",960,1035,t,q(2,.65),t3,z=56,p="ExtraBold",co=AM);texto(c,"Esquema ilustrativo",1720,1050,24,BL,.8,"Medium");return
    if t<t4:
        paisaje(m,t,ocaso=.6,dia=.4,nubes=.4,monte=.6,sol=(1.6,.8));c=m.lienzo(.35);f=ap(t,q(3,.1),t4);w=t*4.2;cae=sm(t,q(3,.55),q(3,.85));c.save();c.translate(7*f*math.sin(t*30),0)
        edif(c,1300,930,220,560,.11*f*math.sin(w),(80,130,150),1,6);caja(c,1180,930,240,26,8,VE)
        c.save();c.translate(620+100,930);c.rotate(-0+24*0);c.translate(-100,0);n=8
        for j in range(n):h=70;off=cae*((j-1)*34 if j>1 else 0)+(5*f*math.sin(t*28+j) if cae<1 else 0);rot=cae*(j*2.2);c.save();c.translate(off,-j*h*(1-.38*cae));c.rotate(rot);caja(c,-110,-h,220,h-3,3,(150,130,124),(90,76,74));[caja(c,-90+i*48,-h+18,28,30,2,(60,60,80)) for i in range(4)];c.restore()
        c.restore();c.restore();texto(c,"rígido",620,1020,50,CO,1,"ExtraBold");texto(c,"flexible",1300,1020,50,VE,1,"ExtraBold");return
    if t<t6:
        m.cielo(0,0,.6,0);c=m.lienzo(0);velo(c,1,(34,40,66));caja(c,-20,850,1960,250,0,(120,86,64),(80,56,44));f=.8;c.save();c.translate(6*math.sin(t*29),4*math.sin(t*33));caja(c,1390,220,330,380,8,(120,180,230),(170,210,240));linea(c,1555,220,1555,600,BL,1,8);linea(c,1390,410,1720,410,BL,1,8)
        k=sm(t,q(4,.45),q(4,.62));k2=sm(t,q(4,.68),q(4,.8));k3=sm(t,q(4,.86),q(4,.96));px=lerp(420,820,k2);py=lerp(910,930,k);c.save();c.translate(px,py);c.scale(1,lerp(1,.68,k));persona(c,0,0,1.75,CI,brazo=.0+.55*k3);c.restore()
        caja(c,560,560,560,34,8,(176,124,84),(130,88,60));[caja(c,x,594,28,330,4,(150,104,70),(100,70,50)) for x in(590,1064)];r=np.random.default_rng(3)
        for i in range(12):u=(t*.7+r.random())%1;circ(c,300+r.random()*1300,-20+u*(560 if True else 0),5+7*r.random(),(200,196,190),.8*(1-u*.5))
        c.restore()
        for i,(s,a) in enumerate((("AGÁCHATE",k),("CÚBRETE",k2),("AGÁRRATE",k3))):texto(c,f"{i+1}. {s}",330+i*620,170,64,(CO,AM,VE)[i],a*ap(t,0,q(5,.0)+.2),"ExtraBold")
        b=q(5,.35);
        for i,(s,u) in enumerate((("ventanas",.33),("escaleras",.55),("ascensor",.8))):a=sm(t,q(5,u),q(5,u+.08));x=330+i*620;panel(c,x-230,100,460,110,a,op=.95,borde=CO);marcaz(c,x-170,155,a);texto(c,s,x+40,172,48,BL,a,"Bold")
        return
    if t<t7:
        paisaje(m,t,dia=1,nubes=.5,mar=1,monte=0,hor=.42,sol=(.4,.86));c=m.lienzo(.35);forma(c,[(900,1090),(1060,900),(1300,760),(1500,520),(1700,420),(1940,380),(1940,1090)],(110,150,96),(70,96,70));u=sm(t,q(6,.55),q.f[6]);P=[(1060,900),(1300,760),(1500,520),(1700,420)];i=min(2,int(u*3));v=u*3-i;x,y=lerp(P[i][0],P[i+1][0],v),lerp(P[i][1],P[i+1][1],v)
        for j,co in enumerate((CI,AM,VE)):persona(c,x-j*64,y+6+j*(34 if u<.95 else 12),.85-.12*j,co,brazo=.3+.2*math.sin(t*9+j))
        flecha(c,1180,640,1420,370,AM,sm(t,q(6,.6),q(6,.75)),16);subir(c,"costa + temblor fuerte o largo = lugar alto",860,130,t,q(6,.3),t7,z=52,p="Bold",co=BL);return
    paisaje(m,t,ocaso=.4,dia=.6,nubes=.4,monte=.6,sol=(1.6,.7));c=m.lienzo(.35);casa(c,960,930,2.2);[persona(c,x,985,1.25*e,co) for x,e,co in((560,1,CI),(660,.95,AM),(740,.65,VE))];a=sm(t,q(7,.1),q(7,.3));panel(c,1290,330,540,420,a,op=.95)
    for i,s in enumerate(("plan familiar","punto de encuentro","mochila lista")):b=sm(t,q(7,.3+.2*i),q(7,.4+.2*i));poli(c,[(1330,430+i*110),(1350,452+i*110),(1386,408+i*110)],VE,b,9);texto(c,s,1410,446+i*110,34,BL,a,"Bold","l")
    texto(c,"prepárate antes",960,170,60,BL,a,"ExtraBold")
def marcaz(c,x,y,a):
    for s in(-1,1):linea(c,x-22,y-22*s,x+22,y+22*s,CO,a,11,6)
def cierre(m,t,q):
    paisaje(m,t,ocaso=1,nubes=.5,monte=1.,sol=(1.4,.44),hor=.24);c=m.lienzo(.4);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    paisaje(m,5,ocaso=1,nubes=.6,monte=.6,sol=(.5,.5),hor=.2);c=m.lienzo(.4,.8);r=np.random.default_rng(5)
    for i,(x,w,h,k) in enumerate(((1130,150,420,-.12),(1310,170,600,.10),(1520,190,760,-.13),(1730,170,520,.12))):edif(c,x,900,w,h,k,(110,120,165),1.3,i)
    c.drawRect(skia.Rect.MakeLTRB(-20,895,W+20,H+20),pin((70,48,42)));P=[(1000,890),(1080,930),(1180,905),(1290,960),(1400,915),(1530,985),(1660,930),(1800,1000),(1930,950)];poli(c,P,(255,90,40),1,34,40);poli(c,P,(20,6,6),1,16);return c
# --- ampliación
def dentro(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3
    m.cielo(120+t*.4,8,.6,.7);c=m.lienzo(.5);x,y,R_=960,1240 if t<t2 else 560,900 if t<t2 else 430
    if t<t2:
        tierra_corte(c,x,y,R_,1,-90,90);circ(c,x,y,R_+8,(110,190,255),.5,16,20);k=R(0,.45,0,.95);linea(c,960,340,960,342+8*k+1,BL,1,6);z=A(0,.35);circ(c,960,344,46,CI,z,5,10);panel(c,1190,120,560,470,z);linea(c,1005,330,1190,240,CI,z,4)
        c.save();c.clipRect(skia.Rect.MakeLTRB(1194,124,1746,586));caja(c,1190,250,560,400,0,(150,112,80),(96,64,50),z);[linea(c,1190,250+i*60,1750,256+i*60,(70,48,40),z*.6,3) for i in range(1,6)];linea(c,1470,250,1470,250+240*k,(12,12,18),z,16);[linea(c,1470+s*60,250,1470,140,GR,z,7) for s in(-1,1)];linea(c,1450,190,1490,190,GR,z,5);c.restore();texto(c,f"{12*k:.0f} km",1610,500,60,AM,z,"ExtraBold");flecha(c,960,520,960,1010,AM,A(1,.05),9);dato(c,"6.371 km","hasta el centro",430,330,A(1,.1),100)
        rot(c,"ni la cáscara de la manzana",430,560,A(1,.55),46,CI)
    else:
        for f,A_,B_ in ((1.,(120,150,96),(120,96,70)),(.985,(214,92,52),(170,54,34)),(.55,(255,170,60),(240,120,40)),(.2,(255,246,200),(255,214,120))):
            r=R_*f;p=pin(A_);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r,[col(B_),col(A_)]));c.drawCircle(x,y,r,p)
        a=A(2,.2,5,.1);reventar(c,x,y-R_,t,q(2,.25),CO,150);circ(c,x,y-R_,16,CO,a,glow=20)
        for i,z in enumerate((-70,-50,-32,-14,14,32,50,70)):
            e=math.radians(-90+z*2.1);xe,ye=x+R_*math.cos(e),y+R_*math.sin(e);xe,ye=(x+R_*math.sin(math.radians(z*2.2)),y-R_*math.cos(math.radians(z*2.2)));xm,ym=(x+xe)/2+(x-(x+xe)/2)*.45*(1 if abs(z)>20 else 0),(y-R_+ye)/2+(y-(y-R_+ye)/2)*.45;P=[((1-u)**2*x+2*u*(1-u)*xm+u*u*xe,(1-u)**2*(y-R_)+2*u*(1-u)*ym+u*u*ye) for u in np.linspace(0,1,30)];poli(c,P,CI,.35*a,4);flujo(c,P,t+i*.07,3,.32,BL,a,7,6)
        flujo(c,[(x,y-R_),(x,y+R_)],t,3,.32,BL,a,7,6);rot(c,"una ecografía de la Tierra",960,90,A(3,.5,4),54,CI);b=A(4,.05)
        circ(c,x,y,R_*.2,BL,b,5,14);texto(c,"hierro",x,y+14,36,(120,60,10),b,"ExtraBold",sombra=False);texto(c,"metal líquido",x,y+R_*.40,40,(80,30,8),A(4,.6),"ExtraBold",sombra=False)
        e=A(5,.0)
        if e>0:
            for i in range(8):
                g=i*PI/4;P=[(x+r_*math.cos(g+d),y+r_*math.sin(g+d)) for r_,d in((250,0),(400,0),(405,.32),(330,.40),(250,.36))];flujo(c,P,t+i*.11,4,.25,(255,236,170),e,8,7)
            rot(c,"el calor es el motor de todo",960,90,e,54,AM)
def _torre(c,x,y,w,h,fl,co,n=9,a=1.):
    """Edificio que se dobla: fl = desplazamiento de la punta."""
    P=lambda u,s:(x+s*w/2+fl*u**1.7,y-h*u)
    for i in range(n):
        u,v=i/n,(i+1)/n;forma(c,[P(u,-1),P(u,1),P(v,1),P(v,-1)],co,tuple(k*.72 for k in co),a)
        for j in range(3):
            z=-.6+.6*j;xx=x+z*w/2+fl*((u+v)/2)**1.7;yy=y-h*(u+v)/2;caja(c,xx-w*.07,yy-h/n*.3,w*.14,h/n*.55,3,(255,222,140),None,a)
    return P(1,0)
def edificio(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t5=q(5)-.3
    s=lambda f,a:a*math.sin(t*f)
    if t<t1:
        paisaje(m,t,dia=.5,ocaso=.5,nubes=.4,monte=.7);k=R(0,.3,0,.8);d=s(17,10*k);c=m.lienzo(.4);c.translate(d,0);caja(c,-50,930,2020,170,0,(96,86,84),(54,46,48));_torre(c,680,930,240,560,s(6,36*k),(120,150,190));c.save();c.translate(1240,930);c.rotate(-24*R(0,.55,0,.8));_torre(c,0,0,240,520,0,(190,130,110));c.restore();[circ(c,1100+i*36,930-20*abs(math.sin(i))-30*R(0,.6,0,.9),40,(170,160,150),.6*R(0,.55,0,.8),glow=10) for i in range(10)]
    elif t<t2:
        paisaje(m,t,dia=1,nubes=.5,monte=.7);c=m.lienzo(.4);caja(c,-10,930,1940,170,0,(110,150,100),(60,96,64));u=t-t1;am=.16+.85*sm(u,.5,t2-t1-1);z=am*math.sin(u*2.6);[linea(c,960+i*280,250,960+i*280+j*90,930,(170,90,70),1,20) for i in(-1,1) for j in(-1,1)];linea(c,660,250,1260,250,(170,90,70),1,22);X,Y=960+520*math.sin(z),250+520*math.cos(z)
        for i in(-34,34):linea(c,960+i,250,X+i,Y,GR,1,5)
        c.save();c.translate(X,Y);c.rotate(-math.degrees(z)*.7);caja(c,-60,0,120,16,6,(180,110,60));persona(c,0,40,1.0,CI);c.restore();persona(c,1510,960,1.5,AM,brazo=.5+.3*math.sin(u*2.6));rot(c,"empujar en el momento justo",960,150,A(1,.35),56,AM)
    elif t<t5:
        k=R(2,.35,3,.1);d=s(5.2,20*k);paisaje(m,t,dia=.35,ocaso=.4,nubes=.5,monte=.6);c=m.lienzo(.4);c.save();c.translate(d,0);caja(c,-50,930,2020,170,0,(96,86,84),(54,46,48));_torre(c,400,930,220,190,s(5.2,5*k),(150,160,180),3);_torre(c,960,930,240,420,s(5.2,130*k)*(1+.2*math.sin(t*.7)),(230,120,100) if k>.3 else (150,160,180),8);_torre(c,1520,930,250,740,s(1.6,22*k),(150,160,180),14);c.restore();rot(c,"resonancia",960,150,A(2,.6,3,.05),76,AM,"ExtraBold");dato(c,"6 a 15 pisos","los más castigados, México 1985",960,170,A(3,.45,4),76,CO);[rot(c,"resistió",x,840 if x<900 else 160,A(4,w),48,VE) for x,w in((400,.05),(1520,.25))]
    else:
        g=t<q(6)-.3
        if g:
            d=s(8,34);c=fondo(m,t);c.save();c.translate(d,0);caja(c,-60,900,2040,190,0,(110,92,80),(60,48,46));[caja(c,600+i*220,850,90,54,10,(24,24,30),(50,50,60)) for i in range(4)];c.restore();[forma(c,[(600+i*220+d,900),(690+i*220+d,900),(690+i*220+d*.12,824),(600+i*220+d*.12,824)],(40,40,50),(20,20,26)) or linea(c,600+i*220+d*.56,862,690+i*220+d*.56,862,AM,1,5) for i in range(4)];caja(c,560,794,830,34,8,(190,200,220),(130,140,160));_torre(c,975+d*.12,794,640,540,d*.08,(130,160,200),8);rot(c,"zapatillas de goma",975,1000,A(5,.5),60,AM);flecha(c,250,980,250+d*3,980,CO,1,10)
        else:
            f=s(1.5,60);paisaje(m,t,dia=.2,ocaso=.5,nubes=.5,monte=.4);c=m.lienzo(.4);caja(c,-10,960,1940,130,0,(80,74,84),(44,40,50));P=lambda u,s_:(960+s_*(230-60*u)+f*u**1.7,960-820*u);p=ruta([P(u,-1) for u in np.linspace(0,1,16)]+[P(u,1) for u in np.linspace(1,0,16)]);p.close();relleno(c,p,(100,140,180),(50,70,110),.95,140,960);[linea(c,*P(u,-1),*P(u,1),(170,210,240),.45,3) for u in np.linspace(.06,1,17)];z=ruta([P(u,-.75) for u in(.60,.94)]+[P(u,.75) for u in(.94,.60)]);z.close();relleno(c,z,(22,30,52),None,1);X,Y=P(.94,0);bx,by=X-f*.95,P(.66,0)[1]
            [linea(c,X+i*50,Y,bx+i*34,by-60,GR,1,5) for i in(-1,1)];bola(c,bx,by,66,(250,190,80),1,12);[flecha(c,1400 if f>0 else 520,330,1400+f*2.2 if f>0 else 520+f*2.2,330,CI,abs(f)/60*A(7,.05),9)];dato(c,"660 toneladas","una bola de acero colgada",370,560,A(6,.4,7,.2),76,AM);rot(c,"la torre va, la bola tira para el otro lado",960,1040,A(7,.1),46,CI)
def _sismo(c,x,y,w,t,f,co=AM,a=1.):
    panel(c,x,y-110,w,220,a);poli(c,[(x+30+(w-60)*u,y+f(u)*86) for u in np.linspace(0,1,260)],co,a,4,8)
def luna7(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3
    if t<t2:
        m.cielo(140+t*.5,6,.6,.7);m.esfera(1560,240,80,0,rot=t*.05,T=t,L=(-.6,.4,.5));k=A(1,.0);d=9*math.sin(t*37)*k;c=m.lienzo(.5);c.save();c.translate(d,0);p=ruta([(-30,720),(480,650,960,710),(1440,770,1950,690),(1950,1090),(-30,1090)]);relleno(c,p,(204,204,210),(92,92,102),1,680,1080);astronauta(c,520,770,1.5);caja(c,1050,770,150,80,14,(230,190,90),(150,110,50));linea(c,1125,770,1125,680,GR,1,5);circ(c,1125,672,10,CO,.5+.5*math.sin(t*6),glow=14);c.restore();r=np.random.default_rng(3);N=r.normal(size=260);b=A(0,.65)
        _sismo(c,560,300,1100,t,lambda u:float(N[int(u*259)])*.5*(math.exp(-u*1.2) if u>.08 else .05)*(1 if u<R(1,0,1,.9)+.06 else .02),CI,b);rot(c,"más de 10 minutos vibrando",1110,480,A(1,.3),48,AM);circ(c,1125,810,60+160*((t*.8)%1),AM,k*(1-(t*.8)%1),6)
    elif t<t3:
        m.cielo(40+t*.4,8,.6,.6);c=m.lienzo(.4);p=pin(BL);p.setShader(lin(0,0,0,760,(150,96,70),(226,160,110)));c.drawRect(skia.Rect.MakeWH(W,H),p);circ(c,1450,330,34,(240,246,255),1,glow=40);relleno(c,ruta([(0,690),(400,560,700,680),(1200,760,1920,640),(1920,1090),(0,1090)]),(190,96,60),(96,44,34),1,600,1080);[c.drawOval(skia.Rect.MakeXYWH(100+i*170+40*math.sin(i*3),800+(i*67)%210,90,26),pin((120,56,40),.7)) for i in range(11)]
        X=720;[linea(c,X+s*70,800,X+s*160,890,GR,1,9) for s in(-1,1)];caja(c,X-120,740,240,70,20,(230,232,240),(140,144,160));[(circ(c,X+s*250,760,104,(60,80,130)),circ(c,X+s*250,760,104,(150,180,240),1,5),[linea(c,X+s*250,760,X+s*250+100*math.cos(z),760+100*math.sin(z),(150,180,240),.6,3) for z in np.linspace(0,2*PI,11)]) for s in(-1,1)];poli(c,[(X+90,745),(X+200,650),(X+300,840)],GR,1,8);bola(c,X+300,866,40,(220,224,236));circ(c,X+300,880,40+240*((t*.6)%1),CI,1-(t*.6)%1,6);dato(c,f"{int(1319*R(2,.3,2,.7)):,}".replace(",","."),"martemotos en cuatro años",1400,560,A(2,.25),110,AM)
    else:
        k=.5+.5*abs(math.sin(t*5));c=fondo(m,t,(30,60,60),(6,18,20));g=A(3,.45)
        for f in range(6):
            for i in range(31):bola(c,(i*66-20+33*(f%2)),330+f*74-26*abs(math.sin(t*5+i*.35+f)),21,((90,150,255),(255,255,255),(255,220,90))[(i*7+f*3)%3],1)
        forma(c,[(0,790),(1920,790),(1920,1090),(0,1090)],(70,160,80),(34,96,50));[linea(c,x,790,x-120,1080,BL,.6,5) for x in(560,960,1360)];r=np.random.default_rng(2);N=r.normal(size=260);_sismo(c,410,930,1100,t,lambda u:float(N[int(u*259+t*30)%260])*.42*max(0,math.sin(t*5-u*30))**2*(1 if t<q(4)-.2 else .25),AM,g);rot(c,"¡GOL!",960,220,A(3,.55,4),110,AM,"ExtraBold");rot(c,"apenas un cosquilleo",960,220,A(4,.05),66,VE)
# --- escena extra
def monta(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3;t6=q(6)-.3
    def corte(c,k,y0=760):
        P=[(0,y0)]+[(x,y0-k*430*math.exp(-((x-1040)/270)**2)*(.72+.28*abs(math.sin(x*.021)))) for x in range(520,1580,26)]+[(1920,y0)]
        relleno(c,ruta(P+[(1920,1090),(0,1090)]),(150,130,120),(64,50,56),1,y0-430,1080)
        for j in range(1,5):poli(c,[(x,y+j*58*(1-.25*k)) for x,y in P],(96,76,76),.6,5)
        S=[p for p in P if y0-p[1]>210]
        if len(S)>2:relleno(c,ruta(S+[(S[-1][0]-14,S[-1][1]+44)]+[(x,y+40+16*math.sin(x*.09)) for x,y in S[::-1]]),BL,(210,224,244),1,y0-430,y0-200)
        return P
    if t<t2 or t3<=t<t5:
        k=R(1,.35,1,1.) if t<t2 else 1;u=R(4,.35,4,.45);sh=14*math.sin(t*50)*math.exp(-max(0,t-q(4,.35))*1.6)*(t>q(4,.35));c=fondo(m,t,(120,170,226),(60,100,170),0);c.save();c.translate(sh,-46*u if t>t3 else 0)
        if t<q(1)-.3:k=1
        corte(c,max(.02,k));c.restore();kk=R(1,.1,1,.5)
        if q(1)-.3<=t<t2:
            texto(c,"INDIA",360,950,70,BL,1,"ExtraBold");texto(c,"ASIA",1660,950,70,BL,1,"ExtraBold");flecha(c,180,860,460,860,CO,1,18)
        rot(c,"también construyen",960,160,A(0,.35,1),66,AM);dato(c,"50 millones de años","",960,160,A(1,.05,2),66,CI);e=A(3,.15,4)
        if e>0:
            panel(c,1360,120,440,340,e);[(c.save(),c.translate(1480+i*200,260),[c.drawArc(skia.Rect.MakeLTRB(-70+j*9,-70+j*9,70-j*9,70-j*9),j*40,300,False,pin((200,170,130),e,8)) for j in range(6)],c.restore()) for i in range(1)];relleno(c,ruta([(1610,330),(1600,200,1680,190),(1760,200,1750,330),(1680,350,1610,330)]),(200,170,130),(140,110,84),e,190,350);[linea(c,1680,336,1624+i*28,216,(110,84,60),e,4) for i in range(5)];texto(c,"animales marinos",1580,420,40,AM,e,"Bold");linea(c,1360,300,1080,350,AM,e,4)
        dato(c,"+1 metro","Nepal, 2015",960,160,A(4,.2),92,AM)
    elif t<t3:
        k=R(2,.15,2,.75);c=fondo(m,t,(90,96,120),(30,32,46),40);caja(c,-10,800,1940,300,0,(80,84,100),(40,42,54));caja(c,1500,380,430,420,10,(150,150,164),(90,90,108));X=1500;L=560-190*k;x0=X-L
        P=[(x0,800-90),(x0,800-200),(x0+110*(1-.1*k),620),(x0+190*(1-.1*k),500),(x0+350*(1-.2*k),500),(x0+400*(1-.25*k),620)];n=7;P+=[(x0+400*(1-.25*k)+(L-400*(1-.25*k))*i/n,632-(90 if i%2 else 20)*k) for i in range(1,n)]+[(X,640),(X,710)];relleno(c,ruta(P),(230,80,76),(130,30,40),1,480,710);[(circ(c,x0+d,716,58,(24,26,34)),circ(c,x0+d,716,26,GR)) for d in(110,L-110)];rot(c,"el metal se arruga y se levanta",960,200,A(2,.3),60,AM)
    elif t<t6:
        paisaje(m,t,dia=1,nubes=.6,monte=.3);c=m.lienzo(.4);c.save();c.translate(-100,60);corte(c,1,820);c.restore();[nube(c,300+i*150+30*math.sin(t*.4+i),420+i*50,.9,.95) for i in range(3)];r=np.random.default_rng(1);[circ(c,240+500*r.random(),(520+300*((t*.6+r.random())%1)),4,BL,.8) for i in range(70)];P=[(1080,640),(1180,730),(1140,800),(1330,860),(1300,960),(1560,1090)];poli(c,P,(90,190,250),1,26);flujo(c,P,t,8,.35,BL,1,7,8);rot(c,"nieve, ríos, agua para millones",1290,190,A(5,.3),56,CI)
    else:
        k=1-R(6,.42,6,.85);c=fondo(m,t,(230,160,120),(110,90,130),0);corte(c,max(.02,k),820);r=np.random.default_rng(5);[linea(c,(x:=(2100*r.random()-t*160)%2100-60),(y:=(1100*r.random()+t*700)%800),x-14,y+40,BL,.35*A(6,.4),3) for i in range(110)];rot(c,"sin esa fuerza: un planeta plano",960,170,A(6,.5),60,CO)
