from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
AZN=(170,205,255)
def nstar(c,x,y,R,t,a=1.,haz=0.,ang=24.,vel=1.6,bri=1.):
    """Estrella de neutrones; haz = intensidad de los chorros."""
    if a<=.004:return
    if haz>0:
        w=t*vel;s=math.sin(w);z=math.radians(ang)*math.cos(w);L=1700
        for d in(-1,1):
            u=(math.sin(z)*d,-math.cos(z)*d);n=(-u[1],u[0]);e=.10+.05*s*d;P=[(x+u[0]*R*.8,y+u[1]*R*.8)]+[(x+u[0]*L+n[0]*L*e*k,y+u[1]*L+n[1]*L*e*k) for k in(-1,1)];p=pin(AZN);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),L,[col((210,230,255),.8*haz*a),col((110,160,255),.25*haz*a),col((60,100,255),0)],[0,.3,1]));q_=skia.Path();q_.moveTo(*P[0]);q_.lineTo(*P[1]);q_.lineTo(*P[2]);q_.close();c.drawPath(q_,p)
    circ(c,x,y,R*1.12,AZN,.5*a*bri,glow=R*.55);p=pin(BL,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x-R*.3,y-R*.3),R*1.6,[col((255,255,255),a),col((176,208,255),a),col((70,110,210),a)]));c.drawCircle(x,y,R,p);c.save();q_=skia.Path();q_.addCircle(x,y,R);c.clipPath(q_,True);r=np.random.default_rng(3)
    for i in range(16):
        lo=(r.random()*2+t*vel/PI)%2-1;la=(r.random()-.5)*1.7;k=math.cos(lo*PI/2)
        if abs(lo)<1:circ(c,x+R*math.sin(lo*PI/2)*math.cos(la),y+R*math.sin(la),R*(.05+.10*r.random())*max(.2,k),(120,160,240),.5*a*k,glow=6)
    c.restore()
def cucharita(c,x,y,e,a=1.,lleno=1.,t=0.):
    c.save();c.translate(x,y);c.rotate(-8);c.scale(e,e);linea(c,60,0,460,-46,(206,212,228),a,20);c.drawOval(skia.Rect.MakeLTRB(-110,-40,90,52),pin((214,220,236),a));c.drawOval(skia.Rect.MakeLTRB(-98,-34,78,34),pin((120,128,150),a));[(c.drawOval(skia.Rect.MakeLTRB(-88,-52,68,24),pin((190,216,255),a*lleno,0,0)),circ(c,-10,-16,64,AZN,.55*a*lleno,glow=40),[circ(c,-70+130*u,-30+36*v,3.5,BL,a*lleno*(.5+.5*math.sin(t*6+i))) for i,(u,v) in enumerate(np.random.default_rng(1).random((26,2)))])] if lleno>0 else None;c.restore()
def montana(c,x,y,e,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);forma(c,[(-330,0),(-210,-170),(-150,-130),(0,-360),(110,-190),(170,-230),(330,0)],(128,140,170),(56,64,92),a);forma(c,[(-66,-258),(0,-360),(62,-262),(30,-272),(4,-236),(-28,-280)],BL,(214,226,244),a);forma(c,[(136,-206),(170,-230),(206,-180),(172,-190)],BL,None,a);c.restore()
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        c=espacio(m,t,60,k=.6);k=R(1,.55,1,.85);an=2.2*k*math.sin(t*1.6);c.save();c.translate(960,760);c.rotate(an);
        if t>=t1:caja(c,-640,-12,1280,24,12,AM,(170,110,50))
        c.restore();A_=math.radians(an);b=sm(t,t1,t1+.6);z=lerp(1.,0,b);X,Y=lerp(960,960-480*math.cos(A_),b),lerp(560,760-480*math.sin(A_)-60,b);cucharita(c,X,Y,lerp(1.7,.95,b),1,R(0,.55,0,.9),t)
        if t>=t1:forma(c,[(960,772),(1050,980),(870,980)],(200,206,224),(110,116,140),b);montana(c,960+470*math.cos(A_),760+470*math.sin(A_)-12,.95*R(1,.45,1,.7)+.01,A(1,.45));[rot(c,s,1430,400,A(1,w,1,w+.17,.25),70,CI) for s,w in(("¿1 kilo?",.12),("¿1 tonelada?",.24))]
        rot(c,"como una montaña entera",960,180,A(1,.68),76,AM,"ExtraBold")
    elif t<t3:
        c=espacio(m,t,120,k=.8);nstar(c,960,500,210,t,1,1,24,5);[rot(c,s,960,900,A(2,w,2,w2),58,CI) for s,w,w2 in(("del tamaño de una ciudad",.12,.42),("cientos de vueltas por segundo",.45,.72),("pesa más que el Sol",.76,1.1))]
    elif t<t4:m.cielo(90+t*.5,8,.6,.8);m.bh(24-.6*(t-t3),9,30+t*.7,t,fov=.42);c=m.lienzo(.6);rot(c,"el paso previo a un agujero negro",960,950,A(3,.3),56,AM)
    else:c=espacio(m,t,120,k=.8);nstar(c,960,460,240,t,1,1,24,3);titulo(c,t,q.f[4]-.2,"Estrellas","de neutrones",120)
CAPAS=((1.,(255,120,70),"hidrógeno"),(.80,(255,170,80),"helio"),(.62,(255,214,110),"carbono"),(.46,(180,230,160),"oxígeno"),(.31,(130,190,240),"silicio"),(.17,(190,190,204),"hierro"))
def muerte(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3;t6=q(6)-.3
    if t<q(0,.6):m.cielo(100+t*.4,8,.6,.8);k=R(0,0,0,.3);m.esfera(1100,520,340*k+2,1,T=t,luz=1.2);m.esfera(330,640,42,1,T=t);c=m.lienzo(.7);circ(c,1100,520,342*k,(90,150,255),.35);rot(c,"el Sol",330,770,A(0,.05,1),44,AM);return
    if t<t4:
        c=espacio(m,t,100,k=.6);cx,cy,R0=760,520,410;f=R(1,.0,1,.85)*6;col_=R(3,.3,3,.8)
        circ(c,cx,cy,R0+14,(255,120,70),.4,glow=60)
        for i,(r_,co,s) in enumerate(CAPAS):
            a=1 if i==0 else sm(f,i-.6,i+.2) if t<t2 else 1;rr=R0*r_*(1-.72*col_ if i==5 else 1);circ(c,cx,cy,rr,co,a);a2=a*(1-A(2,.45) if t<t3 else 0);y=220+i*120;linea(c,cx+rr*.7,cy-rr*.6,1290,y-12,co,.6*a2,3);texto(c,s,1310,y,48,co,a2,"Bold","l")
        if t2<=t<t3:
            circ(c,cx,cy,72+7*math.sin(t*5),CO,.9,6,14);b=A(2,.45);panel(c,1180,560,560,400,b,op=.94) if b>0 else None
            if b>0:fogata(c,1460,880,.7,t,1-.7*R(2,.6,2,.95),b);[circ(c,1400+i*46,800-190*(1-min(1,((t*1.3+i*.3)%1)*1.4)),22,(120,124,140),b) for i in range(3)]
        if t>=t3:
            for i in range(24):z=i*PI/12;d=((t*1.6+i*.13)%1);flecha(c,cx+(330-200*d)*math.cos(z),cy+(330-200*d)*math.sin(z),cx+(290-200*d)*math.cos(z),cy+(290-200*d)*math.sin(z),BL,.9*(1-d)*A(3,.2),7,6)
            dato(c,"70.000 km/s","el centro se desploma",1480,540,A(3,.4),92,CO)
    elif t<t5:
        k=R(4,.45,4,.8);m.cielo(100+t*.4,8,.6,.8);R_=lerp(330,16,k);m.esfera(960,500,R_,0,rot=t*.3,T=t,L=(-.5,.4,.7));c=m.lienzo(.6);circ(c,960,500,R_+8,AZN,k,glow=30);ciudad_(c,1090,t,A(4,.5),1,4,560,1360,.7);rot(c,"la Tierra, en el tamaño de una ciudad",960,200,A(4,.4),56,AM)
    else:
        s=q(5,.55);u=t-s;m.cielo(100+t*.4,8,.6,.9);
        if u<0:m.esfera(960,520,330*(1-.35*sm(t,t5,s)),1,T=t*2,luz=1.3)
        c=m.lienzo(.9)
        if u>=0:
            r=np.random.default_rng(9);k=1-math.exp(-u*.55)
            for i in range(300):z=r.random()*6.28;d=(170+700*r.random()**.6)*k;circ(c,960+d*math.cos(z)*1.2,500+d*math.sin(z)*.9,(3+20*r.random()**3)*(1+.5*k),((255,150,90),(120,190,255),(255,110,140),(255,230,180))[i%4],.6*max(.35,1-u*.05),glow=9)
            circ(c,960,500,860*k,AZN,.5*max(0,1-u*.15),12,30);nstar(c,960,500,26,t,1,.7*sm(u,1.2,2.4),24,5);velo(c,max(0,1-u*2),BL)
        circ(c,960,500,90+10*math.sin(t*4),CI,A(6,.55),5,10);rot(c,"¿y qué queda?",960,760,A(6,.6),70,CI)
def aplasta(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t1:
        c=espacio(m,t,60,k=.5);persona(c,960,1000,3.8,(60,90,150));k=R(0,.5,0,.9);r=np.random.default_rng(2);[circ(c,960+(r.random()-.5)*240,480+500*r.random(),3,CI,k,glow=6) for i in range(90)];rot(c,"casi todo vacío",960,170,A(0,.6),76,CI,"ExtraBold")
    elif t<t4:
        c=fondo(m,t,(30,60,50),(8,18,16),20,VE);k=1+.12*R(1,.4,2,1.)
        c.save();c.translate(960,560);c.scale(k,k)
        for i in range(7):f=1-i*.052;c.drawOval(skia.Rect.MakeLTRB(-820*f,-400*f,820*f,400*f),pin(((70,84,120),(54,66,98))[i%2]))
        r=np.random.default_rng(3)
        for i in range(420):z=r.random()*6.28;f=.70+.28*r.random();circ(c,820*f*math.cos(z),400*f*math.sin(z),5,((255,220,110),(255,255,255),(120,190,255),(255,120,110))[i%4],.8)
        c.drawOval(skia.Rect.MakeLTRB(-540,-250,540,250),pin((52,136,72)));[c.drawRect(skia.Rect.MakeXYWH(-430+i*145,-170,72,340),pin((62,152,82))) for i in range(6)];c.drawRect(skia.Rect.MakeLTRB(-430,-170,430,170),pin(BL,.8,5));linea(c,0,-170,0,170,BL,.8,5);circ(c,0,0,56,BL,.8,5);bola(c,0,0,13,CO,1,20);c.restore()
        a=A(1,.55,2,.2);flecha(c,1160,370,985,540,CO,a,8);rot(c,"núcleo: una canica",1300,340,a,50,CO)
        e=A(2,.0)
        for i in range(5):w=t*(1.7+.2*i)+i*1.26;circ(c,960+735*k*math.cos(w),560+355*k*math.sin(w),15,CI,e,glow=22)
        rot(c,"electrones: en las tribunas",960,130,A(2,.08,2,.6),54,CI);rot(c,"entre medio, nada",960,760,A(2,.55,3),60,BL);b=A(3,.0);rot(c,"vacío con unas pocas canicas",960,130,b,58,AM)
    elif t<t6:
        k=R(4,.12,4,.5);z=R(4,.5,4,.85);n=R(5,.1,5,.7);c=espacio(m,t,60,k=.5);R_=lerp(430,60,k);r=np.random.default_rng(4)
        if n<.02:
            circ(c,960,520,R_,CI,.5*(1-z),4,8,(14,12));[bola(c,960+R_*math.cos(t*(2+i*.2)+i*2.1)*(1-z),520+R_*math.sin(t*(2+i*.2)+i*2.1)*(1-z),15,CI,1-z*.95,14) for i in range(6)];nucleo(c,960,520,24,int(6*(1-z)),12-int(6*(1-z)),1,2,t,3*z);[flecha(c,960+(R_+190)*math.cos(g),520+(R_+190)*math.sin(g),960+(R_+70)*math.cos(g),520+(R_+70)*math.sin(g),CO,A(4,.08,5),16) for g in np.linspace(0,2*PI,9)[:-1]];rot(c,"electrón + protón → neutrón",960,960,A(4,.5),58,CI)
        else:
            for i in range(-9,10):
                for j in range(-5,6):
                    d=math.hypot(i*1.0,j);a=sm(n,d/12,d/12+.12);x=960+i*64+(32 if j%2 else 0);y=520+j*56;bola(c,x+1.5*math.sin(t*20+i*3+j),y,33,(140,164,214),a)
            rot(c,"sin vacío: todo canicas",960,980,A(5,.4),60,AM)
    else:
        c=fondo(m,t,(70,54,90),(20,14,34),40,AM);k=R(6,.35,6,.75);r=np.random.default_rng(6)
        for i in range(260):x0,y0=r.random()*1920,150+r.random()*820;u=sm(k,r.random()*.4,.6+r.random()*.4);x,y=lerp(x0,960,u),lerp(y0,600,u);persona(c,x,y,.34*(1-.9*u),((255,190,90),CI,CO,VE,(176,130,255))[i%5],1-sm(u,.9,1))
        a=A(6,.7);c.save();c.translate(960,600);c.rotate(8);caja(c,-90,-90,180,180,18,BL,(206,212,230),a);[circ(c,-70+140*r.random(),-70+140*r.random(),2.4,(190,196,214),a) for _ in range(50)];c.restore();dato(c,"8.000.000.000","de personas en un cubito de azúcar",960,230,A(6,.62),100,AM)
def ciudad(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t2:
        c=espacio(m,t,140,k=.7);y=lerp(300,440,R(0,.0,0,.3));nstar(c,960,440,320,t,1,0,24,1.4);ciudad_(c,1090,t,1,1,8,0,1920,.75);a=A(0,.3,1);flecha(c,1000,440,1280,440,AM,a,8);flecha(c,920,440,640,440,AM,a,8);dato(c,"20 km","",960,340,a,110,AM);b=A(1,.05);dato(c,"500.000 Tierras","en una sola ciudad",960,420,b,92,AM);
        if a>0:x=640+((t*70)%640);[circ(c,x+s*17,772,14,BL,a,4) for s in(-1,1)];persona(c,x,768,.36,CI,a)
    elif t<t3:
        c=espacio(m,t,140,k=.7);caja(c,-10,880,1940,210,0,(150,190,255),(60,90,180));w=R(2,.3,2,.8);[flecha(c,300+i*330,300,300+i*330,300+480*w,CO,A(2,.2),22) for i in range(5)];dato(c,"×100.000.000.000","la gravedad de la Tierra",960,220,A(2,.15),104,CO)
    elif t<t5:
        c=espacio(m,t,140,k=.7);caja(c,-10,860,1940,230,0,(170,204,255),(60,90,180));g=q(3,.62);h=sm(t,g-.16,g)**2;y=lerp(330,850,h);
        if t<g:
            c.save();c.translate(960,y);c.rotate(14);[forma(c,[(s*52,0),(s*110,-36),(s*110,36)],CO,(170,40,50)) for s in(-1,1)];c.drawOval(skia.Rect.MakeLTRB(-62,-44,62,44),pin((255,110,120)));[linea(c,-30+i*28,-40,-44+i*28,40,BL,.8,9) for i in range(3)];c.restore();linea(c,1240,340,1240,856,GR,A(3,.05),5);rot(c,"1 metro",1400,620,A(3,.05),52,GR);rot(c,"un caramelo",960,220,A(3,.05),56,AM)
        else:
            u=t-g;k=1-math.exp(-u*1.3);r=np.random.default_rng(2);velo(c,max(0,1-u*2.4),BL)
            for i in range(150):z=r.random();x=960+(z-.5)*(200+560*k)*(1 if r.random()<.5 else .35);yy=850-(520*k*r.random());circ(c,x,yy,(30+60*r.random())*(.4+.6*k),((255,170,80),(255,110,60),(255,226,150),(120,80,80))[i%4],.5*max(.35,1-u*.09),glow=14)
            for i in range(70):z=PI+PI*r.random();circ(c,960+330*k*math.cos(z)*r.random()**.4,850-430*k+150*k*math.sin(z)*r.random(),(40+50*r.random())*k,((255,190,110),(220,110,80))[i%2],.5*max(.35,1-u*.09),glow=14)
            dato(c,"7.000.000 km/h","velocidad del golpe",960,230,A(3,.64,4,.05),92,AM);dato(c,"2 toneladas de dinamita","desde un metro",960,230,A(4,.12,4,.5),84,AM);rot(c,"desde el espacio: una bomba atómica",960,230,A(4,.55),74,CO,"ExtraBold")
    else:
        c=espacio(m,t,140,k=.7);k=1+.0*t;caja(c,-10,760,1940,330,0,(180,210,255),(60,90,180));b=A(5,.4);forma(c,[(900,762),(960,762-46*R(5,.45,5,.7)),(1030,762)],BL,(150,180,240),b);panel(c,1180,430,470,240,b);texto(c,"montaña más alta:",1415,505,40,BL,b,"Bold");texto(c,"milímetros",1415,590,64,AM,b,"ExtraBold");linea(c,1180,600,1000,720,CI,b,4)
        if t>=q(6)-.3:e=A(6,.0);velo(c,e*.96);nstar(c,960,480,330,t,e,0,24,.8);rot(c,"la bola más perfecta del universo",960,950,A(6,.2),62,CI)
def patina(c,x,y,e,ab,w,a=1.):
    """Patinadora; ab = apertura de brazos 0..1, w = ángulo de giro."""
    s=math.cos(w);c.save();c.translate(x,y);c.scale(e,e);P_=(226,176,140)
    for d in(-1,1):linea(c,d*14*s,-90,d*(18+10*ab)*s,-10,(70,60,110),a,17);linea(c,d*(18+10*ab)*s-22,2,d*(18+10*ab)*s+22,2,GR,a,5)
    for d in(-1,1):L=24+78*ab;linea(c,d*20*s,-186,d*(20+L)*s,-186-(8*ab)+40*(1-ab),P_,a,14)
    relleno(c,ruta([(-24,-200),(0,-210,24,-200),(20,-140,54,-88),(0,-70,-54,-88),(-20,-140,-24,-200)]),(230,90,150),(140,40,100),a,-210,-70);bola(c,0,-236,27,P_,a);q_=skia.Path();q_.addArc(skia.Rect.MakeLTRB(-29,-266,29,-208),180,180);c.drawPath(q_,pin((70,40,30),a));bola(c,-24*s,-256,12,(70,40,30),a);c.restore()
def giro(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3
    if t<t2:
        k=R(1,.45,1,.7);ab=1-k;c=fondo(m,t,(60,110,160),(14,30,60),50,BL);relleno(c,ruta([(0,860),(960,800,1920,860),(1920,1090),(0,1090)]),(224,240,252),(140,180,214),1,820,1080);w=t*3.2+16*max(0,t-q(1,.45))**1.5*(.6);[c.drawOval(skia.Rect.MakeLTRB(960-(70+i*50)*(.6+ab),880-(8+i*5),960+(70+i*50)*(.6+ab),880+(8+i*5)),pin(BL,.5-.09*i,4)) for i in range(4)];patina(c,960,880,2.5,ab,w);rot(c,"brazos abiertos: lento",960,180,A(0,.4,1,.42),56,CI);rot(c,"brazos pegados: ¡rapidísimo!",960,180,A(1,.55),60,AM)
    elif t<t4:
        k=R(2,.25,2,.75);c=espacio(m,t,120,k=.8);
        if t<q(3)-.3:
            R_=lerp(420,40,k);circ(c,960,500,R_+6,(255,150,90) if k<.6 else AZN,.5,glow=40);nstar(c,960,500,R_,t*(1+3*k),1,0,24,2+4*k);rot(c,"1.000.000 km",960,960,A(2,.1,2,.45),60,AM);rot(c,"20 km",960,960,A(2,.62),66,CI)
        else:
            nstar(c,700,470,170,t,1,.9,22,9);n=int(716*R(3,.1,3,.55));dato(c,f"{n}","vueltas por segundo",700,840,A(3,.05),130,AM);b=A(3,.62);panel(c,1230,240,470,560,b)
            if b>0:c.save();c.translate(1465,560);c.saveLayer(None,pin(BL,b));forma(c,[(-90,-190),(90,-190),(66,70),(-66,70)],(150,214,240),(70,130,190),.7);caja(c,-100,-214,200,28,8,(60,64,84));forma(c,[(-70,74),(70,74),(94,160),(-94,160)],(230,90,90),(150,40,50));w=t*21;linea(c,-46*math.cos(w),50,46*math.cos(w),50,GR,1,9);[circ(c,60*math.cos(w*.4+i)*.9,-40+70*math.sin(i*2.1),13,((255,120,110),(255,220,110),VE)[i%3],.9) for i in range(9)];c.restore();c.restore();texto(c,"unas 350",1465,784,42,CI,b,"ExtraBold")
    else:
        c=espacio(m,t,120,k=.8);b=R(5,.45,5,.8);
        if b<.05:nstar(c,960,500,240,t,1,0,24,10);[c.drawArc(skia.Rect.MakeLTRB(660,420,1260,580),math.degrees(t*9)+i*120,70,False,pin(CI,.8,8)) for i in range(3)];dato(c,"70.000 km por segundo","casi un cuarto de la velocidad de la luz",960,900,A(4,.2,5,.2),76,CI)
        else:
            r=np.random.default_rng(3);[bola(c,960+(240*math.sqrt(g)+700*b*h)*math.cos(z)*1.3,500+(240*math.sqrt(g)+700*b*h)*math.sin(z)*.6,12+22*h*(1-b*.4),(190,214,255),1,8) for g,h,z in zip(r.random(120),r.random(120),r.random(120)*6.28+t*2)];rot(c,"se rompería",960,960,A(5,.6),76,CO,"ExtraBold")
def visita(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t2:
        c=espacio(m,t,120,k=.8);k=R(0,.1,0,.9);nstar(c,1240,480,lerp(170,270,k),t,1,.5 if t<q(1)-.2 else 0,24,1.2);nave(c,lerp(140,420,k),640+10*math.sin(t),1.5,1,t)
        b=A(1,.35)
        if b>0:
            for s in(-1,1):P=[(1510+20,480+s*60),(1480,480+s*250),(1240,480+s*330),(900,480+s*230),(560,620)];P=[((1-u)**2*P[1][0]+2*u*(1-u)*1200+u*u*560,(1-u)**2*P[1][1]+2*u*(1-u)*(480+s*430)+u*u*620) for u in np.linspace(0,1,40)];poli(c,P,AM,.6*b,5,10);flujo(c,P,t,6,.35,BL,b,7,6)
            rot(c,"la luz se dobla: ves la parte de atrás",960,960,b,54,AM)
    elif t<t4:
        c=espacio(m,t,120,k=.8);nstar(c,1480,1240,560,t,1,0,24,.6);u=t-t2;reloj(c,560,460,190,u*6,CI,1);reloj(c,1340,460,190,u*6*.8,AM,1);rot(c,"en la Tierra",560,740,1,48,CI);rot(c,"cerca de la estrella",1340,740,1,48,AM);k=R(3,.15,3,.8);dato(c,f"{12.5*k:.0f} años","",560,250,A(3,.1),76,CI);dato(c,f"{10*k:.0f} años","",1340,250,A(3,.1),76,AM)
    elif t<t6:
        k=R(4,.3,5,.25);z=R(5,.45,5,.65);c=espacio(m,t,120,k=.6);caja(c,-10,900,1940,190,0,(176,208,255),(60,90,180));y=lerp(420,880,z);
        if z<.98:
            c.save();c.translate(960,lerp(470,800,z));c.scale(1-.72*k,1+1.1*k*(1-z));astronauta(c,0,0,1.5);c.restore();flecha(c,1180,420,1180,330,CI,A(4,.1)*(1-z),8);flecha(c,1180,560,1180,560+240*k+40,CO,A(4,.4)*(1-z),18);rot(c,"poco",1320,390,A(4,.15)*(1-z),42,CI);rot(c,"¡muchísimo!",1370,680,A(4,.45)*(1-z),50,CO)
        else:c.drawOval(skia.Rect.MakeLTRB(560,892,1360,908),pin((240,244,255)));rot(c,"más fino que un cabello",960,760,A(5,.68),60,CO)
    else:
        paisaje(m,t,monte=.8,estrellas=1);c=m.lienzo(.6);nstar(c,1340,250,13,t,1,.6,24,4);persona(c,560,1000,1.5,CI);c.save();c.translate(760,790);c.rotate(-34);caja(c,-150,-26,300,52,12,(220,226,242),(110,120,150));caja(c,140,-34,60,68,10,(90,100,140),(50,56,84));c.restore();[linea(c,760,800,760+s*80,1000,GR,1,8) for s in(-1,0,1)];rot(c,"de lejos, y con respeto",960,170,A(6,.3),62,AM)
def limite(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3
    if t<t3:
        m.cielo(100+t*.4,8,.6,.7);c=m.lienzo(.6)
        for i,(x,a,s,sub,co) in enumerate(((380,A(0,.6),"enana blanca","como el Sol",(230,240,255)),(960,A(2,.05),"estrella de neutrones","mucho más pesada",AZN),(1540,A(2,.55),"agujero negro","las más pesadas",AM))):
            panel(c,x-260,230,520,600,a,op=.86,borde=co);
            if i==0:circ(c,x,480,92,(235,242,255),a,glow=50);circ(c,x,480,92,(200,214,240),.4*a,8);m_=A(1,.35);texto(c,"tamaño de la Tierra",x,640,32,GR,m_,"SemiBold")
            elif i==1:nstar(c,x,480,46,t,a,.0,24,6);texto(c,"tamaño de una ciudad",x,640,32,GR,a,"SemiBold")
            elif a>0:
                for j in range(26):w=t*2.4+j*.24;c.drawArc(skia.Rect.MakeLTRB(x-150,480-46,x+150,480+46),math.degrees(w)%360,11,False,pin((255,190,110),a*(.3+.7*(j/26)),14))
                circ(c,x,480,70,(0,0,0),a);circ(c,x,480,74,(255,220,170),a,5,16);c.drawArc(skia.Rect.MakeLTRB(x-150,480-46,x+150,480+46),10,160,False,pin((255,206,130),a,14));texto(c,"ni la luz sale",x,640,32,GR,a,"SemiBold")
            texto(c,s,x,730,44,co,a,"ExtraBold");texto(c,sub,x,784,32,BL,a,"Bold")
    else:
        k=R(3,.2,3,.95);h=R(4,.1,4,.8);m.cielo(100+t*.4,8,.6,.8)
        if h>.55:m.bh(lerp(70,20,(h-.55)/.45),9,30+t*.7,t,fov=.42)
        c=m.lienzo(.7)
        if h<=.55:nstar(c,960,520,200*(1-h*1.75)+4,t,1,0,24,4,1+h);[flujo(c,[(960+900*math.cos(z),520+600*math.sin(z)),(960+520*math.cos(z+.5),520+400*math.sin(z+.5)),(960+190*math.cos(z+1),520+190*math.sin(z+1))],t+i*.1,5,.4,AM,k*(1-h),8,7) for i,z in enumerate(np.linspace(0,6.28,8)[:-1])]
        a=A(3,.05);caja(c,1500,250,60,600,30,(30,38,62),None,a);f=min(1,.55+.45*k);caja(c,1500,850-600*f,60,600*f,30,CO if f>.95 else AM,None,a);linea(c,1470,290,1590,290,CO,a,6);texto(c,"límite: 2 soles y algo",1450,240,36,CO,a,"Bold");rot(c,"la última parada",960,960,A(5,.15),72,AM,"ExtraBold")
def pulsar(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    per=1.337;pul=lambda x:math.exp(-(((x/per)%1-.5)/.045)**2)
    if t<t2:
        c=fondo(m,t,(70,60,80),(22,16,34),30,AM);z=R(1,.0,1,.35);caja(c,-10,820,1940,270,0,(120,84,64),(64,42,40));cientifico(c,330,1010,2.3,t,(210,90,110),(120,60,40),brazo=.35,fem=True);x0=620;caja(c,x0,380,1400,300,10,(246,240,224),(214,204,180));[linea(c,x0,380+i*50,1930,380+i*50,(180,190,210),.6,2) for i in range(1,6)];r=np.random.default_rng(1)
        P=[]
        for i in range(260):x=x0+i*5.1;v=(x+t*150);P.append((x,560-130*pul(v/200)*(1 if t>q(1)-.2 else (1 if 1050<x-0<1090 else .0))-14*math.sin(v*.13)*math.sin(v*.041)))
        poli(c,P,(180,40,50),1,4);dato(c,"1967","Jocelyn Bell",330,260,A(0,.05,2),100);circ(c,1180,500,120,AM,A(1,.05,1,.4),7,12);rot(c,"cada 1,337 segundos",1270,800,A(1,.45),60,AM)
    elif t<t3:
        c=espacio(m,t,60,k=.8);a=1;X,Y=960,520;c.save();c.translate(X,Y+10*math.sin(t*2));c.scale(1.5,1.5);c.drawOval(skia.Rect.MakeLTRB(-130,-170,130,110),pin((120,220,120)));relleno(c,ruta([(-100,30),(-60,150,0,158),(60,150,100,30)]),(120,220,120),(70,150,80));[(c.save(),c.translate(s*58,-20),c.rotate(s*-24),c.drawOval(skia.Rect.MakeLTRB(-44,-62,44,62),pin((14,20,24))),circ(c,-12,-26,12,BL,.8),c.restore()) for s in(-1,1)];poli(c,[(-26,92),(0,102),(26,92)],(40,90,50),1,6);[poli(c,[(s*50,-150),(s*80,-230)],(120,220,120),1,9) or circ(c,s*80,-236,16,AM,.5+.5*pul(t),glow=24) for s in(-1,1)];c.restore();rot(c,"LGM-1: «hombrecitos verdes»",960,960,A(2,.45),62,VE)
    elif t<t4:
        c=espacio(m,t,100,k=1);[nstar(c,x,y,20,t,A(3,w),.5*pul(t*(1+.3*i)),24,6) or circ(c,x,y,60+90*((t*(1+.3*i)/per)%1),CI,A(3,w)*(1-((t*(1+.3*i)/per)%1)),5,8) for i,(x,y,w) in enumerate(((560,380,.0),(1330,300,.1),(1050,700,.5)))];rot(c,"no eran marcianos",960,960,A(3,.65),66,AM)
    elif t<t6:
        c=espacio(m,t,120,k=.7);x,y=1080,430;w=t*2.35;nstar(c,x,y,120,t,1,1,62,2.35);iman_campo(c,x,y,120,t,.5,CI,62*math.cos(w),3,False)
        b=A(4,.62,5,.0);
        if b>0:panel(c,100,300,400,560,b,op=.9);forma(c,[(260,800),(276,470),(324,470),(340,800)],BL,(180,60,60),b);[caja(c,264-i*0,560+i*90,72,34,0,CO,None,b) for i in range(3)];circ(c,300,440,26,AM,b,glow=30);k=math.cos(t*2);forma(c,[(300,430),(300+190*k,370),(300+190*k,500)],(255,236,170),None,.5*b);texto(c,"un faro",300,850,40,BL,b,"Bold")
        e=A(5,.0);p=max(0,math.cos(w))**14;circ(c,300,560,46,(64,140,230),e);circ(c,286,548,16,(80,180,110),e);circ(c,300,560,60+70*p,AM,e*p,8,20);panel(c,120,690,560,180,e);poli(c,[(140+j*5,840-110*max(0,math.cos(w-(103-j)*.09))**14) for j in range(104)],AM,e,5,8);rot(c,"púlsar",1080,960,A(5,.5),84,CI,"ExtraBold")
    else:
        c=fondo(m,t,(80,60,70),(24,16,30),50,AM);k=A(6,.35);cientifico(c,680,1000,2.6,t,(210,90,110),(120,60,40),brazo=.2,fem=True);circ(c,1240,430,150,(255,206,90),1,glow=40);circ(c,1240,430,120,(214,160,50));texto(c,"NOBEL",1240,446,54,(110,70,10),1,"ExtraBold",sombra=False);x=lerp(1240,1240,k);linea(c,1100,290,1380,570,CO,k*(1-A(6,.72)),20,8);rot(c,"no fue incluida",1240,690,A(6,.4,6,.7),52,CO);rot(c,"Jocelyn Bell Burnell",1240,690,A(6,.75),58,AM,"ExtraBold")
def dentro(m,t,q):
    A,R=fases(t,q);c=espacio(m,t,150,k=.6);cx,cy,R_=640,540,400
    L=((1.,(176,208,255),(120,160,230)),(.93,(120,150,230),(90,110,200)),(.84,(110,90,220),(70,60,170)),(.36,(255,140,120),(150,40,90)));act=0 if t<q(1)-.2 else 1 if t<q(2)-.2 else 2 if t<q(3)-.2 else 3
    circ(c,cx,cy,R_+12,AZN,.5,glow=50)
    for i,(f,A_,B_) in enumerate(L):
        r=R_*f;p=pin(A_);p.setShader(skia.GradientShader.MakeRadial(skia.Point(cx,cy),r,[col(B_),col(A_)]));c.drawCircle(cx,cy,r,p)
        if i==act:circ(c,cx,cy,r-6,BL,.5+.4*math.sin(t*4),6,12)
    for i in range(9):z=i*.698+t*.5;P=[(cx+(150+i%3*45)*math.cos(z+j*.05),cy+(150+i%3*45)*math.sin(z+j*.05)) for j in range(16)];poli(c,P,(190,180,255),.5,5)
    texto(c,"?",cx,cy+44,130,BL,.6+.4*math.sin(t*3),"ExtraBold");b=A(0,.0);X=1440;panel(c,1130,190,620,640,b);a=A(0,.35,1)
    [linea(c,1190+i*62,300+j*62,1190+i*62+500*(i==0),300+j*62,(200,220,255),a*.0,3) for i in range(1) for j in range(8)];[(bola(c,1210+i*76+(38 if j%2 else 0),330+j*66,24,(190,214,255),a)) for i in range(7) for j in range(6) if not(i==6 and j%2)];texto(c,"corteza: ×10.000 millones",X,770,36,CI,a,"ExtraBold");texto(c,"más dura que el acero",X,806,28,BL,a,"Bold")
    e=A(1,.05,2)
    if e>0:
        [bola(c,1210+i*92,300+20*math.sin(t+i),28,(255,220,150),e*A(1,.55)) for i in range(6)];[poli(c,[(1170+j*27,560+k*24+10*math.sin(j*.5+t*2+k)) for j in range(21)],(255,226,160),e*A(1,.5),12) for k in range(-3,0)];[forma(c,[(1180,630+k*28),(1660,610+k*28),(1690,624+k*28),(1210,644+k*28)],(255,206,130),(220,150,80),e*A(1,.52)) for k in range(3)];[texto(c,s,X,y,30,BL,e*A(1,.5),"Bold") for s,y in(("ñoquis",380),("espaguetis",590),("lasañas",735))];texto(c,"pasta nuclear",X,800,42,AM,e,"ExtraBold")
    f=A(2,.05,3)
    if f>0:[c.drawOval(skia.Rect.MakeLTRB(X-60-i*36,440-(20+i*13),X+60+i*36,440+(20+i*13)),pin((170,160,255),f*.7,6)) for i in range(5)];[circ(c,X+(80+i*30)*math.cos(t*(4-.3*i)+i),440+(28+i*10)*math.sin(t*(4-.3*i)+i),9,BL,f,glow=12) for i in range(5)];linea(c,X,440,X+90,230,GR,f*(1-R(2,.55,2,.7)),16);texto(c,"sin rozamiento:",X,680,40,BL,f,"Bold");texto(c,"gira para siempre",X,740,46,CI,f*A(2,.6),"ExtraBold")
    g=A(3,.0)
    if g>0:r=np.random.default_rng(4);[bola(c,X+210*(r.random()-.5)*2+14*math.sin(t*(3+i%4)+i),460+170*(r.random()-.5)*2+14*math.cos(t*(2.5+i%3)+i),16,((255,90,90),(90,220,120),(100,150,255))[i%3],g*A(4,.1),8) for i in range(46)];texto(c,"¿?",X,500,190,CO,g*(1-A(4,.1)),"ExtraBold");texto(c,"¿sopa de quarks?",X,750,46,CO,g*A(4,.4),"ExtraBold")
def iman(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t1:c=espacio(m,t,120,k=.7);iman_campo(c,960,520,120,t,1,VI,16*math.sin(t*.5),6);nstar(c,960,520,120,t,1,0,24,1);rot(c,"magnetar",960,960,A(0,.4),88,VI,"ExtraBold")
    elif t<t2:
        m.cielo(120+t*.4,8,.6,.7);m.esfera(230,540,170,0,rot=t*.05,T=t,L=(-.3,.3,.9));m.esfera(1720,540,56,3,L=(-.3,.3,.9));c=m.lienzo(.6);iman_campo(c,980,540,60,t,A(1,.1),VI,0,8);nstar(c,980,540,34,t,1,0,24,2);k=R(1,.5,1,.8);a=A(1,.35)
        for i in range(3):c.save();c.translate(230+i*30,300-i*40);c.rotate(-12+i*8);caja(c,-90,-56,180,112,14,((90,150,255),(255,180,90),VE)[i],(40,60,130),a);caja(c,-90,-34,180,24,0,(20,22,34),None,a*(1-.8*k));texto(c,"????" if k>.5 else "1234",0,36,26,BL,a,"Bold",sombra=False);c.restore()
        rot(c,"tarjetas borradas en todo el planeta",960,930,A(1,.55),56,CO)
    elif t<t3:
        c=espacio(m,t,120,k=.6);k=R(2,.25,2,.7);iman_campo(c,300,520,150,t,.6,VI,0,5);nstar(c,300,520,120,t,1,0,24,1);c.save();c.translate(1230,500);c.scale(1-.82*k,1+1.0*k);atomo(c,0,0,240,t);c.restore();rot(c,"los átomos se estiran como agujas",1230,960,A(2,.3),50,VI)
    elif t<t5:
        g=q(3,.35);u=t-g;m.cielo(120+t*.4,8,.6,.8);
        if t>=q(4)-.3:m.esfera(1320,560,250,0,rot=t*.05,T=t,L=(-1,.1,.3))
        c=m.lienzo(.8);x,y=(960,440) if t<q(4)-.3 else (170,300);nstar(c,x,y,90 if x==960 else 14,t,1,0,24,3)
        if x==960:
            if u>0:k=1-math.exp(-u*1.2);circ(c,x,y,1200*k,BL,max(0,.8-u*.3),glow=80);[circ(c,x,y,(200+i*190)*k*1.4,VI,max(0,.9-u*.16),8,16) for i in range(4)];velo(c,max(0,1-u*2),BL)
            dato(c,"100.000 años de Sol","en una décima de segundo",960,850,A(3,.55),84,AM)
        else:k=((t-q(4))*.45)%1;[linea(c,x,y,1320,560+s*250,VI,.35,3) for s in(-1,1)];[circ(c,x,y,180+1000*((t*.35+i/4)%1),VI,.6*(1-((t*.35+i/4)%1)),5,10) for i in range(4)];circ(c,1320,560,268,(190,150,255),A(4,.35)*(.5+.4*math.sin(t*6)),12,24);rot(c,"llegó hasta nuestra atmósfera",960,960,A(4,.4),56,VI)
    else:m.cielo(100+t*.4,8,.6,1);m.esfera(960,520,260,0,rot=t*.06,T=t,L=(-.5,.4,.7));c=m.lienzo(.5);rot(c,"cerca no hay ninguno",960,930,A(5,.2),66,VE)
def anillo(c,x,y,e,t,a=1.):
    c.drawOval(skia.Rect.MakeLTRB(x-150*e,y-150*e,x+150*e,y+150*e),pin((255,206,90),a,34*e));c.drawOval(skia.Rect.MakeLTRB(x-160*e,y-160*e,x+160*e,y+160*e),pin((255,240,180),.7*a,6*e));c.drawOval(skia.Rect.MakeLTRB(x-134*e,y-134*e,x+134*e,y+134*e),pin((170,110,30),.8*a,6*e))
    for i in range(3):z=t*.8+i*2.1;X,Y=x+150*e*math.cos(z),y+150*e*math.sin(z);k=.5+.5*math.sin(t*4+i*2);[linea(c,X-26*k*e*math.cos(g),Y-26*k*e*math.sin(g),X+26*k*e*math.cos(g),Y+26*k*e*math.sin(g),BL,a*k,4,10) for g in(0,PI/2)]
def oro(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(100,70,40),(30,18,24),60,AM);anillo(c,960,500,1.5,t);rot(c,"¿de dónde salió este oro?",960,840,A(0,.35),62,AM)
    elif t<t2:
        g=q(1,.97);k=sm(t,t1,g);d=lerp(330,46,k**1.6);w=(t-t1)*(1.4)+9*k**3;c=espacio(m,t,120,k=.8)
        for i in range(4):circ(c,960,500,100+900*((t*.4+i/4)%1),VI,.35*(1-((t*.4+i/4)%1)),4,8)
        for s in(-1,1):P=[(960+s*lerp(330,d,1)*(1+j*.004)*math.cos(w-j*.05),500+s*d*(1+j*.004)*.6*math.sin(w-j*.05)) for j in range(26)];poli(c,P,AZN,.4,10,12);nstar(c,960+s*d*math.cos(w),500+s*d*.6*math.sin(w),46,t,1,0,24,3)
        dato(c,"2017","un choque visto en directo",960,900,A(1,.05),88,AM)
    elif t<t3 or t4<=t<t5:
        u=(t-t2) if t<t3 else 4+(t-t4)*.4;c=espacio(m,t,120,k=.8);r=np.random.default_rng(5);k=1-math.exp(-u*.6)
        for i in range(330):z=r.random()*6.28;d=(80+860*r.random()**.7)*k;circ(c,960+d*math.cos(z)*1.15,500+d*math.sin(z)*.85,3+9*r.random()**2,((255,206,90),(255,236,160),(255,170,60))[i%3],(.5+.5*math.sin(t*5+i))*.9,glow=10)
        circ(c,960,500,70*(1-.5*k),BL,1,glow=60);velo(c,max(0,1-u*2),BL)
        if t<t3:dato(c,"oro puro","varias veces la masa de la Tierra",960,860,A(2,.3),100,AM)
        else:b=A(4,.35);circ(c,1560,800,60*b,(64,140,230),b);circ(c,1545,785,20,(80,180,110),b);[circ(c,1560+40*math.cos(i*1.1),800+40*math.sin(i*1.9),6,(255,206,90),b,glow=8) for i in range(9)];rot(c,"llegó antes de que existiera el Sol",960,190,A(4,.3),58,AM)
    elif t<t4:
        c=fondo(m,t,(60,50,70),(16,12,26),40,AM)
        for i,(s,w) in enumerate((("volcán",.05),("fábrica",.2),("el Sol",.35))):
            a=A(3,w);x=420+i*540;panel(c,x-220,280,440,430,a);X=(lambda c,i=i:None)
            if i==0:forma(c,[(x-150,600),(x-40,420),(x+40,420),(x+150,600)],(120,90,90),(60,44,54),a);[circ(c,x+24*math.sin(t*2+j),400-j*22,20+j*4,(200,120,90),a*.5) for j in range(4)]
            elif i==1:caja(c,x-140,480,280,120,6,(150,130,130),(90,76,84),a);[caja(c,x-110+j*90,370,44,116,4,(170,90,80),(110,50,50),a) for j in range(2)];[circ(c,x-88+j*90+10*math.sin(t+k),350-k*24,16+k*5,GR,a*.4) for j in range(2) for k in range(3)]
            else:circ(c,x,490,92,(255,190,80),a,glow=40)
            texto(c,s,x,676,42,BL,a,"Bold");b=A(3,w+.12);linea(c,x-120,360,x+120,600,CO,b,16,8);linea(c,x+120,360,x-120,600,CO,b,16,8)
        rot(c,"nadie más puede fabricarlo",960,900,A(3,.6),60,AM)
    else:
        c=fondo(m,t,(90,60,60),(26,14,26),60,AM);k=R(5,.4,5,.85);anillo(c,960,480,1.5,t);[nstar(c,960+s*92*math.cos(t*1.2),480+s*50*math.sin(t*1.2),26,t,k,0,24,3) for s in(-1,1)];rot(c,"dos estrellas que se encontraron",960,930,A(5,.5),62,AM,"ExtraBold")
def cierre(m,t,q):c=espacio(m,t,120,k=.9);nstar(c,1430,430,150,t,1,.8,24,1.5);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    c=espacio(m,3,120,k=.5,bloom=.8);cucharita(c,1190,400,2.0,1,1,1);montana(c,1400,1040,1.35);return c
# --- escena extra
def mapa12(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t1:c=espacio(m,t,120,k=.8);nstar(c,1150,420,90,t,1,1,50,1.6);nave(c,480,680+10*math.sin(t),1.2,1,t);rot(c,"un faro dice dónde estás",960,960,A(0,.5),58,AM)
    elif t<t3:
        k=R(1,.1,1,.9);c=espacio(m,t,120,k=.7)
        if t<q(2)-.3:nave(c,lerp(300,1100,k),lerp(700,460,k),1.8,1,t);rot(c,"¿y si alguien las encuentra?",960,930,A(1,.6),58,CI)
        else:
            caja(c,300,150,1320,740,30,(226,184,96),(160,116,50));r=np.random.default_rng(12);x,y=900,520
            for i in range(14):
                z=i*2*PI/14+.2*r.random();L=230+240*r.random();k=R(2,.15+i*.03,2,.25+i*.03);X,Y=x+L*1.25*math.cos(z)*k,y+L*.68*math.sin(z)*k;linea(c,x,y,X,Y,(70,44,14),1 if k>0 else 0,6);n=3+i%4
                [linea(c,x+(X-x)*u-9*math.sin(z),y+(Y-y)*u+9*math.cos(z),x+(X-x)*u+9*math.sin(z),y+(Y-y)*u-9*math.cos(z),(70,44,14),k if k>.95 else 0,5) for u in np.linspace(.6,.92,n)];circ(c,X,Y,9+5*math.sin(t*(3+i%5)*1.5),(255,250,220),k if k>.95 else 0,glow=16)
            circ(c,x,y,15,CO,1,glow=20);rot(c,"14 púlsares",1420,230,A(2,.25),50,AM);rot(c,"nuestra casa",900,960,A(2,.8),58,CO)
    elif t<t4:
        c=fondo(m,t,(90,70,110),(24,18,40),60,AM);ciudad_(c,960,t,.7,1,3,0,1920,.8);caja(c,-10,950,1940,140,0,(70,72,90),(40,40,54));caja(c,440,560,24,400,6,GR);caja(c,390,330,124,250,24,(40,44,60));on=(t*1.6)%1<.5;[circ(c,452,375+i*78,30,co,1 if (on and i==1) else .2,glow=26 if (on and i==1) else 0) for i,co in enumerate((CO,AM,VE))];caja(c,1290,540,440,420,12,(214,150,96),(150,90,60));caja(c,1270,540,480,76,10,CO);texto(c,"PANADERÍA",1510,594,48,BL,1,"ExtraBold");caja(c,1330,660,220,160,8,(255,230,160));caja(c,1590,680,100,280,8,(110,64,40));casa(c,900,960,1.2);flecha(c,900,470,900,610,AM,A(3,.35),14);rot(c,"aquí",900,420,A(3,.35),64,AM)
    elif t<t6:
        c=espacio(m,t,120,k=.8);nstar(c,960,500,46,t,1,.8,50,4)
        for i,(d,v,r_,co) in enumerate(((250,1.2,16,GR),(420,.7,30,(200,140,110)),(600,.5,28,(120,150,190)))):c.drawOval(skia.Rect.MakeLTRB(960-d,500-d*.38,960+d,500+d*.38),pin(BL,.25,3));bola(c,960+d*math.cos(t*v+i*2),500+d*.38*math.sin(t*v+i*2),r_,co,A(4,.2))
        dato(c,"1992","los primeros planetas lejanos",960,900,A(4,.15,5),92,AM);rot(c,"mundos de una estrella muerta",960,940,A(5,.1),58,CO)
    else:
        c=espacio(m,t,120,k=.7);x,y=960+60*math.sin(t*.4),620
        for i,(X,Y) in enumerate(((330,260),(1580,240),(1500,900),(360,860))):f=.5+.5*math.cos(t*(4+i*1.3));circ(c,X,Y,24+10*f,AZN,.5+.5*f,glow=40);linea(c,X,Y,x,y,CI,A(6,.1+.05*i)*(.3+.6*f),5,6)
        nave(c,x,y,1.4,1,t);rot(c,"GPS para la galaxia",960,150,A(6,.6),70,AM,"ExtraBold")
