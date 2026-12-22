from comunes import *
capitulo=capitulo_placa
import guion as G
VI=(150,110,255)
def halo(c,x,y,R,a,t=0.,b=.5):
    """Materia oscura: bruma violeta con filamentos suaves."""
    if a<=.004:return
    p=pin(BL,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(0,0),R,[col((170,130,255),a*.62),col((110,70,230),a*.42),col((60,40,170),a*.16),col((30,20,90),0)],[0,.35,.7,1]));c.save();c.translate(x,y);c.scale(1,b+.25);c.drawCircle(0,0,R,p)
    r=np.random.default_rng(3)
    for i in range(26):z=r.random()*6.28+t*.05*(1 if i%2 else -1);d=R*(.15+.6*r.random());c.drawCircle(d*math.cos(z),d*math.sin(z),R*(.08+.12*r.random()),pin((190,160,255),a*.07,blur=R*.07))
    c.restore()
def gal(m,x,y,R,t,inc=.42,rot=-.25,a=1.,tin=(.85,.9,1.),v=.05):galaxia(m,x,y,R,inc,rot,.5+t*v,a,tin)
def gancho(m,t,q):
    k=sm(t,q(1,0),q(1,.6));m.cielo(200+t*.3,12,.6,.7);gal(m,960,520,470,t,a=lerp(1,.55,k));t2=q(2)-.3;t3=q(3)-.3
    if t2<t<t3:
        paisaje(m,t,monte=.5);c=m.lienzo(.45);persona(c,960,930,2.4,CI);r=np.random.default_rng(6)
        for i in range(70):u=(t*(.4+.4*r.random())+r.random())%1;y=80+930*r.random();x=-120+u*2160;linea(c,x,y,x-130,y+18,VI,.55,5,12)
        texto(c,"te atraviesa ahora mismo",960,190,58,BL,ap(t,q(2,.2),t3),"Bold");return
    c=m.lienzo(.5);halo(c,960,520,900,k*(.9+.1*math.sin(t*1.5)),t);subir(c,"todo lo que ves",960,960,t,q(0,.1),q(0,.7),z=56,p="Bold");subir(c,"no brilla · no hace sombra · no se toca",960,960,t,q(1,.3),t2,z=48,p="Bold",co=(200,180,255))
    for i,(s,ok) in enumerate((("está ahí",1),("cuánto pesa",1),("qué es",0))):
        a=ap(t,q(3,(.25,.5,.8)[i]),q(4));x=330+i*470;panel(c,x,890,420,100,a,op=.9);texto(c,s,x+240,955,42,BL,a,"Bold");
        if ok:poli(c,[(x+44,942),(x+62,962),(x+96,920)],VE,a,9)
        else:texto(c,"?",x+70,962,70,CO,a,"ExtraBold")
    titulo(c,t,q.f[4]-.2,"¿Qué es la","materia oscura?",120)
def rubin(m,t,q):
    t2=q(2)-.35;t7=q(7)-.35
    if t<t2:
        m.cielo(20+t*.3,10,.6,.6);m.esfera(960,540,62,1,T=t);w=(t)*1.25;P=[(150,1,"",(.7,.62,.55),9),(230,.70,"",(.95,.8,.5),14),(320,.52,"Tierra",(.35,.6,1.),15),(560,.27,"",(.9,.72,.52),34),(860,.12,"Neptuno",(.35,.5,.95),24)];O=[]
        for R,v,n,A,r in P:x,y=960+R*math.cos(w*v+R),540+R*.5*math.sin(w*v+R);O.append((x,y,n,r,v,R));m.esfera(x,y,r,2,rot=t*.05,T=t,L=(960-x,y-540,120),A=A,B=tuple(k*.6 for k in A))
        c=m.lienzo(.5);capitulo(c,1,"Galaxias que giran mal",t)
        for x,y,n,r,v,R in O:
            c.drawOval(skia.Rect.MakeLTRB(960-R,540-R*.5,960+R,540+R*.5),pin(BL,.22,2));z=w*v+R;poli(c,[(960+R*math.cos(z-j*v*.05),540+R*.5*math.sin(z-j*v*.05)) for j in range(12)],AM,.7,5,8)
            if n:texto(c,n,x,y+r+36,30,BL,1,"Bold")
        subir(c,"cerca: rápido",460,150,t,q(0,.35),t2,z=56,p="Bold",co=AM);subir(c,"lejos: lento",1460,150,t,q(0,.75),t2,z=56,p="Bold",co=CI);return
    m.cielo(60+t*.2,12,.6,.7);t5=q(5)-.35
    if t<t7:
        d=sm(t,q(5,.45),q(5,.95))*(1-sm(t,q(6)-.2,q(6,.25)));k=sm(t,q(6)-.1,q(6,.6));X=lerp(960,620,sm(t,q(3)-.3,q(3,.3))*(1-sm(t,t5,t5+.8)));gal(m,X,520,430,t,a=1-.75*d,inc=.5,rot=-.15);c=m.lienzo(.5);halo(c,X,520,720,k,t,.6);r=np.random.default_rng(4);med=t>q(4)
        for i in range(90):
            R=90+350*r.random();z0=r.random()*6.28;v=(150/max(R,150)) if t<q(3) else 1.;z=z0+t*(.5*v if t<q(3) else .5);R+=d*900*r.random()**.6;x,y=X+R*math.cos(z),520-R*.52*math.sin(z);circ(c,x,y,4+3*r.random(),(255,236,200),.9*(1-.4*d),glow=8)
        if X<950 or (t>q(3) and t<t5):
            a=ap(t,q(3,.25),t5);panel(c,1130,240,700,560,a,op=.94);x0,y0=1210,700;linea(c,x0,y0,x0,310,BL,a,4);linea(c,x0,y0,1780,y0,BL,a,4);texto(c,"velocidad",1290,300,30,GR,a,"Medium");texto(c,"distancia al centro",1590,752,30,GR,a,"Medium")
            f=lambda u:(1-math.exp(-u*7));g=lambda u:f(u) if u<.25 else f(.25)*math.sqrt(.25/u);e=sm(t,q(3,.35),q(3,.7));h=sm(t,q(4,.35),q(4,.95));poli(c,[(x0+560*i/60,y0-330*g(i/60)) for i in range(max(2,int(61*e)))],CI,a*.9,6,0);poli(c,[(x0+560*i/60,y0-330*f(i/60)*(1+.02*math.sin(i))) for i in range(max(2,int(61*h)))],AM,a*(h>0),8,10)
            texto(c,"lo esperado",1660,620,32,CI,a*sm(t,q(3,.6),q(3,.75)),"Bold");texto(c,"lo que midió",1640,345,32,AM,a*sm(t,q(4,.6),q(4,.75)),"Bold")
        subir(c,"lo lógico: el borde, más lento",960,960,t,q(2,.3),q(3),z=50,p="Bold");subir(c,"Vera Rubin, años 70",X,960,t,q(3,.1),q(4),z=52,p="Bold",co=AM);subir(c,"deberían deshacerse",960,960,t,q(5,.3),q(6)-.1,z=60,p="ExtraBold",co=CO);subir(c,"algo invisible las sostiene",960,970,t,q(6,.3),t7,z=60,p="ExtraBold",co=(200,180,255));return
    c=m.lienzo(.4);w=t*.7;caja(c,560,760,800,46,22,(210,90,90),(130,44,54));caja(c,930,330,60,430,8,(230,220,200),(150,130,110));H_=[]
    for i in range(10):z=w+i*2*pi/10;H_.append((math.sin(z),960+350*math.cos(z),i))
    for s,x,i in sorted(H_):linea(c,x,360,x,770,(220,210,190),.4+.3*(s+1)/2,5);persona(c,x,766+22*s,.62+.10*s,(CI,AM,VE,CO,VI)[i%5],1)
    forma(c,[(520,360),(960,190),(1400,360)],(236,100,90),(150,50,60));[circ(c,560+i*89,364,16,(255,220,130) if i%2 else CI,1) for i in range(10)];caja(c,1500,560,330,240,20,(60,70,104),(26,32,56));caja(c,1530,590,270,120,10,(10,16,30));k=sm(t,q(7,.6),q(7,.9));texto(c,f"{lerp(10,60,k):.0f}",1665,690,100,CO if k>.5 else VE,1,"ExtraBold");texto(c,"niños",1665,770,34,BL,1,"Bold");texto(c,"se ven 10",960,960,54,BL,ap(t,q(7,.3),q.d-.2),"Bold")
def zwicky(m,t,q):
    m.cielo(100+t*.3,20,.6,.8);r=np.random.default_rng(9);P=[];fu=sm(t,q(1,.45),q(1,.95))*(1-sm(t,q(2)-.2,q(2,.3)));k=sm(t,q(2,.05),q(2,.5))
    for i in range(17):
        a,b=r.random()*6.28,r.random()*6.28;R=90+270*r.random();s=.35+.3*r.random();x=960+R*1.5*math.cos(a+t*s)*(1+1.4*fu);y=500+R*math.sin(b+t*s*1.1)*(1+1.2*fu);P.append((x,y));galaxia(m,x,y,38+44*r.random(),.3+.6*r.random(),r.random()*6,r.random()*3,1.,((.9,.8,.7),(.7,.8,1.),(1.,.88,.7))[i%3])
    c=m.lienzo(.5);capitulo(c,2,"Una sospecha antigua",t);halo(c,960,500,820,k*(1-.45*sm(t,q(4),q(4,.4))),t,.55);subir(c,"1933",960,980,t,q(0,.2),q(1),z=100,p="ExtraBold",co=AM);subir(c,"Fritz Zwicky",960,1035,t,q(0,.45),q(1),z=40,p="Bold");subir(c,"deberían haberse dispersado",960,1000,t,q(1,.4),q(2)-.1,z=52,p="Bold",co=CO);subir(c,"propuso una materia invisible",960,1000,t,q(2,.15),q(3),z=52,p="Bold",co=(200,180,255))
    a=ap(t,q(3,.0),q(4));u=sm(t,q(3,.1),q(3,.9));barra(c,460,965,1000,26,u,AM,a);texto(c,"1933",400,990,40,BL,a,"Bold","r");texto(c,f"{1933+int(40*u)}",1500,990,40,AM,a,"Bold","l");subir(c,"tener razón demasiado pronto",960,1000,t,q(4,.25),q.d-.2,z=52,p="Bold")
def arcos_l(c,x,y,t,a,n=14,s=5):
    r=np.random.default_rng(s)
    for i in range(n):R=170+250*r.random();z=360*r.random();d=16+38*r.random();co=((130,190,255),(255,190,120),(170,220,255))[i%3];c.drawArc(skia.Rect.MakeLTRB(x-R,y-R*.92,x+R,y+R*.92),z,d,False,pin(co,a*.35,20,10));c.drawArc(skia.Rect.MakeLTRB(x-R,y-R*.92,x+R,y+R*.92),z,d,False,pin(co,a,7))
def lente(m,t,q):
    t1=q(1)-.35;t2=q(2)-.35;t3=q(3)-.35;t4=q(4)-.35
    if t<t1:m.cielo(140+t*.3,12,.6,.6);c=m.lienzo(.45);capitulo(c,3,"Ver lo invisible",t);halo(c,960,520,620,.5+.2*math.sin(t*2),t,.7);texto(c,"?",960,620,300,BL,.85,"ExtraBold");return
    if t<t2:
        paisaje(m,t,dia=1,nubes=.6,monte=.6,sol=(1.6,.85));c=m.lienzo(.35);g=.5+.5*math.sin(t*1.7);arbol(c,1250,970,2.6,mece=9+8*g);arbol(c,620,960,1.8,mece=9+8*g);persona(c,900,985,1.4,AM);r=np.random.default_rng(3)
        for i in range(26):u=(t*(.35+.2*r.random())+r.random())%1;x,y=-50+u*2050,240+r.random()*600+50*math.sin(u*9+i);c.save();c.translate(x,y);c.rotate(t*200+i*40);c.drawOval(skia.Rect.MakeLTRB(-13,-6,13,6),pin((110,180,90) if i%3 else AM));c.restore()
        subir(c,"no ves el viento: ves lo que mueve",960,140,t,q(1,.3),t2,z=54,p="Bold");return
    if t<t3:
        m.cielo(170+t*.2,12,.6,.6);galaxia(m,190,540,120,.6,.4,t*.1,1,(.6,.75,1.));m.esfera(1720,540,90,0,rot=t*.03,T=t,L=(-.8,.3,.5));c=m.lienzo(.5);k=sm(t,q(2,.0),q(2,.25));halo(c,960,540,300,k,t,.8);u=sm(t,q(2,.15),q(2,.7))
        for s in(-1,1):
            P=[(230+1420*i/80,540-s*230*math.exp(-((i/80-.5)/.27)**2)*k) for i in range(81)];poli(c,P[:max(2,int(81*u))],(255,240,200),.9,6,12);b=sm(t,q(2,.72),q(2,.9));linea(c,1640,540-s*28,420,540-s*330,CI,b*.7,3,dash=(12,12));galm(c,330,540-s*350,s,b)
        texto(c,"galaxia real",190,720,34,BL,1,"Bold");texto(c,"mucha masa",960,860,42,(200,180,255),k,"Bold");texto(c,"imágenes que vemos",620,130,38,CI,sm(t,q(2,.8),q(2,.95)),"Bold");return
    if t<t4:
        m.cielo(0,0,.6,0);c=m.lienzo(0);velo(c,1,(34,24,30));k=sm(t,q(3,.35),q(3,.6));fl=1+.05*math.sin(t*13);x=lerp(620,960,0)
        def vela(X,Y,e,a):
            caja(c,X-34*e,Y,68*e,250*e,8,(240,232,214),(190,170,140),a);linea(c,X,Y,X,Y-22*e,(40,30,30),a,5);p=skia.Path();p.moveTo(X,Y-160*e*fl);p.cubicTo(X+60*e,Y-70*e,X+34*e,Y-14*e,X,Y-14*e);p.cubicTo(X-34*e,Y-14*e,X-60*e,Y-70*e,X,Y-160*e*fl);c.drawPath(p,pin((255,150,50),a*.6,blur=26));c.drawPath(p,pin((255,206,110),a))
        vela(520,600,1.3,1);texto(c,"vela",520,1000,42,BL,1,"Bold")
        circ(c,1330,520,290,(220,235,255),.10);circ(c,1330,520,290,BL,.8,8);caja(c,1318,810,24,190,6,(220,235,255),None,.5);caja(c,1200,995,260,14,7,(220,235,255),None,.6)
        for j,w in((0,30),(1,14)):
            for z in(200,20):c.drawArc(skia.Rect.MakeLTRB(1330-190,520-190,1330+190,520+190),z,140,False,pin((255,150,50) if j==0 else (255,224,150),k*(.5 if j==0 else 1),w*2.2 if j==0 else w*2,20 if j==0 else 2))
        texto(c,"a través del vidrio",1330,180,46,AM,k,"Bold");flecha(c,680,520,980,520,BL,k,8);return
    m.cielo(210+t*.2,14,.6,.7);r=np.random.default_rng(12)
    for i in range(12):galaxia(m,960+240*(r.random()-.5)*1.6,520+240*(r.random()-.5),34+46*r.random(),.6+.4*r.random(),0,r.random()*3,1,(1.,.86,.66))
    c=m.lienzo(.5);a=sm(t,q(4,.12),q(4,.4));arcos_l(c,960,520,t,a);h=sm(t,q(4,.6),q(4,.95));halo(c,960,520,640,h,t,.75);subir(c,"galaxias lejanas convertidas en arcos",960,1000,t,q(4,.2),q(4,.75),z=48,p="Bold",co=CI);b=sm(t,q(5,.35),q(5,.55));panel(c,1380,300,460,420,b,op=.92);texto(c,"se ve",1500,650,34,GR,b,"Bold");texto(c,"hay",1710,650,34,GR,b,"Bold");caja(c,1460,545,80,50,6,AM,None,b);z=sm(t,q(5,.6),q(5,.9));caja(c,1670,595-250*z,80,250*z+1,6,VI,None,b);texto(c,"Recreación ilustrativa",1700,1045,24,BL,.8,"Medium")
def galm(c,x,y,s,a):
    c.save();c.translate(x,y);c.rotate(-s*18);c.drawArc(skia.Rect.MakeLTRB(-90,-30,90,70),200,140,False,pin((150,190,255),a*.5,18,8));c.drawArc(skia.Rect.MakeLTRB(-90,-30,90,70),200,140,False,pin((220,235,255),a,6));c.restore()
def bala(m,t,q):
    u=sm(t,.8,q(1,.35))*.5+.5*sm(t,q(1,.35),q(3));m.cielo(250+t*.2,14,.6,.6);r=np.random.default_rng(5);d1=lerp(-640,430,u);G_=[(960+d1+220*(r.random()-.5)*(1.4),500+230*(r.random()-.5),26+34*r.random()) for _ in range(11)];d2=lerp(640,-430,u)
    G_+=[(960+d2+260*(r.random()-.5)*1.4,500+300*(r.random()-.5),26+40*r.random()) for _ in range(14)]
    for i,(x,y,R) in enumerate(G_):galaxia(m,x,y,R,.4+.5*r.random(),0,r.random()*3,1,(1.,.86,.68) if i%2 else (.8,.88,1.))
    c=m.lienzo(.5);capitulo(c,4,"El choque de dos gigantes",t);g=lambda d:d if abs(d)>150 else math.copysign(150,d);fr=sm(u,.42,.62)
    for s,d in((1,d1),(-1,d2)):
        gx=d if u<.45 else s*lerp(abs(0)+20,150,sm(u,.5,1));gx=lerp(d,s*lerp(20,165,sm(u,.5,1)),sm(u,.40,.52));a=lerp(.35,.75,fr)
        for i in range(16):z=i*.9;c.drawCircle(960+gx+(70+40*(i%3))*math.cos(z+t*.1),500+(80+34*(i%4))*math.sin(z),80+24*(i%3),pin((255,90,150),a*.16,blur=36))
    b=sm(t,q(3,.1),q(3,.45))
    for d in(d1,d2):
        p=pin(BL,b);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960+d,500),330,[col((90,130,255),b*.75),col((70,90,240),b*.4),col((40,50,160),0)],[0,.5,1]));c.drawCircle(960+d,500,330,p)
    if .44<u<.75 and t<q(2):e=(u-.44)/.31;velo(c,.35*math.exp(-e*8),(255,200,220))
    subir(c,"Cúmulo bala",960,130,t,q(0,.6),q(1),z=70,p="ExtraBold");subir(c,"gas: chocó y se frenó",960,950,t,q(1,.35),q(2),z=52,p="Bold",co=(255,150,190));subir(c,"¿la gravedad debería estar aquí?",960,950,t,q(2,.4),q(3),z=50,p="Bold");flecha(c,960,860,960,700,BL,ap(t,q(2,.4),q(3)),10)
    subir(c,"la masa está a los costados",960,950,t,q(3,.2),q(4),z=54,p="ExtraBold",co=(150,180,255))
    a=ap(t,q(4,.0),q(5),.4);velo(c,a*.75)
    if a>0:
        k=sm(t,q(4,.05),q(4,.95))
        for s in(-1,1):
            x=960+s*lerp(420,-420,k);y=560+14*math.sin(t*3+s);p=skia.Path();p.moveTo(x-90,y+170);p.lineTo(x-90,y-40);p.arcTo(skia.Rect.MakeLTRB(x-90,y-150,x+90,y+30),180,180,False);p.lineTo(x+90,y+170)
            for i in range(6):p.quadTo(x+90-30*i-15,y+(120 if i%2==0 else 200),x+90-30*(i+1),y+170)
            p.close();c.drawPath(p,pin((205,215,255) if s>0 else (225,205,255),a*.62));[circ(c,x+e*30-s*12,y-60,12,(20,20,40),a) for e in(-1,1)]
    subir(c,"tiene gravedad, pero casi no choca",960,950,t,q(5,.3),q.d-.2,z=54,p="ExtraBold",co=(150,180,255));texto(c,"Recreación ilustrativa",1700,1045,24,BL,.8,"Medium")
def que(m,t,q):
    t2=q(2)-.35;t3=q(3)-.35;t6=q(6)-.35;m.cielo(20+t*.3,10,.6,.55)
    if t<t2:
        c=m.lienzo(.45);capitulo(c,5,"¿Y de qué está hecha?",t);[(panel(c,260+i*490,330,420,400,1,op=.92),texto(c,s,470+i*490,680,38,BL,1,"Bold")) for i,s in enumerate(("estrellas apagadas","planetas perdidos","nubes de gas"))]
        circ(c,470,490,80,(120,60,50),1,glow=10);bola(c,960,490,64,(90,120,170));circ(c,960,490,64,(150,180,230),.0);[c.drawCircle(1450+90*math.cos(i*1.1),490+50*math.sin(i*1.7),58,pin((150,120,170),.3,blur=20)) for i in range(9)]
        for i in range(3):
            a=sm(t,q(1,.05+.14*i),q(1,.12+.14*i));X=470+i*490
            for s in(-1,1):linea(c,X-130,490-120*s,X+130,490+120*s,CO,a,16,8)
        subir(c,"no alcanzan ni de cerca",960,890,t,q(1,.6),t2,z=54,p="Bold",co=CO);return
    if t<t3:
        c=m.lienzo(.45);r=np.random.default_rng(2);halo(c,960,520,560,.6,t,.8)
        for i in range(60):z=r.random()*6.28+t*.1;R=520*r.random()**.5;circ(c,960+R*math.cos(z)*1.4,520+R*math.sin(z)*.8,5,(210,190,255),.6*(.5+.5*math.sin(t*2+i)),glow=8)
        bola(c,960,520,90,(120,80,230),.85,30);texto(c,"?",960,565,130,BL,1,"ExtraBold");subir(c,"¿una partícula desconocida?",960,960,t,q(2,.3),t3,z=54,p="Bold",co=(200,180,255));return
    if t<t6:
        c=m.lienzo(.4);forma(c,[(-20,1100),(-20,560),(300,420),(560,250),(760,140),(960,60),(1140,170),(1380,300),(1640,430),(1940,540),(1940,1100)],(92,88,104),(34,30,44),borde=(130,130,150));forma(c,[(700,170),(760,140),(960,60),(1140,170),(1180,196),(1060,190),(960,150),(840,210)],(236,242,252));r=np.random.default_rng(5);[circ(c,r.random()*W,520+r.random()*540,6+14*r.random(),(66,62,78),.8) for _ in range(60)]
        z=sm(t,q(4)-.3,q(4,.2));caja(c,700,680,520,330,30,(18,22,40),(10,12,26));caja(c,840,720,240,260,24,(90,150,210),(40,80,140),.75);caja(c,840,720,240,260,24,None or (150,200,240),None,.10);[circ(c,870+i*36,742,11,(236,210,130)) for i in range(6)];[circ(c,870+i*36,960,11,(236,210,130)) for i in range(6)];persona(c,1160,1006,.62,AM)
        a=ap(t,q(3,.4),q(4));flecha(c,620,330,620,840,BL,a,6);flecha(c,620,840,620,330,BL,a,6);texto(c,"más de 1 km",470,600,44,BL,a,"Bold");r=np.random.default_rng(8)
        for i in range(26):u=(t*(.25+.2*r.random())+r.random())%1;x0=r.random()*2300-200;x,y=x0+u*300,-50+u*1200;linea(c,x,y,x-22,y-88,VI,.6,4,8)
        s=q(4,.7);e=t-s
        if 0<e<3:circ(c,965,850,10+120*min(1,e*1.4),(190,240,255),max(0,1-e*.8),6,20);circ(c,965,850,14,BL,max(0,1-e*.5),glow=50)
        subir(c,"esperan un destello diminuto",960,640,t,q(4,.4),q(5),z=46,p="Bold",co=CI);subir(c,"décadas de silencio",960,640,t,q(5,.2),t6,z=54,p="Bold",co=GR);return
    gal(m,960,500,380,t);c=m.lienzo(.45)
    for i in range(-8,9):
        f=lambda u,v:(960+u*110,500+v*62+150*math.exp(-(u*u+v*v)/9)-0);poli(c,[f(i,j/2) for j in range(-16,17)],CI,.28,2);poli(c,[f(j/2,i) for j in range(-16,17)],CI,.28,2)
    subir(c,"¿y si no entendemos la gravedad?",960,130,t,q(6,.35),q(6,.75),z=54,p="Bold",co=CI);subir(c,"aún no explica todas las pruebas",960,130,t,q(6,.78),q.d-.2,z=50,p="Bold")
_R={}
def red_datos():
    if not _R:
        r=np.random.default_rng(14);N=np.column_stack([r.random(46)*2300-190,r.random(46)*1300-110]);E=set()
        for i in range(46):
            for j in np.argsort(((N-N[i])**2).sum(1))[1:4]:E.add((min(i,int(j)),max(i,int(j))))
        C=[]
        for i,j in E:
            a,b=N[i],N[j];n=np.array([a[1]-b[1],b[0]-a[0]])*.18*(r.random()-.5);C.append([(1-u)**2*a+2*u*(1-u)*((a+b)/2+n*2)+u*u*b for u in np.linspace(0,1,14)])
        _R["N"],_R["C"]=N,C
    return _R["N"],_R["C"]
def red_dib(c,k,luz,t):
    N,C=red_datos();cx,cy=960,540;z=1+.0006*t*10;f=lambda p:(cx+(p[0]-cx)*z,cy+(p[1]-cy)*z)
    for P in C:Q_=[f(p) for p in P];n=max(2,int(14*k));poli(c,Q_[:n],(110,70,220),.32*k,26,22);poli(c,Q_[:n],(170,140,255),.55*k,3,6)
    r=np.random.default_rng(3)
    for i,p in enumerate(N):
        x,y=f(p);circ(c,x,y,34*k,(130,90,240),.4*k,glow=34)
        if luz>0:
            for j in range(5):z_=r.random()*6.28;d=26*r.random();u=sm(luz,(i%9)/14,(i%9)/14+.3);circ(c,x+d*math.cos(z_),y+d*math.sin(z_),4+3*r.random(),(255,226,170),u,glow=10)
def red(m,t,q):
    t3=q(3)-.35;t4=q(4)-.35;m.cielo(60+t*.2,10,.6,.35)
    if t<t3:c=m.lienzo(.45);capitulo(c,6,"El esqueleto del universo",t);red_dib(c,sm(t,q(1,.2),q(1,.9)),sm(t,q(2,.1),q(2,.9)),t);subir(c,"una red gigantesca",960,130,t,q(1,.5),q(2),z=56,p="Bold",co=(200,180,255));subir(c,"galaxias como rocío en una telaraña",960,130,t,q(2,.35),t3,z=52,p="Bold",co=AM);return
    if t<t4:gal(m,960,500,560,t);c=m.lienzo(.5);halo(c,960,500,900,.5,t,.6);circ(c,1230,560,26+4*math.sin(t*5),CI,sm(t,q(3,.55),q(3,.7)),5,12);texto(c,"tú estás aquí",1230,640,42,CI,sm(t,q(3,.75),q(3,.9)),"Bold");return
    c=m.lienzo(.4);X=210;L=1500;P=[(.05,AM,"5 %","materia normal",.18),(.27,VI,"27 %","materia oscura",.40),(.68,(70,90,170),"68 %","energía oscura",.62)];s=X
    for f,co,n,d,u in P:
        a=sm(t,q(4,u),q(4,u+.1));caja(c,s,430,L*f*a+1,190,0,co,tuple(v*.6 for v in co),a);xc=s+L*f/2 if f>.1 else s+44;texto(c,n,xc,400,64,co if f<.5 else (150,170,250),a,"ExtraBold");texto(c,d,xc,680,36,BL,a,"Bold") if f>.1 else texto(c,d,X-10,325,36,BL,a,"Bold","l");s+=L*f
    a=sm(t,q(5,.05),q(5,.3))
    if a>0:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X-14,414,X+L*.05+14,636),12,12),pin(BL,a,6,8));subir(c,"todo lo que la humanidad estudió",960,850,t,q(5,.15),q.d-.2,z=56,p="Bold",co=AM);linea(c,X+38,700,X+38,832,AM,a,4) ;linea(c,X+38,832,500,832,AM,a,4)
def cierre(m,t,q):
    m.cielo(210+t*.3,12,.6,.7);gal(m,1430,470,430,t);c=m.lienzo(.5);halo(c,1430,470,640,.6,t,.6);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(210,12,.6,.7);gal(m,1390,520,480,3);c=m.lienzo(.6,1.05);halo(c,1390,520,820,1.,3,.75);texto(c,"?",1390,740,620,BL,.95,"ExtraBold");return c
