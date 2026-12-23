from comunes import *
from piezas import *
import guion as G
def sol(m,x,y,R,t,**k):m.esfera(x,y,R,1,T=t,rot=t*.003,**k)
def corte_sol(c,x,y,R,t,a=1.):
    """Interior del Sol: núcleo, zona radiativa y convectiva."""
    if a<=.004:return
    p=pin(BL,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),R,[col((255,255,240),a),col((255,232,150),a),col((255,170,60),a),col((226,96,28),a),col((150,44,14),a)],[0,.2,.5,.8,1]));c.drawCircle(x,y,R,p);circ(c,x,y,R,(255,190,110),a*.8,5,16)
    for k in(.25,.7):circ(c,x,y,R*k,(255,250,230),a*.35,2,dash=(10,10))
def gancho(m,t,q):
    k=sm(t,0,q(2));am=ap(t,q(2)-.3,q(3)-.1,.7)
    if am>.5:
        paisaje(m,t,ocaso=1,nubes=.7,monte=.6,sol=(.89,.20+.10*sm(t,q(2),q(3))));c=m.lienzo(.4);velo(c,1-sm(am,.5,1),(0,0,0));casa(c,560,950,1.3);arbol(c,1400,960,1.5);persona(c,900,975,1.3,CI);return
    m.cielo(30+t*.3,4,.6,.8);R=lerp(150,470,k) if t<q(3) else 330+18*math.sin(t*2.2)*sm(t,q(3),q(3,.4))*(1-sm(t,q(4),q(4,.2)));sol(m,960,540,R,t);c=m.lienzo(.55);velo(c,max(1-sm(am,0,.5) if False else sm(am,0,.5),0),(0,0,0))
    a=ap(t,q(0,.2),q(1,.1));texto(c,"4.000.000 de toneladas",960,960,64,BL,a,"ExtraBold");texto(c,"convertidas en energía cada segundo",960,1016,36,AM,a,"Medium")
    r=np.random.default_rng(int(t*14))
    b=ap(t,q(1,.1),q(2)-.3)
    for i in range(12):z=r.random()*6.28;d=r.random()*R*.8;circ(c,960+d*math.cos(z),540+d*math.sin(z),12+34*r.random(),(255,255,240),b*.7,glow=30)
    x=ap(t,q(4,.05),q.f[4]-.2)
    for i in range(12):
        z=i*2*pi/12;j=8*math.sin(t*6);ca,sa=math.cos(z),math.sin(z);flecha(c,960+(R+190-j)*ca,540+(R+190-j)*sa,960+(R+100-j)*ca,540+(R+100-j)*sa,CI,x,11);z+=pi/12;ca,sa=math.cos(z),math.sin(z);flecha(c,960+(R-110+j)*ca,540+(R-110+j)*sa,960+(R-20+j)*ca,540+(R-20+j)*sa,(255,255,255),x,11)
    titulo(c,t,q.f[4]-.2,"¿Por qué el Sol","no explota?",110)
def tamano(m,t,q):
    t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    m.cielo(90+t*.3,6,.6,.7)
    if t<t2:
        z=sm(t,q(1,.0),q(1,.4));sol(m,600,540,330,t);c=m.lienzo(.5);capitulo(c,1,"Una bola que se sostiene sola",t);a=ap(t,q(0,.35),q(1));texto(c,"No es fuego",1380,470,84,BL,a,"ExtraBold");texto(c,"el fuego necesita oxígeno",1380,535,36,GR,a,"Medium")
        if z>0:
            linea(c,700,450,1130,300,BL,z*.6,3);linea(c,700,610,1130,800,BL,z*.6,3);cl=skia.Path();cl.addCircle(1410,550,310);c.save();c.clipPath(cl,True);c.drawCircle(1410,550,310,pin((60,18,8),z*.96));r=np.random.default_rng(3)
            for i in range(90):
                x=1100+(r.random()*620+t*(80+160*r.random())*(1 if i%2 else -1))%620;y=240+(r.random()*620+t*(60+150*r.random()))%620
                if i%3:circ(c,x,y,6,CI,z,glow=8)
                else:bola(c,x,y,17,CO,z)
            c.restore();circ(c,1410,550,310,AM,z,5,12);texto(c,"PLASMA",1410,940,56,AM,z,"ExtraBold");texto(c,"átomos rotos en pedazos",1410,985,32,BL,z,"Medium")
    elif t<t3:
        sol(m,1500,540,760,t,luz=.85);u=sm(t,q(2,.2),q(2,.5));R=lerp(200,760/109,u);m.esfera(lerp(420,470,u),540,R,0,rot=.35+t*.02,T=t,L=(1,.1,.5));c=m.lienzo(.45);texto(c,"Tierra",470,620,36,CI,u,"Bold");a=sm(t,q(2,.5),q(2,.7));texto(c,"1.300.000",480,300,110,BL,a,"ExtraBold");texto(c,"Tierras cabrían adentro",480,360,40,AM,a,"Bold")
    elif t<t4:
        sol(m,960,520,250,t);c=m.lienzo(.45);k=sm(t,q(3,.1),q(3,.7));c.drawArc(skia.Rect.MakeLTRB(590,150,1330,890),-90,360*.9986*k,False,pin(AM,1,34));c.drawArc(skia.Rect.MakeLTRB(590,150,1330,890),-90+360*.9986,360*.0014+.6,False,pin(CI,k,46));texto(c,"99,86 %",1600,500,92,AM,sm(t,q(3,.75),q(3,.9)),"ExtraBold");texto(c,"es el Sol",1600,560,40,BL,sm(t,q(3,.75),q(3,.9)),"Bold");texto(c,"todo lo demás: 0,14 %",1130,108,36,CI,k,"Bold",al="l")
    else:
        d=sm(t,q(5,.55),q(5,1));sol(m,960,540,330*(1-.45*d*(.8+.2*math.sin(t*9))),t);c=m.lienzo(.5);a=ap(t,q(4,.3),q.d)
        for i in range(16):
            z=i*2*pi/16;u=(t*.6+i*.25)%1;R=560-190*u;flecha(c,960+R*math.cos(z),540+R*math.sin(z),960+(R-80)*math.cos(z),540+(R-80)*math.sin(z),CI,a*math.sin(pi*u),10)
        subir(c,"GRAVEDAD",960,120,t,q(4,.35),q(5),z=70,p="ExtraBold",co=CI);subir(c,"¿Y por qué no se derrumba?",960,120,t,q(5,.45),q.d-.2,z=60,p="Bold")
def pulseada(m,t,q):
    t1=q(1)-.35;t6=q(6)-.35;t7=q(7)-.35;m.cielo(140+t*.3,6,.6,.6)
    if t<t1:
        c=m.lienzo(.3);capitulo(c,2,"La pelea perfecta",t);j=.05*math.sin(t*9);caja(c,460,760,1000,40,12,(126,86,60),(70,46,34));caja(c,880,700,160,62,14,(90,100,130),(50,56,80))
        for s,k in((-1,CI),(1,AM)):
            x=960+s*430;caja(c,x-75,500,150,262,54,k,tuple(v*.55 for v in k));bola(c,x,425,66,(226,176,140));circ(c,x-s*24,418,7,(40,30,34));linea(c,x-s*42,440,x-s*14,446,(120,60,50),1,5);p=[(x-s*40,560),(960+s*150,700),(960+s*26+j*160,520)];poli(c,p,k,1,50);circ(c,p[1][0],p[1][1],26,k)
        bola(c,960+j*160,505,56,(226,176,140));r=np.random.default_rng(int(t*8));[linea(c,960+90*math.cos(z),490+90*math.sin(z),960+125*math.cos(z),490+125*math.sin(z),BL,.6,4) for z in r.random(6)*6.28]
        texto(c,"empate",960,330,66,BL,ap(t,q(0,.7),t1),"ExtraBold");return
    if t6<t<t7:
        c=m.lienzo(.3);casa(c,560,900,3.0);w=(t-t6)*1.5;te=math.sin(w);circ(c,1350,520,230,(12,18,38));c.drawArc(skia.Rect.MakeLTRB(1150,320,1550,720),150,240,False,pin((60,72,110),1,26));c.drawArc(skia.Rect.MakeLTRB(1150,320,1550,720),150,120+100*te,False,pin(CO if te>0 else CI,1,26,0));texto(c,f"{20+4*te:.0f}°",1350,560,120,BL,1,"ExtraBold");texto(c,"calefacción: "+("apagada" if te>.15 else "encendida"),1350,850,46,GR if te>.15 else AM,1,"Bold");texto(c,"Termostato",1350,220,56,BL,1,"Bold");return
    # tamaño: se encoge en 3-4, se infla en 5, vuelve
    enc=ap(t,q(3,.75),q(4,.95),1.3);inf=ap(t,q(5,.02),q(5,.92),1.3);R=285*(1-.25*enc+.24*inf);cx=lerp(960,820,sm(t,q(3),q(3,.5))*(1-sm(t,q(7),q(7,.2))));sol(m,cx,540,R,t,luz=1+.5*enc-.45*inf);c=m.lienzo(.5+.4*enc);n=14
    g=sm(t,q(1,.15),q(1,.5));pr=sm(t,q(2,.15),q(2,.5));gl=1+.4*inf-.0*enc;pl=1+.5*enc-.3*inf
    for i in range(n):
        j=6*math.sin(t*5+i);z=i*2*pi/n;ca,sa=math.cos(z),math.sin(z);L=95*(1 if not enc else 1);flecha(c,cx+(R+60+L-j)*ca,540+(R+60+L-j)*sa,cx+(R+50-j)*ca,540+(R+50-j)*sa,CI,g,11);z+=pi/n;ca,sa=math.cos(z),math.sin(z);L=95*pl;flecha(c,cx+(R-30-L+j)*ca,540+(R-30-L+j)*sa,cx+(R-20+j)*ca,540+(R-20+j)*sa,(255,255,255),pr,11)
    subir(c,"gravedad: hacia adentro",330,150,t,q(1,.2),q(3),z=46,p="Bold",co=CI);subir(c,"presión: hacia afuera",1590,150,t,q(2,.2),q(3),z=46,p="Bold")
    a=ap(t,q(3,.7),q(7)-.2);v=.5+.42*enc-.38*inf;panel(c,1430,250,400,560,a,op=.9);texto(c,"temperatura",1630,310,32,GR,a,"Medium");texto(c,"del centro",1630,348,32,GR,a,"Medium");caja(c,1605,380,50,340,25,(34,42,70),None,a);caja(c,1605,720-340*v,50,340*v+10,25,tuple(lerp(x,y,v) for x,y in zip(CI,CO)),None,a);circ(c,1630,735,42,tuple(lerp(x,y,v) for x,y in zip(CI,CO)),a)
    subir(c,"se encoge → se calienta → se infla",820,1010,t,q(4,.05),q(5),z=46,p="Bold",co=CO);subir(c,"se infla → se enfría → se encoge",820,1010,t,q(5,.05),t6,z=46,p="Bold",co=CI)
    subir(c,"El Sol tiene termostato",960,1010,t,q(7,.45),q.d-.2,z=62,p="ExtraBold",co=AM)
def fusion(m,t,q):
    t1=q(1)-.3;t5=q(5)-.3;t6=q(6)-.3;t7=q(7)-.3
    if t<t1:
        m.cielo(200+t*.3,6,.6,.5);c=m.lienzo(.4);capitulo(c,3,"El horno del centro",t);corte_sol(c,960,540,lerp(380,470,sm(t,0,t1)),t);circ(c,960,540,110+8*math.sin(t*4),BL,.8,5,16);etiqueta(c,"15.000.000 °C",1010,500,1390,250,t,q(0,.45),t1,BL,56,"en el núcleo");return
    if t<t5:
        m.cielo(0,0,.6,0.);c=m.lienzo(0);velo(c,1,(64,22,8));r=np.random.default_rng(6);t2=q(2,.55);t3=q(3)-.2
        for i in range(60):x=(r.random()*2100+t*(220+300*r.random())*(1 if i%2 else -1))%2100-90;y=(r.random()*1200+t*(140+200*r.random())*(1 if i%3 else -1))%1200-60;circ(c,x,y,20*(.5+r.random()*.7),(255,130,70),.22,glow=8)
        def prot(x,y,a=1.,R=62):bola(c,x,y,R,CO,a,18);texto(c,"+",x,y+R*.36,R*1.15,BL,a,"Bold",sombra=False)
        if t<t3:
            u=((t-t1)%2.6)/2.6;d=170+360*abs(2*u-1)**1.4
            if t>q(2,.1):d=lerp(520,58,sm(t,q(2,.1),t2)**1.4)
            prot(960-d,540);prot(960+d,540)
            if t<q(2):b=max(0,1-(d-170)/120);[onda(c,960-60,960+60,460+k*80,14,40,t*12,CI,b,5) for k in range(3)];texto(c,"se rechazan",960,800,54,BL,ap(t,q(1,.6),q(2)),"Bold")
            e=t-t2;velo(c,.9*math.exp(-e*4) if e>0 else 0,(255,250,230));texto(c,"FUSIÓN",960,300,110,AM,ap(t,q(2,.72),t3),"ExtraBold")
        else:
            k=sm(t,q(3,.35),q(3,.75));e=t-q(3,.75);P=[(-1,-1),(1,-1),(-1,1),(1,1)]
            for i,(a_,b_) in enumerate(P):
                x=lerp(480+a_*130,960,k);y=lerp(500+b_*130,500,k);x+=a_*36*k;y+=b_*36*k
                if k<1:prot(x,y)
                else:
                    if i in(1,2):bola(c,1340+a_*36,500+b_*36,62,(170,180,205))
                    else:bola(c,1340+a_*36,500+b_*36,62,CO)
            if e>0:velo(c,.8*math.exp(-e*4),(255,250,230))
            if k>=1:
                for i in range(4):bola(c,480+P[i][0]*80,500+P[i][1]*80,50,CO,.9)
                flecha(c,700,500,1130,500,BL,1,12);texto(c,"helio",1340,720,52,BL,1,"Bold");texto(c,"4 hidrógenos",480,720,52,BL,1,"Bold");a=sm(t,q(4,.35),q(4,.5))
                for i in range(12):z=i*2*pi/12+t*.4;linea(c,1340+150*math.cos(z),500+150*math.sin(z),1340+(200+40*math.sin(t*6+i))*math.cos(z),500+(200+40*math.sin(t*6+i))*math.sin(z),AM,a,7,12)
                texto(c,"pesa 0,7 % menos",1340,790,42,CI,a,"Bold");texto(c,"lo que falta es energía",960,940,60,AM,sm(t,q(4,.7),q(4,.85)),"ExtraBold")
        return
    m.cielo(230+t*.3,6,.6,.6)
    if t<t6:
        sol(m,1400,480,230,t);c=m.lienzo(.45);circ(c,520,520,250,(255,120,70),.28+.08*math.sin(t*4),glow=70);persona(c,520,760,2.9,CI);a=sm(t,q(5,.35),q(5,.5));k=sm(t,q(5,.4),q(5,.9));texto(c,"calor por cada kilo",960,160,50,BL,a,"Bold");barra(c,300,850,440,40,1*k,CO,a);barra(c,1180,850,440,40,.03,AM,a);texto(c,"tú: más de 1 vatio",520,960,42,CO,a,"Bold");texto(c,"Sol: 0,0002 vatios",1400,960,42,AM,a,"Bold")
    elif t<t7:
        sol(m,960,560,lerp(120,440,sm(t,q(6,.35),q(6,.95))),t);c=m.lienzo(.5);subir(c,"arde muy despacio…",960,130,t,q(6,.0),q(6,.45),z=60,p="Bold");subir(c,"…pero es descomunal",960,130,t,q(6,.5),t7,z=60,p="ExtraBold",co=AM)
    else:
        c=m.lienzo(.4);k=sm(t,q(7,.1),q(7,.9));barra(c,260,540,1400,54,k,AM);texto(c,"10.000 millones de años de vida",960,470,56,BL,1,"Bold");x=260+1400*.46;b=sm(t,q(7,.5),q(7,.6));flecha(c,x,740,x,615,CI,b,9);texto(c,"hoy",x,800,48,CI,b,"Bold")
def luz(m,t,q):
    t3=q(3)-.35;t5=q(5)-.35;t4=q(4)-.3
    if t<t3:
        m.cielo(20+t*.3,6,.6,.5);c=m.lienzo(.4);corte_sol(c,960,545,480,t);capitulo(c,4,"El viaje de la luz",t);r=np.random.default_rng(17);P=[(960.,545.)];n=520
        for i in range(n):
            z=r.random()*6.28;d=10+22*r.random();rad=min(1,i/n)**.75*470;x,y=P[-1][0]+d*math.cos(z),P[-1][1]+d*math.sin(z);e=math.hypot(x-960,y-545)+1e-6;f=lerp(1,rad/e,.10);P.append((960+(x-960)*f,545+(y-545)*f))
        k=sm(t,.4,q(2,.9));u=((t-.4)/(q(2,.95)-.4));i=max(2,min(n,int(n*u)));poli(c,P[:i],BL,.75,3,5);circ(c,*P[i-1],12,BL,1,glow=24)
        subir(c,"choca, cambia, vuelve a chocar",1560,180,t,q(1,.25),q(2),z=36,p="Bold");a=ap(t,q(2,.1),t3);texto(c,f"{int(170*sm(t,q(2,.05),q(2,1)))}.000 años",1620,880,70,AM,a,"ExtraBold");texto(c,"según la estimación",1620,930,30,GR,a,"Medium")
    elif t<t4:
        m.cielo(60+t*.3,4,.6,.7);sol(m,150,540,190,t);m.esfera(1660,540,90,0,rot=t*.02+.3,T=t,L=(-1,.1,.25));c=m.lienzo(.5);u=sm(t,q(3,.2),q(3,.95));linea(c,350,540,350+1210*u,540,AM,.6,5,9);circ(c,350+1210*u,540,13,BL,1,glow=22);texto(c,"150 millones de km",960,440,48,BL,ap(t,q(3,.2),t4),"Bold");texto(c,"8 minutos",960,680,92,AM,ap(t,q(3,.65),t4),"ExtraBold")
    elif t<t5:
        paisaje(m,t,ocaso=.85,nubes=.5,monte=.7,sol=(1.35,.34));c=m.lienzo(.45);k=sm(t,q(4,.45),q(4,.65));persona(c,420,970,1.35,CI)
        a=k*.9;q_=skia.Path();s=lambda x,y:(x,y);co=(46,30,34)
        for x,y,r_ in((1050,800,120),(1180,790,130),(930,735,86)):circ(c,x,y,r_,co,k)
        for x in(960,1040,1180,1260):caja(c,x-24,840,48,130,14,co,None,k)
        poli(c,[(870,760),(835,850),(850,930),(890,955)],co,k,34);poli(c,[(880,800),(820,860),(770,850),(745,800)],(236,226,206),k,17);circ(c,905,715,6,(240,220,190),k);poli(c,[(1300,760),(1330,850)],co,k,12);texto(c,"su energía empezó a viajar entonces",960,180,48,BL,ap(t,q(4,.4),t5),"Bold")
    else:
        g=sm(t,q(6)-.3,q(6,.1));m.cielo(100+t*.3,4,.6,.5);sol(m,150,540,230,t,alfa=1-g);c=m.lienzo(.4)
        if g>0:p=pin((232,182,146),g);p.setShader(lin(700,300,1300,900,(240,194,158),(180,120,92),g));c.save();c.translate(960,640);c.rotate(-14);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-210,-330,210,700),200,200),p);caja(c,-128,-285,256,270,110,(255,226,212),(236,178,160),g);c.restore()
        r=np.random.default_rng(8)
        for i in range(90):
            u=(t*(.7+.4*r.random())+r.random())%1;y=60+r.random()*960;y0=540+(y-540)*.25;x=-100+u*2150;yy=lerp(y0,y,min(1,u*1.3)) if g<.5 else y;linea(c,x,yy,x-90,yy,VE,.75,3,6)
        subir(c,"neutrinos: no chocan con nada",960,150,t,q(5,.35),q(6),z=56,p="Bold",co=VE);a=ap(t,q(6,.15),q.d-.2);texto(c,"60.000 millones por segundo",960,150,70,VE,a,"ExtraBold")
def arcos(c,x,y,R,t,a,semilla=3,n=5,e=1.):
    """Lazos magnéticos que salen de una mancha en el borde o el disco."""
    if a<=.004:return
    for i in range(n):
        s=(60+i*34)*e;h=(70+i*52)*e*(1+.06*math.sin(t*2+i));p=skia.Path();p.moveTo(x-s,y);p.cubicTo(x-s*1.1,y-h*1.3,x+s*1.1,y-h*1.3,x+s,y);c.drawPath(p,pin((255,150,70),a*.5,12,8));c.drawPath(p,pin((255,226,170),a*.9,3))
def humor(m,t,q):
    t3=q(3)-.3;t5=q(5)-.35;t6=q(6)-.35;t7=q(7)-.35
    if t<t3:
        m.cielo(40+t*.3,6,.6,.7);z=sm(t,q(2)-.2,q(2,.35));sol(m,960,lerp(560,700,z),lerp(380,620,z),t);c=m.lienzo(.5);capitulo(c,5,"Una estrella con mal humor",t);y=lerp(560,700,z);k=sm(t,q(1,.1),q(1,.6));r=np.random.default_rng(5)
        for i in range(9):
            P=[];f=r.random(4)*6.28
            for j in range(60):u=j/59;P.append((960+(u-.5)*lerp(560,760,z),y-60+math.sin(u*7+f[0]+t*.5)*90+math.sin(u*15+f[1]-t*.4)*50+math.sin(u*3+f[2])*70))
            poli(c,P[:max(2,int(60*k))],CI,.75*(1-z*.6),4,6)
        for x_,y_,s in((-170,-120,1.),(120,60,.72),(230,-210,.5)):
            for g,co in((1,(150,70,20)),(.62,(50,18,8))):c.save();c.translate(960+x_,y+y_);c.scale(1,.72);c.drawCircle(0,0,78*s*g*z+.01,pin(co,.9*z,blur=5));c.restore()
        a=sm(t,q(2,.62),q(2,.78));
        if a>0:etiqueta(c,"una Tierra entera",790,y-120,1330,170,t,q(2,.62),t3,BL,46,"cabe en una mancha grande")
        subir(c,"campos magnéticos enredados",960,110,t,q(1,.2),q(2),z=50,p="Bold",co=CI)
    elif t<t5:
        m.cielo(70+t*.3,4,.6,.8);sol(m,420,900,560,t);c=m.lienzo(.6);t0=q(3,.35);e=t-t0;arcos(c,700,470,0,t,1-sm(e,0,.5),e=1.2);r=np.random.default_rng(7)
        if e>0:
            velo(c,.7*math.exp(-e*3),(255,240,210))
            for i in range(150):u=min(1.5,e*(.05+.09*r.random()));z=-.62+(r.random()-.5)*1.15;d=60+1200*u;c.drawCircle(640+d*math.cos(z),540+d*math.sin(z),24+90*u*r.random(),pin((255,130+60*r.random(),70),.34*(1-u/1.6),blur=16))
        subir(c,"millones de toneladas de plasma",1400,150,t,q(3,.55),q(4),z=48,p="Bold",co=AM);subir(c,"para el Sol, un estornudo",1400,150,t,q(4,.4),t5,z=52,p="Bold")
    elif t<t6:
        k=q(5,.6)
        if t<k:
            m.cielo(90+t*.3,4,.6,.7);m.esfera(1380,540,130,0,rot=.3+t*.02,T=t,L=(-1,.1,.4));c=m.lienzo(.5);r=np.random.default_rng(9)
            for i in range(5):
                s=1+i*.42
                for g in(-1,1):p=skia.Path();p.moveTo(1380,540+g*110);p.cubicTo(1380-230*s,540+g*330*s,1380-250*s,540,1380-190*s,540);c.drawPath(p,pin(CI,.6,3,5));p=skia.Path();p.moveTo(1380,540+g*110);p.cubicTo(1380+300*s,540+g*260*s,1380+520*s,540+g*70,1900,540+g*60*s);c.drawPath(p,pin(CI,.45,3,5))
            for i in range(120):
                u=(t*(.22+.12*r.random())+r.random())%1;y0=r.random()*2-1;x=-60+u*2100;y=540+y0*300;d=x-900
                if d>-250:y+=np.sign(y0+.001)*(430*(1-abs(y0)))*sm(d,-250,330)
                circ(c,x,y,7,(255,170,90),.85,glow=12)
            texto(c,"escudo magnético",1380,130,46,CI,ap(t,q(5,.25),k+1),"Bold")
        else:paisaje(m,t,aurora=1.,monte=.9,mar=.0);c=m.lienzo(.45);persona(c,960,985,1.35,CI,brazo=sm(t,k+.5,k+1.2));subir(c,"auroras",960,160,t,k+.3,t6,z=80,p="ExtraBold",co=VE)
    elif t<t7:
        paisaje(m,t,aurora=.9,monte=.5,mar=1,estrellas=.8);c=m.lienzo(.45);subir(c,"1859",430,260,t,q(6,.02),t7,z=150,p="ExtraBold",co=AM);subir(c,"auroras en el Caribe",430,335,t,q(6,.35),t7,z=42,p="Bold");a=sm(t,q(6,.55),q(6,.65))
        caja(c,1080,760,560,50,10,(126,86,60),(70,46,34),a);caja(c,1240,725,70,36,6,(210,170,90),(140,100,50),a);b=.5+.5*math.sin(t*11);c.save();c.translate(1300,715);c.rotate(-4-7*b);caja(c,-20,-12,250,20,8,(220,190,110),(150,110,60),a);circ(c,215,-14,24,(40,34,40),a);c.restore()
        r=np.random.default_rng(int(t*10))
        for i in range(8):z=r.random()*6.28;L=40+90*r.random();linea(c,1275,715,1275+L*math.cos(z),715+L*math.sin(z),CI,a*(.4+.6*b),4,9)
        texto(c,"telégrafo sin batería",1360,890,42,BL,a,"Bold")
    else:
        m.cielo(120+t*.3,6,.6,.7);sol(m,330,540,250,t);m.esfera(1500,540,170,0,rot=t*.03+.2,T=t,L=(-1,.1,.35));c=m.lienzo(.5)
        for i in range(3):
            z=t*.5+i*2.1;x,y=1500+300*math.cos(z),540+110*math.sin(z)
            if math.sin(z)>-.4 or abs(x-1500)>180:caja(c,x-44,y-9,88,18,3,(70,120,220));caja(c,x-14,y-17,28,34,5,(220,224,236))
        x=900;caja(c,x-60,520,120,70,14,(214,220,234),(120,128,150));circ(c,x-72,555,26,(60,90,150));caja(c,x-24,430,48,88,4,(70,120,220));caja(c,x-24,594,48,88,4,(70,120,220));linea(c,820,555,600,545,VE,.5+.4*math.sin(t*5),4,8,dash=(16,12));subir(c,"vigilancia permanente",960,170,t,q(7,.6),q.d-.2,z=54,p="Bold",co=VE)
def final(m,t,q):
    m.cielo(170+t*.3,6,.6,.8);t2=q(2)-.35;t5=q(5)-.2
    if t<t2:
        sol(m,960,430,220,t);c=m.lienzo(.5);capitulo(c,6,"¿Y cuándo se termina?",t);a=sm(t,q(0,.4),q(0,.7));k=lerp(1,.54,sm(t,q(0,.5),q(1,.6)));barra(c,460,800,1000,50,k,AM if k>.3 else CO,a);texto(c,"combustible del centro",960,770,38,BL,a,"Bold");texto(c,"quedan 5.000 millones de años",960,930,54,CI,sm(t,q(1,.25),q(1,.4)),"ExtraBold");return
    g=sm(t,q(2,.4),q(3,.6));f=sm(t,t5,q(5,.6));cx=520;R=lerp(120,610,g)
    if f<1:m.esfera(cx,540,R*(1+.5*f),1,T=t*.6,alfa=1-f,luz=lerp(1,.62,g),rot=t*.002)
    PX=[(740,14,(.62,.55,.5),(.35,.3,.28),"Mercurio"),(930,24,(.95,.78,.5),(.75,.5,.3),"Venus"),(1210,28,None,None,"Tierra"),(1560,20,(.9,.42,.25),(.55,.22,.14),"Marte")]
    for i,(x,r_,A,B,n) in enumerate(PX):
        al=1-sm(R,x-cx-60,x-cx+10) if i<2 else 1
        if al>0 and f<.5:m.esfera(x,540,r_,0 if i==2 else 2,rot=t*.03+.3,T=t,L=(-1,.2,.4),A=A or(1,1,1),B=B or(1,1,1),alfa=al)
    c=m.lienzo(.5)
    if g*(1-f)>.01:  # la gigante roja se enfría por fuera: se tiñe de rojo
        w=lambda u:col(tuple(lerp(255,v,u*g*(1-f)) for v in(255,112,64)),1);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx,540),R*1.5,[w(1),w(1),w(0)],[0,.68,1]));p.setBlendMode(skia.BlendMode.kMultiply);c.drawCircle(cx,540,R*1.5,p)
    if f<.5:
        for x,r_,_,_,n in PX:texto(c,n,x,540+r_+44,28,BL,1-sm(R,x-cx-90,x-cx-20),"Bold")
        subir(c,"el centro se encoge, lo de afuera se infla",1300,180,t,q(2,.4),q(3),z=42,p="Bold");subir(c,"Gigante roja",1450,180,t,q(3,.1),q(4),z=80,p="ExtraBold",co=CO);texto(c,"¿?",1210,470,60,AM,ap(t,q(3,.7),q(4)),"ExtraBold")
        a=ap(t,q(4,.1),t5);panel(c,1260,130,600,190,a,op=.9);texto(c,"supernova: 8 soles o más",1560,205,40,CO,a,"Bold");texto(c,"nuestro Sol: 1",1560,270,40,VE,a,"Bold")
    if f>0:
        r=np.random.default_rng(9);u=max(0,t-t5)
        for i in range(170):z=r.random()*6.28;d=(150+330*r.random()**.5)*(1+.05*u);d=min(d,620);c.drawCircle(cx+440+d*math.cos(z+.02*u),540+d*.72*math.sin(z+.02*u),46+40*r.random(),pin(((90,220,200),(255,110,130),(150,130,255))[i%3],.085*f,blur=30))
        circ(c,960,540,15+2*math.sin(t*3),(235,245,255),f,glow=36);etiqueta(c,"Enana blanca",975,530,1290,250,t,q(5,.65),q.d-.2,CI,50,"del tamaño de la Tierra")
def cierre(m,t,q):
    m.cielo(210+t*.3,6,.6,.8);sol(m,1430,500,300,t);c=m.lienzo(.5);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(210,6,.6,.8);sol(m,1420,540,440,3,luz=1.15);c=m.lienzo(.8,1.05)
    for i in range(12):z=i*2*pi/12;flecha(c,1420+620*math.cos(z),540+620*math.sin(z),1420+490*math.cos(z),540+490*math.sin(z),CI,1,22,20)
    return c
# --- ampliación
def _solc(c,x,y,R,t,k=1.):
    for f,A,B in ((1.,(255,150,50),(255,196,90)),(.71,(255,176,70),(255,214,120)),(.25,(255,240,190),(255,255,240))):
        r=R*f;p=pin(A);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r,[col(B),col(A)]));c.drawCircle(x,y,r,p)
def capas(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    if t<t3:
        z=1+1.1*R(1,0,1,.3)-1.1*R(2,0,2,.3);m.cielo(30+t*.4,6,.6,.6);c=m.lienzo(.6);c.save();c.translate(960,540);c.scale(z,z);circ(c,0,0,430,(255,140,40),.7,glow=80);_solc(c,0,0,430,t);r=np.random.default_rng(3)
        for i in range(90):a_=r.random()*6.28;d=108*math.sqrt(r.random());circ(c,d*math.cos(a_+t*.4)+3*math.sin(t*19+i),d*math.sin(a_+t*.4)+3*math.cos(t*17+i),3,(255,140,60),.9)
        b=A(2,.1)
        for i in range(10):
            a_=i*.628+.2;P=[(120*math.cos(a_),120*math.sin(a_))];g=np.random.default_rng(i)
            for j in range(9):P.append(((120+j*21)*math.cos(a_)+g.normal()*13,(120+j*21)*math.sin(a_)+g.normal()*13))
            flujo(c,P,t+i*.13,3,.16,BL,b,5,4,8)
        c.restore();texto(c,"núcleo",960,555,40 if z<1.3 else 58,(120,50,10),A(0,.4,2),"ExtraBold",sombra=False)
        a=A(1,.35,2);caja(c,1480,430,120,120,14,(255,236,190),(230,150,70),a);dato(c,"150 gramos","en un cubo de 1 centímetro",1530,720,a,72)
        rot(c,"la energía pasa de mano en mano",960,1010,b*(t<t3),52,AM)
    elif t<t5:
        c=fondo(m,t,(200,90,30),(90,26,10),30,(255,220,140));p=pin(BL);p.setShader(lin(0,220,0,1080,(255,190,90),(230,90,30)));c.drawRect(skia.Rect.MakeLTRB(0,230,W,H),p);r=np.random.default_rng(6)
        for i in range(6):
            x=160+i*320
            for s in(-1,1):
                P=[(x+s*34,980),(x+s*40,640),(x+s*46,330),(x+s*90,270),(x+s*140,360),(x+s*146,660),(x+s*130,930),(x+s*60,1000)];flujo(c,P[:4],t+i*.1+s*.05,7,.3,(255,246,200),1,11,9,12);flujo(c,P[3:],t+i*.1+s*.05,7,.3,(170,40,20),1,11,9,0)
            c.drawPath(ruta([(x-150,250),(x-80,190+8*math.sin(t*2+i),x+80,190+8*math.sin(t*2+i),x+150,250)]),pin((255,226,150),.9,12))
        rot(c,"sube caliente",470,560,A(3,.35,4),46,(255,240,180));rot(c,"baja frío",1130,700,A(3,.5,4),46,CI);a=A(4,.1);linea(c,650,120,950,120,BL,a,5);[linea(c,x,100,x,140,BL,a,5) for x in(650,950)];rot(c,"1.000 km cada burbuja",800,80,a,50,AM)
    else:
        m.cielo(60+t*.4,6,.6,.7);m.esfera(960,1500,900,1,T=t);c=m.lienzo(.7);h=R(5,.5,5,.9);r=np.random.default_rng(2)
        for i in range(46):
            u=(t*.12+r.random())%1;z=-PI/2+(r.random()-.5)*1.7;poli(c,[(960+(905+k)*math.cos(z+.02*math.sin(k*.02+t)),1500+(905+k)*math.sin(z+.02*math.sin(k*.02+t))) for k in range(int(30+420*u),int(130+470*u),14)],(255,214,170),h*(1-u)*.7,5,10)
        dato(c,"5.500 °C","superficie",960,900,A(5,.05,6,.0),92,AM);dato(c,"más de 1.000.000 °C","atmósfera",960,230,A(5,.55,6),92,CO)
        a=A(6,.05);caja(c,90,150,760,410,26,NE,None,.72*a);fogata(c,240,480,.62,t,1,a);k=R(6,.1,6,.6);persona(c,390+330*k,520,.95,CI,a);termometro(c,790,440,230,.2+.75*k,a);rot(c,"¿más lejos, más calor?",470,630,a,44,CO)
def energia(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        m.cielo(30+t*.4,6,.6,.6);m.esfera(420,560,330,1,T=t);c=m.lienzo(.6);reloj(c,960,560,130,t*1.0*60 if False else min(1,max(0,(t-q(1))/2.))*15,AM,A(0,.3));dato(c,"1 segundo","de Sol",960,860,A(1,.0,2),72,AM);k=R(1,.25,1,.95);ciudad_(c,800,t,A(1,.2),1,5,1190,1790,.8);dato(c,f"{int(500000*k):,} años".replace(",","."),"de energía para toda la humanidad",1490,300,A(1,.3,2),84,CI)
    elif t<t3:
        m.cielo(90+t*.4,6,.6,.8);m.esfera(520,540,190,1,T=t);m.esfera(1480,540,26,0,rot=t*.2,T=t,L=(-1,.1,.2));c=m.lienzo(.6)
        for i in range(30):z=i*2*PI/30;flujo(c,[(520+210*math.cos(z),540+210*math.sin(z)),(520+1500*math.cos(z),540+1500*math.sin(z))],t+i*.21,5,.13,AM,.75,5,5,5)
        circ(c,1480,540,58,CI,A(2,.45),4,10);rot(c,"nos toca una miga",1480,690,A(2,.5),56,CI);rot(c,"menos de 1 en 2.000 millones",1330,920,A(2,.65),46,BL)
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.7,mar=1,sol=(1.3,.82));c=m.lienzo(.4)
        for i in range(5):y=250+i*70;poli(c,[(((t*170+i*330)%2500)-400+j*16,y+16*math.sin(j*.35+i)) for j in range(22)],BL,.6*A(3,.25),5,6)
        for i in range(9):x=180+i*190;flujo(c,[(x,860),(x+20*math.sin(i),380)],t+i*.17,4,.28,CI,A(3,.4),7,5)
        forma(c,[(-10,1090),(-10,850),(280,880),(560,1000),(640,1090)],(70,140,80),(30,80,50));[arbol(c,70+i*105,930+i*22,1.25,1,mece=4*math.sin(t*1.7+i)) for i in range(5)];rot(c,"viento",1500,210,A(3,.28),46);rot(c,"lluvia",1180,640,A(3,.42),46,CI);rot(c,"vida",420,760,A(3,.65),46,VE)
    elif t<t5:
        c=fondo(m,t,(30,60,90),(8,14,30));k=R(4,.35,4,.85);p=pin(BL);p.setShader(lin(0,180,0,560,(60,150,200),(20,70,120)));c.drawRect(skia.Rect.MakeLTRB(120,180,900,560),p);[caja(c,120,560+i*110,780,110,0,((150,116,84),(116,88,70),(84,64,58),(40,34,40))[i]) for i in range(4)];r=np.random.default_rng(5)
        for i in range(8):flujo(c,[(180+i*95,90),(180+i*95,330)],t+i*.2,3,.5,AM,1,6,5)
        for i in range(60):x=140+740*r.random();u=(t*.07+r.random())%1;y=220+u*(320+430*k);circ(c,x+8*math.sin(t+i),y,5+3*r.random(),VE if y<560 else (60,50,50),.95)
        caja(c,1200,420,300,440,26,(220,70,60),(140,36,40));caja(c,1236,460,228,120,12,(24,34,60));texto(c,"LUZ",1350,542,64,AM,1,"ExtraBold",sombra=False);poli(c,[(1500,560),(1590,600),(1600,800),(1560,860)],(40,44,60),1,16);flecha(c,930,820,1170,760,AM,A(4,.4),12);rot(c,"luz atrapada hace millones de años",510,120,A(4,.5),44,VE);rot(c,"gasolina = Sol guardado",1350,350,A(4,.1),48,AM)
    else:
        m.cielo(30+t*.4,6,.6,.7);m.esfera(960,480,290,1,T=t);c=m.lienzo(.6);a=A(5,.3);barra(c,460,890,1000,44,1-.004,AM,a);linea(c,1457,870,1457,955,CO,a,5);rot(c,"lo que gastó en 4.600 millones de años",1240,1030,A(5,.5),44,CO);rot(c,"casi todo sigue ahí",700,860,a,44,AM)
def hermanas(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    if t<t3:
        m.cielo(140+t*.5,-8,.6,.9);g=R(0,.3,1,.2);m.esfera(1240,470,330*g+2,1,T=t,luz=1.25);m.esfera(430,560,72,1,T=t);c=m.lienzo(.8);circ(c,1240,470,330*g,(90,150,255),.5*g);circ(c,1240,470,334*g,(150,190,255),.5*g,8,60);rot(c,"el Sol",430,720,A(0,.3),48,AM);rot(c,"20 veces más pesada",1240,900,A(1,.05,2),52,(170,200,255))
        a=A(1,.55);caja(c,130,850,700,170,22,NE,None,.75*a);texto(c,"Sol: 10.000 millones de años",160,915,34,AM,a,"Bold","l");texto(c,"Gigante: 10 millones",160,980,34,(170,200,255),a,"Bold","l");caja(c,1240,0,0,0,0,BL)
        b=A(2,.1)
        if b>0:caja(c,900,960,680,90,20,NE,None,.8*b);texto(c,"combustible",930,1016,34,BL,b,"Bold","l");barra(c,1160,990,390,34,1-R(2,.2,2,1.),CO,b)
    elif t<t5:
        s=q(3,.72);u=t-s;m.cielo(140+t*.5,-8,.6,.9);e=1-.45*sm(t,q(3,.35),s) if u<0 else 0
        if u<0:m.esfera(960,520,330*e,1,T=t*2,luz=1.3)
        galaxia(m,330,880,170,.35,.4,t*.05,A(4,.2));c=m.lienzo(.9)
        if u>=0:
            r=np.random.default_rng(9);k=1-math.exp(-u*.7);circ(c,960,520,60+90*math.exp(-u),BL,1,glow=90)
            for i in range(230):z=r.random()*6.28;d=(120+620*r.random()**.6)*k;circ(c,960+d*math.cos(z)*1.15,520+d*math.sin(z)*.9,(3+16*r.random()**3)*(1+.5*k),((255,150,90),(120,190,255),(255,110,140),(255,230,180))[i%4],.75*max(.25,1-u*.06),glow=9)
            circ(c,960,520,780*k,(150,200,255),.5*max(0,1-u*.2),10,30);velo(c,max(0,1-u*2.2),(255,255,255))
        rot(c,"el centro se desploma",960,1010,A(3,.4,3,.75),56,CO);rot(c,"brilla como una galaxia entera",960,1010,A(4,.35),60,AM)
    else:
        m.cielo(140+t*.5,-8,.6,.8);c=m.lienzo(.6);persona(c,960,1010,3.6,(60,90,150));r=np.random.default_rng(4);k=R(5,.1,5,.9)
        for i in range(110):z=r.random()*6.28;d=1300*r.random()+300;u=sm(k,r.random()*.6,r.random()*.35+.65);x0,y0=960+d*math.cos(z),500+d*math.sin(z);x1,y1=960+(r.random()-.5)*170,560+r.random()*420;circ(c,lerp(x0,x1,u),lerp(y0,y1,u),4+4*r.random(),(AM,CI,CO)[i%3],.9,glow=9)
        for s,sub,x,y,co,w in(("O","oxígeno: tu aire",430,330,CI,.1),("Ca","calcio: tus huesos",430,640,BL,.45),("Fe","hierro: tu sangre",1490,480,CO,.65)):ficha(c,x,y,370,240,s,sub,A(5,w,6,.9),co,lambda c,co=co:atomo(c,0,-14,66,t,1,2,co))
        rot(c,"eres polvo de estrellas",960,170,A(6,.5),80,AM,"ExtraBold")
# --- escena extra
def campana(m,t,q):
    A,R=fases(t,q);t4=q(4)-.3;t5=q(5)-.3
    if t4<=t<t5:
        c=fondo(m,t,(50,90,70),(14,26,24),50,VE);k=max(0,math.sin(t*5))**6;relleno(c,ruta([(560,560),(560,300,960,300),(1360,300,1360,560),(1360,820,960,820),(560,820,560,560)]),(90,180,90),(24,90,50),1,300,820);[c.drawPath(ruta([(620+i*136,430-60*math.sin(i*.63)),(600+i*136+20,560,620+i*136,690+60*math.sin(i*.63))]),pin((20,80,44),1,18)) for i in range(6)];[circ(c,960,360,80+i*70+60*((t*5/6.28)%1),BL,max(0,.7-.2*i)*(1-((t*5/6.28+.75)%1)),7) for i in range(4)];y=300-140*(1-k);bola(c,960,y-60,56,(226,176,140));caja(c,930,y-300,60,220,30,(226,176,140),(190,130,100));rot(c,"¡toc, toc!",1480,330,1,72,AM);return
    b=1+.018*math.sin(t*2.6);m.cielo(120+t*.4,8,.6,.6);m.esfera(960,510,330*b,1,T=t,luz=1.1);c=m.lienzo(.6);s=t>=q(3)-.3
    if not s:
        [circ(c,960,510,350+240*((t*.4+i/4)%1),AM,.5*(1-((t*.4+i/4)%1)),6,12) for i in range(4)];dato(c,"5 minutos","cada latido",1580,330,A(1,.5,2),84,AM);rot(c,"demasiado grave para tu oído",960,960,A(2,.55),54,CI);rot(c,"el Sol canta",960,960,A(0,.4,1),70,AM,"ExtraBold")
    else:
        circ(c,960,510,322,(40,14,8),.72*A(3,.35))
        for j,(n,co) in enumerate(((5,CI),(7,AM),(4,(255,150,200)))):
            P=[];d=.6*j+t*.05
            for i in range(n):
                z0,z1=d+i*2*PI/n,d+(i+1)*2*PI/n;h=math.cos(PI/n)*(.55+.1*j)
                for u in np.linspace(0,1,16):r=(1-u)**2+2*u*(1-u)*h+u*u;z=lerp(z0,z1,u);P.append((960+318*r*math.cos(z),510+318*r*math.sin(z)))
            poli(c,P,co,.55*A(3,.4),4,8);flujo(c,P,t+j*.2,6,.12,BL,A(3,.4),8,6)
        circ(c,960,510,225,(255,200,120),A(5,.4,6),5,10,(16,12));rot(c,"aquí empieza a hervir",1500,820,A(5,.5,6),48,AM);rot(c,"una ecografía del Sol",960,960,A(3,.55,5),58,CI)
        e=A(6,.1);circ(c,1130,420,34,(20,8,6),e*(.6+.4*math.sin(t*4)),glow=6);circ(c,1130,420,62,CO,e,5,12,(10,10));rot(c,"mancha del otro lado",1500,330,e,48,CO);rot(c,"escuchamos a través de una estrella",960,960,A(6,.6),56,CI)
