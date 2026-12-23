from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
LG=(-.35,.25,.9)
def luna(m,x,y,R,rot=0.,L=LG,**k):m.esfera(x,y,R,3,rot=rot,tilt=.0,L=L,**k)
def lunita(c,x,y,R,ang,sol=None,a=1.):
    """Luna vista desde arriba: media cara clara marcada (la que mira a la Tierra según ang)."""
    if a<=.004:return
    bola(c,x,y,R,(196,200,212),a);c.save();c.translate(x,y);c.rotate(math.degrees(ang));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(-R,-R,R,R),-90,180);c.drawPath(p,pin(AM,.62*a));circ(c,R*.45,-R*.28,R*.09,(60,40,20),a);circ(c,R*.45,R*.28,R*.09,(60,40,20),a);c.restore()
def tierra2(c,x,y,R,a=1.):
    bola(c,x,y,R,(64,140,230),a,16);circ(c,x-R*.25,y-R*.15,R*.3,(80,180,110),a*.8);circ(c,x+R*.35,y+R*.3,R*.22,(80,180,110),a*.8)
def gancho(m,t,q):
    if t<q(3)-.3:
        paisaje(m,t,mar=1,monte=0,hor=.3,estrellas=.8);luna(m,960,390,lerp(230,265,sm(t,0,q(3))));c=m.lienzo(.45)
        for i,(x,s,co) in enumerate(((330,"hace 2.000 años",AM),(960,"",VE),(1590,"tus nietos",CI))):
            pass
        a=ap(t,q(0,.7),q(1));texto(c,"Cleopatra, hace 2.000 años",960,830,50,AM,a,"Bold");a=ap(t,q(1,.05),q(1,.5));texto(c,"dinosaurios, hace 100 millones",960,830,50,VE,a,"Bold");a=ap(t,q(1,.55),q(2));texto(c,"tus nietos",960,830,50,CI,a,"Bold")
        dino(c,960,1040,1.1,ap(t,q(1,.0),q(1,.55)));texto(c,"misma cara",960,830,60,BL,ap(t,q(2,.3),q(3)-.4),"ExtraBold")
    else:
        m.cielo(40+t*.4,8,.6,.8);w=sm(t,q(4,.05),q(4,.4));u=t-q(3);luna(m,960,470,300,rot=lerp(.10*math.sin(u*2.2),0,w)+0);c=m.lienzo(.45);subir(c,"¿Acaso no gira?",960,890,t,q(3,.2),q(4),z=70,p="Bold");subir(c,"Sí. Pero con truco.",960,890,t,q(4,.05),q(5),z=70,p="Bold",co=AM);titulo(c,t,q.f[5]-.2,"¿Por qué la Luna siempre","muestra la misma cara?",92)
def dino(c,x,y,e,a):
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);p=skia.Path();p.moveTo(-330,-70);p.cubicTo(-220,-95,-170,-170,-60,-185);p.cubicTo(30,-195,90,-170,130,-190);p.cubicTo(190,-230,190,-330,240,-372);p.cubicTo(262,-392,320,-386,330,-364);p.cubicTo(330,-350,290,-346,270,-340);p.cubicTo(256,-260,250,-170,170,-100);p.lineTo(170,0);p.lineTo(120,0);p.lineTo(112,-72);p.lineTo(-50,-72);p.lineTo(-60,0);p.lineTo(-112,0);p.lineTo(-118,-86);p.cubicTo(-180,-66,-250,-60,-330,-70);p.close();c.drawPath(p,pin((20,30,44),a));c.drawPath(p,pin((90,130,150),a*.8,3));c.restore()
def giro(m,t,q):
    t4=q(4)-.35
    if t<t4:
        m.cielo(0,0,.6,0.);c=m.lienzo(0);velo(c,1,(16,24,48));x0,x1,y0,y1=460,1460,110,990;P=[((x0,y0,x1,y0+26),CO,"norte"),((x1-26,y0,x1,y1),AM,"este"),((x0,y1-26,x1,y1),VE,"sur"),((x0,y0,x0+26,y1),CI,"oeste")]
        k=0 if t<q(1,.1) else sm(t,q(1,.1),q(2,.9));cx,cy=960,550;c.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),pin((44,56,92)));[c.drawLine(x0,y0+i*80,x1,y0+i*80,pin((34,44,76),1,2)) for i in range(1,11)]
        z=2*pi*k+pi/2;px,py=cx+290*math.cos(z),cy+290*math.sin(z);esp={0:2,1:3,2:0,3:1}[int(((math.degrees(z)-90+45)%360)//90)]
        for i,(r,co,n) in enumerate(P):
            v=(math.exp(-(((t-q(2,.9))*1.6-[2,3,0,1][i])%4-.5)**2*6) if k>=1 else 0);c.drawRect(skia.Rect.MakeLTRB(*r),pin(co,1 if (i==esp and 0<k<1) else .55+.45*v));c.drawRect(skia.Rect.MakeLTRB(*r),pin(co,.8*v,blur=16)) if v>.02 else None
        circ(c,cx,cy,290,BL,.3,3,dash=(10,12));caja(c,cx-44,cy-44,88,88,12,(170,116,76),(120,80,52));caja(c,cx-44,cy-58,88,18,8,(130,86,56))
        
        if k<=0:u=(t*.8)%1;circ(c,px,py,50+50*u,CI,.7*(1-u),4);[linea(c,px,py-90-60*j-40*((t*1.2)%1)*0,px,py-120-60*j,(226,176,140),.35+.35*math.sin(t*5-j*1.4),6) for j in range(2)]
        c.save();c.translate(px,py);c.rotate(math.degrees(z)+180);c.scale(1+.035*math.sin(t*3),1+.035*math.sin(t*3));c.drawOval(skia.Rect.MakeLTRB(-30,-62,30,62),pin(CI));bola(c,0,0,38,(120,84,60));c.drawPath(skia.Path().moveTo(34,-14).lineTo(56,0).lineTo(34,14).close(),pin((226,176,140)));c.restore()
        flecha(c,px-46*0+(px-cx)*.2,py+(py-cy)*.2,px+(px-cx)*.42,py+(py-cy)*.42,(P[esp][1]),(1 if 0<k<1 else 0)*.9,8);texto(c,"tu espalda",px+(px-cx)*.33+(170 if abs(px-cx)<150 else 0),py+(py-cy)*.33+(10 if abs(px-cx)<150 else -40),30,BL,1 if .02<k<.98 else 0,"Bold")
        capitulo(c,1,"Gira, pero con truco",t);subir(c,"tú también giraste: 1 vuelta",960,1048,t,q(3,.35),t4,z=62,p="ExtraBold",co=AM);return
    m.cielo(90+t*.2,6,.6,.6);t6=q(6)-.3
    if t<t6 and t>=q(5)-.3:
        c=m.lienzo(.4);w=(t-q(5))*.75;cx,cy=640,540;circ(c,cx,cy,330,BL,.3,3,dash=(10,12));tierra2(c,cx,cy,86);lunita(c,cx+330*math.cos(w),cy+330*math.sin(w),58,pi);texto(c,"si no girara",cx,120,50,CO,1,"ExtraBold");texto(c,"lo que verías",1430,190,42,BL,1,"Bold");u=w-0
        # desde la Tierra: se ve la mitad pintada según el ángulo
        bola(c,1430,520,230,(196,200,212));cl=skia.Path();cl.addCircle(1430,520,230);c.save();c.clipPath(cl,True);fr=math.cos(w);x=1430+460*(math.sin(w)*.5);p=skia.Path();s=math.sin(w)
        d=math.sin(w);k=math.cos(w)
        # borde de la cara marcada: medio disco + elipse
        lado=1 if d>=0 else -1;p.addArc(skia.Rect.MakeLTRB(1200,290,1660,750),-90,180*lado);c.drawPath(p,pin(AM,.62));e=skia.Rect.MakeLTRB(1430-230*abs(k),290,1430+230*abs(k),750)
        c.drawOval(e,pin((215,196,150) if k>0 else (190,194,206),1));c.restore();texto(c,"todos los lados, en un mes",1430,850,42,BL,1,"Bold");return
    c=m.lienzo(.4);w=(t-t4)*.62;cx,cy=960,560;R=360;circ(c,cx,cy,R,BL,.3,3,dash=(10,12));tierra2(c,cx,cy,96);lunita(c,cx+R*math.cos(w),cy+R*math.sin(w),66,w+pi);k=((w%(2*pi))/(2*pi))
    x,y=cx+R*math.cos(w),cy+R*math.sin(w);linea(c,cx+100*math.cos(w),cy+100*math.sin(w),x-70*math.cos(w),y-70*math.sin(w),AM,.6,3,dash=(8,8))
    a=ap(t,q(4,.25),q(5)-.3);texto(c,"una vuelta a la Tierra",330,480,36,BL,a,"Bold");texto(c,"27 días",330,560,76,CI,a,"ExtraBold");a=ap(t,q(4,.7),q(5)-.3);texto(c,"una vuelta sobre sí misma",1590,480,36,BL,a,"Bold");texto(c,"27 días",1590,560,76,AM,a,"ExtraBold")
    subir(c,"la cara marcada siempre nos mira",960,110,t,q(6,.1),q(7),z=54,p="Bold",co=AM);subir(c,"¿Casualidad? Para nada",960,110,t,q(7,.0),q.d-.2,z=54,p="Bold")
def elip(c,x,y,a,b,r,co,al=1.,w=0):
    c.save();c.translate(x,y);c.rotate(math.degrees(r));c.drawOval(skia.Rect.MakeLTRB(-a,-b,a,b),pin(co,al,w));c.restore()
def freno(m,t,q):
    t2=q(2)-.35;t7=q(7)-.35
    if t<t2:
        k=sm(t,q(1),q(1,.6));m.cielo(130+t*.3,8,.6,.8)
        if t<q(1)-.2:luna(m,1300,500,200,rot=t*.35);m.esfera(480,560,260,0,rot=t*.12,T=t,L=(-.6,.4,.7));c=m.lienzo(.5);capitulo(c,2,"La gravedad como freno",t);c.drawArc(skia.Rect.MakeLTRB(1050,250,1550,750),200,110,False,pin(AM,.9,8,6));texto(c,"giraba más rápido",1300,830,46,AM,sm(t,q(0,.6),q(0,.8)),"Bold");return
        paisaje(m,t,monte=.8,estrellas=.8,ocaso=.0);luna(m,1000,400,lerp(40,330,k));c=m.lienzo(.45);r=np.random.default_rng(4)
        for i in range(9):x=100+i*220;forma(c,[(x-120,1080),(x-30,940-60*r.random()),(x+20,960),(x+130,1080)],(70,34,28),(28,12,12));circ(c,x-10,960,10,(255,120,50),.5+.4*math.sin(t*3+i),glow=26)
        circ(c,1650,240,40,BL,ap(t,q(1,.35),t2),3,dash=(6,6));texto(c,"tamaño actual",1650,330,30,BL,ap(t,q(1,.35),t2),"Medium");texto(c,"Recreación ilustrativa",1700,1040,24,BL,.8,"Medium");return
    if t<t7:
        m.cielo(170+t*.2,6,.6,.5);c=m.lienzo(.4);tx,ty,lx,ly=330,540,1300,540;tierra2(c,tx,ty,170);es=sm(t,q(2,.6),q(2,.9))
        t3=q(3,.4);lento=sm(t,q(4),q(5,.9));ad=.55*sm(t,q(3,.4),q(3,.8))*(1-lento);A=230+46*es;B=230-26*es
        # superficie que gira (cráteres) y bulto adelantado
        elip(c,lx,ly,A,B,-ad,(150,154,170));elip(c,lx,ly,A,B,-ad,BL,.9,4)
        g=.0;vr=lambda u:1.6*(1-sm(u,q(4),q(5,.9)));n=60;g=sum(vr(t2+(t-t2)*(i+.5)/n) for i in range(n))*(t-t2)/n
        for i in range(9):z=g*1.+i*.698+.3;rr=.62 if i%2 else .34;circ(c,lx+A*rr*math.cos(z)*.96,ly-B*rr*math.sin(z),24 if i%2 else 34,(112,116,134),.9)
        a=ap(t,q(2,.1),q(3));flecha(c,lx-A-20,ly,lx-A-190,ly,CI,a,18);flecha(c,lx+A+20-0,ly+0,lx+A-50,ly,CI,a*.8,8);texto(c,"tira más",lx-A-110,ly-50,36,CI,a,"Bold");texto(c,"tira menos",lx+A+110,ly-40,32,CI,a,"Bold")
        px,py=lx-A*math.cos(ad),ly+0+A*math.sin(ad)
        a=ap(t,q(3,.45),q(5));texto(c,"bulto",px-30,py+90,40,AM,a,"Bold");circ(c,px,py,20,AM,a,glow=18);b=ap(t,q(4,.05),q(5,.8));flecha(c,px-15,py-10,px-120,py-70*(ad>.05),CO,b*(.6+.4*math.sin(t*5)),14)
        if vr(t)>.05:c.save();c.drawArc(skia.Rect.MakeLTRB(lx-310,ly-310,lx+310,ly+310),-60,-60*vr(t),False,pin(BL,.8,8));c.restore()
        subir(c,"la Tierra la estira un poquito",960,130,t,q(2,.6),q(3),z=50,p="Bold");subir(c,"el bulto se adelanta",960,130,t,q(3,.5),q(4),z=50,p="Bold",co=AM);subir(c,"y la Tierra tira de él: la frena",960,130,t,q(4,.05),q(5),z=50,p="Bold",co=CO);subir(c,"hasta quedar sincronizada",960,130,t,q(5,.4),q(6),z=50,p="Bold");subir(c,"Acoplamiento de marea",960,140,t,q(6,.35),t7,z=74,p="ExtraBold",co=AM);return
    m.cielo(210+t*.2,6,.6,.8);w=(t-t7)*.55;N=[("Ío",(.95,.85,.4),190,1.8,26),("Europa",(.85,.8,.72),300,1.2,23),("Ganímedes",(.6,.56,.52),420,.8,34),("Calisto",(.45,.42,.4),560,.5,31)]
    m.esfera(960,540,120,2,rot=t*.08,T=t,L=(-.5,.4,.8),A=(.9,.72,.52),B=(.6,.4,.26));P=[]
    for n,A,R,v,r in N:x,y=960+R*1.45*math.cos(w*v+R),540+R*.62*math.sin(w*v+R);P.append((n,x,y,r));m.esfera(x,y,r,2,rot=.2,T=0,L=(-.5,.4,.8),A=A,B=tuple(k*.6 for k in A))
    c=m.lienzo(.45)
    for n,_,R,_,_ in N:c.drawOval(skia.Rect.MakeLTRB(960-R*1.45,540-R*.62,960+R*1.45,540+R*.62),pin(BL,.25,2))
    for n,x,y,r in P:texto(c,n,x,y+r+38,30,BL,1,"Bold");d=math.hypot(960-x,540-y);linea(c,x+(960-x)/d*(r+6),y+(540-y)/d*(r+6),x+(960-x)/d*(r+40),y+(540-y)/d*(r+40),AM,1,6)
    subir(c,"no es una rareza: Júpiter y sus lunas",960,100,t,q(7,.05),q.d-.2,z=48,p="Bold")
def oculta(m,t,q):
    t1=q(1)-.35;t3=q(3)-.35;t5=q(5)-.35
    if t<t1:
        m.cielo(20+t*.3,6,.6,.7);luna(m,960,480,320,rot=.5,L=(.95,.15,.25));c=m.lienzo(.45);capitulo(c,3,"No hay un lado oscuro",t);k=sm(t,q(0,.75),q(0,.9));subir(c,"el lado oscuro",960,920,t,q(0,.3),t1,z=72,p="ExtraBold");linea(c,650,896,650+620*k,896,CO,1 if k>0 else 0,12);return
    if t<t3:
        m.cielo(50+t*.2,6,.6,.6);m.esfera(-120,540,330,1,T=t);c=m.lienzo(.5);tierra2(c,1450,540,120);k=sm(t,q(2,.0),q(2,.35));w=lerp(pi*.55+.25*(t-t1),pi*1.0,k) if t>q(2) else pi*.55+.25*(t-t1);w0=pi*.55+.25*(min(t,q(2))-t1);w=lerp(w0,pi,k);x,y=1450+430*math.cos(w),540-330*math.sin(w);circ(c,1450,540,0,BL,0);c.drawOval(skia.Rect.MakeLTRB(1020,210,1880,870),pin(BL,.3,3))
        bola(c,x,y,84,(214,218,228));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(x-84,y-84,x+84,y+84),-90,180);c.drawPath(p,pin((8,10,22),.86));an=math.atan2(540-y,1450-x)
        c.save();c.translate(x,y);c.rotate(math.degrees(an));c.drawArc(skia.Rect.MakeLTRB(-98,-98,98,98),-90,180,False,pin(AM,1,8));c.drawArc(skia.Rect.MakeLTRB(-98,-98,98,98),90,180,False,pin(CI,1,8));c.restore()
        for i in range(6):u=(t*.4+i/6)%1;flecha(c,260+u*520,300+i*96,360+u*520,300+i*96,AM,.6*math.sin(pi*u),6)
        texto(c,"cara visible",330,960,38,AM,1,"Bold");texto(c,"cara oculta",330,1010,38,CI,1,"Bold");subir(c,"los dos lados reciben luz",960,110,t,q(1,.5),q(2),z=54,p="Bold");subir(c,"Luna nueva: el lado oculto a pleno Sol",960,110,t,q(2,.3),t3,z=52,p="Bold",co=CI);return
    if t<t5:
        k=sm(t,q(4,.4),q(4,.65));m.cielo(100+t*.4,6,.6,.9);m.esfera(960,2330,1560,3,L=(-.5,.8,.35),rot=.6,luz=lerp(1,.16,k));m.esfera(330,240,62,1,T=t,alfa=1-k);c=m.lienzo(.5);astronauta(c,960,690,.95,saludo=.2)
        a=ap(t,q(3,.2),q(4));texto(c,"1 día lunar",960,150,52,BL,a,"Bold");barra(c,460,190,1000,44,.5,AM,a);texto(c,"2 semanas de luz",710,290,36,AM,a,"Bold");texto(c,"2 semanas de noche",1210,290,36,CI,a,"Bold")
        a=ap(t,q(4,.05),q(4,.5));texto(c,"120 °C",960,250,130,CO,a,"ExtraBold");a=ap(t,q(4,.6),t5);texto(c,"−170 °C",960,250,130,CI,a,"ExtraBold");return
    m.cielo(150+t*.3,6,.6,.7);luna(m,960,470,320,rot=.5,L=(-.4,.3,.85));c=m.lienzo(.45);subir(c,"oscuro, no",620,930,t,q(5,.55),q.d-.2,z=66,p="ExtraBold",co=GR);subir(c,"misterioso, sí",1310,930,t,q(5,.75),q.d-.2,z=66,p="ExtraBold",co=AM)
def otra(m,t,q):
    t1=q(1)-.35;t2=q(2)-.35;t5=q(5)-.35;m.cielo(200+t*.3,6,.6,.75)
    if t<t1:
        luna(m,1000,540,250,rot=.5,L=(.6,.3,.7));c=m.lienzo(.45);capitulo(c,4,"El otro lado",t);u=t/t1;x,y=lerp(300,1640,u),lerp(880,230,u)-90*math.sin(pi*u);sonda(c,x,y,1,t);f=max(0,1-abs(t-q(0,.8))*3);velo(c,.6*f,(255,255,255));texto(c,"1959",330,260,110,AM,sm(t,q(0,.1),q(0,.3)),"ExtraBold");texto(c,"Luna 3",330,320,44,BL,sm(t,q(0,.4),q(0,.6)),"Bold");return
    if t<t2:
        luna(m,960,540,330,rot=.5);c=m.lienzo(.45);r=np.random.default_rng(int(t*12));c.drawRect(skia.Rect.MakeLTRB(540,130,1380,950),pin((120,120,120),.28))
        for i in range(60):y=130+i*13.8;c.drawLine(540,y,1380,y,pin((10,10,14),.35+.25*r.random(),4))
        c.drawRect(skia.Rect.MakeLTRB(530,120,1390,960),pin(BL,.9,16));texto(c,"Recreación de una foto de la época",960,1020,28,GR,1,"Medium");return
    if t<t5:
        k=q(3)-.2;luna(m,500,540,290,rot=0.);b=sm(t,k,k+.6);luna(m,1420,540,290,rot=.5,alfa=max(.02,b));c=m.lienzo(.45);texto(c,"cara visible",500,920,46,AM,1,"Bold");texto(c,"cara oculta",1420,920,46,CI,b,"Bold")
        a=ap(t,q(2,.25),q(3));etiqueta(c,"llanuras de lava fría",430,430,800,190,t,q(2,.35),q(3),AM,42);subir(c,"cráteres sobre cráteres",1420,170,t,q(3,.35),q(4),z=46,p="Bold",co=CI)
        a=ap(t,q(4,.05),t5);velo(c,a*.55);
        if a>0:
            for x,h,n in((560,60,"corteza fina"),(1360,130,"corteza gruesa")):
                caja(c,x-250,500-h,500,h,6,(170,174,190),(120,124,142),a);caja(c,x-250,500,500,170,6,(255,120,50),(150,40,20),a);texto(c,n,x,730,42,BL,a,"Bold")
                L=140 if x<900 else 62
                for j in(-120,0,120):u=(t*.7+j*.01)%1;linea(c,x+j,500,x+j,500-L*min(1,u*1.6),(255,170,70),a,12,14)
        return
    luna(m,960,560,250,rot=.5);m.esfera(230,560,80,0,rot=t*.04,T=t,L=(-.2,.3,.9));c=m.lienzo(.5);x,y=1175,455;caja(c,x-24,y-26,48,26,4,(220,200,120),(150,130,70));linea(c,x-20,y,x-30,y+16,BL,1,4);linea(c,x+20,y,x+30,y+16,BL,1,4);circ(c,x,y-30,7,VE,.6+.4*math.sin(t*6),glow=16)
    a=ap(t,q(5,.45),q.d-.2);sonda(c,1500,190,.9,t,a);u=(t*.9)%1;linea(c,x,y-34,1490,200,VE,a*.8,4,8,dash=(14,12));linea(c,1470,185,310,520,VE,a*.8,4,8,dash=(14,12));circ(c,lerp(x,1490,min(1,u*2)) if u<.5 else lerp(1470,310,u*2-1),lerp(y-34,200,min(1,u*2)) if u<.5 else lerp(185,520,u*2-1),10,BL,a,glow=18)
    b=ap(t,q(6,.0),q.d-.2);linea(c,320,560,705,560,CO,b,6,8);marcax(c,740,560,b);texto(c,"2019",330,250,100,AM,ap(t,q(5,.02),q.d),"ExtraBold");texto(c,"Chang'e 4",330,310,42,BL,ap(t,q(5,.1),q.d),"Bold");texto(c,"satélite de enlace",1500,110,36,VE,a,"Bold");subir(c,"la Luna tapa la señal directa",960,980,t,q(6,.05),q.d-.2,z=50,p="Bold",co=CO)
def marcax(c,x,y,a):
    for s in(-1,1):linea(c,x-22,y-22*s,x+22,y+22*s,CO,a,10,8)
def sonda(c,x,y,e,t,a=1.):
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);c.rotate(8*math.sin(t*.6));caja(c,-26,-42,52,84,14,(214,218,230),(120,126,146),a);[caja(c,s*82-46,-20,92,40,3,(70,120,220),(40,70,150),a) for s in(-1,1)];linea(c,0,42,0,72,BL,a,4);circ(c,0,78,8,CO,a*(.5+.5*math.sin(t*6)),glow=14);c.restore()
def origen(m,t,q):
    t3=q(3)-.35;t4=q(4)-.35;t6=q(6)-.35;m.cielo(260+t*.3,6,.6,.7)
    if t<t3:
        ch=q(2,.05);e=t-ch;u=sm(t,q(1)-.3,ch);lava=sm(e,0,.8);m.esfera(1120,560,250,2,rot=t*.05,T=t,L=(-.6,.4,.7),A=(.75,.42,.28),B=(.35,.17,.12))
        if e<0:m.esfera(lerp(-250,800,u**1.4),lerp(120,400,u**1.4),130,2,rot=t*.08,T=t,L=(-.6,.4,.7),A=(.62,.55,.5),B=(.36,.3,.28))
        c=m.lienzo(.6);capitulo(c,5,"¿De dónde salió la Luna?",t);r=np.random.default_rng(5);circ(c,1120,560,252,(255,100,30),lava*.55,glow=70)
        texto(c,"Tierra joven",1120,880,40,BL,ap(t,q(1,.2),ch),"Bold");texto(c,"tamaño de Marte",lerp(-250,800,u**1.4)+30,lerp(120,400,u**1.4)-160,36,AM,ap(t,q(1,.55),ch),"Bold")
        if e>0:
            velo(c,.95*math.exp(-e*2.2),(255,240,210))
            for i in range(170):v=(1-math.exp(-e*(.25+.4*r.random())));z=pi+(r.random()-.42)*2.4;d=200+900*v*r.random()**.5;circ(c,1120-120+d*math.cos(z),560-90+d*math.sin(z)*.8,4+13*r.random()*(1-.4*v),(255,150+int(80*r.random()),70),.95,glow=10 if i%4==0 else 0)
        texto(c,"Recreación ilustrativa",1700,1040,24,BL,.8,"Medium")
    elif t<t4:
        k=sm(t,t3+.4,q(3,.95));r=np.random.default_rng(8);C=[];w0=(t-t3)*.7;LX,LY=960+640*math.cos(w0+.5),540+200*math.sin(w0+.5)
        for i in range(260):R=400+430*r.random();z=r.random()*6.28+w0*(620/R)**1.5;x,y=960+R*math.cos(z),540+R*.31*math.sin(z);f=sm(k,r.random()*.7,1);C.append((lerp(x,LX,f),lerp(y,LY,f),3+7*r.random(),f))
        atras=[p for p in C if p[1]<540];m.esfera(960,540,210,2,rot=t*.08,T=t,L=(-.6,.4,.7),A=(.8,.36,.2),B=(.3,.14,.1));c=m.lienzo(.55)
        for x,y,s,f in C:
            if y>540 or (x-960)**2+(y-540)**2>212**2:circ(c,x,y,s,(255,170,110),.9*(1-f*.5))
        bola(c,LX,LY,70*k+.1,lerp_c((255,150,90),(200,204,216),k),1,14);subir(c,"los restos se juntan",960,120,t,q(3,.3),t4,z=56,p="Bold",co=AM)
    elif t<t6:
        k=sm(t,q(5)-.2,q(5,.2));c=m.lienzo(.4)
        for x,co,n in((620,(150,154,164),"roca de la Luna"),(1300,(146,136,128),"roca de la Tierra")):
            forma(c,[(x-180,620),(x-150,470),(x-40,400),(x+100,430),(x+190,540),(x+150,650),(x-60,680)],co,tuple(v*.45 for v in co),borde=tuple(v*1.2 for v in co));r=np.random.default_rng(3);[circ(c,x-120+240*r.random(),470+160*r.random(),5+12*r.random(),tuple(v*.7 for v in co),.9) for _ in range(16)];texto(c,n,x,770,44,BL,1,"Bold")
        texto(c,"≈",960,590,150,AM,sm(t,q(4,.7),q(4,.85)),"ExtraBold");subir(c,"un pedazo de nuestra propia casa",960,220,t,q(5,.5),t6,z=60,p="Bold",co=CI)
    else:
        w=(t-t6)*1.3;luna(m,960,500,320,rot=.045*math.sin(w));c=m.lienzo(.45);p=.5+.5*math.sin(w);flecha(c,900,130,760,130,BL,.25+.7*(1-p),9);flecha(c,1020,130,1160,130,BL,.25+.7*p,9);k=sm(t,q(7,.4),q(7,.8));barra(c,560,900,800,40,.59*k,AM,k);texto(c,f"{59*k:.0f} % visible",960,1005,52,AM,k,"ExtraBold")
def lerp_c(a,b,k):return tuple(lerp(x,y,k) for x,y in zip(a,b))
def aleja(m,t,q):
    t1=q(1)-.35;t3=q(3)-.35;t4=q(4)-.35;t5=q(5)-.35
    if t<t1:
        paisaje(m,t,mar=1,monte=0,hor=.34+.05*math.sin(t*.8),estrellas=.8);luna(m,1350,300,120);c=m.lienzo(.45);capitulo(c,6,"La Luna se está yendo",t);subir(c,"las mareas nos frenan",700,300,t,q(0,.5),t1,z=58,p="Bold",co=CI);return
    m.cielo(20+t*.3,6,.6,.7)
    if t<t3:
        k=sm(t,q(2)-.2,q(2,.2));m.esfera(480,560,260,0,rot=t*.06,T=t,L=(-.6,.4,.7));c=m.lienzo(.5);dino(c,480,330,.55,k)
        a=1-k;texto(c,"cada siglo",1300,360,44,BL,a,"Bold");texto(c,"+2 milisegundos",1300,480,92,AM,a*sm(t,q(1,.35),q(1,.55)),"ExtraBold");texto(c,"por día",1300,545,40,GR,a*sm(t,q(1,.35),q(1,.55)),"Medium")
        x,y=1300,520;circ(c,x,y,230,(12,18,38),k*.95);circ(c,x,y,230,BL,k,8)
        for i in range(12):z=i*pi/6;linea(c,x+195*math.cos(z),y+195*math.sin(z),x+215*math.cos(z),y+215*math.sin(z),BL,k,5)
        z=t*1.6;linea(c,x,y,x+165*math.sin(z),y-165*math.cos(z),CI,k,8);linea(c,x,y,x+105*math.sin(z/12),y-105*math.cos(z/12),AM,k,12);texto(c,"23 horas y media",x,860,64,AM,k*sm(t,q(2,.5),q(2,.7)),"ExtraBold");return
    if t<t4:
        u=sm(t,q(3,.1),q(3,.95));x=lerp(1000,1560,u);m.esfera(330,540,210,0,rot=t*.06,T=t,L=(-.4,.4,.8));luna(m,x,540,lerp(130,96,u));c=m.lienzo(.5);flecha(c,560,540,x-150,540,CI,.9,7);texto(c,"3,8 cm por año",960,300,92,AM,sm(t,q(3,.45),q(3,.6)),"ExtraBold");texto(c,"como crecen tus uñas",960,365,42,BL,sm(t,q(3,.75),q(3,.85)),"Bold");return
    if t<t5:
        m.esfera(200,900,330,0,rot=.3,T=t,L=(-.3,.6,.7));luna(m,1560,260,170);c=m.lienzo(.5);x0,y0,x1,y1=420,680,1470,310;p=(t-q(4,.35))%2.6/1.3;a=sm(t,q(4,.35),q(4,.45));k=min(1,p);linea(c,x0,y0,lerp(x0,x1,k),lerp(y0,y1,k),VE,a*.9,6,14)
        if p>1:linea(c,x1,y1,lerp(x1,x0,p-1),lerp(y1,y0,p-1),BL,a,4,12)
        c.save();c.translate(1470,310);c.rotate(-20);caja(c,-26,-26,52,52,6,(190,220,255),(90,130,190));[linea(c,-26+i*17,-26,-26+i*17,26,(60,90,140),1,2) for i in(1,2)];[linea(c,-26,-26+i*17,26,-26+i*17,(60,90,140),1,2) for i in(1,2)];c.restore();texto(c,"espejo",1400,440,40,CI,sm(t,q(4,.2),q(4,.35)),"Bold");texto(c,"ida y vuelta: 2,5 segundos",900,820,56,AM,sm(t,q(4,.75),q(4,.9)),"ExtraBold");return
    lej=sm(t,q(6)-.2,q(6,.4));u=sm(t,t5+.2,q(5,.75));x=lerp(560,960,u);m.cielo(60,6,.6,.35+.5*u*(1-lej));R=lerp(262,215,lej);m.esfera(960,520,255,1,T=t,luz=lerp(1,.55,u));c=m.lienzo(.5+.5*u*(1-lej));circ(c,x,520,R,(5,6,12))
    if u>.98:circ(c,960,520,R+4,(255,240,220),.7*(1-lej),6,30)
    subir(c,"eclipse total",960,930,t,q(5,.75),q(6),z=66,p="ExtraBold",co=AM);subir(c,"en 600 millones de años: siempre un anillo",960,930,t,q(6,.3),q.d-.2,z=48,p="Bold")
def cierre(m,t,q):
    paisaje(m,t,mar=1,monte=0,hor=.3,estrellas=.9);luna(m,1480,360,lerp(210,190,sm(t,0,60)));c=m.lienzo(.45);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(150,6,.6,.8);luna(m,1360,540,460,rot=.5,L=(-.75,.3,.55),luz=1.25);c=m.lienzo(.5,1.1);return c
# --- ampliación
def _sueloL(c,y=780,a=1.,A=(204,204,210),B=(92,92,102),sem=3):
    p=ruta([(0,y+20),(480,y-60,960,y),(1440,y+60,1920,y-20),(1920,1090),(0,1090)]);relleno(c,p,A,B,a,y-30,1080);r=np.random.default_rng(sem)
    for i in range(22):x,z,s=r.random(3);yy=y+60+(1000-y)*z;R_=(30+110*s)*(.4+z);c.drawOval(skia.Rect.MakeXYWH(x*1900,yy,R_,R_*.24),pin((70,70,80),.55*a));c.drawOval(skia.Rect.MakeXYWH(x*1900+3,yy+3,R_,R_*.22),pin((150,150,160),.5*a))
def crater(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t3:
        m.cielo(90+t*.4,8,.6,.7);m.esfera(960,540,270,0,rot=.8+t*.06,T=t,L=(-.3,.2,.9));c=m.lienzo(.6);k=R(1,.0,1,.4);r=np.random.default_rng(3)
        for i in range(9):u=(t*.28+i/9)%1;z=r.random()*6.28;x,y=960+230*r.random()*math.cos(z),540+230*r.random()*math.sin(z);circ(c,x,y,20+520*u,(CI,AM,CO)[i%3],k*(1-u)*.8,5,8)
        for i,(s,x,y) in enumerate((("radio",420,300),("televisión",1500,300),("teléfonos",1480,820))):rot(c,s,x,y,A(1,.2+.12*i,2),50,(CI,AM,CO)[i])
        a=A(2,.0);rot(c,"un susurro en medio de una fiesta",960,980,a,56,AM);[persona(c,250+i*70+(1130 if i>2 else 0),900+8*abs(math.sin(t*5+i)),.95,(CI,AM,CO,VE,VI,RO)[i],a,brazo=.8*abs(math.sin(t*4+i*2))) for i in range(6)]
    elif t<t4:
        m.cielo(90+t*.4,8,.6,.8);m.esfera(330,540,170,0,rot=t*.05,T=t,L=(-.3,.2,.9));luna(m,1080,540,190,rot=1.5);c=m.lienzo(.6);forma(c,[(1240,440),(1920,250),(1920,830),(1240,640)],(20,40,90),(10,20,50),.35*A(3,.2))
        for i in range(8):
            u=(t*.22+i/8)%1;d=180+900*u;P=[(330+d*math.cos(z),540+d*math.sin(z)) for z in np.linspace(-.5,.5,30)];P=[z_ for z_ in P if z_[0]<1080-math.sqrt(max(0,190**2-(z_[1]-540)**2)) or abs(z_[1]-540)>190+.09*(z_[0]-1080)]
            [circ(c,*z_,3.5,CI,(1-u)*.9) for z_ in P]
        rot(c,"silencio",1520,560,A(3,.35),76,VE,"ExtraBold")
    elif t<t6:
        m.cielo(140+t*.5,4,.6,1);c=m.lienzo(.5);_sueloL(c,700);k=R(4,.3,4,.8);c.drawOval(skia.Rect.MakeLTRB(330,640,1590,1010),pin((120,120,130)));c.drawOval(skia.Rect.MakeLTRB(370,672,1550,1000),pin((46,46,58)));c.save();p=skia.Path();p.addOval(skia.Rect.MakeLTRB(370,672,1550,1000));c.clipPath(p,True)
        for i in range(12):
            f=1-i/12
            if 1-f<=k:c.drawOval(skia.Rect.MakeLTRB(960-590*f,836-164*f+20*(1-f),960+590*f,836+164*f+20*(1-f)),pin(CI,.8,3))
        for i in range(24):z=i*2*PI/24;linea(c,960,856,960+590*k*math.cos(z),836+164*k*math.sin(z),(190,226,255),.55,2)
        c.restore();[linea(c,960+s*560,800,960,420,GR,k,3) for s in(-1,1)];caja(c,925,400,70,46,10,(220,226,240),(120,130,150),k);circ(c,960,452,10,AM,k,glow=14);b=A(5,.0);[onda(c,960-0,960+1,300,1,40,0,CI,0) for _ in(0,)]
        for i in range(6):u=(t*.25+i/6)%1;poli(c,[(960+(700*(1-u)+30)*math.cos(z),430-(700*(1-u)+30)*math.sin(z)) for z in np.linspace(.9,2.24,24)],VI,b*min(1,4*u,3*(1-u)),5,10)
        rot(c,"un plato gigante en un cráter",960,330,A(4,.35,5),46,CI);rot(c,"señales de antes de las estrellas",960,330,b,46,VI)
    else:
        m.cielo(200+t*.5,2,.6,1);c=m.lienzo(.5);p=pin(BL);relleno(c,ruta([(0,520),(300,470,520,520),(700,980,960,1000),(1220,980,1400,520),(1620,470,1920,500),(1920,1090),(0,1090)]),(204,204,210),(92,92,102),1,480,1080);relleno(c,ruta([(520,520),(700,980,960,1000),(1220,980,1400,520),(960,600,520,520)]),(24,26,44),(8,10,22),1,520,1000);[linea(c,-20,120+i*46,1920,470+i*20-60,(255,230,160),.25,10) for i in range(5)];circ(c,60,130,60,(255,245,220),1,glow=60);r=np.random.default_rng(2);b=A(6,.6)
        for i in range(70):x=960+(r.random()-.5)*430;y=985-abs(r.random())*70*(1-((x-960)/260)**2);s=12+26*r.random();forma(c,[(x,y-s),(x+s*.6,y),(x,y+s*.5),(x-s*.6,y)],(210,240,255),(90,160,220),b*(.6+.4*math.sin(t*2+i)))
        rot(c,"hielo en la sombra eterna",960,780,A(6,.6,7),52,CI);[ficha(c,480+i*480,270,380,250,s,"",A(7,w),co,ic) for i,(s,w,co,ic) in enumerate((("agua",.05,CI,lambda c:relleno(c,ruta([(0,-70),(60,10,0,60),(-60,10,0,-70)]),CI,AZ,1,-70,50)),("aire",.35,BL,lambda c:[circ(c,s*24,-6,34,(150,210,255),.85) for s in(-1,1)]),("combustible",.5,NA,lambda c:relleno(c,ruta([(0,-80),(70,0,20,50),(0,60,-20,50),(-60,10,0,-80)]),(255,220,110),(255,90,50),1,-80,55)))) ]
def sinluna(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3;t6=q(6)-.3
    if t<t2:
        g=q(0,.62);k=sm(t,g,g+.35);paisaje(m,t,mar=1,monte=.0,hor=.34,estrellas=.7+.3*k);
        if k<.99:luna(m,960,330,190*(1-k)+1)
        c=m.lienzo(.5);reventar(c,960,330,t,g+.2,BL,330);velo(c,.30*k,(0,0,8));playa(c,t,960,.9);persona(c,520,1040,1.5,CI,brazo=.8*R(0,.35,0,.55)*(1-k));rot(c,"noches siempre oscuras",960,250,A(1,.3),60,CI)
    elif t<t3:
        k=R(2,.45,2,.8);s=math.sin(t*1.4);agua(m,t,520+s*(170-110*k),9,.9);c=m.lienzo(.4);[linea(c,1500,y,1560,y,BL,.9,5) for y in range(300,800,50)];caja(c,1480,260,20,820,4,(240,240,246),(120,120,136));rot(c,"mareas con Luna",700,190,A(2,.0,2,.5),56,AM);rot(c,"solo con el Sol: mucho más bajas",760,190,A(2,.52),56,CI);barco(c,760,520-0+s*(170-110*k),.8,1,3*math.sin(t))
    elif t<t5:
        k=R(4,.0,4,.6);an=23.4+k*30*math.sin((t-q(4))*1.1);m.cielo(90+t*.4,8,.6,.7);m.esfera(860,560,240,0,rot=t*.35,T=t,L=(-.8,.2,.5));x=0
        if k<.95:luna(m,1510,420,62*(1-k)+1)
        c=m.lienzo(.6);c.save();c.translate(860,560);c.rotate(an);linea(c,0,-400,0,-245,AM,1,9,10);linea(c,0,245,0,400,AM,1,9,10);circ(c,0,-400,14,AM,1,glow=12);c.drawArc(skia.Rect.MakeLTRB(-70,-380,70,-330),20,290,False,pin(CI,.9,6));c.restore();b=A(3,.5,4,.1);flecha(c,1430,440,1130,520,CI,b,8);rot(c,"la Luna la mantiene firme",960,1000,A(3,.5,4),56,CI);rot(c,"sin ella, se bambolea",960,1000,A(4,.1),60,CO)
    elif t<t6:
        k=R(5,.0,5,.45);paisaje(m,t,dia=.9,nubes=.7,monte=.9,sol=(1.35,.8));c=m.lienzo(.4);c.save();c.clipRect(skia.Rect.MakeLTRB(0,0,955,H));velo(c,.45*k,(225,236,255));ciudad_(c,900,t,1,0,4,60,900,.9);relleno(c,ruta([(0,900),(300,900-120*k,600,880-60*k),(800,820,960,900),(960,1090),(0,1090)]),(240,246,255),(170,200,235),k,780,1080);r=np.random.default_rng(2);[circ(c,(r.random()*980+20*math.sin(t+i))%955,(r.random()*1080+t*(90+70*r.random()))%1080,3+4*r.random(),BL,k*.9) for i in range(110)];c.restore()
        c.save();c.clipRect(skia.Rect.MakeLTRB(965,0,1920,H));j=R(5,.35,5,.7);[arbol(c,1030+i*110,960,1.8*(1-.55*j),1-j) for i in range(8)];velo(c,.35*j,(255,170,80));relleno(c,ruta([(960,900),(1200,800,1450,900),(1700,820,1920,880),(1920,1090),(960,1090)]),(240,196,120),(180,120,70),j,820,1080);c.restore();caja(c,954,0,12,H,0,BL);rot(c,"hielo",480,250,A(5,.1),66,CI);rot(c,"desierto",1440,250,A(5,.4),66,AM)
    else:
        if t<q(7)-.3:
            c=espacio(m,t,60);k=R(6,.05,6,.35);reloj(c,960,480,230,t*9,AM,1);dato(c,"mucho menos de 24 horas","duraría el día sin el freno de la Luna",960,880,A(6,.15),84,AM)
        else:
            paisaje(m,t,monte=.6,mar=0,estrellas=.7);luna(m,1180,360,170);c=m.lienzo(.5);caja(c,0,0,430,H,0,(60,46,52),(34,26,34));caja(c,1490,0,430,H,0,(60,46,52),(34,26,34));caja(c,0,820,W,260,0,(74,56,58),(40,30,36));linea(c,960,0,960,820,(120,92,80),1,16);linea(c,430,420,1490,420,(120,92,80),1,16);c.drawRect(skia.Rect.MakeLTRB(430,-20,1490,820),pin((140,108,92),1,26));persona(c,700,1040,1.9,CI);rot(c,"parte de la maquinaria",1200,970,A(7,.65),62,AM)
def huellas(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t2 or t4<=t<t6:
        m.cielo(140+t*.5,6,.6,.35);m.esfera(1500,250,80,0,rot=t*.05,T=t,L=(-.6,.4,.5));c=m.lienzo(.5);_sueloL(c,690)
        if t<t2:
            astronauta(c,640,740,1.7,saludo=.0);a=A(0,.7);c.save();c.translate(1180,860);forma(c,[(-150,30),(120,60),(170,-70),(-90,-110)],(210,220,240),(110,120,150),a);[circ(c,-88+i*52+j*10,-76+j*30+i*9,11,CI,a*(.65+.35*math.sin(t*3+i+j)),glow=6) for i in range(5) for j in range(4)];c.restore();rot(c,"un espejo",1180,1010,a,52,CI);dato(c,"1969","Apolo 11",350,250,A(1,.1),110)
        else:
            z=1+.06*(t-t4);a=A(4,.0,5)
            for i in range(5 if t>=q(5)-.3 else 1):
                e=(2.9*z,.0)[0] if t<q(5)-.3 else .9;x,y=(960,800) if e>1 else (330+i*300,840+(i%2)*70);c.save();c.translate(x,y);c.rotate(82 if e<1 else 74);c.scale(e,e*.9);p=ruta([(-44,-90),(-50,-130,0,-134),(50,-130,46,-80),(40,-10,40,60),(40,110,0,112),(-40,110,-38,50),(-36,-20,-44,-90)]);c.drawPath(p,pin((110,110,120)));c.drawPath(p,pin((236,236,240),.8,4));[linea(c,-34,yy,34,yy,(62,62,74),1,9) for yy in range(-108,100,24)];c.restore()
            rot(c,"sin viento ni lluvia: millones de años",960,1040,a,50,AM);dato(c,"12 personas","y ninguna en el otro lado",960,300,A(5,.05),110,AM);[astronauta(c,210+i*137,600,.42) for i in range(12)] if t>q(5,.05) else None
    elif t<t4:
        m.cielo(90+t*.4,8,.6,.8);m.esfera(300,640,190,0,rot=.5+t*.02,T=t,L=(-.3,.4,.8));luna(m,1600,380,120);c=m.lienzo(.8);u=((t-q(2))/2.6)%1;v=1-abs(2*u-1);x0,y0,x1,y1=420,520,1500,420;linea(c,x0,y0,x1,y1,(110,255,150),.22,4);X,Y=lerp(x0,x1,v),lerp(y0,y1,v);d=1 if u<.5 else -1;linea(c,X,Y,X-d*120,Y+d*11,(110,255,150),1,9,16);circ(c,x1,y1,12,CI,1,glow=16);circ(c,x0,y0,12,AM,1,glow=16);dato(c,f"{2.6*u:.1f} s".replace(".",","),"ida y vuelta de la luz",960,740,A(2,.2,3,.1),110,VE);rot(c,"distancia medida casi al milímetro",960,900,A(3,.15),56,CI)
    else:
        paisaje(m,t,monte=.7,estrellas=.9);luna(m,960,330,200);c=m.lienzo(.5);persona(c,960,1010,1.15,AM,brazo=R(6,.3,6,.5));rot(c,"tal vez seas tú",960,690,A(6,.7),80,AM,"ExtraBold")
# --- escena extra
def ilusion(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t4:
        k=R(1,.05,1,.35) if t<q(2)-.3 else (R(2,.55,2,.75) if t<t3 else (0 if t<q(3,.62) else 1));e=1-.5*(1-0)*0;up=k
        X,Y=lerp(1180,1180,up),lerp(700,250,up);Rm=(150-85*k) if t<q(2)-.3 else 92
        paisaje(m,t,monte=.35,estrellas=1);m.esfera(X,Y,Rm,3,L=(-.1,.1,1),luz=1.3);c=m.lienzo(.6);relleno(c,ruta([(0,860),(700,820,1300,850),(1700,870,1920,840),(1920,1090),(0,1090)]),(20,34,40),(8,12,20),1,820,1080)
        [casa(c,x,866,.5) for x in(760,1480)];[arbol(c,x,866,.55) for x in(920,1390,1600)];d=A(2,.1,3)
        if d>0:c.save();c.translate(X,Y-10);relleno(c,ruta([(-60,500),(-58,20),(-58,-70,0,-72),(58,-70,58,20),(60,500)]),(232,182,146),(196,140,108),.93*d,-70,500);relleno(c,ruta([(-34,10),(-36,-50,0,-54),(36,-50,34,10),(0,30,-34,10)]),(250,214,190),None,d);c.restore();rot(c,"mide lo mismo",480,330,A(2,.75),66,AM)
        rot(c,"¿gigante?",480,330,A(0,.6,1),66,AM);rot(c,"¿chiquita?",480,330,A(1,.2,2),66,CI);rot(c,"comparada con casas",480,330,A(3,.25,3,.58),54,AM);rot(c,"sin nada al lado",480,330,A(3,.64),54,CI)
    elif t<t5:
        c=fondo(m,t,(40,50,90));k=A(4,.65)
        for x,r,n,d in((560,46,8,150),(1360,130,6,290)):[circ(c,x+d*math.cos(i*2*PI/n),500+d*math.sin(i*2*PI/n),r,(120,140,190),1-.75*k) for i in range(n)];bola(c,x,500,84,AM,1,10)
        [linea(c,480,y,1520,y,BL,.8*k,4) for y in(416,584)];rot(c,"idénticos",960,980,k,72,AM,"ExtraBold")
    else:
        s=t>=q(6)-.3;paisaje(m,t,monte=.4,estrellas=1);k=1-.42*R(6,.35,6,.6) if s else 1;m.esfera(1240,560,150*k,3,L=(-.1,.1,1),luz=1.3);c=m.lienzo(.6)
        if not s:[cientifico(c,380+i*250,1000,1.6,t+i,co,p,1,.3+.3*math.sin(t*2+i*2),False,True) for i,(co,p) in enumerate((((236,230,214),(200,200,200)),((90,130,220),(80,50,30))))];rot(c,"2.000 años de discusión",960,170,A(5,.2),60,CI)
        else:
            x,y=560,1000;[poli(c,[(x+d*20,y-190),(x+d*78,y-90),(x+d*84,y)],(40,50,90),1,40) for d in(-1,1)];caja(c,x-62,y-262,124,100,46,(40,50,90));[linea(c,x+d*44,y-180,x+d*30,y-60,CI,1,26) for d in(-1,1)];bola(c,x,y-104,42,(232,182,146));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(x-44,y-146,x+44,y-60),0,180);c.drawPath(p,pin((60,40,30)));[circ(c,x+d*15,y-112,5,(30,20,20)) for d in(-1,1)];rot(c,"boca abajo, se desinfla",960,170,A(6,.3),58,AM)
