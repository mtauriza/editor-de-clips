from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
AR=[((255,70,60),"rojo",1.),((255,150,50),"naranja",.88),((255,225,70),"amarillo",.80),((90,220,110),"verde",.72),((70,140,255),"azul",.62),((165,90,255),"violeta",.54)]
def ocas(t,a,b):return sm(t,a,b)
def frasco(c,x,y,e,a):
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-110,-300,110,0),34,34);c.drawRRect(r,pin((220,240,255),.16*a));c.drawRRect(r,pin(BL,.85*a,6));linea(c,-78,-250,-78,-50,BL,.6*a,9);caja(c,-88,-340,176,46,10,(190,140,90),(130,90,56),a);c.restore()
def gancho(m,t,q):
    k=sm(t,q(1,.1),q(1,.95))*(1-sm(t,q(3)-.3,q(3,.15)))
    k+=sm(t,q(4,.45),q(4,.95))*(1-sm(t,q(5),q(5,.35)));sy=lerp(.80,.375,k);paisaje(m,t,dia=1-k,ocaso=k,nubes=.55,mar=1,monte=.0,hor=.36,sol=(1.25,sy));c=m.lienzo(.4)
    frasco(c,960,850,1.6,ap(t,q(3,.35),q(4,.1)));subir(c,"aire: transparente",960,960,t,q(3,.6),q(4,.1),z=52,p="Bold");subir(c,"¿De dónde sale el azul?",960,200,t,q(4,.02),q(4,.5),z=66,p="Bold");subir(c,"¿Y el rojo?",960,200,t,q(4,.52),q(5),z=66,p="Bold")
    titulo(c,t,q.f[5]-.2,"¿Por qué el cielo","es azul?",120)
def blanca(m,t,q):
    t3=q(3)-.35;t5=q(5)-.35;t6=q(6)-.35
    m.cielo(20+t*.2,8,.6,.3);c=m.lienzo(.4)
    if t<t3:
        capitulo(c,1,"La luz blanca esconde un secreto",t);k=sm(t,q(1,.35),q(1,.6));x0=960 if k>0 else 1920;u=sm(t,.3,1.6);poli(c,[(-20,640),(lerp(-20,lerp(1940,860,min(1,k*4)),u),lerp(640,lerp(500,556,min(1,k*4)),u))],BL,1,16,20)
        a=sm(t,q(1,.05),q(1,.3));forma(c,[(960,300),(720,740),(1200,740)],(200,226,255),(120,160,220),a*.38,borde=BL)
        if k>0:
            for i,(co,n,_) in enumerate(AR):
                y=360+i*92;L=sm(t,q(1,.55),q(1,.95));p=[(860,556),(1050,530+i*10),(lerp(1050,1940,L),lerp(530+i*10,y,L))];poli(c,p,co,.95,22,16)
                a=sm(t,q(2,.03+i*.075),q(2,.03+i*.075)+.3);texto(c,n,1700,y+2,40,BL,a,"Bold")
        subir(c,"luz blanca",330,480,t,q(0,.35),q(1,.3),z=54,p="Bold");subir(c,"Isaac Newton",330,250,t,q(1,.1),q(2),z=54,p="Bold",co=AM);texto(c,"hace más de 300 años",330,305,34,GR,ap(t,q(1,.15),q(2)),"Medium")
    elif t<t5:
        for i,(co,n,l) in enumerate(((AR[0][0],"roja",380),(AR[4][0],"azul",236))):
            y=360+i*380;a=sm(t,q(3,.3)+i*.4,q(3,.3)+i*.4+.6);onda(c,140,1780,y,80,l,t*3,co,a,11,18);X=260+(l*1.);texto(c,n,190,y-120,54,co,a,"ExtraBold","l")
            b=sm(t,q(4,.45+i*.3),q(4,.55+i*.3));flecha(c,960,y+130,960+l,y+130,BL,b,5);flecha(c,960+l,y+130,960,y+130,BL,b,5);texto(c,("onda larga","onda corta")[i],960+l+40,y+143,40,BL,b,"Bold","l")
    elif t<t6:
        caja(c,-20,300,1960,470,0,(150,98,62),(64,38,26));[linea(c,-20,330+i*48,1940,325+i*48+10*math.sin(i),(96,60,40),.4,4) for i in range(10)];onda(c,-20,1940,535,60,48,t*3,AR[0][0],1,6,12);texto(c,"un cabello, muy ampliado",960,230,50,BL,1,"Bold");texto(c,"unas 100 ondas de luz roja",960,870,60,AR[0][0],sm(t,q(5,.55),q(5,.75)),"ExtraBold")
    else:
        for i,(co,n,l,s) in enumerate(((AR[0][0],"ROJO","onda larga",380),(AR[4][0],"AZUL","onda corta",150))):
            a=sm(t,q(6,.55+i*.25),q(6,.62+i*.25));x=180+i*820;panel(c,x,300,740,470,a,op=.9,borde=co);texto(c,n,x+370,420,90,co,a,"ExtraBold");onda(c,x+60,x+680,560,60,s,t*3,co,a,9,12);texto(c,l,x+370,710,48,BL,a,"Bold")
_r=np.random.default_rng(11);_M=[(260+1500*a,170+720*b) for a,b in _r.random((44,2))]
def choque(m,t,q):
    t1=q(1)-.35;t2=q(2)-.35;t5=q(5)-.35
    if t<t1:
        m.cielo(100+t*.3,4,.6,.5);m.esfera(960,1500,1000,0,rot=.4+t*.004,T=t,L=(-.4,.8,.4));c=m.lienzo(.5);capitulo(c,2,"El aire juega con la luz",t);u=sm(t,.4,q(0,.45));poli(c,[(-20,120),(lerp(-20,820,u),lerp(120,520,u))],(255,246,214),.95,14,20);z=sm(t,q(0,.5),q(0,.75));linea(c,900,500,1240,240,BL,z*.6,3);linea(c,900,520,1240,730,BL,z*.6,3);circ(c,1440,480,270,(24,60,120),z*.96)
        r=np.random.default_rng(3);cl=skia.Path();cl.addCircle(1440,480,268);c.save();c.clipPath(cl,True)
        for i in range(34):x=1180+(r.random()*540+t*60*(r.random()-.5)*2)%540;y=210+(r.random()*540+t*60*(r.random()-.5)*2)%540;b=(120,190,255) if i%5 else (255,120,110);bola(c,x-11,y,15,b,z);bola(c,x+11,y,15,b,z)
        c.restore();circ(c,1440,480,270,CI,z,5,10);texto(c,"moléculas de aire",1440,810,44,BL,z,"Bold");return
    if t<t2:
        c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(24,110,160),(8,50,96)));c.drawRect(skia.Rect.MakeWH(W,H),p);co=q(1,.62);v=ap(t,t1,co) ;w=ap(t,co,t2)
        for i in range(12):x=(i*230+t*170)%2300-100;p=pin((220,245,255),v*.85,14);c.drawLine(x,0,x+10*math.sin(t*2+i),H,p)
        P=[(960+dx*150,170+j*185+(dx%2)*90) for dx in(-1,0,1) for j in range(5)]
        for i in range(26):
            x=i*46+(t*120)%46-60
            if x<770:c.drawLine(x,0,x,H,pin((220,245,255),w*.6,6))
        for x,y in P:
            for j in range(5):R=(j*46+t*120)%230;circ(c,x,y,24+R,(220,245,255),w*.55*(1-R/230),5)
            circ(c,x+8,y+10,26,(4,24,48),.5);bola(c,x,y,25,(150,104,70))
        subir(c,"ola larga: pasa de largo",960,1010,t,q(1,.25),co,z=54,p="Bold");subir(c,"olas cortas: rebotan por todos lados",960,1010,t,co+.1,t2,z=54,p="Bold",co=CI);return
    if t<t5:
        m.cielo(0,0,.6,0.);c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(10,30,74),(30,84,150)));c.drawRect(skia.Rect.MakeWH(W,H),p)
        for i,(x,y) in enumerate(_M):x+=8*math.sin(t+i);y+=8*math.cos(t*1.2+i);bola(c,x-10,y,14,(150,190,230),.75);bola(c,x+10,y,14,(150,190,230),.75)
        for i in range(5):y=200+i*160;onda(c,-40,2000,y,16,210,t*8,AR[0][0],.85*ap(t,t2,t5),6,8)
        b=ap(t,q(3,.05),t5);r=np.random.default_rng(5)
        for i in range(16):
            x,y=-60.,180+r.random()*720;P=[(x,y)];X,Y=_M[int(r.random()*44)];P.append((X,Y))
            for j in range(4):
                cand=[_M[int(r.random()*44)] for _ in range(6)];X,Y=min(cand,key=lambda w:abs(math.hypot(w[0]-P[-1][0],w[1]-P[-1][1])-330));P.append((X,Y))
            z=r.random()*6.28;P.append((X+1500*math.cos(z),Y+1500*math.sin(z)));D=[0]
            for j in range(1,len(P)):D.append(D[-1]+math.hypot(P[j][0]-P[j-1][0],P[j][1]-P[j-1][1]))
            s=((t*620+r.random()*3000)%(D[-1]+200))
            def pt(d):
                d=max(0,min(D[-1],d));j=max(1,int(np.searchsorted(D,d)));j=min(j,len(P)-1);v=(d-D[j-1])/(D[j]-D[j-1]+1e-6);return(lerp(P[j-1][0],P[j][0],v),lerp(P[j-1][1],P[j][1],v))
            poli(c,[pt(s-190+k*10) for k in range(20)],(110,180,255),b,7,12);circ(c,*pt(s),9,BL,b)
        subir(c,"la roja sigue recta",960,100,t,q(2,.35),q(3),z=56,p="Bold",co=(255,150,140));subir(c,"la azul rebota por todo el cielo",960,100,t,q(3,.2),q(4),z=56,p="Bold",co=CI);a=ap(t,q(4,.2),t5);panel(c,560,400,800,260,a,op=.92);barra(c,620,470,680*.235,46,1,AR[0][0],a);barra(c,620,560,680,46,sm(t,q(4,.4),q(4,.8)),(90,160,255),a);texto(c,"×1",620+680*.235+30,510,48,BL,a,"ExtraBold","l");texto(c,"×4",1210,602,52,BL,a*sm(t,q(4,.75),q(4,.9)),"ExtraBold","l");return
    paisaje(m,t,dia=1,nubes=.45,monte=.6,sol=(.35,.84));c=m.lienzo(.4);persona(c,1250,975,1.5);r=np.random.default_rng(8);b=ap(t,q(5,.3),q(7,.2))
    for i in range(11):
        x,y=560+r.random()*1300,90+r.random()*430;u=(t*.5+i*.17)%1;linea(c,x,y,lerp(x,1250,u),lerp(y,720,u),(200,232,255),b*.8*math.sin(pi*u),5,8)
        v=(t*.5+i*.17+.5)%1;linea(c,lerp(380,x,max(0,v-.2)),lerp(172,y,max(0,v-.2)),lerp(380,x,v),lerp(172,y,v),(255,248,210),b*.7*math.sin(pi*v),4,6)
    subir(c,"luz azul desde todo el cielo",960,1040,t,q(5,.5),q(6),z=52,p="Bold");subir(c,"es luz que se perdió en el camino",960,1040,t,q(6,.4),q(7),z=52,p="Bold");subir(c,"Dispersión de Rayleigh",960,560,t,q(7,.1),q.d-.2,z=84,p="ExtraBold")
def ojo(c,x,y,e,a,mx=0):
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);p=skia.Path();p.moveTo(-260,0);p.quadTo(0,-230,260,0);p.quadTo(0,230,-260,0);c.drawPath(p,pin((244,244,250),a));c.save();c.clipPath(p,True);bola(c,mx,0,106,(70,130,200),a);circ(c,mx,0,48,(8,10,20),a);circ(c,mx+26,-28,16,BL,a);c.restore();c.drawPath(p,pin((226,176,140),a,12));c.restore()
def espectro(c,x,y,w,h,a,vals=None):
    for i,(co,n,_) in enumerate(AR):
        v=1 if vals is None else vals[i];z=w/6;caja(c,x+i*z+10,y-h*v,z-20,h*v,8,co,tuple(k*.6 for k in co),a);texto(c,n,x+(i+.5)*z,y+44,28,BL,a,"Bold")
def violeta(m,t,q):
    t3=q(3)-.35;t5=q(5)-.35;t7=q(7)-.35
    if t<t3:
        k=ap(t,q(1,.7),t3+1);paisaje(m,t,dia=1,nubes=.4,monte=.6,sol=(1.5,.84));c=m.lienzo(.4);velo(c,k*.55,(120,40,230));capitulo(c,3,"¿Y por qué no es violeta?",t);persona(c,960,975,1.5,AM,brazo=.0);a=ap(t,q(1,.02),q(2));[(onda(c,200,1720,250+i*170,46,l,t*4,co,a,9,14),texto(c,n,200,200+i*170,40,BL,a,"Bold","l")) for i,(co,n,l) in enumerate(((AR[4][0],"azul",150),(AR[5][0],"violeta: aún más corta",105)))]
        texto(c,"¿?",960,560,150,BL,ap(t,q(1,.75),q(2,.4)),"ExtraBold");subir(c,"dos razones",960,330,t,q(2,.3),t3,z=80,p="ExtraBold");return
    if t>=t7:
        paisaje(m,t,dia=.9,ocaso=.0,nubes=.6,monte=.6,sol=(1.5,.84));c=m.lienzo(.4);velo(c,.38,(170,60,230));f=math.sin(t*7);x=500+(t-t7)*120;y=430+20*math.sin(t*2)
        for s in(-1,1):forma(c,[(x-40,y),(x-10+s*30,y-190*f),(x+70,y)],(60,120,220) if s>0 else (40,90,180))
        forma(c,[(x-150,y-16),(x-60,y-24),(x+80,y-26),(x+130,y-6),(x+80,y+30),(x-50,y+22),(x-160,y+26)],(90,160,250),(230,140,80));bola(c,x+108,y-14,36,(90,160,250));circ(c,x+120,y-20,6,(10,10,20));forma(c,[(x+140,y-20),(x+186,y-6),(x+140,y+4)],AM);subir(c,"¿Cómo será su cielo?",960,180,t,q(7,.35),q.d-.2,z=60,p="Bold");texto(c,"Recreación imaginaria",1700,1030,24,BL,.8,"Medium");return
    m.cielo(30+t*.2,8,.6,.4)
    if t<t5:
        m.esfera(330,520,190,1,T=t,luz=1-.8*sm(t,q(4)-.3,q(4)),alfa=1-sm(t,q(4)-.3,q(4)));c=m.lienzo(.4);k=sm(t,q(4,.35),q(4,.8));ojo(c,350,520,1.0,sm(t,q(4)-.2,q(4,.1)),40);A=[.86,.93,1,.99,.95,.62];B=[.55,.85,1,.95,.42,.10];a=1;espectro(c,680,800,1100,480,a,[lerp(u,v,k) for u,v in zip(A,B)])
        subir(c,"1. lo que manda el Sol",1230,190,t,t3,q(4)-.1,z=54,p="Bold",co=AM);subir(c,"2. lo que ven tus ojos",1230,190,t,q(4),t5,z=54,p="Bold",co=CI);texto(c,"Valores aproximados",1230,920,28,GR,.9,"Medium")
    else:
        k=sm(t,q(5,.2),q(5,.8));c=m.lienzo(.4)
        for i,(co,n,_) in enumerate(AR):
            for j in range(4):u=(t*.5+j/4+i*.07)%1;circ(c,lerp(120,820,u),lerp(200+i*130,540,u**1.5),15,co,math.sin(pi*u),glow=10)
        p=skia.Path()
        for x,y,R in((960,420,120),(1060,430,110),(1110,530,110),(1040,620,115),(930,630,110),(860,530,115),(980,530,130)):p=skia.Op(p,skia.Path().addCircle(x,y,R),skia.PathOp.kUnion_PathOp)
        c.drawPath(p,pin((240,150,165)));c.drawPath(p,pin((255,206,214),1,6));[poli(c,[(870+i*50+18*math.sin(j*.9+i),420+j*24) for j in range(10)],(200,100,120),.8,7) for i in range(5)]
        flecha(c,1240,530,1370,530,BL,k,12);r=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(1420,350,1800,710),30,30);c.drawRRect(r,pin((120,190,250),k));texto(c,"celeste",1610,800,56,BL,k,"ExtraBold");subir(c,"el color se fabrica en tu cabeza",960,960,t,q(6,.45),t7,z=58,p="Bold",co=AM)
def atardecer(m,t,q):
    t1=q(1)-.35;t5=q(5)-.35
    if t<t1:
        k=sm(t,.2,t1);paisaje(m,t,ocaso=k,dia=1-k,nubes=.55,mar=1,monte=0,hor=.36,sol=(1.2,lerp(.72,.39,k)));c=m.lienzo(.4);capitulo(c,4,"Un camino mucho más largo",t);return
    if t<t5:
        m.cielo(60+t*.2,4,.6,.4);c=m.lienzo(.4);cx,cy,R,A=960,2150,1500,1640;p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx,cy),A,[col((120,190,255),.0),col((110,180,255),.75),col((60,120,220),.0)],[0,R/A,1]));c.drawCircle(cx,cy,A,p);circ(c,cx,cy,R,(40,92,70));circ(c,cx,cy,R,(90,170,120),1,8);persona(c,960,655,.62,AM)
        a=ap(t,q(1,.1),q(2,.05));u=sm(t,q(1,.15),q(1,.6));poli(c,[(960,60),(960,lerp(60,560,u))],(255,246,214),a,14,14);circ(c,960,60,44,AM,a,glow=36);etiqueta(c,"capa fina de aire",975,530,1300,330,t,q(1,.55),q(2),BL,44)
        b=sm(t,q(2,.05),q(2,.3));y0=590;x1=970;xe=cx+math.sqrt(A*A-(cy-y0)**2);k=sm(t,q(2,.25),q(2,.85));circ(c,1850,y0,50,(255,130,60),b,glow=40);n=60;P=[(lerp(1800,x1,i/n),y0) for i in range(n+1)]
        for i in range(int(n*k)):v=max(0,min(1,(xe-P[i][0])/(xe-x1)));co=tuple(lerp(g,h,v**.8) for g,h in zip((255,248,224),(255,92,40)));linea(c,*P[i],*P[i+1],co,b,14,12 if i%6==0 else 0)
        flecha(c,xe,y0-80,x1+30,y0-80,BL,ap(t,q(2,.6),q(3,.1)),5);texto(c,"casi 40 veces más aire",1350,y0-110,46,AM,ap(t,q(2,.6),q(3,.1)),"Bold")
        d=ap(t,q(3,.1),q(4,.8));r=np.random.default_rng(4)
        for i in range(26):x=lerp(xe,x1+120,r.random()**.8);z=r.random()*6.28;u=(t*.6+r.random())%1;L=240*u;onda_corta(c,x,y0,z,L,d*(1-u))
        subir(c,"el azul se queda por el camino",960,200,t,q(3,.35),q(4),z=54,p="Bold",co=CI);subir(c,"llegan el naranja y el rojo",960,200,t,q(4,.5),t5,z=56,p="Bold",co=(255,140,80));return
    g=sm(t,q(6)-.3,q(6,.1));m.cielo(100+t*.2,4,.6,.6);m.esfera(960,540,330,0,rot=.18+t*.004,T=t,L=(-1,.1,.12));m.esfera(90,540,120,1,T=t);c=m.lienzo(.5)
    a=ap(t,q(5,.2),q.d);poli(c,[(230,360),(1010,360)],(255,240,210),a*.8,8,12);poli(c,[(1010,360),(1290,360)],(255,90,40),a*.9,8,12);circ(c,1005,330,14,(255,110,60),a,glow=22);circ(c,770,380,14,CI,a,glow=22);etiqueta(c,"tu atardecer",1005,330,1370,190,t,q(5,.25),q.d,(255,150,90),48);etiqueta(c,"su cielo azul",770,380,560,150,t,q(5,.55),q.d,CI,48)
    r=np.random.default_rng(6);[onda_corta(c,lerp(720,960,r.random()),360,r.random()*6.28,130*((t*.6+r.random())%1),a*.8) for _ in range(12)];subir(c,"dos mitades de la misma luz",960,1000,t,q(6,.3),q.d-.2,z=58,p="Bold")
def onda_corta(c,x,y,z,L,a):
    ca,sa=math.cos(z),math.sin(z);P=[]
    for j in range(16):d=L+j*4;h=8*math.sin(j*1.1);P.append((x+d*ca-h*sa,y+d*sa+h*ca))
    poli(c,P,(110,180,255),max(0,a),4,8)
def cocina(m,t,q):
    t5=q(5,.55)
    if t>=t5:
        k=sm(t,q(7),q(7,.6));paisaje(m,t,dia=1-.25*k,nubes=.8,monte=.6,sol=(1.45,.84),tormenta=.45*k);c=m.lienzo(.35)
        from mundo import nube as nb
        nb(c,820,420,2.3);velo(c,.0);a=ap(t,q(6,.1),q(7));r=np.random.default_rng(4);g=k
        if g>0:c.drawOval(skia.Rect.MakeLTRB(500,400,1150,520),pin((70,78,100),.75*g,blur=40))
        for i,(co,n,_) in enumerate(AR):z=i*pi/3+t*.15;linea(c,820,330,820+430*math.cos(z),330+240*math.sin(z),co,a,9,10)
        circ(c,820,330,62,(190,226,250),a);circ(c,820,330,62,BL,a,4);texto(c,"gota",820,344,34,(20,40,80),a,"Bold",sombra=False)
        subir(c,"todos los colores por igual = blanco",960,960,t,q(6,.45),q(7),z=54,p="Bold");subir(c,"muy gruesa: gris",960,960,t,q(7,.3),q.d-.2,z=56,p="Bold");subir(c,"Por eso las nubes son blancas",960,960,t,t5+.1,q(6,.3),z=56,p="Bold");return
    m.cielo(0,0,.6,0.);c=m.lienzo(0);os=sm(t,q(1,.05),q(1,.3));p=pin(BL);p.setShader(lin(0,0,0,H,tuple(lerp(a,b,os) for a,b in zip((92,104,140),(10,12,24))),tuple(lerp(a,b,os) for a,b in zip((58,64,92),(6,8,16)))));c.drawRect(skia.Rect.MakeWH(W,H),p);caja(c,-20,850,1960,260,0,tuple(lerp(a,b,os) for a,b in zip((160,112,78),(40,28,24))),(24,16,14));capitulo(c,5,"Un atardecer en tu cocina",t)
    x,y,w,h=960,850,190,560;L=sm(t,q(1,.45),q(1,.6));le=sm(t,q(0,.6),q(1,.2));bl=sm(t,q(5,.1),q(5,.5))
    if L>0:
        forma(c,[(500,600),(500,660),(x-w,760),(x-w,520)],(255,250,230),(255,250,230),.30*L);forma(c,[(x+w,520),(x+w,760),(1940,900),(1940,380)],lerp3((255,150,70),(120,110,100),bl),None,.42*L*(1-.6*bl))
    a_=lerp3((120,150,180),(170,205,255),L*le);b_=lerp3(a_,(255,160,90),L*le);a_=lerp3(a_,(236,240,246),bl);b_=lerp3(b_,(236,234,230),bl);p=pin(BL);p.setShader(lin(x-w,0,x+w,0,a_,b_,.35+.35*le+.3*bl));c.drawRect(skia.Rect.MakeLTRB(x-w+8,y-h+90,x+w-8,y-14),p)
    r=np.random.default_rng(7)
    for i in range(70):circ(c,x-w+20+r.random()*(2*w-40)+6*math.sin(t+i),y-h+100+r.random()*(h-130)+6*math.cos(t*.8+i),3.4,BL,.6*le)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x-w,y-h,x+w,y),18,18),pin(BL,.8,7));linea(c,x-w+34,y-h+40,x-w+34,y-60,BL,.45,10)
    n=ap(t,q(0,.45),q(0,1));cc=max(n,ap(t,q(5,.02),q(5,.4)))
    if cc>0:
        c.save();c.translate(x+90,y-h-130);c.rotate(-42);caja(c,-60,-150,120,170,12,(246,248,252),(190,200,220),cc);texto(c,"leche",0,-60,34,(40,90,190),cc,"Bold",sombra=False);c.restore()
        for i in range(4):u=(t*1.3+i/4)%1;circ(c,x+10,y-h-90+u*180,8,BL,cc*(1-u*.3))
    T=sm(t,q(1,.2),q(1,.42));c.save();c.translate(lerp(-300,400,T),630);caja(c,-190,-62,290,124,22,(44,48,66),(20,22,34));circ(c,92,0,20,(255,255,240),1,glow=50*L+1);c.restore()
    if T>.9:
        texto(c,"linterna",330,760,34,GR,1,"Medium")
    etiqueta(c,"de lado: azulado",900,520,640,250,t,q(2,.2),q(4),CI,46,"tu cielo de mediodía");a=ap(t,q(3,.15),q(4));ojo(c,1700,640,.5,a,-60);texto(c,"a través: anaranjado",1560,300,46,(255,170,90),a,"Bold");texto(c,"tu atardecer",1560,350,34,BL,a,"Medium")
    subir(c,"leche en el vaso = moléculas en el aire",960,150,t,q(4,.2),q(5),z=50,p="Bold",co=AM);subir(c,"demasiada leche: todo blanco",960,150,t,q(5,.2),t5,z=50,p="Bold")
def lerp3(a,b,k):return tuple(lerp(x,y,k) for x,y in zip(a,b))
def suelo_marte(c,t,k):
    r=np.random.default_rng(3)
    for j,(y,h,co) in enumerate(((700,90,(150,84,56)),(770,50,(120,62,42)),(860,30,(92,46,32)))):
        co=tuple(v*(1-.45*k) for v in co);P=[(0,H),(0,y)]+[(x,y-h*(.5+.5*math.sin(x*.0035*(j+1)+j*2))-8*math.sin(x*.02+j)) for x in range(0,1960,40)]+[(1940,H)];forma(c,P,co,tuple(v*.6 for v in co))
    for i in range(38):x,y=r.random()*W,850+r.random()**1.5*220;s=8+30*r.random()*(y-800)/260;forma(c,[(x-s,y),(x-s*.6,y-s*.7),(x+s*.3,y-s*.8),(x+s,y)],tuple(v*(1-.45*k) for v in (134,74,52)),(50,26,20))
def robot(c,x,y,e,t):
    c.save();c.translate(x,y);c.scale(e,e)
    for X in(-110,0,110):circ(c,X,-30,32,(40,42,54));circ(c,X,-30,14,(130,136,150));linea(c,X,-30,0,-80,(150,156,170),1,9)
    caja(c,-130,-150,260,66,8,(214,206,190),(140,126,110));linea(c,60,-150,60,-270,(180,184,196),1,12);c.translate(60,-280);c.rotate(8*math.sin(t*.8));caja(c,-44,-30,88,46,8,(226,226,232),(150,150,160));circ(c,34,-8,12,(40,80,140));c.restore()
def rojo(c,x,y,R):
    """Convierte una esfera gris con cráteres en Marte: óxido y casquete polar."""
    c.save();q=skia.Path();q.addCircle(x,y,R+1);c.clipPath(q,True);cap=pin((205,205,205),.55,blur=R*.02);forma_=skia.Path();r=np.random.default_rng(5);P=[(x+R*.34*math.cos(i*pi/12)*(1+.14*(r.random()-.5)),y-R*.945+R*.10*math.sin(i*pi/12)*(1+.3*(r.random()-.5))) for i in range(24)];forma_.addPoly([skia.Point(*k) for k in P],True)
    p=pin((255,132,78));p.setBlendMode(skia.BlendMode.kMultiply);c.drawCircle(x,y,R+2,p);p=pin((120,46,20),.35);p.setBlendMode(skia.BlendMode.kScreen);cl=lin(x-R,y,x+R,y,(255,150,90),(0,0,0));p.setShader(cl);c.drawCircle(x,y,R,p);c.drawPath(forma_,cap);c.restore()
def marte(m,t,q):
    t0=q(1)-.4;t5=q(5)-.35;t6=q(6)-.35
    if t<t0:m.cielo(140+t*.3,4,.6,.8);R=lerp(260,340,sm(t,0,t0));m.esfera(1200,540,R,3,rot=1.9+t*.02,T=t,L=(-.7,.3,.65),base=.03);c=m.lienzo(.35);rojo(c,1200,540,R);capitulo(c,6,"Un atardecer azul",t);return
    if t>=t6:
        m.cielo(180+t*.3,4,.6,.8);m.esfera(520,540,330,1,T=t);x=lerp(700,1020,sm(t,t6,q.d));m.esfera(x,480,70,2,rot=t*.1,T=t,L=(-.3,.1,-.9),A=(.4,.6,.9),B=(.2,.3,.5));c=m.lienzo(.5);circ(c,x,480,76,CI,.8,7,16);L=ap(t,q(6,.35),q.d)
        for i,(co,n,_) in enumerate(AR):caja(c,1260+i*90,560,84,170*(.5 if i in(1,4) else 1),4,co,None,L)
        subir(c,"la luz delata de qué está hecho el aire",1150,180,t,q(6,.1),q.d-.2,z=46,p="Bold",co=CI);texto(c,"huellas de otros mundos",1530,800,38,BL,L,"Bold");return
    k=sm(t,q(2,.0),q(2,.5));m.cielo(0,0,.6,0.);c=m.lienzo(0);p=pin(BL);d1,d2=(196,140,96),(232,186,136);n1,n2=(58,50,58),(150,128,120);p.setShader(lin(0,0,0,760,lerp3(d1,n1,k),lerp3(d2,n2,k)));c.drawRect(skia.Rect.MakeWH(W,H),p);sy=lerp(180,590,sm(t,q(1),q(4,.9)));sx=820
    for R,a in((520,.35),(330,.4),(190,.5)):c.drawCircle(sx,sy,R,pin((110,170,235),a*k,blur=R*.45))
    c.drawCircle(sx,sy,80,pin((235,245,255),.6,blur=36));circ(c,sx,sy,27,(255,255,255))
    r=np.random.default_rng(9);[circ(c,(r.random()*W+t*30*(1+r.random()))%W,r.random()*760,2.6,(236,170,120),.45) for _ in range(110)]
    suelo_marte(c,t,k);robot(c,1420,910,1.25,t);subir(c,"de día: color caramelo",960,130,t,q(1,.55),q(2),z=54,p="Bold");subir(c,"al atardecer: azul",960,130,t,q(2,.4),q(3),z=60,p="ExtraBold")
    a=ap(t,q(3,.1),q(4));panel(c,70,110,560,240,a,op=.88);bola(c,350,230,30,(200,110,70),a);onda(c,100,600,190,10,46,t*6,(110,180,255),a,5,6);z=.9;poli(c,[(100,262),(330,240),(270,320)],AR[0][0],a,6,6);poli(c,[(100,280),(340,250),(420,330)],AR[0][0],a,6,6);texto(c,"grano de polvo",500,325,26,BL,a,"Medium")
    texto(c,"Recreación basada en fotos de los robots",1600,1040,24,BL,ap(t,q(4),t5+.6),"Medium")
    a=ap(t,t5,t6+.3)
    if a>0:
        velo(c,a*.8)
        for i,(n,A,B,C,D) in enumerate((("Tierra",(110,185,250),(170,220,255),(80,60,130),(255,130,70)),("Marte",d1,d2,(70,66,80),(120,170,225)))):
            for j,(g,h) in enumerate(((A,B),(C,D))):x,y=460+j*560,190+i*380;b=a*sm(t,q(5,.05+.22*(i*2+j)),q(5,.12+.22*(i*2+j)));p=pin(BL,b);p.setShader(lin(0,y,0,y+310,g,h,b));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,510,310),24,24),p);circ(c,x+255,y+(90 if j==0 else 270),24,BL,b,glow=20)
            texto(c,n,400,360+i*380,56,BL,a,"ExtraBold","r")
        texto(c,"día",715,150,44,BL,a,"Bold");texto(c,"atardecer",1275,150,44,BL,a,"Bold")
def cierre(m,t,q):
    paisaje(m,t,ocaso=1,nubes=.6,mar=1,monte=0,hor=.36,sol=(1.4,.42));c=m.lienzo(.4);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    paisaje(m,5,dia=1,nubes=.6,mar=1,monte=0,hor=.3,sol=(1.45,.8));c=m.lienzo(.4);persona(c,1450,1050,3.0,AM,brazo=1);return c
# --- ampliación
def negro(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3
    if t<t3:
        k=.22*R(1,.0,1,.6)+.78*R(2,.05,2,.6);
        if k<.32:paisaje(m,t,dia=1-k*1.2,nubes=.45*(1-k*3),monte=1.,hor=.36-k*.9,sol=(1.2,.8),estrellas=0)
        else:m.cielo(60+t*.4,20,.6,.55*sm(k,.6,1));m.esfera(960,4300-900*(k-.3),3400,0,rot=.4+t*.01,T=t,L=(.4,.7,.5));
        c=m.lienzo(.4)
        if k>=.32:p=pin(BL);p.setShader(lin(0,0,0,1080,(18,56,150),(110,180,250),1-sm(k,.32,.8)));c.drawRect(skia.Rect.MakeWH(W,H),p)
        a=A(1,.05,2,.02);forma(c,[(500,1090),(760,760),(860,800),(1010,560),(1180,820),(1300,770),(1560,1090)],(120,132,156),(54,62,84),a);forma(c,[(915,690),(1010,560),(1090,680),(1030,665),(985,705)],BL,None,a);persona(c,1006,568,.62,AM,a,brazo=.5)
        b=A(2,.02);y=620-50*math.sin(t*.7);
        if b>0:
            q_=ruta([(960,y-330),(1120,y-330,1130,y-140,985,y+30),(935,y+30),(790,y-140,800,y-330,960,y-330)]);relleno(c,q_,(255,120,110),(170,40,60),b,y-330,y+30);[linea(c,960+s*22,y+30,960+s*22,y+95,BL,b,3) for s in(-1,1)];caja(c,922,y+92,76,58,10,(180,120,70),(110,70,40),b)
        X=1700;caja(c,X-14,160,28,760,14,(40,60,110),None,.8);caja(c,X-14,920-740*min(1,k),28,740*min(1,k)+2,14,CI,None,1);texto(c,f"{int(30*min(1,k))} km",X,120,58,BL,1,"ExtraBold");rot(c,"casi sin aire: cielo negro",780,170,A(2,.55),62,CI)
    elif t<t4:
        m.cielo(30+t*.5,10,.6,.12);m.esfera(1480,260,95,0,rot=t*.04,T=t,L=(-.6,.4,.5));c=m.lienzo(.5);circ(c,280,190,62,(255,250,230),1,glow=90);p=ruta([(0,820),(480,740,960,800),(1440,860,1920,780),(1920,1080),(0,1080)]);relleno(c,p,(206,206,212),(96,96,104),1,760,1080);r=np.random.default_rng(3)
        for i in range(26):x,y,s=r.random(3);yy=860+210*y;c.drawOval(skia.Rect.MakeXYWH(x*1900,yy,(40+130*s)*(.5+y),(12+30*s)*(.5+y)),pin((130,130,138),.7))
        astronauta(c,960,700+8*math.sin(t*1.3),1.9);rot(c,"en la Luna: mediodía con cielo negro",960,1010,A(3,.3),52,AM)
    else:
        k=R(5,.05,5,.3);m.cielo(90+t*.4,8,.6,.7);m.esfera(960,540,330,0,rot=.5+t*.05,T=t,L=(-.6,.5,.6),luz=1-k) if k<.99 else None;c=m.lienzo(.5)
        if k>0:
            q_=ruta([(960,300),(1090,180,1330,270,1310,540),(1290,800,1090,900,960,850),(830,900,630,800,610,540),(590,270,830,180,960,300)]);relleno(c,q_,(230,60,56),(130,20,40),k,200,900);c.drawPath(q_,pin(CI,k*(.6+.4*math.sin(t*3)),9,16));poli(c,[(960,300),(975,230),(1010,180)],(110,70,44),k,16);relleno(c,ruta([(1000,215),(1080,120,1170,170),(1100,250,1000,215)]),VE,(50,120,70),k,120,250)
            flecha(c,1590,360,1300,400,CI,A(5,.5),9);rot(c,"el aire: como la cáscara",1560,320,A(5,.5),50,CI)
        rot(c,"una capa finita, pegada al suelo",960,1000,A(4,.45,5),56,CI)
def polvo5(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3
    if t<t2:
        k=R(1,.1,1,.8);paisaje(m,t,dia=.1,ocaso=.35+.65*k,nubes=.4,mar=1,monte=0,hor=.36,sol=(.9,.41));c=m.lienzo(.4);playa(c,t,940,1);persona(c,460,1030,1.6,(120,80,110));r=np.random.default_rng(4)
        for i in range(90):x,y,s=r.random(3);circ(c,(x*W+t*(12+20*s))%W,y*680+8*math.sin(t+i),2+3*s,(255,220,170),.55*k,glow=5)
        [rot(c,s,560+i*400,220,A(1,.3+.15*i),50,AM) for i,s in enumerate(("polvo","humo","sal"))]
    elif t<t4:
        k=R(2,.2,2,.8);paisaje(m,t,dia=.25*(1-k),ocaso=.4+.6*k,nubes=.6,mar=1,monte=0,hor=.34,sol=(-.95,.40));c=m.lienzo(.5);velo(c,.22*k,(255,40,10));b=A(2,.05,3,.02)
        if b>0:
            r=np.random.default_rng(2)
            for i in range(120):u=(t*(.10+.08*r.random())+r.random())%1;z=(r.random()-.5);circ(c,1240+z*(60+760*u**1.4)-60*u,720-640*u**.8,(20+95*u),(lambda k_:(int(70+90*k_),int(56+72*k_),int(64+74*k_)))(r.random()),.5*b*(1-u*.8),glow=4)
            forma(c,[(860,960),(1130,690),(1200,720),(1250,690),(1340,725),(1660,960)],(70,50,60),(26,18,30),b);[flujo(c,[(1210,715),(1210+s*60,820),(1210+s*130,955)],t+s*.3,6,.35,(255,120,40),b,9,8,14) for s in(-1,0,1)];dato(c,"1883","volcán Krakatoa",440,260,b,110)
        d=A(3,.05);ciudad_(c,1085,t,d,1);r=np.random.default_rng(3)
        if d>0:
            x=1920-((t-q(3))*230)%2300;caja(c,x,985,300,84,14,(230,50,44),(140,20,24),d);caja(c,x-76,1002,84,67,12,(230,50,44),(140,20,24),d);caja(c,x-64,1012,40,30,6,(180,220,250),None,d);[circ(c,x+z,1070,24,(20,20,28),d) for z in(-30,90,230)];circ(c,x+20,978,13,(90,150,255) if math.sin(t*12)>0 else CO,d,glow=24);linea(c,x+30,978,x+290,970,BL,d,7);rot(c,"¡pero era solo el atardecer!",960,220,A(3,.6),60,AM)
    else:
        k=R(4,.3,4,.7);m.cielo(120+t*.4,6,.6,.8);m.esfera(150,540,130,1,T=t);m.esfera(900,540,150,0,rot=t*.05,T=t,L=(-1,.05,.12));m.esfera(1560,540,72+60*R(5,.0,5,.4),3,L=(-.2,.1,1),luz=1.05-.55*k);c=m.lienzo(.6);forma(c,[(900,392),(1900,470),(1900,610),(900,688)],(0,0,0),None,0);RL=72+60*R(5,.0,5,.4);circ(c,1560,540,RL+1,(255,56,20),.62*k)
        for s in(-1,1):poli(c,[(300,540+s*110),(900,540+s*160),(1560-RL*.4,540+s*24)],(255,80,50),.7*k,6,14);flujo(c,[(300,540+s*110),(900,540+s*160),(1560-RL*.4,540+s*24)],t,8,.35,(255,150,90),k,6,5)
        circ(c,900,540,156,(255,70,40),.8*k,5,16);rot(c,"la luz roja se dobla en nuestro aire",960,240,A(4,.6,5,.2),52,CO);rot(c,"todos los atardeceres del mundo",960,240,A(5,.35),66,CO,"ExtraBold")
def mariposa(c,x,y,e,t,A_,B_,a=1.):
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);f=.72+.28*math.sin(t*2.2)
    for s in(-1,1):
        c.save();c.scale(s*e*f,e);relleno(c,ruta([(6,-10),(90,-230,300,-250,310,-150),(316,-50,150,10,6,6)]),A_,B_,1,-240,10);relleno(c,ruta([(6,6),(170,20,240,120,160,190),(80,230,20,110,6,20)]),A_,B_,1,6,220);c.drawPath(ruta([(6,-10),(90,-230,300,-250,310,-150),(316,-50,150,10,6,6)]),pin((14,14,24),1,12));c.drawPath(ruta([(6,6),(170,20,240,120,160,190),(80,230,20,110,6,20)]),pin((14,14,24),1,12));[linea(c,10,-6,z,w,(14,14,24),.5,4) for z,w in((250,-200),(290,-120),(220,-40),(180,60),(120,170))];c.restore()
    caja(c,-9*e,-60*e,18*e,170*e,9*e,(40,34,40));[poli(c,[(s*3*e,-58*e),(s*20*e,-110*e),(s*46*e,-130*e)],(40,34,40),1,4*e) for s in(-1,1)];c.restore()
def azules(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t3:
        z=1+.9*R(1,.35,1,.8)-.9*R(2,.0,2,.3);c=fondo(m,t,(30,66,120));c.save();c.translate(960,520);c.scale(1.7*z,1.7*z);ojo(c,0,0,1,1,14*math.sin(t*.8)*(1-R(1,0,1,.2)));c.restore();b=A(1,.45,2,.1);r=np.random.default_rng(3)
        for i in range(44):
            g=r.random()*6.28;d=190+150*r.random();x,y=960+d*math.cos(g),520+d*math.sin(g);linea(c,x-26*math.cos(g),y-26*math.sin(g),x+26*math.cos(g),y+26*math.sin(g),(220,236,255),.55*b,4);w=r.random()*6.28;u=(t*.7+r.random())%1;onda_corta(c,x,y,w,20+150*u,(1-u)*b*.8)
        rot(c,"sin pintura azul: fibras que reparten la luz",960,1000,b,50,CI);rot(c,"un pedacito de cielo en la cara",960,1000,A(2,.3),56,AM)
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.3,monte=.7,sol=(1.4,.82));c=m.lienzo(.4);velo(c,.35,(10,40,20));k=R(3,.33,3,.62);mariposa(c,700+30*math.sin(t*.6),500+22*math.sin(t*1.1),1.5,t,(90,200,255),(20,70,200));r=np.random.default_rng(5)
        a=A(3,.35);[circ(c,1430+190*(r.random()-.5)*(1.6-y),930-150*y*k,5+5*r.random(),(120+int(40*r.random()),84,56),a) for y in r.random(170)];caja(c,1240,935,380,26,12,(210,214,226),None,a);rot(c,"molida: polvo marrón",1430,1030,a,44,(214,160,110));rot(c,"el azul nace de su forma",700,960,A(3,.7),50,CI)
    elif t<t6:
        c=fondo(m,t,(20,120,190),(4,16,54),40,BL,100);p=pin(BL);p.setShader(lin(0,0,0,H,(80,190,240),(3,14,48)));c.drawRect(skia.Rect.MakeWH(W,H),p);C_=((255,70,60),(255,170,60),(255,240,110),(90,230,130),(90,170,255));L=(250,360,520,760,1080)
        for i in range(5):
            x=300+i*110;y1=L[i];P=pin(BL);P.setShader(lin(0,0,0,y1,C_[i],C_[i],.75));P=pin(C_[i],.8,26);p2=pin(BL,1,30);p2.setShader(skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,y1)],[col(C_[i],.9),col(C_[i],0)]));c.drawLine(x,0,x,y1,p2)
        rot(c,"el rojo se pierde primero",520,960,A(4,.4,5,.6),48,CO);[pez(c,(200+i*430-t*40)%2100-80,820+40*math.sin(t+i),.7,t+i) for i in range(4)]
        k=R(5,.05,5,.6);a=A(5,.0);X=1360;Y=lerp(180,760,k);p=tuple(lerp(u,v,k) for u,v in zip((235,50,46),(34,26,40)));circ(c,X,Y,92,p,a);circ(c,X-52,Y+6,74,p,a);circ(c,X+52,Y+6,74,p,a);poli(c,[(X,Y-80),(X+10,Y-120),(X+30,Y-140)],(90,60,40),a,12);circ(c,X-40,Y-34,16,BL,.35*(1-k)*a);linea(c,1660,180,1660,760,BL,a*.6,4);circ(c,1660,Y,14,AM,a,glow=8);texto(c,f"{int(20*k)} m",1700,Y+16,54,BL,a,"ExtraBold","l")
    else:
        paisaje(m,t,dia=1,nubes=.35,mar=1,monte=0,hor=.40,sol=(1.3,.85));c=m.lienzo(.4);playa(c,t,930);persona(c,960,1030,2.1,CI,brazo=R(6,.4,6,.6));[mariposa(c,420+i*1080+60*math.sin(t*.7+i),420+40*math.sin(t*1.3+i),.5,t+i,(90,200,255),(20,70,200),A(6,.3)) for i in range(2)];rot(c,"es luz jugando",960,230,A(6,.75),84,AM,"ExtraBold")
# --- escena extra
def cian(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    def rueda(c,x,y,r,a=1.,sel=-1):
        n=30
        for i in range(n):
            k=i/(n-1);co=tuple(lerp(u,v,k**.8) for u,v in zip((250,252,255),(8,22,80)));z=-90+i*360/n;p=skia.Path();p.moveTo(x+r*.62*math.cos(math.radians(z)),y+r*.62*math.sin(math.radians(z)));p.arcTo(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),z,360/n-1.2,False);p.arcTo(skia.Rect.MakeLTRB(x-r*.62,y-r*.62,x+r*.62,y+r*.62),z+360/n-1.2,-(360/n-1.2),False);p.close();c.drawPath(p,pin(co,a))
        circ(c,x,y,r+8,BL,a,8);circ(c,x,y,r*.6,BL,a,5)
        if sel>=0:z=math.radians(-90+(sel+.5)*360/n);flecha(c,x,y,x+r*.56*math.cos(z),y+r*.56*math.sin(z),AM,a,10)
    if t<t3:
        paisaje(m,t,dia=1,nubes=.1,monte=.8);c=m.lienzo(.4);g=A(1,.35);cientifico(c,520,1010,2.1,t,(120,70,60),(210,206,200),brazo=.7);rueda(c,1120,430,300,g,lerp(3,14,R(2,.1,2,.6))+1.2*math.sin(t*2)*(1-A(2,.6)) if t>=q(2)-.3 else -1);dato(c,"1789","",420,220,A(0,.5,1),96);rot(c,"cianómetro",1120,820,A(1,.7),62,CI);rot(c,"¿cuál coincide?",1120,920,A(2,.3),46,AM)
    elif t<t5:
        k=R(3,.1,3,.75);c=fondo(m,t,tuple(lerp(a,b,k) for a,b in zip((130,190,250),(24,60,150))),tuple(lerp(a,b,k) for a,b in zip((90,150,230),(10,26,90))),0);relleno(c,ruta([(0,1000),(300,800),(520,840),(980,300),(1240,560),(1400,500),(1920,900),(1920,1090),(0,1090)]),(150,160,186),(60,66,90),1,300,1080);forma(c,[(850,452),(980,300),(1120,440),(1060,430),(1000,500),(930,430)],BL);P=[(380,830),(600,760),(780,560),(975,306)];x=np.interp(k,[0,.3,.65,1],[p[0] for p in P]);y=np.interp(k,[0,.3,.65,1],[p[1] for p in P]);persona(c,x,y+6,.7,CO,brazo=.8);rueda(c,1560,300,170,1,lerp(8,23,k));dato(c,f"{int(lerp(1000,4800,k)):,} m".replace(",","."),"",360,240,A(3,.05),84,BL)
        r=np.random.default_rng(2);[circ(c,1920*r.random(),(400+680*r.random()),3,(255,240,200),A(4,.4)*.8) for i in range(180)];rot(c,"depende de lo que flota en el aire",960,980,A(4,.45),54,AM)
    else:
        s=t>=q(6)-.3;paisaje(m,t,dia=1,nubes=.25 if not s else .1,monte=.8);c=m.lienzo(.4);z=(1-R(5,.3,5,.7)) if not s else .75*R(6,.05,6,.35);velo(c,.62*z,(224,220,212));agujas_lluvia_(c,t,A(5,.15,5,.5)) ;persona(c,560,1000,1.6,CI);rueda(c,1380,400,220,1,lerp(17,3,z));rot(c,"después de la lluvia" if not s else "humo y humedad",1380,740,1,56,CI if not s else GR)
def agujas_lluvia_(c,t,a):
    r=np.random.default_rng(3);[linea(c,x,y,x-8,y+44,(210,230,255),.6*a,3) for x,y in(((1960*r.random()-t*20)%1960,(1100*r.random()+t*1300)%1150-50) for i in range(150))] if a>.01 else None
