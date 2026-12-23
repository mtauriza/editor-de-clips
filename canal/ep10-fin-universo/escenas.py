from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
HI,RO,MO=(150,215,255),(255,110,90),(200,150,255)
_r=np.random.default_rng(21);_G=[((a-.5)*2,(b-.5)*2,28+44*e,.35+.6*f,g*6,h*3) for a,b,e,f,g,h in _r.random((26,6))]
def campo(m,esc,t,a=1.,cen=(960,520),n=26,luz=1.,rmax=3000,tam=1.,tin=None):
    """Galaxias repartidas; esc = factor de escala del espacio."""
    for i,(x,y,R,inc,g,r) in enumerate(_G[:n]):
        X,Y=cen[0]+x*760*esc,cen[1]+y*430*esc
        if -150<X<W+150 and -150<Y<H+150 and math.hypot(X-cen[0],Y-cen[1])<rmax:galaxia(m,X,Y,R*tam,inc,g,r+t*.03,a*luz,tin or ((.75,.85,1.),(1.,.88,.7),(.9,.9,1.))[i%3])
def malla(c,esc,a,cen=(960,520),co=CI):
    if a<=.004:return
    p=95*esc;k=int(1100/p)+1
    for i in range(-k,k+1):linea(c,cen[0]+i*p,0,cen[0]+i*p,H,co,a,2);linea(c,0,cen[1]+i*p,W,cen[1]+i*p,co,a,2)
def gancho(m,t,q):
    lu=1-.93*sm(t,q(0,.4),q(1,.9));t2=q(2)-.35;t3=q(3)-.35
    if t<t2:m.cielo(200+t*.3,12,.6,.75*max(.12,lu));galaxia(m,960,520,500,.45,-.3,.5+t*.05,max(.05,lu));c=m.lienzo(.5);subir(c,"¿También se va a acabar?",960,960,t,q(1,.45),t2,z=60,p="Bold");return
    if t<t3:
        paisaje(m,t,monte=.7,estrellas=1.1);c=m.lienzo(.45);k=sm(t,t2,q(2,.3));forma(c,[(1180,950),(1180,720),(1560,720),(1560,950)],(180,186,206),(90,96,120));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(1180,540,1560,900),180,180);c.drawPath(p,pin((226,230,242)));c.save();c.translate(1370,690);c.rotate(-35);caja(c,-34,-250,68,260,8,(70,80,110),(40,46,70));c.restore();persona(c,960,985,1.4,CI)
        r=np.random.default_rng(2);a=ap(t,q(2,.3),t3);[texto(c,s,300+i*330,300+90*math.sin(i*2.1+t*.6),46,CI,a*(.5+.4*math.sin(t+i)),"Bold") for i,s in enumerate(("13.800","70 %","z = 1,1","H₀","10¹⁰⁰"))];return
    m.cielo(100+t*.3,12,.6,.7);c=m.lienzo(.5);k=sm(t,q(3,.55),q(3,.8));tres(c,t,[sm(t,q(3,.55)+i*.3,q(3,.55)+i*.3+.5) for i in range(3)],-1 if t<q(4) else 0 if t<q(4,.3) else 1 if t<q(4,.52) else 2);subir(c,"hacia el futuro…",960,520,t,q(3,.1),q(3,.52),z=80,p="ExtraBold",co=AM);titulo(c,t,q.f[4]-.2,"¿Cómo va a terminar","el universo?",112)
def tres(c,t,A,sel):
    for i,(n,co) in enumerate((("FRÍO",HI),("DESGARRO",RO),("COLAPSO",MO))):
        x=350+i*610;a=A[i]*(1 if sel in(-1,i) else .35);panel(c,x-240,260,480,520,a,op=.9,borde=co);texto(c,n,x,720,52,co,a,"ExtraBold");y=470
        if i==0:[linea(c,x+110*math.cos(j*pi/3),y+110*math.sin(j*pi/3),x-110*math.cos(j*pi/3),y-110*math.sin(j*pi/3),co,a,9,10) for j in range(3)];[[linea(c,x+70*math.cos(z),y+70*math.sin(z),x+70*math.cos(z)+36*math.cos(z+s),y+70*math.sin(z)+36*math.sin(z+s),co,a,7) for s in(-.7,.7)] for z in[j*pi/3 for j in range(6)]]
        elif i==1:
            for j in range(8):z=j*pi/4+.2;d=26+14*math.sin(t*3);forma(c,[(x+d*math.cos(z),y+d*math.sin(z)),(x+(d+88)*math.cos(z-.33),y+(d+88)*math.sin(z-.33)),(x+(d+88)*math.cos(z+.33),y+(d+88)*math.sin(z+.33))],co,(150,40,40),a)
        else:
            for j in range(8):z=j*pi/4;flecha(c,x+130*math.cos(z),y+130*math.sin(z),x+52*math.cos(z),y+52*math.sin(z),co,a,8)
            circ(c,x,y,22+6*math.sin(t*4),BL,a,glow=30)
def expande(m,t,q):
    t2=q(2)-.35;t4=q(4)-.35;t5=q(5)-.35;t6=q(6)-.35
    if t<t2:e=1+.35*sm(t,.3,t2);m.cielo(20,10,.6,.4);campo(m,e*.8,t);c=m.lienzo(.5);capitulo(c,1,"Todo se aleja",t);malla(c,e*.8,.13);a=ap(t,q(1,.4),t2);[flecha(c,960+x*600*e,520+y*340*e,960+x*760*e,520+y*430*e,AM,a,7) for x,y,*_ in _G[:14]];return
    if t<t4:
        m.cielo(0,0,.6,0);c=m.lienzo(0);p=pin(BL);p.setShader(lin(0,0,0,H,(70,40,34),(34,20,20)));c.drawRect(skia.Rect.MakeWH(W,H),p);k=sm(t,q(2,.4),q(3,.9));e=lerp(.55,1.,k);caja(c,250,130,1420,830,40,(44,44,56),(24,24,32));caja(c,310,190,1300,700,26,(120,56,24),(70,30,16));[linea(c,330+i*640,870 if i<0 else 860,960+i*320,860,(255,130,50),0,1) for i in(0,)];[linea(c,340,y,1580,y,(255,120,40),.55+.25*math.sin(t*3+y),7,14) for y in(230,850)]
        p=skia.Path();rx,ry=590*e,270*e;p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(960-rx,540-ry,960+rx,540+ry),200*e,200*e));pp=pin(BL);pp.setShader(lin(0,540-ry,0,540+ry,(236,176,100),(180,116,60)));c.drawPath(p,pp);r=np.random.default_rng(7);S_=[]
        for i in range(13):x,y=(r.random()-.5)*1.6,(r.random()-.5)*1.5;S_.append((960+x*rx,540+y*ry));bola(c,*S_[-1],24,(96,50,60))
        a=ap(t,q(3,.2),t4);x0,y0=S_[4];circ(c,x0,y0,34,CI,a,6,10)
        for i,(x,y) in enumerate(S_):
            if i!=4:d=math.hypot(x-x0,y-y0);flecha(c,x,y,x+(x-x0)/d*(24+d*.10),y+(y-y0)/d*(24+d*.10),CI,a,6)
        subir(c,"cada pasa ve alejarse a las demás",960,1020,t,q(3,.3),t4,z=48,p="Bold");return
    if t<t5:e=lerp(.55,1.25,sm(t,t4,t5));m.cielo(60,10,.6,.4);campo(m,e,t);c=m.lienzo(.5);malla(c,e,.34);subir(c,"se estira el propio espacio",960,1010,t,q(4,.6),t5,z=56,p="Bold",co=CI);return
    if t<t6:
        k=sm(t,q(5,.05),q(5,.6));e=lerp(1.25,.012,k);m.cielo(60,10,.6,.4*(1-k));campo(m,e,t,luz=1-.6*sm(k,.7,1),tam=lerp(1,.1,k));c=m.lienzo(.5+k);circ(c,960,520,8+120*sm(k,.7,1)*(1+.06*math.sin(t*7)),(255,236,200),sm(k,.6,1),glow=150*k+1);texto(c,"⏪" if False else "",0,0,10);subir(c,"Big Bang",960,280,t,q(5,.55),t6,z=100,p="ExtraBold",co=AM);subir(c,"hace 13.800 millones de años",960,860,t,q(5,.7),t6,z=50,p="Bold");return
    u=t-t6;e=.02+1.6*sm(u,0,3.2)**1.2;m.cielo(60,10,.6,.4*sm(u,0,1.5));campo(m,e,t);c=m.lienzo(.5);velo(c,max(0,1-u*1.6),(255,240,215));subir(c,"¿y hacia adelante?",960,540,t,q(6,.4),q.d-.2,z=84,p="ExtraBold")
def sorpresa(m,t,q):
    t1=q(1)-.35;t2=q(2)-.35;t4=q(4)-.35;t5=q(5)-.35
    if t<t1 or t4<=t<t5:
        paisaje(m,t,dia=1,nubes=.5,monte=.7,sol=(1.5,.84));c=m.lienzo(.35);s=.9 if t<t1 else q(4,.15);b=t-s;persona(c,960,985,1.7,CI,brazo=1 if b<.6 or t>t4 else .3)
        if t<t1:u=max(0,b)%2.4;y=720-(1100*u-460*u*u) if b>0 else 720;y=min(720,y);flecha(c,1130,y-20,1130,y+70,CO,ap(t,q(0,.4),t1),10);capitulo(c,2,"La gran sorpresa",t)
        else:y=720-(120*b+260*b**2.4) if b>0 else 720;[linea(c,1040+k,y+60,1040+k,min(720,y+60+130*b),AM,.7 if b>0 else 0,6) for k in(-22,0,22)]
        pelota_(c,1040,y,34);subir(c,"cada vez más rápido",960,180,t,q(4,.5),t5,z=60,p="Bold");return
    if t<t2:k=sm(t,q(1,.3),t2);e=.6+.5*(1-(1-k)**2);m.cielo(20,10,.6,.4);campo(m,e,t);c=m.lienzo(.5);malla(c,e,.15);[flecha(c,960+x*760*e,520+y*430*e,960+x*640*e,520+y*360*e,CO,ap(t,q(1,.5),t2),8) for x,y,*_ in _G[:16]];subir(c,"la gravedad debería frenarlo",960,1010,t,q(1,.55),t2,z=54,p="Bold",co=RO);return
    if t<t4:
        m.cielo(140+t*.3,10,.6,.6);galaxia(m,520,480,300,.5,-.4,1+t*.03);c=m.lienzo(.55);s=q(2,.55);e=t-s
        if e>0:b=math.exp(-e*.22)*min(1,e*4);circ(c,690,380,22*b,BL,1,glow=120*b+1);[linea(c,690,380,690+260*b*math.cos(z),380+260*b*math.sin(z),BL,.6*b,4,10) for z in(0,pi/2,pi,3*pi/2)]
        texto(c,"supernova: un faro",560,880,46,BL,ap(t,q(2,.6),t4),"Bold");a=sm(t,q(2,.65),q(2,.8));panel(c,1050,220,780,640,a,op=.94);x0,y0=1140,770;linea(c,x0,y0,x0,300,BL,a,4);linea(c,x0,y0,1770,y0,BL,a,4);texto(c,"tamaño del universo",1290,275,28,GR,a,"Medium");texto(c,"tiempo",1690,820,28,GR,a,"Medium");f=lambda u:.5*u**.55;g=lambda u:.36*u**.6+.62*u**3.4;k1=sm(t,q(2,.8),q(2,1));k2=sm(t,q(3,.35),q(3,.85));poli(c,[(x0+590*i/60,y0-440*f(i/60)) for i in range(max(2,int(61*k1)))],CO,a*(k1>0),7);poli(c,[(x0+590*i/60,y0-440*g(i/60)) for i in range(max(2,int(61*k2)))],AM,a*(k2>0),10,12);texto(c,"frenando",1660,610,34,CO,a*k1,"Bold");texto(c,"¡acelerando!",1500,400,46,AM,sm(t,q(3,.75),q(3,.9)),"ExtraBold");return
    k=sm(t,q(5),q(5,.5));e=.7+.5*((t-t5)/(q.d-t5))**2;m.cielo(250,10,.6,.35);campo(m,e,t);c=m.lienzo(.5);malla(c,e,.2,co=(150,120,255));[flecha(c,960+x*700*e,520+y*400*e,960+x*800*e,520+y*455*e,(170,140,255),k*.9,8) for x,y,*_ in _G[:18]]
    subir(c,"ENERGÍA OSCURA",960,560,t,q(5,.7),q(6),z=120,p="ExtraBold",co=(200,180,255));a=ap(t,q(6,.05),q.d-.2);velo(c,.45*a);c.drawArc(skia.Rect.MakeLTRB(700,280,1220,800),-90,360,False,pin((60,66,100),a,54,0));c.drawArc(skia.Rect.MakeLTRB(700,280,1220,800),-90,360*.68*sm(t,q(6,.05),q(6,.4)),False,pin((170,140,255),a,54,10));texto(c,"68 %",960,575,110,BL,a,"ExtraBold")
def pelota_(c,x,y,R):bola(c,x,y,R,CO)
def helado(m,t,q):
    t1=q(1)-.35;t3=q(3)-.35;t4=q(4)-.35;t5=q(5)-.35;t6=q(6)-.35;H_=[(q(1,.2),"mañana, y pasado mañana…"),(q(2,.05),"en 100.000 millones de años"),(q(3,.05),"muchísimo después"),(q(4,.05),"en 100 billones de años"),(q(5,.55),"en un tiempo casi sin nombre")]
    if t<t1:m.cielo(30,10,.6,.5);c=m.lienzo(.5);capitulo(c,3,"Final uno: el gran frío",t);tres(c,t,[1,.4*(1-sm(t,.3,1.5)),.4*(1-sm(t,.3,1.5))],-1);return
    if t<t3:
        k=sm(t,q(1,.1),q(2,.2));e=lerp(.75,4.5,k**1.6);m.cielo(30,10,.6,.0);campo(m,e,t,luz=1-.9*k,tin=lerp_c((.9,.9,1.),(1.,.35,.2),k) if k>.02 else None);galaxia(m,960,520,lerp(170,360,k),.5,-.3,1+t*.03);c=m.lienzo(.5);persona(c,960,1060,.001,CI) if False else None;subir(c,"como barcos en el horizonte",960,120,t,q(1,.5),q(2)-.1,z=52,p="Bold");subir(c,"¿no existe nada más?",960,120,t,q(2,.6),t3,z=60,p="Bold",co=HI)
    elif t<t4:
        k=sm(t,t3,q(3,.7));m.cielo(0,0,.6,0);galaxia(m,960,520,440,.5,-.3,1+t*.02,1-.72*k,lerp_c((.8,.9,1.),(1.,.4,.22),k));m.esfera(1530,300,90,1,T=t*.4,alfa=sm(t,q(3,.5),q(3,.65)),luz=.55);c=m.lienzo(.5);w=lambda u:col(tuple(lerp(255,v,u) for v in(255,92,54)),1);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(1530,300),200,[w(1),w(1),w(0)],[0,.6,1]));p.setBlendMode(skia.BlendMode.kMultiply);c.drawCircle(1530,300,200,p);texto(c,"enana roja",1530,470,40,RO,sm(t,q(3,.55),q(3,.7)),"Bold")
    elif t<t5:
        m.cielo(0,0,.6,0);c0=1;r=np.random.default_rng(4);k=(t-q(4))/(q.f[4]-q.i[4]);c=m.lienzo(.5);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,540),1150,[col((30,24,44),1),col((7,6,16),1)]));c.drawRect(skia.Rect.MakeWH(W,H),p)
        for i in range(60):f=.05+.75*r.random();z=1-sm(k,f-.08,f);circ(c,120+1680*r.random(),130+760*r.random(),3+6*r.random(),(255,110,70),z*.9,glow=14)
        z=1-sm(k,.86,.97);circ(c,960,520,13,(255,120,80),z,glow=50);circ(c,960,520,60+20*math.sin(t*2),BL,ap(t,q(4,.45),q(4,.9))*.7,3);texto(c,"la última",960,640,44,BL,ap(t,q(4,.45),q(4,.92)),"Bold")
    elif t<t6:
        k=sm(t,q(5,.45),q.f[5]);e=max(.0,1-k**3);m.cielo(0,0,.6,.10);c=m.lienzo(.6);R=170*e**.5;circ(c,960,520,R*1.12+2,(255,170,110),.75*(e>0),7,22);circ(c,960,520,R,(0,0,0),1);r=np.random.default_rng(6)
        for i in range(60):u=(t*.25+r.random())%1;z=r.random()*6.28;d=R+u*420;circ(c,960+d*math.cos(z),520+d*math.sin(z),3.4,(255,220,180),sm(t,q(5,.35),q(5,.55))*(1-u)*(e>0),glow=6)
        b=t-(q.f[5]-.05);circ(c,960,520,20+260*max(0,b),BL,max(0,1-b*1.6)*(b>0),glow=90);texto(c,"Stephen Hawking",960,860,48,AM,ap(t,q(5,.35),q(5,.65)),"Bold")
    else:
        # luz débil y perdida en un espacio que se sigue estirando; después, la fogata que se apaga
        u=t-t6;t7=q(7)-.3;m.cielo(0,0,.6,0);c=m.lienzo(0);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,540),1150,[col((22,30,62),1),col((5,7,18),1)]));c.drawRect(skia.Rect.MakeWH(W,H),p);b=sm(t,t7,t7+1.2)
        malla(c,1+.10*u,.10*(1-b),co=(110,140,210));r=np.random.default_rng(3)
        for i in range(34):
            z=r.random()*6.28;d=(90+560*r.random())*(1+.07*u);x,y=960+1.5*d*math.cos(z),540+d*.8*math.sin(z);a=(.45+.35*math.sin(t*1.1+i*2))*(1-.75*b);circ(c,x,y,3.5+3*r.random(),(170,195,255),a,glow=16)
            for k in range(1,5):circ(c,x-k*9*math.cos(z),y-k*6*math.sin(z),2.4,(130,160,230),a*(.45-.09*k))
        subir(c,"frío, oscuro, en silencio",960,150,t,q(6,.5),t7+.2,z=60,p="Medium",co=(175,195,235))
        if b>0:
            v=1-.93*sm(t,q(7,.25),q(7,1));hx,hy=960,760;h=pin((255,130,50),.42*b*(.15+.85*v)*(1+.08*math.sin(t*11)),blur=130);c.drawCircle(hx,hy-120,130+130*v,h)
            for k in range(80):f=(t*(.6+.5*r.random())+r.random())%1;c0=hx+(r.random()-.5)*250*(1-f*.72)*(.45+.55*v)+10*math.sin(t*5+k)*f;circ(c,c0,hy+6-f*430*(.12+.88*v),(42*(1-f)+4)*(.3+.7*v),(255,int(205-135*f),int(95*(1-f))),b*.5*(1-f)*min(1,v*1.8),glow=16)
            for e,(y0,co) in enumerate(((0,(120,80,56)),(16,(150,100,68)))):c.save();c.translate(hx,hy+26);c.rotate(-13 if e else 13);caja(c,-190,-24,380,46,22,co,(70,46,36),b);[circ(c,-150+k*50,-2,11,(255,110,40),b*(.25+.45*v+.2*math.sin(t*3+k)),glow=14) for k in range(7)];c.restore()
            for k in range(8):f=(t*.16+r.random())%1;circ(c,hx+40*math.sin(k*2+f*5)+(k-4)*8,hy-40-f*430,26+60*f,(150,160,190),b*.13*(1-f)*(1-v),0,0)
            for k in range(16):f=(t*(.25+.2*r.random())+r.random())%1;circ(c,hx+(r.random()-.5)*260+30*math.sin(t*2+k),hy-f*480,3,(255,170,80),b*(1-f)*(.2+.8*v),glow=6)
    for i,(a,s) in enumerate(H_):b=H_[i+1][0]-.2 if i<4 else t6;texto(c,s,960,1010,46,GR,ap(t,a,b),"Bold")
def lerp_c(a,b,k):return tuple(lerp(x,y,k) for x,y in zip(a,b))
def desgarro(m,t,q):
    t1=q(1)-.35;t2=q(2)-.35;t3=q(3)-.35;tp=q(3,.5);t4=q(4)-.35;t5=q(5)-.35
    if t<t1:m.cielo(30,10,.6,.5);c=m.lienzo(.5);capitulo(c,4,"Final dos: el gran desgarro",t);tres(c,t,[.35,1,.35],-1);return
    if t<t2 or t>=t5:
        m.cielo(80,10,.6,.4);c=m.lienzo(.45);x0,y0=420,830;linea(c,x0,y0,x0,230,BL,1,5);linea(c,x0,y0,1540,y0,BL,1,5);texto(c,"fuerza de la energía oscura",x0+20,200,36,GR,1,"Medium","l");texto(c,"tiempo",1480,890,36,GR,1,"Medium");k=sm(t,q(1,.15),q(1,.95)) if t<t2 else 1;P=lambda f,k:[(x0+1080*i/80,y0-f(i/80)) for i in range(max(2,int(81*k)))];poli(c,P(lambda u:190,1 if t>=t2 else sm(t,q(1,.1),q(1,.45))),HI,1,8,8);poli(c,P(lambda u:190+370*u**4,k),RO,1,9,12);texto(c,"constante",1640,650,38,HI,1,"Bold");texto(c,"cada vez más",1660,280,38,RO,k,"Bold")
        a=ap(t,q(5,.3),q.d-.2);panel(c,560,330,760,190,a,op=.95,borde=VE);texto(c,"los datos no apuntan ahí",940,410,46,VE,a,"Bold");texto(c,"y faltaría muchísimo",940,475,38,BL,a,"Medium");return
    m.cielo(30,10,.6,.4)
    if t<t3:
        k1=sm(t,q(2,.05),q(2,.5));k2=sm(t,q(2,.55),q(2,1));campo(m,lerp(.9,4.2,k1),t,n=20,luz=1-.7*k2) ;galaxia(m,960,520,330*(1+.5*k2),.5,-.3,1+t*.05,1-.9*k2);c=m.lienzo(.5);r=np.random.default_rng(5)
        for i in range(150):z=r.random()*6.28;R=330*r.random()**.6*(1+4.5*k2**2*(.4+r.random()));circ(c,960+R*math.cos(z+t*.1),520+R*.5*math.sin(z+t*.1),4,(255,236,200),.9*sm(t,q(2,.4),q(2,.55)),glow=8)
        e=lerp(.9,4.2,k1)
    elif t<tp:
        k=sm(t,q(3,.05),q(3,.45))**2;m.esfera(960,520,110,1,T=t);c0=[(230,.9,(.7,.6,.5),12),(330,.6,(.95,.8,.5),18),(450,.4,(.4,.65,1.),20),(620,.25,(.9,.5,.3),16)];O=[]
        for R,v,A,r in c0:z=t*v+R;R2=R*(1+3*k);m.esfera(960+R2*1.3*math.cos(z),520+R2*.55*math.sin(z),r,2,T=t,L=(-math.cos(z),math.sin(z),.4),A=A,B=tuple(x*.6 for x in A))
        c=m.lienzo(.5);[c.drawOval(skia.Rect.MakeLTRB(960-R*1.3,520-R*.55,960+R*1.3,520+R*.55),pin(BL,.3*(1-k),2)) for R,*_ in c0];e=1.5+2*k
    elif t<t4:
        k=sm(t,q(3,.62),t4)**2;
        if k<.03:m.esfera(960,520,300,0,rot=.3+t*.02,T=t,L=(-.5,.4,.75))
        else:m.esfera(960,520,300,0,rot=.3+t*.02,T=t,L=(-.5,.4,.75),alfa=max(0,1-k*4))
        c=m.lienzo(.5);r=np.random.default_rng(8)
        if k>.0:
            circ(c,960,520,250*(1-k*.6),(255,120,40),min(1,k*8)*(1-k),glow=90)
            for i in range(80):z=r.random()*6.28;R=300*r.random()**.5*(1+3.4*k*(.5+r.random()));s=18+34*r.random();x,y=960+R*math.cos(z),520+R*math.sin(z);w=t*(r.random()-.5)*4;co=((70,130,200),(90,150,90),(150,110,80),(235,240,250))[i%4];forma(c,[(x+s*(.7+.3*math.sin(j*3+i))*math.cos(w+j*1.25),y+s*(.7+.3*math.sin(j*3+i))*math.sin(w+j*1.25)) for j in range(5)],co,tuple(v*.45 for v in co),min(1,k*8))
        e=2.2+2*k
    else:
        k=sm(t,q(4,.2),q(4,.6))**2;c=m.lienzo(.5);r=np.random.default_rng(6)
        for i in range(12):z=i*2.4;R=(46*math.sqrt(i/12+.05)*1.5)*(1+16*k);bola(c,960+R*math.cos(z),520+R*math.sin(z),30,CO if i%2 else (170,180,205),1-k*.6)
        for j in range(3):z=t*2.4*(1+j*.2)+j*2;R=(230+60*j)*(1+3*k);c.save();c.translate(960,520);c.rotate(j*60);c.drawOval(skia.Rect.MakeLTRB(-R,-R*.36,R,R*.36),pin(CI,.5*(1-k),3,4));circ(c,R*math.cos(z),R*.36*math.sin(z),12,CI,1-k*.5,glow=14);c.restore()
        g=sm(t,q(4,.6),q(4,.9))
        if g>0:P=[(960+(70 if i%2 else -70)*(.4+.6*r.random()),-20+i*60) for i in range(20)];forma(c,[(x-90*g**2-6*g,y) for x,y in P]+[(x+90*g**2+6*g,y) for x,y in P[::-1]],(255,250,240),(255,170,140),g)
        e=2.5+3*k
    malla(c,e,.16,co=RO);subir(c,"galaxias",960,1000,t,q(2,.05),q(2,.5),z=60,p="ExtraBold",co=RO);subir(c,"estrellas",960,1000,t,q(2,.55),t3,z=60,p="ExtraBold",co=RO);subir(c,"planetas sueltos",960,1000,t,q(3,.05),tp,z=60,p="ExtraBold",co=RO);subir(c,"planetas rotos",960,1000,t,tp+.1,t4,z=60,p="ExtraBold",co=RO);subir(c,"átomos",960,1000,t,q(4,.1),q(4,.55),z=60,p="ExtraBold",co=RO)
def rebote(m,t,q):
    t1=q(1)-.35;t4=q(4)-.35;t5=q(5)-.35
    if t<t1:m.cielo(30,10,.6,.5);c=m.lienzo(.5);capitulo(c,5,"Final tres: el gran colapso",t);tres(c,t,[.35,.35,1],-1);return
    if t<t4:
        u=sm(t,q(2,.0),q(2,.45));k=sm(t,q(2,.6),q(3,.95));e=lerp(.8,1.15,u)*(1-.985*k**1.5);m.cielo(30,10,.6,.4+1.4*k*(1-sm(k,.85,1)));campo(m,e,t,tam=1-.7*k,luz=1+.5*k,tin=lerp_c((.9,.9,1.),(.6,.8,1.4),k) if k>.02 else None);c=m.lienzo(.5+.9*k,1+.5*k);malla(c,max(.12,e),.2*(1-k),co=MO);[flecha(c,960+x*760*e,520+y*430*e,960+x*650*e,520+y*368*e,MO,ap(t,q(1,.55),q(3,.3)),8) for x,y,*_ in _G[:16]];circ(c,960,520,(10+170*sm(k,.75,1))*(1+.05*math.sin(t*5)),(255,245,230),sm(k,.6,1),glow=200*k+1)
        subir(c,"la gravedad gana la pulseada",960,1010,t,q(1,.6),q(2),z=54,p="Bold",co=MO);subir(c,"se detiene… y vuelve",960,1010,t,q(2,.35),q(3),z=54,p="Bold",co=MO);return
    if t<t5:
        s=q(4,.62);u=t-s;m.cielo(30,10,.6,.4*sm(u,.5,2.5));
        if u>0:campo(m,.03+1.05*(1-math.exp(-u*.9)),t)
        c=m.lienzo(.6);b=1+.05*math.sin(t*5)+.09*math.sin(t*9)*sm(t,q(4,.3),s);circ(c,960,520,(180*b if u<0 else 180+2200*u),(255,245,230),1 if u<0 else max(0,1-u*1.1),glow=(200 if u<0 else 60));subir(c,"¿rebote?",960,900,t,q(4,.45),s,z=80,p="ExtraBold",co=AM);subir(c,"¿otro universo?",960,1000,t,s+.4,t5,z=64,p="ExtraBold",co=AM);return
    m.cielo(30+t,10,.6,.4);campo(m,1.08,t);c=m.lienzo(.5);velo(c,.4);subir(c,"una idea hermosa",960,500,t,q(5,.0),q.d-.2,z=80,p="ExtraBold",co=AM);subir(c,"sin confirmar",960,590,t,q(5,.45),q.d-.2,z=54,p="Bold")
def hoy(m,t,q):
    t1=q(1)-.35;t2=q(2)-.35;t3=q(3)-.35
    if t<t1:m.cielo(60,10,.6,.5);c=m.lienzo(.5);capitulo(c,6,"¿Y qué sabemos hoy?",t);tres(c,t,[1,1,1],-1);subir(c,"todavía no lo sabemos",960,160,t,q(0,.55),t1,z=62,p="ExtraBold",co=AM);return
    if t<t2:
        m.cielo(90,10,.6,.25);c=m.lienzo(.5);r=np.random.default_rng(9);k=sm(t,q(1,.1),q(1,.6));N=1500
        for s in(-1,1):
            for i in range(N//2):
                u=r.random()**.6;z=(r.random()-.5)*1.25;z+=.05*math.sin(u*22+z*9);d=60+720*u
                if u<k:c.drawCircle(960+s*d*math.cos(z)*1.05,560+d*math.sin(z)*.8,2.6,pin((AM,CI,(200,170,255),BL)[i%4],.85))
        circ(c,960,560,15,BL,1,glow=26);texto(c,"nosotros",960,620,32,BL,1,"Bold");texto(c,"cada punto, una galaxia",960,1010,46,GR,ap(t,q(1,.3),q(1,.7)),"Bold");subir(c,"¿se está debilitando?",960,130,t,q(1,.7),t2,z=64,p="ExtraBold",co=AM);texto(c,"Mapa ilustrativo",1720,1040,24,BL,.8,"Medium");return
    if t<t3:
        m.cielo(120,10,.6,.4);c=m.lienzo(.45);caja(c,560,230,800,620,16,(250,244,230),(226,214,190));[linea(c,640,340+i*62,1280-(160 if i==6 else 0),340+i*62,(170,160,150),1 if i<6 else 0,6) for i in range(7)];k=sm(t,q(2,.55),q(2,.8));linea(c,630,650,630+640*k,650,CO,1 if k>0 else 0,14);texto(c,"FIN",960,790,90,(70,60,70),1-k*.7,"ExtraBold",sombra=False);texto(c,"¿FIN?",960,790,90,CO,k,"ExtraBold") if k>.5 else None;subir(c,"falta confirmarlo",960,150,t,q(2,.1),q(2,.55),z=56,p="Bold");return
    paisaje(m,t,monte=.8,estrellas=1.4,aurora=.35*sm(t,q(4),q(5)),mar=1);galaxia(m,1420,300,190,.4,-.4,1+t*.02,sm(t,q(4,.2),q(4,.5)));c=m.lienzo(.55);[persona(c,x,1000,e,co,brazo=b*sm(t,q(4,.5),q(4,.8))) for x,e,co,b in((830,1.5,CI,1),(950,1.4,AM,0),(1050,1.0,VE,.8))];subir(c,"el mejor momento para mirar",960,150,t,q(3,.3),q(4),z=58,p="Bold",co=AM);subir(c,"una de las épocas más brillantes",960,150,t,q(5,.3),q.d-.2,z=58,p="Bold",co=AM)
def cierre(m,t,q):
    paisaje(m,t,monte=.8,estrellas=1.3,mar=1,aurora=.3);galaxia(m,1450,320,250,.4,-.4,1+t*.02);c=m.lienzo(.5);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(30,10,.6,.25);r=np.random.default_rng(4);galaxia(m,1420,540,520,.55,-.4,1,1.,(1.,.55,.4));c=m.lienzo(.9,1.1)
    for i in range(120):z=r.random()*6.28;d=300+700*r.random();x,y=1420+d*math.cos(z),540+d*math.sin(z)*.8;linea(c,x,y,x+50*math.cos(z),y+40*math.sin(z),(255,190,130),.8*r.random(),4,8)
    return c
# --- ampliación
def _snova(m,c,x,y,s,a=1.,co=(200,220,255)):
    if a>0:circ(c,x,y,7*s,BL,a,glow=26*s);[linea(c,x-math.cos(z)*46*s,y-math.sin(z)*46*s,x+math.cos(z)*46*s,y+math.sin(z)*46*s,co,.75*a,3*s,10) for z in(0,PI/2)];[linea(c,x-math.cos(z)*24*s,y-math.sin(z)*24*s,x+math.cos(z)*24*s,y+math.sin(z)*24*s,co,.6*a,2.4*s,8) for z in(PI/4,3*PI/4)]
def _coche(c,x,y,e,luz):
    [circ(c,x+s*62*e,y,(60+190*luz)*e,(255,236,180),.22+.2*luz,glow=(40+60*luz)*e) for s in(-1,1)];caja(c,x-100*e,y-40*e,200*e,74*e,20*e,(60,70,110),(26,30,54));caja(c,x-70*e,y-94*e,140*e,60*e,20*e,(40,50,84),(26,30,54));[circ(c,x+s*62*e,y,17*e,BL,1,glow=26*e) for s in(-1,1)];[caja(c,x+s*70*e-16*e,y+30*e,32*e,22*e,4*e,(10,10,16)) for s in(-1,1)]
def velas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t1:
        m.cielo(100+t*.4,8,.6,.8);galaxia(m,1560,330,120,.5,.3,t*.1);c=m.lienzo(.5);k=R(0,.5,0,.9);persona(c,300,960,1.4,CI,brazo=.6);P=[(360,860),(1480,390)];X,Y=lerp(P[0][0],P[1][0],.55*k),lerp(P[0][1],P[1][1],.55*k);linea(c,*P[0],X,Y,AM,1,26);[linea(c,lerp(P[0][0],X,u),lerp(P[0][1],Y,u)-12,lerp(P[0][0],X,u)+3,lerp(P[0][1],Y,u)+2,(90,50,10),1,3) for u in np.linspace(0,1,26)];texto(c,"?",1110,470,150,CO,A(0,.75),"ExtraBold")
    elif t<t3:
        if t<q(2)-.3:
            paisaje(m,t,monte=.7,mar=0,estrellas=.8);c=m.lienzo(.6);forma(c,[(900,770),(1020,770),(1700,1090),(220,1090)],(56,58,72),(34,36,48));[linea(c,960,770+u*u*320,960,770+(u+.06)**2*320,BL,.7,3+12*u) for u in((i/6+t*.25)%1 for i in range(6))];k=.5-.5*math.cos((t-t1)*1.0);_coche(c,960+70*k,790+190*k,.16+1.0*k,k);rot(c,"débil: está lejos" if k<.5 else "encandila: está cerca",960,250,min(1,abs(k-.5)*6),62,CI if k<.5 else AM)
        else:
            c=espacio(m,t,60);[(relleno(c,ruta([(x-26*e,y+56*e),(x-34*e,y+30*e,x-66*e,y+10*e,x-66*e,y-30*e),(x-66*e,y-110*e,x+66*e,y-110*e,x+66*e,y-30*e),(x+66*e,y+10*e,x+34*e,y+30*e,x+26*e,y+56*e)]),(255,240,180),(255,200,90),A(2,.05+.15*i),y-90*e,y+56*e),caja(c,x-26*e,y+58*e,52*e,34*e,6*e,GR,(100,110,130),A(2,.05+.15*i)),circ(c,x,y-30*e,110*e,(255,220,130),.16*A(2,.05+.15*i),glow=50*e)) for i,(x,y,e) in enumerate(((430,560,2.0),(930,520,1.05),(1240,500,.6),(1440,490,.34)))];rot(c,"misma potencia, distinta distancia",960,850,A(2,.5),58,AM)
    elif t<t5:
        m.cielo(100+t*.4,8,.6,.8);G=((430,560,300,1.5),(1010,400,150,.8),(1500,300,70,.42));w=t>=q(4)-.3
        for i,(x,y,R_,s) in enumerate(G):
            if w or i==0:galaxia(m,x,y,R_,.5,.3+i,t*.06)
        c=m.lienzo(.7);g=q(3,.45)
        for i,(x,y,R_,s) in enumerate(G):
            if (w or i==0) and t>g:_snova(m,c,x+R_*.45,y-R_*.18,s*(1+.12*math.sin(t*5+i))*min(1,(t-g)*3));reventar(c,x+R_*.45,y-R_*.18,t,g if i==0 else q(4,.05+.15*i),BL,120*s)
        rot(c,"una bombilla de fábrica",1240,850,A(3,.7,4),62,AM);[rot(c,s,x,y,A(4,.1+.2*i),48,CI) for i,(s,x,y) in enumerate((("cerca",430,840),("lejos",1010,620),("más lejos",1500,450)))]
    else:
        c=espacio(m,t,60);k=R(5,.05,5,.6);r=np.random.default_rng(4);panel(c,300,170,1320,720,1);flecha(c,390,810,1560,810,GR,1,4,0);flecha(c,390,810,390,220,GR,1,4,0);texto(c,"distancia",1530,860,34,GR,1,"Bold","r");texto(c,"qué tan débil se ve",410,230,34,GR,1,"Bold","l");poli(c,[(400+1080*u,800-430*u) for u in np.linspace(0,1,20)],GR,.8,5,0,(16,12));f=lambda u:800-430*u-95*u**2.4
        for i in range(46):
            u=(i+.5)/46
            if u<k:circ(c,400+1080*u,f(u)+(r.random()-.5)*36,9,AM,1,glow=9)
        b=A(5,.6);poli(c,[(400+1080*u,f(u)) for u in np.linspace(0,1,40)],CO,b,6,10);rot(c,"lo esperado",1370,545,A(5,.1),38,GR);rot(c,"lo que vieron",1200,250,b,42,CO);rot(c,"el universo acelera",960,1000,A(6,.6),70,CO,"ExtraBold")
MS=("ENE","FEB","MAR","ABR","MAY","JUN","JUL","AGO","SEP","OCT","NOV","DIC")
def calendario(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    if t<t3 or t>=t5:
        c=espacio(m,t,170);k=R(5,.05,5,.8) if t>=t5 else 0
        for i,s in enumerate(MS):
            x,y=210+(i%4)*390,130+(i//4)*285;a=1 if t>=t5 else A(0,.45+.03*i);h=t>=t5 and i<k*12;panel(c,x,y,350,250,a,borde=CO if h else (70,90,130));caja(c,x,y,350,56,16,(150,50,50) if h else (50,70,130),None,a);texto(c,s,x+175,y+42,38,BL,a,"ExtraBold")
            for d in range(30):circ(c,x+42+(d%10)*30,y+100+(d//10)*46,8,(255,96,60) if h else (90,110,160),a*(.9 if h else .5),glow=6 if h else 0)
        circ(c,252,230,15+4*math.sin(t*4),AM,A(1,.15),glow=20);rot(c,"Big Bang",330,440 if False else 118,A(1,.2,5),42,AM);b=A(1,.6,3) if t<t3 else 1;circ(c,210+3*390+42+9*30,130+2*285+192,15,CO,b,glow=20);rot(c,"se apaga la última estrella",1560,1000,A(1,.6,5),40,CO);z=A(2,.5)
        if t<t3 and z>0:
            velo(c,.72*z);reloj(c,960,470,230,0 if False else 0,CI,0);circ(c,960,440,230,(16,24,50),z);circ(c,960,440,230,CI,z,8,16);[linea(c,960+200*math.sin(i*PI/6),440-200*math.cos(i*PI/6),960+218*math.sin(i*PI/6),440-218*math.cos(i*PI/6),BL,z,5) for i in range(12)];w=1.21*R(2,.55,2,.9);linea(c,960,440,960+180*math.sin(w*2*PI),440-180*math.cos(w*2*PI),BL,z,8);linea(c,960,440,960+115*math.sin(w*PI/6),440-115*math.cos(w*PI/6),AM,z,12);dato(c,"1 de enero, 1:12 a. m.","la fecha de hoy",960,830,z,84,AM)
        rot(c,"estrellas rojas, brillando despacio",960,1050,A(5,.3,6),44,CO)
        if t>=q(6)-.3:velo(c,.6*A(6,.0));[circ(c,160+i*200,330+60*math.sin(i*1.1),20,((255,220,120),CI,CO,VE)[i%4],A(6,.45+.03*i),glow=34) for i in range(9)];poli(c,[(60+i*20,300+60*math.sin((i*20-100)/200*1.1)) for i in range(91)],GR,A(6,.2),4);rot(c,"recién encendían las luces",960,600,A(6,.5),80,AM,"ExtraBold")
    else:
        k=R(3,.45,4,.9);m.cielo(120+t*.4,8,.6,.8);galaxia(m,lerp(420,820,k),560,330,.5,.2,t*.1);galaxia(m,lerp(1560,1120,k),470,360,.42,2.2,-t*.09,1.,(1.,.8,.6));c=m.lienzo(.6);rot(c,"Vía Láctea",lerp(420,700,k),880,A(3,.3,4),46,CI);rot(c,"Andrómeda",lerp(1560,1240,k),880,A(3,.5,4),46,AM);rot(c,"el Sol se apaga antes del amanecer",960,130,A(3,.0,3,.45),52,AM);rot(c,"casi ninguna estrella chocaría",960,960,A(4,.25),56,VE)
def vacio(m,t,q):
    A,R=fases(t,q);t4=q(4)-.3;t6=q(6)-.3
    def f(u):return 330+330*u*1.0+0-120*math.exp(-((u-.36)/.07)**2)*-1*.9-0*u+(170*math.exp(-((u-.80)/.13)**2))
    if t<t4:
        c=fondo(m,t,(50,44,110),(10,10,34),60,VI);P=[(1920*u,f(u)) for u in np.linspace(0,1,120)];relleno(c,ruta(P+[(1920,1090),(0,1090)]),(96,84,170),(34,28,80),1,330,1080);poli(c,P,(190,180,255),1,7,10);e=q(2,.55);u=.37+.012*math.sin(t*2)
        if t>e and t<q(3)-.3:z=sm(t,e+.3,e+2.);u=lerp(.37,.835,z**1.4)
        y=f(u)-46;bola(c,1920*u,y,46,AM,1,14);rot(c,"parece que ya llegó",710,300,A(1,.4,2),50,CI);flecha(c,1600,560,1600,730,CO,A(2,.1,3),10);rot(c,"un valle más profundo",1500,520,A(2,.1,3),50,CO);flecha(c,500,f(.37)-50,610,f(.37)-50,VE,A(2,.4,2,.75),12);rot(c,"¿el universo entero?",960,200,A(3,.25),66,VI,"ExtraBold");rot(c,"el final extra",960,200,A(0,.4,1),66,AM)
        if t>q(3)-.3:c.save();c.clipPath((lambda p:(p.addCircle(1920*u,y,45),p)[1])(skia.Path()),True);circ(c,1920*u,y,46,(20,20,60));r=np.random.default_rng(1);[circ(c,1920*u-44+88*r.random(),y-44+88*r.random(),1.6+1.6*r.random(),BL,.9) for i in range(40)];c.restore();circ(c,1920*u,y,46,VI,1,4,14)
    elif t<t6:
        k=R(4,.35,5,.95);m.cielo(120+t*.4,8,.6,.8);r=np.random.default_rng(8);[galaxia(m,x*1920,y*1080,40+80*z,.3+.6*z,z*6,t*.05) for x,y,z in r.random((9,3))];c=m.lienzo(.6);R_=30+1000*k;p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(420,760),R_,[col((90,20,120),.95),col((150,50,190),.9),col((230,150,255),.95)],[0,.8,1]));c.drawCircle(420,760,R_,p) if t>q(4,.3) else None;circ(c,420,760,R_,BL,1 if t>q(4,.3) else 0,5,24);[poli(c,[(420+R_*.9*j/14*math.cos(z+.5*math.sin(t+j*.4)),760+R_*.9*j/14*math.sin(z+.5*math.sin(t+j*.4))) for j in range(15)],(255,170,240),.25,3) for z in np.linspace(0,6.28,13)] if t>q(4,.3) else None;rot(c,"otras reglas adentro",560,820,A(4,.75,5),50,BL);rot(c,"llegaría junto con la luz del aviso",1180,180,A(5,.25),54,CO)
    else:
        paisaje(m,t,monte=.7,estrellas=1);c=m.lienzo(.5);persona(c,960,1010,1.4,CI,brazo=0);b=A(6,.3);texto(c,"10",890,470,170,AM,b,"ExtraBold");texto(c,"100",1090,390,86,AM,b,"ExtraBold");rot(c,"años, o incluso más",960,590,b,52);rot(c,"puedes dormir tranquilo",960,200,A(6,.12,6,.3),60,VE)
# --- escena extra
def fogata10(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3
    def estacion(c,x,y,e,a=1.):c.save();c.translate(x,y);c.rotate(t*8);c.scale(e,e);circ(c,0,0,80,GR,a,16);[linea(c,0,0,80*math.cos(z),80*math.sin(z),GR,a,8) for z in np.linspace(0,2*PI,7)[:-1]];bola(c,0,0,26,BL,a);[circ(c,80*math.cos(z),80*math.sin(z),6,AM,a,glow=12) for z in np.linspace(0,2*PI,13)[:-1]];c.restore()
    if t<t2:
        c=espacio(m,t,60,k=lerp(.8,.12,R(0,.1,0,.8)));estacion(c,960,480,1.7);rot(c,"¿podría alguien sobrevivir?",960,890,A(0,.5,1),60,CI);rot(c,"quizás sí",960,890,A(1,.55),84,VE,"ExtraBold")
    elif t<t3:
        m.cielo(100+t*.3,8,.6,.15);m.esfera(1180,500,230,1,T=t*.6,luz=.75);c=m.lienzo(.6);circ(c,1180,500,232,(255,40,20),.5,glow=60);estacion(c,560+20*math.sin(t*.4),520,1.2);dato(c,"billones de años","una enana roja",960,900,A(2,.5),80,CO)
    elif t<t5:
        m.bh(26,9,30+t*.7,t,fov=.42,skyk=.12,disco=.35+.65*R(3,.4,3,.8));c=m.lienzo(.7)
        for i,(x,y) in enumerate(((330,330),(1600,360),(420,850),(1530,820),(960,960))):estacion(c,x,y+10*math.sin(t+i),.7,A(3,.5) if i<2 else A(4,.1))
        flujo(c,[(330,330),(620,420),(820,520)],t,6,.5,CI,A(3,.45,4),9,9);rot(c,"la última fogata",960,140,A(4,.05),72,AM,"ExtraBold")
    else:
        c=espacio(m,t,60,k=.10);k=R(5,.05,5,.8)
        if t<q(6)-.3:reloj(c,960,470,210,(t-t5)*(12*(1-k)+.6),CI,1);rot(c,"dormir siglos para vivir un día",960,880,A(5,.4),58,CI)
        else:fogata(c,900,860,1.1,t,1,1);persona(c,1180,880,1.7,CI,brazo=.25);resplandor(c,960,760,560,(255,150,60),.4);texto(c,"?",1290,560+10*math.sin(t*2),130,AM,A(6,.65),"ExtraBold")
