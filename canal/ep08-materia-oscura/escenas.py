from comunes import *
from piezas import *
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
# --- ampliación
def _honda(c,x,y,t,w,R_=250,a=1.):
    persona(c,x,y+230,1.7,CI,a,brazo=1);X,Y=x+R_*math.cos(w),y-60+R_*.32*math.sin(w);linea(c,x+42,y-10,X,Y,BL,a,4);bola(c,X,Y,30,(170,160,150),a);return X,Y
def pesar(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t5=q(5)-.3;t6=q(6)-.3;t7=q(7)-.3
    if t<t1 or t>=t7:
        m.cielo(120+t*.4,8,.6,.7);k=0 if t<t1 else R(7,.35,7,.6);galaxia(m,560,470-60*k,300,.5,.2,t*.1);c=m.lienzo(.5);an=-7*k;c.save();c.translate(960,780);c.rotate(an if t>=t1 else 4*math.sin(t*2));caja(c,-460,-12,920,24,12,AM,(170,110,50));[caja(c,s*400-150,12+20,300,18,9,GR) or linea(c,s*400,0,s*400,34,GR,1,6) for s in(-1,1)];c.restore();forma(c,[(960,790),(1040,990),(880,990)],(200,206,224),(110,116,140));texto(c,"?",1360,700,260,CI,A(0,.3,1) if t<t1 else 0,"ExtraBold");a=A(7,.05)
        if t>=t7:[circ(c,1240+i*60,740-(i%2)*46+50*k,24,AM,a,glow=10) for i in range(4)];rot(c,"lo que se ve",1330,900,a,48,AM);rot(c,"lo que pesa",560,960,a,48,CI);rot(c,"faltaba casi todo",960,170,A(7,.6),76,CO,"ExtraBold")
    elif t<t3:
        k=R(2,.0,2,.4);u=t-t1;e=q(2,.62);w=u*3.2+max(0,t-q(2))**2*.35*(1 if t<e else 0)+(0 if t<e else (e-q(2))**2*.35);paisaje(m,t,dia=1,nubes=.5,monte=.7);c=m.lienzo(.4)
        if t<e:
            X,Y=_honda(c,960,640,t,w);[circ(c,960+250*math.cos(w-j*.12),580+80*math.sin(w-j*.12),22-j*2,(170,160,150),.25) for j in range(1,8)];rot(c,"más rápido = más fuerza",960,250,A(2,.05,2,.6),60,AM)
        else:
            persona(c,960,870,1.7,CI,brazo=1);z=(t-e);X,Y=1180+900*z,560-260*z+200*z*z;bola(c,X,Y,30,(170,160,150));linea(c,1002,630,1180,690+20*math.sin(t*4),BL,1,4);rot(c,"si aflojas, se escapa",960,250,A(2,.66,3),60,CO)
    elif t<t5:
        m.cielo(120+t*.4,8,.6,.7);galaxia(m,960,560,560,.6,.0,t*.16);c=m.lienzo(.5);w=t*1.1;X,Y=960+470*math.cos(w),560+470*.58*math.sin(w);b=A(3,.1);linea(c,960,560,X,Y,CI,.8*b,5,12,(16,12));circ(c,X,Y,18,AM,1,glow=26);g=(-math.sin(w),.58*math.cos(w));flecha(c,X,Y,X+150*g[0],Y+150*g[1],AM,A(4,.1),8);rot(c,"la cuerda es la gravedad",960,150,A(3,.2,4),56,CI);rot(c,"velocidad  →  peso",960,150,A(4,.3),64,AM,"ExtraBold")
    elif t<t6:
        c=espacio(m,t,60)
        for s,x,co,n in((1,300,(110,160,255),"se acerca: más azul"),(-1,1060,(255,110,90),"se aleja: más roja")):
            a=A(5,.35 if s>0 else .65);X=x+140+s*0;L_=44 if s>0 else 96;circ(c,x-40 if s>0 else x+100,480,60,BL,a,glow=40);circ(c,x-40 if s>0 else x+100,480,60,co,.6*a);P=[(x+(40 if s>0 else 180)+j*4,480+56*math.sin(j*4*2*PI/L_-t*7)) for j in range(120)];poli(c,P,co,a,8,12);flecha(c,(x-40 if s>0 else x+220),650,(x+140 if s>0 else x+40),650,co,a,9);rot(c,n,x+240,820,a,48,co)
        rot(c,"la velocidad se lee en el color",960,190,A(5,.15),56,AM)
    else:
        paisaje(m,t,dia=.3,ocaso=.6,nubes=.4,monte=.0);c=m.lienzo(.4);caja(c,-10,830,1940,260,0,(66,68,80),(40,42,52));[caja(c,((i*300-t*0)%2100)-90,940,150,12,4,BL,None,.6) for i in range(7)];X=lerp(-200,2150,sm(t,t6,q(6,1.)+.6) if False else max(0,min(1,(t-t6)/max(1,q(6,1.)-t6+.3))));v=300
        for i in range(12):u=(t*1.0+i/12)%1;r_=900*u;cx=X-v*.55*u*1.2;circ(c,cx,840,r_*.9,AM,.45*(1-u),5)
        caja(c,X-190,740,330,150,20,BL,(190,196,214));caja(c,X+90,780,120,110,20,BL,(190,196,214));caja(c,X+120,796,66,44,8,(90,140,190));caja(c,X-190,826,400,18,0,CO);caja(c,X-70,712,70,30,10,(90,150,255) if math.sin(t*14)>0 else CO);[circ(c,X+z,894,34,(24,24,32)) or circ(c,X+z,894,14,GR) for z in(-110,130)];caja(c,X-80,764,16,50,2,CO);caja(c,X-97,781,50,16,2,CO);persona(c,960,1060,1.5,CI);rot(c,"aguda" if X<960 else "grave",960,300,1,92,CI if X<960 else CO,"ExtraBold")
def _sala(c,t):
    p=pin(BL);p.setShader(lin(0,0,0,840,(58,66,104),(38,42,72)));c.drawRect(skia.Rect.MakeWH(W,840),p);caja(c,-10,840,1940,260,0,(96,70,60),(56,40,38));caja(c,1290,190,380,330,10,(24,34,76),(60,70,120));[linea(c,1480,190,1480,520,(150,120,100),1,10),linea(c,1290,355,1670,355,(150,120,100),1,10)];caja(c,180,640,620,230,40,(190,90,80),(120,50,56));caja(c,150,560,680,190,40,(210,104,90),(150,66,66));caja(c,220,700,540,70,24,(226,124,106),(170,80,74));linea(c,1150,880,1150,430,GR,1,9);forma(c,[(1090,430),(1210,430),(1180,330),(1120,330)],(255,220,140),(240,170,80));circ(c,1150,420,150,(255,210,120),.14,glow=60)
def aqui(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t1 or 0<=(t-q(4)+.3)<(t5-q(4)+.3):
        m.cielo(0,0,.6,0);c=m.lienzo(.4);_sala(c,t);persona(c,470,860,1.7,CI);r=np.random.default_rng(4);k=A(0,.4) if t<t1 else 1
        for i in range(70):y=r.random()*1080;x=(r.random()*2300+t*(700+300*r.random()))%2300-200;linea(c,x-90,y-20,x,y,VI,.55*k,3,6)
        rot(c,"está aquí, ahora mismo",1150,980,A(0,.55,1) if t<t1 else 0,56,VI)
        a=A(4,.2,5)
        if a>0:panel(c,1000,560,760,330,a,op=.9);[circ(c,1210+90*math.cos(z)*1.4,725+50*math.sin(z),30,(110,220,140),a) for z in np.linspace(0,6.28,24)];caja(c,1090,665,240,120,60,(130,230,150),(60,150,90),a);[poli(c,[(1330+j*9,725+s*24+10*math.sin(t*7+j*.8+s)) for j in range(12)],(110,220,140),a,5) for s in(-1,1)];texto(c,"una bacteria",1210,840,36,BL,a,"Bold");texto(c,">",1460,750,90,AM,a,"ExtraBold");circ(c,1610,725,7,VI,a,glow=22);texto(c,"la de tu casa",1610,840,36,VI,a,"Bold")
    elif t<t3 or t>=t5:
        fin=t>=t5;m.cielo(100+t*.4,8,.6,.7);galaxia(m,960,560,330,.45,.15,t*.08);c=m.lienzo(.5);r=np.random.default_rng(5);k=1 if fin else R(1,.05,1,.4)
        for i in range(520):
            d=60+620*r.random()**.8;z=r.random()*6.28+t*.02;f=.5+.8*(fin)*R(5,.3,5,.7);circ(c,960+d*math.cos(z)*1.25,560+d*math.sin(z)*.78,2+2.5*r.random(),VI,k*.6*(1-d/760)*(1.5 if fin else 1),glow=5)
        c.drawOval(skia.Rect.MakeLTRB(130,50,1790,1070),pin(VI,.09*k,0,60)) ;z=t*.35;X,Y=960+215*math.cos(z),560+100*math.sin(z)
        if not fin:circ(c,X,Y,11,AM,1,glow=18);dato(c,"220 km por segundo","a través de esa nube",960,960,A(1,.6,2),72,AM);a=A(2,.05)
        if not fin and a>0:
            panel(c,430,250,1060,560,a,op=.94);c.save();c.clipRect(skia.Rect.MakeLTRB(434,254,1486,806));[linea(c,(r.random()*1300-t*(1300+400*r.random()))%1300+330,260+r.random()*540,(0),0,VI,0,0) for _ in(0,)];g=np.random.default_rng(1)
            for i in range(40):yy=265+530*g.random();xx=1550-((t*(1500+500*g.random())+g.random()*1300)%1300);linea(c,xx,yy,xx+130,yy,VI,.75*a,4)
            caja(c,434,720,1052,90,0,(70,72,86),(44,46,58),a);caja(c,860,560,230,70,30,CO,(150,40,50),a);[circ(c,x,690,56,(26,26,34),a) or circ(c,x,690,56,GR,a,8) for x in(820,1110)];poli(c,[(1110,690),(1050,560),(1010,520)],GR,a,12);persona(c,940,650,1.1,CI,a,brazo=.35);c.restore();rot(c,"un viento que no se siente",960,890,a,54,VI)
        if fin:rot(c,"está en todas partes",960,190,A(5,.4,6),64,VI);rot(c,"poquito × inmensidad = muchísimo",960,190,A(6,.05),66,AM,"ExtraBold")
    else:
        m.cielo(100+t*.4,8,.6,.7);m.esfera(520,540,280,0,rot=t*.06,T=t,L=(-.4,.3,.8));c=m.lienzo(.5);r=np.random.default_rng(2);[circ(c,520+270*math.sqrt(r.random())*math.cos(z),540+270*math.sqrt(r.random())*math.sin(z),4,VI,.9,glow=8) for z in r.random(90)*6.28];a=A(3,.45);texto(c,"=",960,580,130,BL,a,"ExtraBold");panel(c,1130,300,640,500,a,op=.75);relleno(c,ruta([(1330,360),(1450,340,1570,360),(1600,560,1590,740),(1450,770,1310,740),(1300,560,1330,360)]),(244,240,226),(190,180,156),a,340,770);caja(c,1330,350,240,34,8,CO,(170,50,50),a);caja(c,1340,480,220,150,16,CO,(170,50,50),a);texto(c,"ARROZ",1450,560,46,BL,a,"ExtraBold");texto(c,"1 kg",1450,610,38,BL,a,"Bold");rot(c,"un paquete de arroz",1450,890,a,48,VI);rot(c,"toda la que hay en el planeta",520,930,A(3,.35),46,VI)
def neutrino(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3:
        c=fondo(m,t,(40,40,70),(12,10,26),40,VI);caja(c,560,170,1220,620,20,(36,76,66),(22,50,46));c.drawRect(skia.Rect.MakeLTRB(560,170,1780,790),pin((150,110,80),1,18));cientifico(c,330,1000,2.2,t,(90,84,110),brazo=.75*R(1,.4,1,.7));a=A(0,.4 if t<t1 else 0);texto(c,"100",820,440,110,BL,A(1,.05),"ExtraBold");texto(c,"=",1010,440,110,BL,A(1,.1),"ExtraBold");texto(c,"70",1180,440,110,BL,A(1,.15),"ExtraBold");texto(c,"+",1360,440,110,CO,A(1,.25),"ExtraBold");k=A(1,.6);circ(c,1540,400,64,VI,(.3+.3*math.sin(t*4))*A(1,.25),5,10,(12,10));circ(c,1540,400,30,VI,k,glow=30);texto(c,"?",1540,425,70,CO,A(1,.25)*(1-k),"ExtraBold");dato(c,"1930","Wolfgang Pauli",330,250,A(1,.05,3),90)
        b=A(2,.05);[rot(c,s,860+i*330,640,A(2,.05+.18*i),44,VI) for i,s in enumerate(("invisible","casi sin peso","lo cruza todo"))]
        if b>0:
            for i in range(6):u=(t*.7+i/6)%1;circ(c,560+1220*u,560,9,VI,b*(1-abs(2*u-1)),glow=14)
        rot(c,"«nadie la detectará jamás»",1170,920,A(2,.55),50,CO)
    elif t<t4:
        c=fondo(m,t,(16,60,110),(4,12,30));caja(c,560,200,800,700,60,(50,140,210),(12,50,110),.85);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(560,200,1360,900),60,60),pin(GR,1,10));[circ(c,590 if s<0 else 1330,260+i*64,20,(230,200,120)) for s in(-1,1) for i in range(10)];[circ(c,630+i*66,872,20,(230,200,120)) for i in range(11)];g=q(3,.45)
        for i in range(12):u=((t*.6+i/12)%1);linea(c,2000*u-60,200+i*56,2000*u,206+i*56,VI,.6,4,8)
        reventar(c,980,560,t,g,CI,330,40);[circ(c,980,560,60+230*((t-g)*.5%1),CI,(1-((t-g)*.5%1))*.8,6,12) for _ in range(1) if t>g];dato(c,"26 años después","la encontraron: el neutrino",960,1000,A(3,.45),66,AM)
    elif t<t5:
        m.cielo(80+t*.4,8,.6,.6);m.esfera(-60,200,330,1,T=t);c=m.lienzo(.5);p=ruta([(860,1090),(830,700),(840,360,1010,340),(1180,360,1190,700),(1160,1090)]);relleno(c,p,(238,190,154),(200,140,108),1,340,1080);relleno(c,ruta([(900,620),(880,400,1010,385),(1140,400,1122,620),(1010,690,900,620)]),(255,224,206),(240,190,170),1,385,680);r=np.random.default_rng(6)
        for i in range(150):u=(t*(.9+.4*r.random())+r.random())%1;y0=-100+900*r.random();x=300+1700*u;y=y0+430*u;linea(c,x-46,y-12,x,y,VI,.75,3,6)
        dato(c,"60.000.000.000","por segundo, en tu uña",1520,860,A(4,.3),62,VI)
    else:
        m.cielo(140+t*.4,8,.6,.8);b=R(6,.0,6,.2);galaxia(m,960,500,300*b+2,.5,.2,t*.1,b*.8);c=m.lienzo(.5);r=np.random.default_rng(3)
        for i in range(60):u=(t*(.8+.5*r.random())+r.random())%1;y=r.random()*1080;x=2300*u-200;linea(c,x-130,y,x,y,VI,.8*(1-b),4,8)
        rot(c,"demasiado livianos y rápidos",960,540,A(5,.35,6),64,VI);k=R(6,.55,6,.9)
        for i in range(17):x=960+(i-8)*lerp(0,110,k);poli(c,[(x+20*math.sin(j*.5+t*1.4),130+j*46) for j in range(18)],CI,.6*k,3)
        for j in range(18):poli(c,[(960+(i-8)*lerp(0,110,k)+20*math.sin(j*.5+t*1.4),130+j*46) for i in range(17)],CI,.6*k,3)
        rot(c,"hay que inventar una red mejor",960,980,A(6,.65),62,AM,"ExtraBold")
# --- escena extra
def sin(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        c=fondo(m,t,(50,44,90));cientifico(c,480,1010,2.2,t,(90,130,220),brazo=.4);panel(c,800,240,860,420,A(0,.1));texto(c,"F = G · m · M / r²",1230,450,86,BL,A(0,.15),"ExtraBold");texto(c,"¿y si está mal?",1230,570,56,CO,A(0,.4),"Bold");return
    if t<t4:
        s=t>=q(3)-.3;galaxia(m,520,420,60,.5,.4,t*.05,.7);galaxia(m,1500,300,50,.8,1.2,t*.05,.6);c=m.lienzo(.6);r=np.random.default_rng(8);a=R(1,.35,1,.7);resplandor(c,960,520,470,(200,210,240),.32*a);v=.10
        for i in range(260):z=r.random()*6.28+t*v;d=390*math.sqrt(r.random());circ(c,960+d*math.cos(z),520+d*.72*math.sin(z),2+2.4*r.random(),(236,236,255),a*(.35+.5*r.random()))
        for i in range(8):z=i*.785+t*v*1.4;d=170+(i*67)%180;x,y=960+d*math.cos(z),520+d*.72*math.sin(z);b=A(2,.1,3);bola(c,x,y,10,AM,a,16);flecha(c,x,y,x-60*math.sin(z),y+44*math.cos(z),AM,b,6)
        dato(c,"2018","",330,220,A(1,.05,2),96,CI);rot(c,"van despacio",960,970,A(2,.45,3),62,AM);circ(c,960,520,450,(170,130,255),A(3,.1),5,10,(22,20));rot(c,"casi sin materia oscura",960,970,A(3,.1),62,(190,160,255));return
    if t<t5:
        c=fondo(m,t,(100,64,44),(30,18,18),60,AM);caja(c,-10,780,1940,310,0,(130,86,56),(70,44,34))
        for i in range(4):
            x=330+i*420;b=A(4,.08+.05*i);u=i==2 and t>q(4,.45);c.drawOval(skia.Rect.MakeLTRB(x-150,650,x+150,730),pin((236,238,246),b));relleno(c,ruta([(x-150,690),(x-130,840,x,846),(x+130,840,x+150,690)]),(236,238,246),(170,176,196),b,690,846);c.drawOval(skia.Rect.MakeLTRB(x-128,662,x+128,718),pin((190,104,50),b));[circ(c,x-70+j*46,690+8*math.sin(j*3),13,((240,170,60),(110,170,80),(230,110,60),(240,220,160))[j],b) for j in range(4)];texto(c,"sin sal" if u else "salado",x,600,46,CI if u else CO,b,"ExtraBold");circ(c,x,740,200,CI,1 if u else 0,7,14) 
        rot(c,"la sal es un ingrediente",960,250,A(4,.72),70,AM,"ExtraBold");return
    m.cielo(100+t*.4,8,.6,.6);k=R(6,.45,6,.95);[galaxia(m,960+s*(420-200*k if k<.5 else 320+240*(k-.5)*2)*1,500,190,.6,.4+s,t*.1,1) for s in(-1,1)];c=m.lienzo(.6);[halo(c,960+s*(420-200*k if k<.5 else (320-600*(k-.5))),500,330,A(5,.0),t) for s in(-1,1)];rot(c,"la gravedad es igual en todas partes",960,950,A(5,.3,6),56,CI);rot(c,"se puede perder en un choque",960,950,A(6,.65),58,(190,160,255))
