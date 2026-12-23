from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140);HI=(170,225,255)
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,**k):paisaje(m,t,dia=1,nubes=.3,monte=0,**k);return m.lienzo(.4)
def frio_(m,t,b=30):return fondo(m,t,(40,84,130),(8,18,44),b,CI)
def cal(k):return tuple(int(v) for v in (lerp(110,255,k),lerp(200,110,k),lerp(255,70,k)))
def parts(c,x,y,w,h,k,t,n=40,r_=15,a=1.,sem=2,caja_=True,F=None):
    """Partículas que vibran; k=agitación 0..1; F=fase acumulada."""
    r=np.random.default_rng(sem);F=t*(.6+5*k) if F is None else F;caja_ and (caja(c,x,y,w,h,18,(16,28,54),None,.55*a),c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),18,18,pin(BL,.5*a,4)))
    for i in range(n):
        u,v,f,g=r.random(),r.random(),r.random()*6.28,r.random()*6.28;A_=k*.32;X=x+r_+(w-2*r_)*min(1,max(0,.5+(u-.5)*(1-A_*.6)+A_*math.sin(F*(1+u)+f)));Y=y+r_+(h-2*r_)*min(1,max(0,.5+(v-.5)*(1-A_*.6)+A_*math.sin(F*(1.1+v)+g)));bola(c,X,Y,r_,cal(k),a,8)
def tmo(c,x,y,h,k,a=1.):termometro(c,x,y,h,k,a)
def copo(c,x,y,r,co=BL,a=1.,g=0.,w=5):[(linea(c,x,y,x+r*math.cos(z),y+r*math.sin(z),co,a,w),[linea(c,x+.6*r*math.cos(z),y+.6*r*math.sin(z),x+.6*r*math.cos(z)+.3*r*math.cos(z+s*.9),y+.6*r*math.sin(z)+.3*r*math.sin(z+s*.9),co,a,w) for s in(-1,1)]) for z in np.linspace(g,g+2*PI,7)[:-1]]
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(130,60,40),(34,14,20),40,CO);k=R(0,.15,0,1);tmo(c,560,960,820,.15+.85*k);n=[.35,.55,.75];s="1.000 °C" if t<q(0,n[1]) else "1.000.000 °C" if t<q(0,n[2]) else "1.000.000.000 °C";texto(c,s,1200,480,110,AM,A(0,n[0]),"ExtraBold");rot(c,"y sigue...",1200,620,A(0,.85),56,CO);[flecha(c,1200+i*70-70,860,1200+i*70-70,740,CO,A(0,.3)*(.5+.5*math.sin(t*4+i)),12) for i in range(3)]
    elif t<t2:c=frio_(m,t);k=1-R(1,.05,1,.6);tmo(c,560,960,820,.6*k);caja(c,360,985,400,26,6,(190,200,224),(110,120,150));dato(c,"-273,15 °C","el fondo",1240,480,A(1,.5),150,CI)
    elif t<t3:c=espacio(m,t);[copo(c,200+i*310,200+120*(i%2),50,HI,.4,t*.2+i) for i in range(6)];rot(c,"más frío: imposible",960,560,A(2,.1),84,CI)
    elif t<t4:c=frio_(m,t);caja(c,-10,900,1940,190,0,(220,238,250),(130,170,210));k=R(3,.0,3,.8);persona(c,300+900*(1-(1-k)**2)*.92,920,1.4,CO);linea(c,1420,300,1420,900,CI,1,12,20,[20,14]);texto(c,"0",1580,660,260,CI,1,"ExtraBold");rot(c,"nadie llegó. Nadie va a llegar",840,190,A(3,.2),62,AM)
    else:c=frio_(m,t,60);[copo(c,(i*213+30*t*(1+i%3))%1920,(i*157+60*t*(1+i%2))%1080,20+14*(i%3),HI,.45,t*.3+i,3) for i in range(16)];titulo(c,t,q.f[4]-.2,"El cero","absoluto",190)
def pista(c,t,k,F,a=1.):
    caja(c,-10,820,1940,270,0,tuple(int(v*(.4+.6*k)) for v in (90,60,130)),(24,18,44));[forma(c,[(320+i*320,0),(220+i*320+140*math.sin(F*.4+i),820),(420+i*320+140*math.sin(F*.4+i),820)],(CO,AM,VE,CI,VI)[i],None,.18*k) for i in range(5)]
    for i in range(9):x=200+i*190+22*k*math.sin(F*1.3+i*2);y=960+(i%2)*60-70*k*abs(math.sin(F*1.7+i));c.save();c.translate(x,y);c.rotate(10*k*math.sin(F*1.7+i*1.7));persona(c,0,0,1.35,(CO,CI,AM,VE,VI)[i%5],a,.9*k*(.5+.5*math.sin(F*1.7+i)));c.restore()
def frio(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    if n<=0:c=frio_(m,t);copo(c,960,470,260,HI,1,t*.1,16);k=R(0,.42,0,.55);[linea(c,700,210,700+520*k,210+520*k,CO,1 if k>0 else 0,26,16)];rot(c,"el frío no existe",960,880,A(0,.42),80,CO)
    elif n==1:c=fondo(m,t,(120,50,90),(30,14,40),0,CO);pista(c,t,1,t*4.4);rot(c,"música fuerte = caliente",960,170,A(1,.5),64,CO)
    elif n==2:k=max(.15,1-.85*R(2,0,2,.6));c=fondo(m,t,(40,50,100),(14,16,40),0,CI);pista(c,t,k,t*1.4);rot(c,"música suave = frío",960,170,A(2,.4),64,CI)
    elif n==3:c=fondo(m,t,(50,50,90),(14,14,34),30);parts(c,240,240,600,560,1,t);parts(c,1080,240,600,560,.18,t);rot(c,"caliente",540,880,1,56,CO);rot(c,"frío",1380,880,1,56,CI);rot(c,"temperatura = cuánto baila la materia",960,130,A(3,.35),58,AM)
    elif n==4:
        c=fondo(m,t,(70,80,100),(22,26,40),0,BL);caja(c,1000,300,560,560,24,(190,198,216),(110,120,144));rr=R(4,.3,4,.9);resplandor(c,1000,600,60+280*rr,(255,140,80),.6*rr);relleno(c,ruta([(-10,540),(500,520),(700,520,900,560),(1010,570,1010,610),(1000,640,880,634),(600,660,400,720),(-10,760)]),PIEL,(190,130,100),1,520,760);[flecha(c,860+((t*120+i*90)%360),600+((i%3)-1)*50,940+((t*120+i*90)%360),600+((i%3)-1)*50,(255,150,80),A(4,.55)*(1-((t*120+i*90)%360)/420),14) for i in range(4)];rot(c,"no te da frío: te roba calor",960,960,A(4,.65),64,AM)
    else:
        c=fondo(m,t,(120,92,70),(50,36,32),0,AM);caja(c,1100,140,420,760,8,(90,140,190),(190,220,240));[copo(c,1130+(i*67+t*30)%360,160+(i*97+t*70)%700,16,BL,.9,0,3) for i in range(10)];forma(c,[(1520,140),(1690,200),(1690,960),(1520,900)],(140,92,60),(100,64,44));caja(c,-10,900,1940,190,0,(110,78,60),(70,48,40));persona(c,420,1000,2.2,CO,1,.9);[flecha(c,700+((t*170+i*130)%520),430+i*110,800+((t*170+i*130)%520),430+i*110,(255,150,80),A(5,.45),16) for i in range(4)];rot(c,"se escapa el calor",560,230,A(5,.55),62,AM)
def fondo_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=fondo(m,t,(60,50,110),(16,14,36),30,VI);k=1. if n==0 else 1-R(1,.2,1,.72);[caja(c,330+i*64,540-h,44,2*h,10,cal(k)) for i in range(20) for h in[8+230*k*abs(math.sin(t*(3+(i*7)%5)+i*1.3))*(.4+.6*math.sin(i*.16)**1)]];caja(c,330,900,1260,24,12,(60,64,100));circ(c,330+1260*k,912,32,AM,1,0,14);rot(c,"volumen",960,1000,A(0,.3),44,BL) if n==1 else None;rot(c,"silencio",960,250,A(1,.75),90,CI)
    elif n==2:k=1-R(2,0,2,.5);c=frio_(m,t);parts(c,300,190,760,660,k*.9,t,46,17,F=t*4);tmo(c,1300,850,620,.7*k);dato(c,"0 absoluto","ya no queda calor",1590,470,A(2,.6),70,CI)
    else:
        c=fondo(m,t,(70,60,90),(20,18,34),0,AM);x=960;relleno(c,ruta([(x-330,330),(x-330,760),(x-300,860,x,880),(x+300,860,x+330,760),(x+330,330)]),(70,100,170),(40,60,120),1,330,880);poli(c,[(x-300,350),(x-300,750),(x-200,820),(x,850),(x+200,820),(x+300,750),(x+300,350)],(230,190,90),1,5,0,[18,12]);k=R(3,.3,3,.7);relleno(c,ruta([(x-110,340),(x-150,340+250*k,x-90,340+260*k),(x,340+300*k,x+90,340+260*k),(x+150,340+250*k,x+110,340)]),BL,(200,206,226),k,340,640);rot(c,"un bolsillo vacío",960,200,A(3,.5),64,AM)
def globito(c,x,y,e,co=CO,a=1.):relleno(c,ruta([(x,y+110*e),(x-100*e,y+50*e,x-100*e,y-100*e,x,y-100*e),(x+100*e,y-100*e,x+100*e,y+50*e,x,y+110*e)]),co,tuple(v*.5 for v in co),a,y-100*e,y+110*e);forma(c,[(x,y+104*e),(x-14*e,y+128*e),(x+14*e,y+128*e)],co,None,a);circ(c,x-36*e,y-44*e,17*e,BL,.5*a)
def nevera(c,x,y,e,ab=1.,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);caja(c,-200,-760,400,760,30,(214,220,234),(150,158,180),a);caja(c,-176,-736,352,320,14,(60,110,160),(150,200,235),a*ab);caja(c,-176,-390,352,360,14,(196,202,218),(160,168,188),a);caja(c,120,-330,18,160,8,(120,128,150),None,a);[copo(c,-120+i*80,-690+(i%2)*30,18,BL,.8*ab*a,i,3) for i in range(4)];c.restore()
def globo_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=frio_(m,t);texto(c,"-273,15",960,470,200,CI,1,"ExtraBold");rot(c,"¿y quién lo midió?",960,700,A(0,.3),66,AM)
    elif n==1:c=fondo(m,t,(130,150,170),(60,76,100),0,BL);caja(c,-10,930,1940,160,0,(170,140,110),(120,94,74));nevera(c,1200,940,1.05);k=R(1,.42,1,.75);u=R(1,.28,1,.38);globito(c,lerp(500,1200,u),lerp(500,360,u),lerp(1.7,1.25,u)*(1-.42*k));rot(c,"mismo aire, menos espacio",500,170,A(1,.7),56,CI)
    elif n==2:c=frio_(m,t);k=1-R(2,.1,2,.9);w=lerp(260,800,k);parts(c,300,300,760,460,.15+.8*k,t,1,1,0);caja(c,300,300,900,460,18,(16,28,54),None,.7);c.drawRoundRect(skia.Rect.MakeXYWH(300,300,900,460),18,18,pin(BL,.6,5));parts(c,300,304,w,452,.15+.7*k,t,34,16,caja_=False);caja(c,300+w,304,34,452,8,(200,206,222),(130,138,160));caja(c,334+w,512,1300-w,36,10,(170,176,196));tmo(c,1720,800,520,.1+.8*k);rot(c,"cada grado menos, un poquito menos",860,900,A(2,.4),56,AM)
    elif n==3:
        c=fondo(m,t,(40,50,90),(12,14,34),0);panel(c,180,140,1560,760,1);X=lambda T_:lerp(340,1640,(T_+273)/373);Y=lambda v:800-560*v;linea(c,300,800,1680,800,BL,.8,5);linea(c,X(0),220,X(0),800,BL,.3,3,0,[10,10]);texto(c,"0 °C",X(0),855,40,BL,.8);texto(c,"100 °C",X(100),855,40,BL,.8);k=R(3,.3,3,.62)
        for j,(p,co) in enumerate(((1,CI),(.72,AM),(.46,VI))):f=lambda T_:Y(p*(T_+273)/373);linea(c,X(-60),f(-60),X(100),f(100),co,1,9,10);[circ(c,X(g),f(g),11,co) for g in(-60,-20,20,60,100)];g=lerp(-60,-273,k);k>0 and linea(c,X(-60),f(-60),X(g),f(g),co,.9,6,8,[18,14])
        z=A(3,.62);circ(c,X(-273),800,26,CO,z,7,16);dato(c,"-273 °C","todas apuntan aquí",520,300,A(3,.72),76,CO);texto(c,"espacio que ocupa",1420,230,34,BL,.7);
    else:
        c=fondo(m,t,(110,90,70),(30,24,24),0,AM);relleno(c,ruta([(620,420),(620,1090),(1300,1090),(1300,420)]),(20,18,26),(4,4,10),1,420,1090);[caja(c,520+ (i%2)*50 if s<0 else 1300-(i%2)*0,420+i*84,100 if s<0 else 100,78,8,(130,120,116),(96,88,88)) for s in(-1,1) for i in range(8)];caja(c,480,380,960,54,12,(150,140,134),(110,100,98));linea(c,960,140,960,1090,(210,180,130),.95,10);linea(c,560,140,1360,140,(120,84,58),1,26);[linea(c,x,140,x,390,(120,84,58),1,22) for x in(560,1360)];persona(c,320,980,2.,CI,1,.4);rot(c,"sin bajar hasta el fondo",1000,250,A(4,.3),60,AM)
def kelvin_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=frio_(m,t);[(tmo(c,x,900,680,.62,1),texto(c,s,x,130,56,co,1,"Bold")) for x,s,co in((520,"Celsius",AM),(1320,"kelvin",CI))]
        [(rot(c,a_,x+190,y,A(0,u),46,co)) for a_,x,y,u,co in(("-273",520,900,.3,AM),("0",1320,900,.6,CI),("0 °C",520,430,.3,AM),("273",1320,430,.6,CI))];rot(c,"el fondo de verdad",920,1010,A(0,.7,1,0),54,CI)
        if n==1:copo(c,960,430,70,HI,1,t*.2);linea(c,760,430,880,430,AM,1,6,6,[12,10]);rot(c,"elegido por comodidad",940,1010,A(1,.45),54,AM)
    elif n<=3:
        c=dia_(m,t);k=A(3,.1);H=lambda v:v*2.15
        for x,s1,s2,v0,v1,co,u in((620,"ayer: 10 °C","ayer: 283 K",150,H(283),CI,.15),(1300,"hoy: 20 °C","hoy: 293 K",300,H(293),CO,.4)):
            z=R(3,.05,3,.4);h=lerp(v0,v1,z);a=A(2,u) if n==2 else 1;caja(c,x-120,900-h,240,h,14,co,tuple(v*.6 for v in co),a);rot(c,s1 if z<.5 else s2,x,980,a,54,co)
        linea(c,400,902,1520,902,BL,1,6);rot(c,"¿el doble?",960,190,A(2,.55,3,.2),76,AM);rot(c,"apenas un poquito más",960,150,A(3,.65),64,VE)
    else:
        paisaje(m,t,dia=1,ocaso=.7,monte=0,nubes=.1);c=m.lienzo(.7);resplandor(c,960,300,1000,(255,140,50),.4);persona(c,960,1000,2.4,CO,1);c.save();c.translate(1160,760);caja(c,-46,-120,92,170,18,AM,(230,140,40));caja(c,-28,-160,56,44,8,BL);texto(c,"SPF",0,-40,34,BL,1,"ExtraBold",sombra=False);c.restore();[linea(c,-20,0,0,0,BL,0,1)];dato(c,"293 °C","eso sería el doble",480,330,A(4,.35),100,CO);[bola(c,960+(i-2)*50,470+((t*160+i*60)%200),7,CI,1-((t*160+i*60)%200)/200) for i in range(5)]
def escalera_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    def placa(s,b,a=1.):panel(c,1330,90,500,230,a);texto(c,b,1580,200,78,CI,a,"ExtraBold");texto(c,s,1580,275,40,BL,a,"SemiBold")
    if n<=0:
        c=frio_(m,t);k=R(0,.4,0,1);caja(c,560,120,800,960,16,(140,150,176),(80,88,112));caja(c,600,220,720,860,0,(30,34,50));[caja(c,600+(-1 if s<0 else 0)*0+(0 if s<0 else 360+300*0)+(-s*0)+ (s*0) - (300*(1-k) if s<0 else 0)+(300*(1-k) if s>0 else 0) if 0 else (600-0 if s<0 else 960),220,max(2,(360*k)),860,0,(190,198,216),(130,138,162)) if s<0 else caja(c,1320-360*k,220,max(2,360*k),860,0,(190,198,216),(130,138,162)) for s in(-1,1)];texto(c,"▼" if 0 else "-1",960,195,60,CO,1,"ExtraBold");k<.98 and None;flecha(c,1500,400,1500,700,CO,.6+.4*math.sin(t*5),22)
    elif n==1:c=fondo(m,t,(130,150,170),(60,76,100),0,BL);caja(c,-10,960,1940,130,0,(170,140,110),(120,94,74));nevera(c,760,970,1.12);placa("tu congelador","-18 °C")
    elif n==2:
        paisaje(m,t,dia=.7,nubes=.4,monte=.7);c=m.lienzo(.5);caja(c,-10,800,1940,290,0,(236,244,252),(180,204,230));persona(c,600,980,2.,CO,1,1);u=R(2,.68,2,.95);r=np.random.default_rng(4)
        for i in range(110):z=-.3-2.0*r.random();v=300+420*r.random();x=660+math.cos(z)*v*u*1.1;y=620+math.sin(z)*v*u+420*u*u;u>0 and circ(c,x,y,4+6*r.random(),BL,.95*(1-.3*u),0,8)
        u>0 and [bruma(c,700+(i-3)*130*u,470-60*math.sin(i)*u,90*u+20,BL,.5*(1-u*.5)) for i in range(7)];placa("Antártida","-89 °C")
    elif n==3:c=espacio(m,t);relleno(c,ruta([(-10,1090),(-10,640),(300,560,560,640),(640,900,960,900),(1240,900,1320,660),(1600,560,1930,620),(1930,1090)]),(150,150,158),(60,60,70),1,560,1090);relleno(c,ruta([(560,640),(640,900,960,900),(1240,900,1320,660),(960,740,560,640)]),(16,16,26),(6,6,14),1,640,900);forma(c,[(-10,300),(560,640),(-10,560)],(255,240,190),None,.2);rot(c,"aquí nunca dio el Sol",940,1000,A(3,.25),56,AM);copo(c,950,810,40,HI,.8,t*.2);placa("cráter lunar","-248 °C")
    elif n==4:c=espacio(m,t);placa("espacio vacío","-270 °C");resplandor(c,760,600,700,(255,140,90),.35*A(4,.55));rot(c,"la tibieza del Big Bang",760,600,A(4,.6),62,AM)
    else:
        if t<q(5,.55):c=espacio(m,t);[bola(c,x,y,8,HI,1,20) for x,y in((300,300),(1500,240),(1200,800))];texto(c,"?",960,660,340,CI,1,"ExtraBold")
        else:
            c=fondo(m,t,(60,80,110),(16,22,40),0,CI);caja(c,-10,900,1940,190,0,(80,90,116),(44,50,70));caja(c,760,300,400,600,40,(190,198,216),(110,120,146));circ(c,960,540,120,(12,20,40));circ(c,960,540,120,CI,1,8,14);bola(c,960,540,16+3*math.sin(t*4),HI,1,40);[linea(c,x0,y0,960,540,CO,.8,5,10) for x0,y0 in((300,540),(1620,540),(960,120))];cientifico(c,380,1000,2.,t,(240,242,250),(60,44,36),1,.5,True);cientifico(c,1560,1000,2.,t,(240,242,250),(40,34,40),1,0);rot(c,"aquí, en la Tierra",960,1010,A(5,.65),62,VE)
def rosa_(c,x,y,e,a=1.,co=CO,tallo=True):
    c.save();c.translate(x,y);c.scale(e,e);tallo and (linea(c,0,0,0,330,(70,140,80),a,16),forma(c,[(0,180),(80,120),(110,150),(0,220)],(80,160,90),None,a));[circ(c,55*math.cos(z),50*math.sin(z)*.9,52,tuple(v*.8 for v in co),a) for z in np.linspace(0,2*PI,7)[:-1]];[circ(c,28*math.cos(z+.4),26*math.sin(z+.4),38,co,a) for z in np.linspace(0,2*PI,6)[:-1]];c.drawArc(skia.Rect.MakeLTRB(-26,-26,26,26),0,270,False,pin(tuple(v*.6 for v in co),a,7));c.restore()
def rosa(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    def mesa_():c=fondo(m,t,(70,100,140),(20,30,54),0,CI);caja(c,-10,860,1940,230,0,(150,160,184),(90,100,126));return c
    vap=lambda c,x,y,w,a=1.:[bruma(c,x+(((i*.618+t*.12)%1)-.5)*w,y-20-70*((t*.3+i*.37)%1),60,BL,.45*a*(1-((t*.3+i*.37)%1))) for i in range(14)]
    if n<=0:c=frio_(m,t);dato(c,"-196 °C","siguiente parada",960,480,1,170,CI)
    elif n==1:
        c=mesa_();c.save();c.translate(1140,330);c.rotate(-38*R(1,.4,1,.55));caja(c,-120,-140,240,260,30,(200,208,226),(130,138,162));c.restore();k=R(1,.5,1,.6);k>0 and relleno(c,ruta([(1010,360),(960,420,950,600),(945,840),(985,840),(990,600,1040,380)]),HI,BL,.9*k,360,840);c.drawOval(skia.Rect.MakeLTRB(560-200*k,840,1000+300*k,930),pin(HI,.75*k));[bola(c,600+i*74+14*math.sin(t*6+i),880+8*math.sin(t*9+i*2),9,BL,.8*k) for i in range(10)];vap(c,950,860,1100,max(.3,k));rot(c,"aire líquido",480,300,A(1,.1),66,CI)
    elif n==2:
        c=mesa_();g=q(2,.32)
        if t<q(2,.5):
            u=t-g;co=tuple(int(lerp(a_,b_,.45)) for a_,b_ in zip(CO,HI))
            if u<0:rosa_(c,960,440,1.3,1,co);vap(c,960,460,300,.7)
            else:r=np.random.default_rng(6);[(c.save(),c.translate(960+(r.random()-.5)*1000*min(1,u*1.2)*1.3,min(880+30*r.random(),440-300*r.random()*u+700*u*u)),c.rotate(r.random()*360+u*200),forma(c,[(-18,-12),(22,-6),(6,20)],co,HI),c.restore()) for _ in range(50)];linea(c,960,540,960,860,(70,140,80),1,20)
            c.save();c.translate(1500,560);c.rotate(-58*_sm(t,g-.35,g));caja(c,-24,-40,40,400,12,(170,120,80),(120,82,54));caja(c,-130,-120,250,110,16,(150,158,180),(90,98,122));c.restore();rot(c,"como un vaso",520,250,A(2,.3),62,CO)
        else:
            v=abs(math.sin(t*4));caja(c,760,840-0,460,50,8,(180,130,84),(130,90,60));y=740+60*(1-0)*min(1,(t-q(2,.5))*.3);linea(c,980,y,980,860,(180,186,204),1,14);linea(c,955,y,1005,y,(200,206,222),1,12);c.save();c.translate(1330,y-40);c.rotate(8+34*v);c.drawPath(ruta([(-360,30),(-180,130,40,0)]),pin((250,214,90),1,80));c.drawPath(ruta([(-360,30),(-180,130,40,0)]),pin(HI,.4,80));caja(c,30,-30,50,40,8,(120,84,50));c.restore();rot(c,"plátano martillo",700,250,1,66,AM)
    elif n==3:
        c=mesa_();relleno(c,ruta([(640,560),(660,860,960,870),(1260,860,1280,560)]),(200,208,226),(130,138,162),1,560,870);c.drawOval(skia.Rect.MakeLTRB(640,510,1280,610),pin((255,244,220)));k=R(3,.3,3,.6);[circ(c,860+i*100,520-20*(i%2),96*k,co,1) for i,co in enumerate(((255,220,200),(255,244,220),(240,190,200)))];vap(c,960,560,700,1);linea(c,1180,560,1460,220,(180,186,204),1,22);rot(c,"helado en un minuto",960,230,A(3,.3),66,AM);rot(c,"cristales diminutos",960,1000,A(3,.65),54,CI)
    else:c=fondo(m,t,(130,50,50),(40,14,20),0,CO);forma(c,[(960,180),(1330,820),(590,820)],AM,(240,160,40));forma(c,[(960,270),(1254,776),(666,776)],(40,30,30));caja(c,935,420,50,210,20,AM);circ(c,960,700,30,AM);rot(c,"en casa, no: quema",960,940,A(4,.2),70,CO)
def super(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(70,80,90),(22,26,34),0,AM);caja(c,-10,880,1940,210,0,(110,80,62),(60,42,36));cientifico(c,460,1000,2.4,t,(60,66,86),(170,170,180),1,.6);caja(c,1100,300,240,580,60,(200,220,240),None,.35);c.drawRoundRect(skia.Rect.MakeXYWH(1100,300,240,580),60,60,pin(BL,.9,7));k=R(0,.3,0,.8);caja(c,1112,868-300*k,216,300*k,50,HI,(90,150,220),.85);[bola(c,1140+(i*37)%160,860-((t*120+i*50)%280)*k,6,BL,.7*k) for i in range(8)];dato(c,"-269 °C","helio líquido, 1908",1600,430,A(0,.3),72,CI);rot(c,"Heike Kamerlingh Onnes",460,360,A(0,.65),42,BL)
    elif n==1:
        c=fondo(m,t,(40,50,90),(12,14,34),0);panel(c,260,150,1400,720,1);linea(c,360,780,1580,780,BL,.8,5);linea(c,360,220,360,780,BL,.8,5);k=R(1,.1,1,.8);x=lerp(1540,400,k);X=np.linspace(1540,x,60);f=lambda X_:780-(330+(X_-760)*.18 if X_>760 else 330*_sm(X_,735,760));poli(c,[(v,f(v)) for v in X],CO,1,10,12);circ(c,x,f(x),16,AM,1,0,20);texto(c,"resistencia",500,270,42,CO,1,"Bold");texto(c,"más frío",560,835,42,CI,1,"Bold");flecha(c,460,822,390,822,CI,1,8);rot(c,"desapareció",1180,620,A(1,.75),70,VE)
    elif n==2:
        c=fondo(m,t,(70,64,100),(20,18,36),0,AM);caja(c,-10,250,1940,740,0,(110,104,130),(70,64,90));g=q(2,.62);k=_sm(t,g,g+.8);r=np.random.default_rng(9)
        P=[]
        for i in range(34):x=90+((i*5)%17)*112+30*r.random();y=430+(i%3)*190+30*r.random();y1=(400+30*(i%2)) if (i%3==0 or (i%3==1 and i%2)) else 930+30*(i%2);P.append((lerp(y,y1,k)+0,x,.95,(150,150,176)))
        u=((t-T[2])*.045+.05*math.sin(t*3)) if t<g else .0;x0=(g-T[2])*.045;px=(200+1500*u if t<g else 200+1500*(x0+(t-g)*.32));py=700+(40*math.sin(t*5) if t<g else 0);P.append((py,px%2000,1.15,AM));[persona(c,x,y,e*1.2,co) for y,x,e,co in sorted(P)];t<g and [linea(c,px+60*math.cos(z),py-120+60*math.sin(z),px+95*math.cos(z),py-120+95*math.sin(z),CO,.5+.5*math.sin(t*12),7) for z in(-1,-.3,.4)];rot(c,"cable normal: todos se chocan" if t<g else "superconductor: paso libre",960,150,1,62,CO if t<g else VE)
    elif n==3:
        c=frio_(m,t);c.drawOval(skia.Rect.MakeLTRB(460,380,1460,800),pin((200,208,226),1,60));c.drawOval(skia.Rect.MakeLTRB(460,370,1460,790),pin((150,160,186),1,40));[(lambda z:bola(c,960+500*math.cos(z),580+210*math.sin(z),15,AM,1,20))(t*2+i*PI/7) for i in range(14)];rot(c,"años girando, sin pila",960,580,A(3,.4),64,VE)
    else:c=fondo(m,t,(130,160,180),(60,84,110),0,BL);caja(c,-10,900,1940,190,0,(180,190,206),(130,140,160));caja(c,900,200,700,720,90,(236,240,248),(180,188,206));circ(c,1250,540,200,(40,50,76));circ(c,1250,540,200,HI,1,10,14);caja(c,380,610,900,40,14,(200,206,222));caja(c,500,650,80,260,8,(160,168,188));c.save();c.translate(1130,604);c.rotate(-90);c.scale(1,1);persona(c,0,0,1.5,CI);c.restore();[c.drawArc(skia.Rect.MakeLTRB(1250-r_,540-r_,1250+r_,540+r_),0,360,False,pin(CI,.4*(1-(r_-210)/200),6)) for r_ in[220+((t*60)%60)+i*60 for i in range(3)]];rot(c,"un imán a 4 grados del fondo",720,160,A(4,.4),56,CI)
def vaso_(c,x,y,e,k,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);h=420*k;relleno(c,ruta([(-150+0,0),(-150,-h),(150,-h),(150,0)]),HI,(90,160,230),.85*a,-h,0);poli(c,[(-160,-480),(-160,6),(160,6),(160,-480)],BL,a,10);c.restore()
def fluido(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=frio_(m,t,60);vaso_(c,960,860,1.2,.8);[bola(c,820+(i*53)%280,840-((t*160+i*61)%380),10,BL,.8*(1-R(0,.6,0,.9))) for i in range(16)];dato(c,"-271 °C","dos grados menos",1500,400,A(0,.15),80,CI)
    elif n==1:
        c=frio_(m,t);c.drawOval(skia.Rect.MakeLTRB(560,300,1360,860),pin((210,218,236)));c.drawOval(skia.Rect.MakeLTRB(600,330,1320,830),pin((80,150,220)));[poli(c,[(960+(340-i*11)*math.cos(z+i*.24+t*3.4),580+(236-i*7.6)*math.sin(z+i*.24+t*3.4)) for i in range(30)],BL,.75,8) for z in np.linspace(0,2*PI,5)[:-1]];k=1-R(1,.35,1,.5);k>0 and (linea(c,960+90*math.cos(t*3.4),580+60*math.sin(t*3.4)-400*(1-k),1160+90*math.cos(t*3.4),160+60*math.sin(t*3.4)-400*(1-k),(190,196,214),1,24));rot(c,"y sigue... y sigue...",960,970,A(1,.65),62,AM)
    elif n==2:
        c=frio_(m,t)
        for x,s,ok,co in((560,"agua: no pasa",0,(70,130,220)),(1360,"superfluido: pasa",1,HI)):
            caja(c,x-220,280-0,440,300,0,co,tuple(v*.7 for v in co),.85);caja(c,x-240,580,480,50,6,(170,150,140),(110,96,92));[linea(c,x-200+i*40,582,x-200+i*40,628,(40,36,44),1,3) for i in range(11)];poli(c,[(x-226,230),(x-226,600)],BL,1,8);poli(c,[(x+226,230),(x+226,600)],BL,1,8);ok and [bola(c,x-200+(i%11)*40,640+((t*220+i*73)%230),6,HI,1-((t*220+i*73)%230)/260,10) for i in range(33)];rot(c,s,x,950,1,54,VE if ok else CO)
    elif n==3:
        c=frio_(m,t);k=.8-.62*R(3,.1,3,1);x,y,e=960,760,1.25;vaso_(c,x,y,e,k);H=y-420*k*e;[linea(c,x-160*e,480 if 0 else y-480*e,x-160*e,y-480*e,HI,0,1)]
        for s in(-1,1):
            P=[(x+s*150*e,H),(x+s*150*e,y-490*e),(x+s*172*e,y-490*e),(x+s*172*e,y+8)];poli(c,P,HI,.9*A(3,.15),12,14);flecha(c,x+s*118*e,y-300*e+150,x+s*118*e,y-300*e,BL,A(3,.2)*(.5+.5*math.sin(t*4)),10);flecha(c,x+s*214*e,y-300*e,x+s*214*e,y-300*e+150,BL,A(3,.3)*(.5+.5*math.sin(t*4)),10)
            [(lambda u:relleno(c,ruta([(x+s*165*e,y+14+u*230-24),(x+s*165*e-15,y+22+u*230,x+s*165*e,y+30+u*230),(x+s*165*e+15,y+22+u*230,x+s*165*e,y+14+u*230-24)]),HI,CI,A(3,.4)*(1-u),y+u*230,y+40+u*230))((t*1.2+i*.5)%1) for i in range(2)]
        rot(c,"trepa y se va",1580,420,A(3,.25),66,AM)
    else:c=frio_(m,t,60);texto(c,"SUPERFLUIDO",960,560,170,CI,A(4,.45),"ExtraBold");rot(c,"no es un truco",960,760,A(4,0),60,AM)
def laser(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(70,30,60),(16,10,26),0,CO);[linea(c,0,y0,960,540,CO,A(0,.35),16,24) for y0 in(200,880)];[linea(c,1920,y0,960,540,CO,A(0,.35),16,24) for y0 in(200,880)];bola(c,960,540,46,HI,1,50);rot(c,"¿enfriar con láser?",960,950,A(0,.4),70,AM)
    elif n==1:
        c=fondo(m,t,(90,70,60),(30,24,28),0,AM);forma(c,[(-10,960),(1930,960),(1930,700),(-10,700)],(190,140,90),(140,96,60));[linea(c,-10,740+i*50,1930,740+i*50,(120,82,52),.5,3) for i in range(5)];u=(t-T[1]);D=max(1,q(2)-q(1));k=min(1,u/D);x=150+800*(1-(1-k)**2.2);bx=x;c.save();c.translate(bx,720);c.rotate((bx/110)*57.3);circ(c,0,0,115,(50,60,130));circ(c,-20,-20,95,(74,86,170),.8);[circ(c,a_,b_,13,(16,18,40)) for a_,b_ in((30,-50),(62,-40),(44,-14))];c.restore();N=1 if k<.5 else 16;[(lambda v:circ(c,(1800-(1800-bx-115)*v) if v<.7 else bx+115+(v-.7)*900,680+((i*37)%80)-40-(max(0,v-.7)*900 if v>.7 else 0),17,BL,1 if v<.95 else 0))((t*1.1+i*.62)%1) for i in range(N)];rot(c,"una, nada" if k<.55 else "miles la frenan",960,220,1,66,CO if k<.55 else VE)
    elif n==2:
        c=fondo(m,t,(70,30,60),(16,10,26),0,CO);u=(t-T[2])/max(1,q(3)-q(2));A_=300*(1-_sm(u,.1,.8))+8;x=960+A_*math.sin(t*3.2);y=500+A_*.5*math.sin(t*4.1);[foton(c,(1900-((t*600+i*240)%900)) if s>0 else (20+((t*600+i*240)%900)),500+(i%3-1)*70,90,0 if s<0 else 180,CO,.9,9,30,5) for s in(-1,1) for i in range(4)];bola(c,x,y,44,cal(A_/308),1,40);rot(c,"frenar = enfriar",960,900,A(2,.6),68,CI)
    elif n==3:
        c=fondo(m,t,(80,64,60),(24,20,28),0,AM);relleno(c,ruta([(200,560),(220,860,480,870),(740,860,760,560)]),BL,(190,196,214),1,560,870);c.drawOval(skia.Rect.MakeLTRB(200,510,760,610),pin((90,56,38)));[bruma(c,480+(i-2)*70+80*((t*.4+i*.2)%1),480-200*((t*.4+i*.2)%1),50,BL,.5*(1-((t*.4+i*.2)%1))) for i in range(5)];k=R(3,.3,3,.95);linea(c,1060,860,1060,lerp(300,700,k),BL,0,1);poli(c,[(1060+i*24,lerp(330,600,k)+(1-((i-14)/14)**2)*lerp(530,260,k)) for i in range(29)],BL,1,10,8);r=np.random.default_rng(4)
        for i in range(34):
            v=i/34;f=q(3,.3+.6*(1-v));out=max(0,t-f) if v>.45 else 0;x=1396+(r.random()-.5)*lerp(230,560,v)*(1-.35*k);y=840-lerp(10,430,v)*(1-.45*k)+10*math.sin(t*(2+6*v)+i);bola(c,x+out*300*(1 if i%2 else -1),y-out*420,13,cal(v),max(0,1-out*.9),8)
        rot(c,"soplar el café",480,960,A(3,.05),54,AM);rot(c,"se van los más rápidos",1396,960,A(3,.45),54,CO)
    else:c=frio_(m,t,50);dato(c,"0,000000001 °C","por encima del fondo, o menos",960,500,A(4,.15),140,CI)
def condensado(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    r=np.random.default_rng(12);P=[(960+(r.random()-.5)*1100,500+(r.random()-.5)*560,r.random()*6.28) for _ in range(40)]
    if n<=1:
        c=frio_(m,t,20);k=0 if n==0 else R(1,.1,1,.5);k2=0 if n==0 else R(1,.5,1,.85);[(bola(c,lerp(x,960,k2)+20*(1-k)*math.sin(t*3+f),lerp(y,500,k2)+20*(1-k)*math.cos(t*3+f),18,HI,1-k,14),resplandor(c,lerp(x,960,k2),lerp(y,500,k2),60+130*k,(120,200,255),.5*k*(1-.72*k2))) for x,y,f in P]
        if k2>0:resplandor(c,960,500,430,(150,215,255),.8*k2);[c.drawOval(skia.Rect.MakeLTRB(960-r_*1.5,500-r_,960+r_*1.5,500+r_),pin(BL,.55*k2*(1-r_/300),6)) for r_ in[((t*50)%70)+70*i for i in range(4)]];bola(c,960,500,70,HI,k2,70)
        rot(c,"miles... como uno solo",960,960,A(1,.65),66,AM)
    elif n==2:
        c=fondo(m,t,(40,60,80),(10,14,30),0,AM);g=q(2,.42);u=t>=g
        for f in range(5):
            y=380+f*140
            for i in range(17):x=60+i*115+(f%2)*55;d=(16*abs(math.sin(t*3.2)) if u else 6*math.sin(t*(3+(i*7+f)%5)+i));persona(c,x,y+130-d,.95,(AM if u else (CO,CI,AM,VE,VI)[(i*3+f*2)%5]),1,1. if u else 0)
        [texto(c,"bla" if not u else "",((i*337)%1800)+60,170+((i*91)%120),40,BL,.5+.5*math.sin(t*4+i)) for i in range(9)] if not u else [c.drawArc(skia.Rect.MakeLTRB(960-r_*2,900-r_,960+r_*2,900+r_),200,140,False,pin(AM,.5*(1-r_/900),12)) for r_ in[((t*300)%180)+180*i for i in range(5)]];rot(c,"una sola voz",960,170,A(2,.7),76,AM)
    elif n==3:
        c=fondo(m,t,(90,70,56),(34,24,22),0,AM);cientifico(c,440,1000,2.4,t,(90,80,80),(200,200,206),1,.4);persona_=cientifico(c,1480,1000,2.4,t,(70,90,120),(24,20,24),1,0);rot(c,"Einstein",440,380,1,52,AM);rot(c,"Bose",1480,380,1,52,CI);k=R(3,.6,3,.9);dato(c,str(int(1925+70*k)),"70 años de espera" if k>.98 else "predicho",960,470,1,150,VE if k>.98 else AM)
    else:
        c=frio_(m,t,40)
        for i,(s,co) in enumerate((("sólido",(150,160,190)),("líquido",(70,140,220)),("gas",(200,206,224)),("plasma",(230,120,220)),("condensado",CI))):
            a=A(4,.12+.05*i) if i==4 else 1;x=250+i*355;panel(c,x-155,300,310,400,a);r_=np.random.default_rng(i);texto(c,s,x,770,44,co,a,"Bold");
            if i==0:[bola(c,x-90+60*j,400+60*k_,24,co) for j in range(4) for k_ in range(4)]
            elif i==4:resplandor(c,x,490,150,HI,a);bola(c,x,490,46+4*math.sin(t*3),HI,a,50)
            else:[bola(c,x+(r_.random()-.5)*230+12*math.sin(t*(2+i)+j),(640-r_.random()*130 if i==1 else 330+330*r_.random())+12*math.cos(t*(2+i)+j),18 if i==1 else 12,co if (i<3 or j%2) else AM,1,8) for j in range(26 if i==1 else 14)]
        rot(c,"el quinto estado",960,190,A(4,.1),66,AM);rot(c,"solo donde lo fabricamos",960,930,A(4,.7),56,VE)
def sirve(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(60,60,100),(18,18,40),40,VE);persona(c,960,980,2.6,CI);rot(c,"ya lo estás usando",960,220,A(0,.55),70,VE)
    elif n==1:
        if t<q(1,.5):c=espacio(m,t);caja(c,440,240,360,640,44,(30,34,50),(16,18,30));caja(c,462,276,316,560,16,(70,130,110),(50,100,90));[linea(c,470+i*70,280,500+i*60,830,(200,220,200),.5,7) for i in range(5)];circ(c,620,530,24,CO,1,0,16);reloj(c,1320,520,230,t*7,CI,1);[bola(c,1320+70*math.cos(t*2+i*2.1),520+70*math.sin(t*2+i*2.1),14,HI,.9,20) for i in range(3)];poli(c,[(800,520),(1080,520)],AM,.8,6,8,[14,12]);rot(c,"relojes de átomos",1320,860,A(1,.2),58,AM)
        else:
            c=fondo(m,t,(50,50,80),(16,16,34),0)
            for x,b,s,co in((520,1,"se mueve: borrosa",CO),(1400,0,"quieto: nítida",VE)):caja(c,x-320,220,640,560,10,(240,240,244));caja(c,x-290,250,580,470,4,(60,90,130),(30,50,80));[persona(c,x+(j-3)*34*b,700,1.9,CI,.22 if b else (1 if j==3 else 0)) for j in range(7)];rot(c,s,x,880,1,54,co)
    elif n==2:
        c=dia_(m,t,rx=t*.4) if 0 else dia_(m,t);caja(c,-10,800,1940,60,0,(150,158,178),(100,108,130));[caja(c,((i*320-t*1500)%2240)-160,860,60,240,0,(130,138,158),(90,98,118)) for i in range(7)];[linea(c,((i*430-t*2600)%2500)-300,200+i*90,((i*430-t*2600)%2500),200+i*90,BL,.5,6) for i in range(6)];y=752+5*math.sin(t*5);relleno(c,ruta([(-10,y),(-10,y-230),(1000,y-230),(1300,y-220,1660,y-40),(1690,y,1600,y)]),BL,(176,190,216),1,y-230,y);caja(c,-10,y-90,1500,22,0,(50,110,210));[caja(c,40+i*120,y-190,80,60,14,(40,60,90)) for i in range(8)];forma(c,[(1180,y-190),(1330,y-130),(1180,y-130)],(40,60,90));resplandor(c,800,790,500,CI,.0);[linea(c,100+i*150,y+8,100+i*150,798,CI,.7,8,14) for i in range(10)];dato(c,"603 km/h","sin tocar las vías",960,220,A(2,.45),90,VE)
    elif n==3:
        c=fondo(m,t,(50,50,70),(14,14,26),0,AM);OR=(236,186,90);linea(c,960,0,960,150,(150,156,176),1,60)
        for i,w in enumerate((420,360,300,240,180)):y=150+i*150;c.drawOval(skia.Rect.MakeLTRB(960-w,y-34,960+w,y+44),pin((150,104,40)));c.drawOval(skia.Rect.MakeLTRB(960-w,y-44,960+w,y+34),pin(OR));[linea(c,960+s*w*.7,y+10,960+s*w*.6,y+130,(250,214,130),1,8) for s in(-1,-.5,0,.5,1) if i<4];i<4 and [c.drawArc(skia.Rect.MakeLTRB(960+s*w*.35-26,y+50,960+s*w*.35+26,y+112),0,300,False,pin((250,214,130),1,5)) for s in(-1,1)]
        caja(c,900,790,120,90,10,(70,80,110),(40,46,70));resplandor(c,960,835,140,CI,.7+.3*math.sin(t*4));rot(c,"más fría que el espacio",400,560,A(3,.35),50,CI);rot(c,"un poco de calor y se borra",1520,560,A(3,.65),48,CO)
    else:
        c=espacio(m,t);m.cielo(90+t*.3,8,.6,.8);m.esfera(960,1900,1250,0,rot=t*.02,T=t,L=(-.4,.6,.5));c=m.lienzo(.6);c.save();c.translate(960,380+10*math.sin(t));c.rotate(-8);caja(c,-90,-50,180,100,24,(220,226,240),(150,158,178));caja(c,-330,-20,660,36,10,(200,206,222),(140,148,168));[caja(c,s*400-90,-190+j*200,180,170,6,(60,80,150),(40,54,110)) for s in(-1,1) for j in range(2)];[linea(c,s*400,-190,s*400,180,(230,190,110),1,5) for s in(-1,1)];c.restore();rot(c,"átomos que no se caen",960,800,A(4,.45),60,CI)
def ranita(c,x,y,e,co,t=0.,a=1.,ojos=True):
    c.save();c.translate(x,y);c.scale(e,e);osc=tuple(v*.7 for v in co)
    for s in(-1,1):relleno(c,ruta([(s*70,-20),(s*190,-110,s*200,-10),(s*200,20,s*120,14),(s*70,10,s*70,-20)]),osc,osc,a,-110,20);c.drawPath(ruta([(s*60,-50),(s*110,-10,s*90,14)]),pin(co,a,20));circ(c,s*62,-190,34,co,a);circ(c,s*62,-192,22,BL if ojos else osc,a);ojos and circ(c,s*62,-190,12,(20,24,24),a);not ojos and linea(c,s*62-18,-190,s*62+18,-190,(20,40,40),a,5)
    relleno(c,ruta([(-110,0),(-150,-160,-70,-190),(0,-200,70,-190),(150,-160,110,0),(0,30,-110,0)]),co,osc,a,-190,20);c.drawPath(ruta([(-50,-120),(0,-96,50,-120)]),pin((40,60,40),a,6));c.restore()
def tardi(c,x,y,e,t,a=1.):
    c.save();c.translate(x,y);c.rotate(6*math.sin(t));c.scale(e,e);co=(214,176,140);[c.drawPath(ruta([(-130+i*84,50),(-140+i*84+10*math.sin(t*4+i),110,-120+i*84+16*math.sin(t*4+i),130)]),pin((176,136,106),a,34)) for i in range(4)];relleno(c,ruta([(-210,20),(-220,-90,-90,-110),(60,-130,160,-80),(250,-60,240,10),(220,70,60,76),(-160,84,-210,20)]),co,(150,108,84),a,-120,80);[c.drawPath(ruta([(-120+i*76,-108),(-140+i*76,-20,-120+i*76,72)]),pin((150,108,84),.7*a,6)) for i in range(4)];circ(c,236,-14,26,(120,80,66),a);circ(c,238,-14,12,(50,30,30),a);circ(c,186,-48,9,(30,24,30),a);c.restore()
def rana(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=1:
        paisaje(m,t,dia=.6,nubes=.5,monte=.8);c=m.lienzo(.4);caja(c,-10,850,1940,240,0,(236,244,252),(180,204,230));persona(c,700,1010,2.5,CO if n==0 else tuple(int(lerp(a_,b_,R(1,.1,1,.8))) for a_,b_ in zip(CO,CI)),1);[copo(c,(i*137+t*60)%1960-20,(i*211+t*150)%1100,12+6*(i%3),BL,.9,t+i,3) for i in range(24)];n==1 and (tmo(c,1300,880,600,.75-.4*R(1,.2,1,.7)),dato(c,"27 °C","corazón en peligro",1600,420,A(1,.5),76,CO))
    elif n==2:
        s=t<q(2,.8);paisaje(m,t,dia=.7 if s else 1,nubes=.4,monte=.6);c=m.lienzo(.4);caja(c,-10,820,1940,270,0,*(((236,244,252),(180,204,230)) if s else ((120,170,90),(70,110,60))));[arbol(c,x,840,2.,1) for x in(180,1740)]
        if s:ranita(c,960,900,1.7,(130,170,180),t,1,False);caja(c,640,500,640,440,60,HI,(120,190,240),.35);[copo(c,(i*137+t*60)%1960-20,(i*211+t*150)%1100,14,BL,.9,t+i,3) for i in range(20)];rot(c,"corazón: detenido",960,300,A(2,.32),62,CI);rot(c,"su propio jarabe la protege",960,1000,A(2,.6),52,AM)
        else:u=(t-q(2,.8));ranita(c,760+300*u,900-260*abs(math.sin(u*3.4)),1.4,(110,190,90),t);[circ(c,300+i*230,960+(i%2)*40,14,(CO,AM,VI)[i%3]) for i in range(7)];rot(c,"¡y se va saltando!",960,260,1,66,VE)
    else:
        c=fondo(m,t,(40,100,120),(8,26,44),40,CI);k=R(3,.42,3,.55)-R(3,.7,3,.85);tardi(c,960,560,2.1,t*(1 if k<.5 else 0)+0*t);[copo(c,960+520*math.cos(i*1.05),540+330*math.sin(i*1.05),60,HI,k,t*.2+i) for i in range(6)];caja(c,440,200,1040,700,90,HI,None,.25*max(0,k));dato(c,"casi -273 °C","",960,130,max(0,min(1,k)),70,CI);rot(c,"y siguió caminando",960,980,A(3,.88),62,VE)
def nunca(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=frio_(m,t);persona(c,700,960,2.4,CO,1,.5);linea(c,1160,200,1160,960,CI,1,12,20,[20,14]);texto(c,"0",1440,660,300,CI,1,"ExtraBold");rot(c,"¿y un pasito más?",800,190,A(0,.2),64,AM)
    elif n==1:c=fondo(m,t,(50,50,90),(14,14,34),0);parts(c,240,330,420,420,.7,t,24);parts(c,1020-60,330,420,420,.2,t,24,sem=5);flecha(c,690,540,930,540,AM,.6+.4*math.sin(t*5),24);rot(c,"calor",810,450,1,50,AM);rot(c,"algo más frío",1170,850,1,52,CI);k=A(1,.55);panel(c,1480,330,360,420,k);texto(c,"?",1660,610,220,CO,k,"ExtraBold");rot(c,"más frío que 0: nada",1570,960,k,46,CO)
    elif n==2:
        c=frio_(m,t);caja(c,-10,820,1940,270,0,(200,214,234),(120,144,184));caja(c,1640,200,300,620,0,(150,130,130),(96,84,90));[linea(c,1640,260+i*70,1930,260+i*70,(80,70,76),1,4) for i in range(9)];X0,X1=200,1600;K=7;u=R(2,.28,2,.9)*K;i=int(u);f=_sm(u-i,0,.7);p=lambda j:X1-(X1-X0)*.5**j;x=lerp(p(i),p(i+1),f);persona(c,x,850,1.6,CO);[(linea(c,p(j),880,p(j),930,CO,1 if j<=i else .2,6),texto(c,("1/2","1/4","1/8")[j-1],(p(j)+p(j-1))/2,990,44,AM,1 if j<=i else .2,"Bold") if 1<=j<=3 else None) for j in range(K)];linea(c,X0,905,X1,905,CO,.8,5);rot(c,"cada vez, la mitad",860,220,A(2,.35),64,AM)
    elif n==3:c=frio_(m,t,20);r=np.random.default_rng(5);[(resplandor(c,560+j*200,300+i*170,80,HI,.4),bola(c,560+j*200+9*math.sin(t*23+i*3+j),300+i*170+9*math.cos(t*27+i+j*5),30,HI,1,20)) for i in range(4) for j in range(5)];rot(c,"siempre queda un temblor",960,980,A(3,.5),64,AM)
    else:c=espacio(m,t);galaxia(m,960,520,520,.45,t*.12,.3,1.);c=m.lienzo(.9);rot(c,"el universo no sabe quedarse quieto",960,980,A(4,.2),64,AM)
def cierre(m,t,q):
    c=frio_(m,t,50);[copo(c,1300+(i*131)%560,(i*157+50*t)%1080,24+10*(i%3),HI,.5,t*.3+i,3) for i in range(9)];tmo(c,1600,900,640,.35*(1-R_(t,q)));cierre_comun(c,t,q,G.IDEAS,G.PROX)
def R_(t,q):return _sm(t,q(2),q(3))
def mini(m):
    c=fondo(m,3.,(50,120,190),(6,14,40),60,CI);tmo(c,1560,980,800,.06);resplandor(c,1560,960,360,CI,.7);[copo(c,1150+(i*233)%760,120+(i*317)%860,50+20*(i%3),HI,.55,i,7) for i in range(8)];return c
