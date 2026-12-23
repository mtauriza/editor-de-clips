from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140)
def onda(c,x0,x1,y,n,A,t,co=AM,w=10,a=1.,glow=16,v=16.,halo=True):
    """Cuerda sujeta en dos puntas vibrando en su modo n."""
    xs=np.linspace(0,1,120)
    if halo:
        for s in(-1,1,-.5,.5):poli(c,[(lerp(x0,x1,u),y+s*A*math.sin(n*PI*u)) for u in xs],co,.16*a,w*.6)
    poli(c,[(lerp(x0,x1,u),y+A*math.sin(n*PI*u)*math.cos(t*v)) for u in xs],co,a,w,glow)
def cuerda(c,x,y,R,n,t,co=AM,w=8,a=1.,amp=.2,glow=18):
    """Cuerda cerrada (lazo) vibrando con n lóbulos."""
    P=[(x+R*(1+amp*math.cos(n*z)*math.cos(t*7+n)+.05*math.sin(2*z+t*2))*math.cos(z+t*.3),y+R*(1+amp*math.cos(n*z)*math.cos(t*7+n)+.05*math.cos(3*z-t))*math.sin(z+t*.3)) for z in np.linspace(0,2*PI,150)];poli(c,P,co,a,w,glow);poli(c,P,BL,.55*a,w*.35)
def guitarra(c,x,y,e,t,viva=2,dedo=None,ang=-12):
    """Guitarra acostada, mástil a la derecha. dedo: 0..1 posición."""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e)
    caja(c,120,-34,760,68,8,(92,56,40),(60,34,26));[linea(c,190+i*(74-i*2),-34,190+i*(74-i*2),34,(214,206,180),.8,4) for i in range(10)];forma(c,[(870,-40),(1010,-62),(1030,0),(1010,62),(870,40)],(70,42,32),(44,26,20));[circ(c,905+i*40,s*66,11,(230,226,210)) for i in range(3) for s in(-1,1)]
    q=skia.Path();q.moveTo(-420,0);q.cubicTo(-430,-230,-190,-270,-90,-170);q.cubicTo(-30,-110,40,-200,120,-150);q.cubicTo(190,-100,190,100,120,150);q.cubicTo(40,200,-30,110,-90,170);q.cubicTo(-190,270,-430,230,-420,0);q.close();relleno(c,q,(226,150,72),(150,82,36),1,-250,250);c.drawPath(q,pin((110,60,28),1,8));circ(c,0,0,84,(40,24,20));circ(c,0,0,92,(250,214,150),1,5);caja(c,-300,-60,34,120,6,(80,46,32))
    for i in range(6):
        yy=-25+i*10
        if i==viva:onda(c,-284,880 if dedo is None else lerp(-284,880,dedo),yy,1,16,t,AM,5,1,10,34,False);linea(c,lerp(-284,880,dedo),yy,880,yy,(236,232,220),1,3) if dedo is not None else None
        else:linea(c,-284,yy,880,yy,(236,232,220),1,3)
    if dedo is not None:caja(c,lerp(-284,880,dedo)-20,-120,40,110,20,PIEL,(190,140,110))
    c.restore()
def corchea(c,x,y,e,co,a=1.):linea(c,x+14*e,y,x+14*e,y-70*e,co,a,6*e,8);c.save();c.translate(x,y);c.rotate(-20);c.drawOval(skia.Rect.MakeLTRB(-18*e,-12*e,18*e,12*e),pin(co,a));c.restore();poli(c,[(x+14*e,y-70*e),(x+34*e,y-54*e),(x+36*e,y-34*e)],co,a,7*e)
def libro(c,x,y,e,ang,co,ti,a=1.,ic=None):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);caja(c,-190,-250,380,500,14,co,tuple(v*.5 for v in co),a);caja(c,-190,-250,40,500,14,tuple(v*.42 for v in co),None,a);caja(c,186,-236,18,472,4,(240,236,222),(200,196,184),a);texto(c,ti,16,-160,44,BL,a,"ExtraBold");c.translate(20,40);ic(c) if ic else None;c.restore()
def planetario(c,t):circ(c,0,0,46,AM,1,0,20);[(c.drawOval(skia.Rect.MakeLTRB(-r,-r*.5,r,r*.5),pin(BL,.4,3)),circ(c,r*math.cos(t*v),r*.5*math.sin(t*v),q,co)) for r,v,q,co in((90,1.4,13,CI),(140,.9,18,CO))]
def L_grande(c,x,y,e,ang,t,a=1.):libro(c,x,y,e,ang,(60,110,200),"LO ENORME",a,lambda c:planetario(c,t))
def L_chico(c,x,y,e,ang,t,a=1.):libro(c,x,y,e,ang,(200,80,110),"LO DIMINUTO",a,lambda c:atomo(c,0,0,110,t,1,3))
def manzana(c,x,y,r,a=1.):circ(c,x-r*.3,y,r*.85,(220,60,60),a);circ(c,x+r*.3,y,r*.85,(220,60,60),a);circ(c,x-r*.45,y-r*.35,r*.2,BL,.5*a);linea(c,x,y-r*.7,x+r*.15,y-r*1.3,(110,74,50),a,r*.14);forma(c,[(x+r*.15,y-r*1.1),(x+r*.8,y-r*1.5),(x+r*.6,y-r*.95)],(100,190,90),None,a)
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:
        c=fondo(m,t,(120,70,50),(34,18,26),40,AM);s=t>=q(0,.42);guitarra(c,860,560,1.12,t,2,.62 if s else None);co=CI if s else AM;[corchea(c,240+i*190+30*math.sin(t+i),300-((t*70+i*60)%180),1.1,co,.9*(1-((t*70+i*60)%180)/180)) for i in range(4)];rot(c,"do" if s else "la",1580,300,A(0,.12) if not s else 1,110,co,"ExtraBold")
    elif t<t2:
        espacio(m,t,80,10,.9);c=m.lienzo(.55);r=np.random.default_rng(3);[cuerda(c,140+1640*r.random(),120+840*r.random(),16+26*r.random(),2+i%5,t+i,(AM,CI,CO,VE,MO)[i%5] if "MO" in globals() else (AM,CI,CO,VE,RO)[i%5],4,.75*A(1,.1+.6*r.random()),.25,10) for i in range(46)];persona(c,960,800,2.6,CI,A(1,.3));rot(c,"¿todo, hecho de cuerdas?",960,980,A(1,.6),62,AM)
    elif t<t3:
        c=fondo(m,t,(60,40,110),(14,10,34),60,CI);[(cuerda(c,480+i*960,480,150,3+2*i,t,(CI,AM)[i],12,A(2,.03+.3*i),.22,26),rot(c,("electrón","fotón")[i],480+i*960,770,A(2,.03+.3*i),58,(CI,AM)[i])) for i in range(2)]
    elif t<t4:
        c=fondo(m,t,(50,60,90));panel(c,460,230,1000,560,1);rot(c,"la más ambiciosa",960,390,A(3,.35),76,AM,"ExtraBold");rot(c,"y la más discutida",960,590,A(3,.55),76,CO,"ExtraBold")
    else:espacio(m,t,80,10,.7);c=m.lienzo(.6);cuerda(c,960,540,330,5,t,CI,12,.55,.14,30);cuerda(c,960,540,390,8,t*.8,AM,8,.4,.1,24);titulo(c,t,q.f[4]-.2,"La teoría","de cuerdas",150)
def pelea(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t3:c=fondo(m,t,(50,60,110),(14,16,38),40,CI);a=A(1,.15);L_grande(c,560,500,1.15,-4,t,a);L_chico(c,1360,500,1.15,4,t,A(2,.05));rot(c,"Einstein",560,870,A(1,.75),56,CI);rot(c,"mecánica cuántica",1360,870,A(2,.45),56,CO)
    elif t<t4:c=fondo(m,t,(50,90,70),(14,30,26),40,VE);L_grande(c,560,480,1,-4,t);L_chico(c,1360,480,1,4,t);[(linea(c,x-46,860,x-10,900,VE,A(3,.2),16,14),linea(c,x-10,900,x+70,800,VE,A(3,.2),16,14)) for x in(560,1360)];rot(c,"miles de pruebas, cero fallos",960,1010,A(3,.45),54,VE)
    elif t<t5:
        c=fondo(m,t,(60,130,70),(24,70,40),0);[caja(c,260+i*175,250+j*145,175,145,0,(236,236,220) if (i+j)%2 else (70,130,80)) for i in range(8) for j in range(4)];circ(c,960,540,150,BL,.7,8);x=960+420*math.sin(t*1.3);y=560-150*abs(math.sin(t*2.6));bola(c,x,y,62,BL);[circ(c,x+30*math.cos(k*1.256+t*3),y+30*math.sin(k*1.256+t*3),13,(30,30,40)) for k in range(5)]
        for i,co in enumerate(((250,250,250),(40,40,52),(250,250,250),(40,40,52))):X=430+i*350;forma(c,[(X-46,820),(X-26,700),(X-40,640),(X+40,640),(X+26,700),(X+46,820)],co,tuple(v*.7 for v in co));circ(c,X,615,40,co)
        rot(c,"¿fútbol o ajedrez?",960,150,A(4,.3),68,AM)
    else:
        if t<q(5,.55):m.bh(26,9,30+t*2,t);c=m.lienzo(.6);rot(c,"pesadísimo y diminuto a la vez",960,970,A(5,.25),58,AM)
        else:
            c=fondo(m,t,(110,40,50),(30,12,20),0);s=5*math.sin(t*40)*(1-R(5,.6,5,.75));caja(c,620+s,150,680,800,36,(60,66,90),(30,34,52));caja(c,680+s,210,560,170,14,(170,210,170),(120,160,124));[caja(c,690+s+i*140,430+j*122,116,96,16,(120,128,160) if i<3 else AM,(80,86,112) if i<3 else (190,120,40)) for i in range(4) for j in range(4)];x,y=1100+s,296;P=[(x+100*math.cos(z)/(1+math.sin(z)**2),y+100*math.sin(z)*math.cos(z)/(1+math.sin(z)**2)*1.2) for z in np.linspace(0,2*PI,80)];poli(c,P,(30,60,40),1,14);rot(c,"no entendiste algo",960,1010,A(5,.85),58,CO)
def sueno(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(50,60,110),(14,16,38),40,CI);k=.5-.5*math.cos(t*1.6);L_grande(c,520+130*k,500,1,-5,t);L_chico(c,1400-130*k,500,1,5,t);rot(c,"¿por qué juntarlos?",960,960,A(0,.3),64,AM)
    elif t<t2:
        paisaje(m,t,dia=.0,monte=.3,nubes=.05,estrellas=1) if False else m.cielo(90+t*.3,14,.6,.8);m.esfera(1420,300,130,3,rot=.3,T=t,L=(-.4,.3,.85));c=m.lienzo(.5);relleno(c,ruta([(-10,1090),(-10,860),(500,790,960,830),(1400,870,1930,820),(1930,1090)]),(50,100,70),(20,46,36),1,780,1090);arbol(c,430,870,2.6);y=lerp(420,800,min(1,((t*.55)%1.5))**2);manzana(c,640,y,38);persona(c,880,900,1.5,(150,110,180));e=A(1,.65);flecha(c,1420,460,1420,620,CI,e,14);flecha(c,730,470,730,640,CI,e,14);rot(c,"la misma fuerza",960,980,e,64,CI,"ExtraBold")
    elif t<t3:
        c=fondo(m,t,(60,40,100),(18,12,36),40,AM);rayo(c,430,240,520,620,14,int(t*9),1,1.,3) if t%1<.8 else None;(iman_campo(c,1480,430,100,t,1),caja(c,1380,392,100,76,6,CO),caja(c,1480,392,100,76,6,CI));rot(c,"electricidad",470,740,1,54,AM);rot(c,"imanes",1480,740,1,54,CO);e=A(2,.35);texto(c,"=",960,470,150,BL,e,"ExtraBold");rot(c,"motores · radio · televisión · internet",960,920,A(2,.6),52,CI)
    elif t<t4:
        c=fondo(m,t,(70,66,90),(24,22,38),0);caja(c,-10,880,1940,210,0,(80,66,60),(50,40,40));caja(c,420,700,1080,150,20,(230,236,246),(170,180,200));caja(c,400,560,40,330,8,(120,90,70));caja(c,1480,640,40,250,8,(120,90,70));caja(c,440,620,260,110,40,BL,(210,216,230));cientifico(c,640,770,1.5,t,(130,150,200),(236,236,240),1,.4,False,True);caja(c,700,720,800,130,30,(110,140,200),(70,90,150));[(c.save(),c.translate(820+i*170,660-10*math.sin(t+i)),c.rotate(-12+i*11),caja(c,-66,-46,132,92,4,(250,248,236),(222,218,200)),[linea(c,-46,-24+j*18,46-(j*13)%30,-24+j*18,(80,90,130),1,4) for j in range(4)],c.restore()) for i in range(4)];dato(c,"30 años","buscando una sola ley",1420,310,A(3,.35),96,AM)
    else:
        c=fondo(m,t,(110,80,50),(40,26,22),0,AM);relleno(c,ruta([(-10,1090),(200,700),(1720,700),(1930,1090)]),(150,100,64),(96,60,40),1,700,1090);c.save();c.translate(960,830);c.rotate(-4);caja(c,-330,-150,660,250,8,(252,248,234),(226,220,200));texto(c,"¿una sola ley?",0,-10,76,(50,60,110),1,"ExtraBold",sombra=False);c.restore();cuerda(c,960,380,170,5,t,AM,11,A(4,.45),.2,26);rot(c,"las cuerdas: el intento más famoso",960,150,A(4,.6),54,AM)
def punto(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    c=fondo(m,t,(50,60,110),(14,16,38),50,CI)
    if t<t1:circ(c,960,500,14,BL,A(0,.4),0,40);circ(c,960,500,120+30*math.sin(t*3),CI,.4*A(0,.5),4,10);rot(c,"¿un punto?",960,860,A(0,.6),70,CI)
    elif t<t3:
        k=R(1,.1,2,.35);d=lerp(560,6,k);[(bola(c,960+s*d,440,20,co),flecha(c,960+s*(d-40),440,960+s*(d-40-min(d*.6,60+160*k)),440,AM,.9 if d>120 else 0,10)) for s,co in((-1,CI),(1,CO))];z=max(0,k-.93)/.07;resplandor(c,960,440,60+500*z,(255,220,150),z*.9);caja(c,1500,900-660*k**5-20,150,660*k**5+20,10,CO,(150,50,60));rot(c,"fuerza",1575,960,1,46,CO);rot(c,"sin límite...",960,760,A(1,.45,2,.1),54,BL);rot(c,"¡infinita!",960,760,A(2,.3),84,CO,"ExtraBold")
    elif t<t4:k=R(3,.05,3,.3);[linea(c,960,500,960,501,CI,1-k,28,20)];cuerda(c,560,470,130*k+4,4,t,CI,10,k,.2,20);cuerda(c,1360,470,130*k+4,5,t+2,CO,10,k,.2,20);rot(c,"un hilo tiene tamaño",960,820,A(3,.3),62,AM);
    elif t<t5:
        caja(c,150,220,760,560,24,(60,50,90),(34,28,56),.7);caja(c,1010,220,760,560,24,(60,50,90),(34,28,56),.7);y=330+60*abs(math.sin(t*2.4));forma(c,[(516,y-90),(544,y-90),(531,y+150),(529,y+150)],(220,226,240),(140,150,176));bola(c,530,620,64,CO);flecha(c,530,540,530,556,BL,0);s=20*abs(math.sin(t*2.4));relleno(c,ruta([(1150,600),(1130,480-s,1230,490),(1390,470+s*1.6,1550,490),(1650,480-s,1630,600),(1650,710,1550,690),(1390,720,1230,690),(1130,710,1150,600)]),(240,244,252),(170,184,216),1,480,710);bola(c,1390,430+s*1.4,64,CO);rot(c,"aguja",530,860,A(4,.35),60,CO);rot(c,"almohada",1390,860,A(4,.65),60,VE)
    else:
        P=lambda s:ruta([(960+s*330-90,200),(960+s*330-80,430,960+s*110-70,480),(960-90,560,960-90,850)]) if s<0 else ruta([(960+s*330+90,200),(960+s*330+80,430,960+s*110+70,480),(960+90,560,960+90,850)])
        q_=ruta([(540,200),(550,480,870,520,870,850),(1050,850),(1050,520,1370,480,1380,200),(1200,200),(1190,400,960,440,960,470),(960,440,730,400,720,200)]) if False else None
        p=skia.Path();p.moveTo(540,200);p.cubicTo(550,520,870,500,870,850);p.lineTo(1050,850);p.cubicTo(1050,500,1370,520,1380,200);p.lineTo(1200,200);p.cubicTo(1190,400,1040,470,960,470);p.cubicTo(880,470,730,400,720,200);p.close();relleno(c,p,(90,190,250),(190,110,230),.75,200,850)
        for u in((t*.35)%1,(t*.35+.5)%1):
            if u<.5:v=u/.5;[c.drawOval(skia.Rect.MakeLTRB(X-88,200+230*v-24,X+88,200+230*v+24),pin(BL,.9,7)) for X in(630+90*v**2,1290-90*v**2)]
            else:v=(u-.5)/.5;w=lerp(170,90,min(1,v*1.8));c.drawOval(skia.Rect.MakeLTRB(960-w,540+310*v-24,960+w,540+310*v+24),pin(BL,.9,7))
        rot(c,"sin infinitos",960,960,A(5,.25),76,VE,"ExtraBold");rot(c,"dos cuerdas se unen",330,560,A(5,.1),42,CI)
def nota(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:
        c=fondo(m,t,(120,70,50),(34,18,26),40,AM)
        for i in range(3):y=290+i*270;a=A(0,.12+.2*i);onda(c,420,1500,y,i+1,82,t,(AM,CI,CO)[i],10,a);[circ(c,X,y,14,GR,a) for X in(420,1500)];rot(c,("entera","dos mitades","tres partes")[i],210,y+14,a,42,(AM,CI,CO)[i]);corchea(c,1660,y+30,1.3,(AM,CI,CO)[i],a)
    elif t<t2:
        c=fondo(m,t,(50,40,110),(14,12,38),50,CI)
        for i,(n,s,co) in enumerate(((3,"electrón",CI),(5,"quark",CO),(2,"luz",AM))):a=A(1,.2+.22*i);x=380+i*580;cuerda(c,x,460,150,n,t+i,co,12,a,.24,26);rot(c,s,x,760,a,60,co)
    elif t<t3:
        c=fondo(m,t,(50,50,90),(16,16,36),30,CI);k=R(2,.62,2,.85);r=np.random.default_rng(6)
        for i in range(17):x0=320+(i%6)*256;y0=280+(i//6)*220;x=lerp(x0,960,k);y=lerp(y0,520,k);co=((230,80,80),(80,140,230),(250,190,70),(90,190,120))[i%4];a=1-k;caja(c,x-76,y-40,152,86,8,co,tuple(v*.6 for v in co),a);[caja(c,x-56+j*40,y-58,28,20,5,co,None,a) for j in range(3)]
        cuerda(c,960,500,210,4,t,AM,14,k,.22,34);rot(c,"una sola pieza",960,900,A(2,.8),70,AM)
    elif t<t4:
        c=fondo(m,t,(70,40,90),(20,12,34),40,AM);k=R(3,.1,3,.7);cuerda(c,620,480,150,2+int(k*6),t*(1+k*1.5),tuple(lerp(a,b,k) for a,b in zip(CI,CO)),10+6*k,1,.14+.12*k,18+22*k);y=lerp(-70,70,k);linea(c,1100,480-y,1640,480+y,GR,1,16);forma(c,[(1310,800),(1370,480),(1430,800)],(120,126,150),(70,76,96));[(linea(c,X,480+s*y,X,560+s*y,GR,1,6),caja(c,X-90,560+s*y,180,20,8,GR)) for X,s in((1110,-1),(1630,1))];caja(c,1590,560+y-90,80,90,10,CO,(150,50,60));cuerda(c,1110,520-y,26,2,t,CI,5,1);rot(c,"más energía = más pesada",960,960,A(3,.35),60,AM)
    else:
        c=fondo(m,t,(120,50,50),(34,14,24),0);[forma(c,[(X0,-10),(X0+s*330,-10),(X0+s*250,400),(X0+s*120,1090),(X0,1090)],(170,40,50),(100,20,34)) for X0,s in((-10,1),(1930,-1))];k=R(4,.45,4,.65);[persona(c,500+i*115,(760 if i%2 else 900),1.05,(60,60,80),(1-k)) for i in range(9)];cuerda(c,960,560,240,3+int(t*1.2)%5,t,(AM,CI,CO,VE)[int(t*1.2)%4],14,k,.22,34);rot(c,"un solo instrumento, cien maneras",960,960,A(4,.7),56,AM)
def regalo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(130,90,50),(44,28,24),0,AM);caja(c,520,170,880,620,18,(44,80,70),(28,54,48));[poli(c,[(600+j*24,280+i*110+12*math.sin(j*1.7+i*2)*(1 if j%5 else 0)) for j in range(int(28*A(0,.05+.1*i)))],BL,.7,4) for i in range(4)];cuerda(c,1240,640,60,4,t,AM,6,1);persona(c,430,960,1.9,(200,120,60),1,.4);persona(c,1490,960,1.9,(90,140,110));dato(c,"años 70","",960,900,A(0,.3),76,AM)
    elif t<t4:
        c=fondo(m,t,(50,46,100),(14,12,34),40,CI);g=t>=t2;e=R(2,.3,2,.8)
        for i in range(5):x=300+i*330;s=i==4;co=(CI,CO,VE,MO if "MO" in globals() else RO,AM)[i];bx=x+(24*math.sin(t*11)*(1-R(1,.8,1,.9)) if s and not g else 0);ex=lerp(x,960,e) if s else x;a=(1-e) if g and not s else 1;cuerda(c,ex if s and g else bx,460,86*(1+(1.0*e if s else 0)),2+i,t+i,co,9,a*(A(1,.02+.03*i) if not s else A(1,.2)),.22,20);rot(c,("electrón","quark","luz","neutrino","¿?")[i],x,660,a*(1-e if s else 1)*A(1,.1),44,co)
        rot(c,"nadie la pidió",960,880,A(1,.3,2),58,AM);rot(c,"¡la gravedad!",960,850,A(2,.72),96,AM,"ExtraBold")
        if t>=t3:rot(c,"salió sola",960,980,A(3,.4),52,BL)
    elif t<t5:
        c=fondo(m,t,(90,110,130),(36,46,62),0,BL);caja(c,-10,860,1940,230,0,(170,130,96),(120,86,62));caja(c,380,250,620,610,8,(230,190,140),(190,146,100));[caja(c,410,280+i*190,560,166,4,(250,226,190),(226,196,150)) for i in range(3)];k=R(4,.35,4,.5);x,y=1360,560;c.save();c.translate(x,y);c.rotate(-20+8*math.sin(t*1.5));circ(c,-110,0,74,AM,k,30,10+20*R(4,.6,4,.8));caja(c,-40,-16,270,32,6,AM,None,k);[caja(c,X,10,30,54,4,AM,None,k) for X in(130,190)];c.restore();rot(c,"¡la llave de tu casa!",1360,790,A(4,.65),56,AM);rot(c,"te sobra una pieza",1360,330,A(4,.33),50,BL)
    else:
        c=fondo(m,t,(60,90,110),(16,28,44),60,AM);k=R(5,.1,5,.5);L_grande(c,lerp(420,740,k),500,1,-8*(1-k),t);L_chico(c,lerp(1500,1180,k),500,1,8*(1-k),t);cuerda(c,960,500,lerp(20,400,k),6,t,AM,12,k,.1,34);rot(c,"en la misma página",960,970,A(5,.5),66,VE,"ExtraBold")
def tamano(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(50,46,100),(14,12,34),60,CI);k=R(0,.1,0,.9);cuerda(c,960,480,lerp(300,3,k),4,t,AM,max(2,12*(1-k)),1,.2,20);circ(c,960,480,90,BL,A(0,.6),5,12);rot(c,"¿la ves?",960,800,A(0,.65),64,AM)
    elif t<t2:m.cielo(80+t*2,10,.6,1.1);r=np.random.default_rng(2);[galaxia(m,960+(r.random()-.5)*1300,540+(r.random()-.5)*640,40+50*r.random(),.4+.8*r.random(),t*.05,r.random()*6,.7*A(1,.4)) for _ in range(9)];c=m.lienzo(.6);k=.12+.88*R(1,.1,1,.75);atomo(c,960,520,470*k,t,1,3);rot(c,"un átomo tan grande como el universo",960,1000,A(1,.55),56,CI)
    elif t<t3:paisaje(m,t,dia=1,nubes=.3,monte=.5);c=m.lienzo(.4);arbol(c,1080,930,4.2,mece=6*math.sin(t));persona(c,700,940,1.5,CO);cuerda(c,1080,560,300,6,t,AM,12,A(2,.4),.1,26);rot(c,"la cuerda: un árbol",960,140,A(2,.5),70,AM,"ExtraBold")
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.35,monte=.4);c=m.lienzo(.4);u=(t*.05)%1;linea(c,200,330,1500,250,BL,.7,7);circ(c,1500,250,10,BL);persona(c,420,960,1.6,CI,mira=(1,-1)) if False else persona(c,420,960,1.6,CI);e=A(3,.45);circ(c,1500,250,46,AM,e,7,12);panel(c,780,440,1000,420,e);avion(c,1280,640,1.5,0,e,t,BL);rot(c,"adentro: 300 personas",1280,800,A(3,.6),46,AM)
    else:
        m.cielo(80+t,10,.6,.8);galaxia(m,960,500,560,.75,t*.05,.3,1);c=m.lienzo(.6);e=A(4,.35);c.drawOval(skia.Rect.MakeLTRB(960-600,500-430,960+600,500+430),pin(AM,.9*e,12));[circ(c,960+600*math.cos(t*2+i*PI),500+430*math.sin(t*2+i*PI),16,BL,e,0,24) for i in range(2)];rot(c,"un acelerador como la galaxia",960,1000,A(4,.55,5),58,AM);rot(c,"inauguración: esta semana no",960,1000,A(5,.35),58,CO)
def cable(c,x0,y0,x1,y1,r,t,a=1.):
    c.save();c.translate(x0,y0);c.rotate(math.degrees(math.atan2(y1-y0,x1-x0)));L=math.hypot(x1-x0,y1-y0);p=pin(BL,a);p.setShader(lin(0,-r,0,r,(110,116,140),(28,30,44)));c.drawRect(skia.Rect.MakeLTRB(0,-r,L,r),p);[c.drawArc(skia.Rect.MakeLTRB(x-r*.35,-r,x+r*.35,r),-90,180,False,pin((150,160,190),.45*a,3)) for x in np.arange(40,L,max(60,r*.8))] if r>20 else None;c.restore()
def hormiga(c,x,y,e,t,a=1.,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);[(poli(c,[(X,0),(X+14*math.sin(t*14+i*2+(s>0)*3),s*34),(X+20*math.sin(t*14+i*2+(s>0)*3),s*58)],(90,30,24),a,6)) for i,X in enumerate((-16,2,20)) for s in(-1,1)];c.drawOval(skia.Rect.MakeLTRB(-84,-28,-18,28),pin((150,50,36),a));c.drawOval(skia.Rect.MakeLTRB(-24,-17,24,17),pin((170,60,44),a));circ(c,42,0,22,(150,50,36),a);[(circ(c,52,s*9,5,BL,a),poli(c,[(58,s*8),(80,s*22),(94,s*18)],(90,30,24),a,4)) for s in(-1,1)];c.restore()
def dimensiones(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        c=fondo(m,t,(50,46,100),(14,12,34),50,CI);n=9 if t>q(0,.6) else 3;[caja(c,140+i*165,400,130,190,18,(CI if i<3 else AM if i<9 else CO),tuple(v*.5 for v in (CI if i<3 else AM if i<9 else CO)),A(0,.2+.03*i) if i<3 else A(0,.58+.02*i) if i<9 else A(0,.88)) for i in range(9)];texto(c,"espacio",860,680,46,BL,A(0,.3),"Bold");caja(c,1650,400,130,190,18,CO,(120,40,60),A(0,.85));texto(c,"tiempo",1715,680,46,CO,A(0,.85),"Bold");dato(c,"9 + 1 = 10","dimensiones",960,860,A(0,.85),88,AM)
    elif t<t2:
        c=fondo(m,t,(50,60,100),(14,18,34),40,CI);x,y=820,600;[(flecha(c,x-dx,y-dy,x+dx,y+dy,co,A(1,w),18),flecha(c,x+dx,y+dy,x-dx,y-dy,co,A(1,w),18),rot(c,s,X,Y,A(1,w),42,co)) for dx,dy,co,w,s,X,Y in((230,-130,AM,.1,"adelante y atrás",1210,410),(340,0,CI,.25,"izquierda y derecha",1390,615),(0,-300,CO,.4,"arriba y abajo",820,240))];persona(c,x,y+90,1.1,VE);rot(c,"¿y las otras seis?",960,980,A(1,.65),68,AM,"ExtraBold")
    elif t<t4:
        paisaje(m,t,dia=1,nubes=.3,monte=.5);c=m.lienzo(.4);k=0 if t<t3 else R(3,.0,3,.2);r=lerp(5,190,k**2);
        if k<.35:[(caja(c,X-16,430,32,640,4,(120,84,60),(80,54,40)),caja(c,X-80,450,160,18,4,(120,84,60))) for X in(230,1690)]
        cable(c,-20,440+60*k,1940,440+60*k,r,t)
        if k<.2:e=A(2,.45);x=960+300*math.sin(t*1.2);bola(c,x,428,14,CO,e);[flecha(c,960+s*120,360,960+s*330,360,AM,e,12) for s in(-1,1)];rot(c,"parece una línea",960,240,A(2,.25),62,AM)
        else:
            z=t*1.3;y=500-r*math.cos(z);front=math.sin(z)>0;hormiga(c,860,y,1.5*(.55+.45*abs(math.sin(z))),t,1 if front else .16,90 if front else -90)
            c.drawArc(skia.Rect.MakeLTRB(1150,280,1290,720),-90,180,False,pin(AM,A(3,.35),12));c.drawArc(skia.Rect.MakeLTRB(1150,280,1290,720),90,180,False,pin(AM,.35*A(3,.35),6));rot(c,"otra dirección",1500,240,A(3,.35),58,AM);rot(c,"escondida a la vista",960,900,A(3,.65),56,BL)
    elif t<t5:
        c=fondo(m,t,(50,40,110),(14,12,38),0);s=.5
        for j in range(5):
            for i in range(9):
                d=1+j*.28;x=960+(i-4)*150*d;y=330+j*125*d*.86;a=A(4,.05+.05*j);linea(c,x-75*d,y,x+75*d,y,(110,130,210),.5*a,3);linea(c,x,y,960+(i-4)*150*(d+.28),330+(j+1)*125*(d+.28)*.86,(110,130,210),.5*a,3) if j<4 else None
                for h in range(3):P=[(x+30*d*math.cos(z)*math.cos(h*1.05+t*.8+i),y-30*d+30*d*math.sin(z)*(.6+.4*math.sin(h*2+t))) for z in np.linspace(0,2*PI,30)];poli(c,P,(AM,CI,CO)[h],.85*a,2.5*d,6)
        rot(c,"enroscadas, en cada punto",960,130,A(4,.25),62,AM);persona(c,300,900,1.7,VE,A(4,.6)) if False else None;rot(c,"también en la punta de tu nariz",960,1000,A(4,.65),50,CI)
    else:c=fondo(m,t,(120,70,50),(34,18,26),40,AM);guitarra(c,700,430,.82,t);[cuerda(c,560+i*400,860,80,2+i*2,t+i,(CI,AM,CO)[i],9,A(5,.6+.06*i),.24,20) for i in range(3)];rot(c,"la forma decide las notas",960,130,A(5,.35),62,AM)
def elefante_(c,x,y,e,t,a=1.,co=(150,158,180)):
    c.save();c.translate(x,y);c.scale(e,e);os=tuple(v*.6 for v in co)
    [caja(c,X,60,74,200,20,co,os,a) for X in(-190,-90,60,150)];c.drawOval(skia.Rect.MakeLTRB(-250,-170,260,150),pin(co,a)) if False else relleno(c,ruta([(-250,0),(-250,-180,0,-180),(260,-180,260,0),(260,150,0,150),(-250,150,-250,0)]),co,os,a,-180,150);poli(c,[(250,-40),(300,20+10*math.sin(t*3)),(296,90)],os,a,12)
    circ(c,-280,-80,120,co,a);P=[(-370,-60),(-420,40),(-420,140),(-440+16*math.sin(t*2),210),(-490+20*math.sin(t*2),220)];[linea(c,*P[i],*P[i+1],co,a,58-i*8) for i in range(4)];[circ(c,*P[i],29-i*4,co,a) for i in range(1,4)];linea(c,-350,10,-400,90,(250,246,230),a,16);z=8*math.sin(t*2);relleno(c,ruta([(-250,-170),(-130-z,-210,-120-z,-70),(-130-z,50,-230,40),(-280,-40,-250,-170)]),tuple(v*.88 for v in co),os,a,-200,50);circ(c,-325,-105,11,(24,24,34),a);c.restore()
def elefante(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(60,50,100),(18,14,34),40,CI)
        for i in range(5):a=A(0,.35+.08*i);x=300+i*330;y=440+14*math.sin(t*2+i);caja(c,x-130,y-170,260,340,20,(CI,CO,AM,VE,RO)[i],tuple(v*.45 for v in (CI,CO,AM,VE,RO)[i]),a);cuerda(c,x,y-30,62,2+i,t+i,BL,7,a,.2,12);texto(c,f"teoría {i+1}",x,y+130,42,BL,a,"ExtraBold")
        rot(c,"¿cuál es la buena?",960,820,A(1,.35),68,AM)
    else:
        paisaje(m,t,dia=1,nubes=.2,monte=.4);c=m.lienzo(.4);k=1 if t>=q(4,.4) else (.0 if t<t4 else R(4,.2,4,.4));dato(c,"1995","",1650,170,A(2,.25,3),84,AM)
        c.save();elefante_(c,1000,660,1.45,t,1);c.restore();
        if k<1:c.saveLayer(None,pin(BL,1-k));[nube(c,820+i*150,520+(i%2)*190,1.5,.97,(214,220,236),(150,158,184)) for i in range(5)];c.restore()
        for i,(x,y,co,s,sx,sy,f) in enumerate(((330,980,CO,"¡una manguera!",270,470,(3,.02)),(1090,1010,CI,"¡un árbol!",1300,1010,(3,.38)),(760,1000,AM,"¡un abanico!",760,330,(3,.68)))):
            if i==2:x,y=700,1010
            persona(c,x,y,1.35,co,1,.6);caja(c,x-36,y-236,72,20,6,(30,30,44)) if t<q(4,.4) else None;rot(c,s,sx,sy,A(*f,4,.3),52,co)
        rot(c,"el mismo elefante",960,120,A(4,.45,5),68,VE,"ExtraBold")
        if t>=t5:panel(c,560,60,800,230,1);texto(c,"teoría M",960,170,100,AM,A(5,.4),"ExtraBold");texto(c,"¿M de...? nadie se puso de acuerdo",960,240,38,BL,A(5,.7),"Bold")
def membrana(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    def iman(c,x,y,a=1.):c.save();c.translate(x,y);[c.drawArc(skia.Rect.MakeLTRB(-90,-90,90,90),z0,90,False,pin(co,a,56)) for z0,co in((180,CO),(270,CI))];[(caja(c,X-28,0,56,70,2,co,None,a),caja(c,X-28,60,56,34,2,(230,232,240),None,a)) for X,co in((-90,CO),(90,CI))];c.restore()
    def clip(c,x,y,a=1.):poli(c,[(x-20,y-50),(x-20,y+56),(x+20,y+56),(x+20,y-70),(x-34,y-70),(x-34,y+74),(x+34,y+74),(x+34,y-30)],(226,230,242),a,8,6)
    if t<t2:
        c=fondo(m,t,(90,110,130),(36,46,62),0,BL)
        if t<q(1,.42):k=R(1,.1,1,.25) if t>=t1 else 0;caja(c,-10,800,1940,290,0,(190,150,110),(130,96,70));u=sm(k,.5,1);iman(c,960,lerp(170,330,k)-0);clip(c,960,lerp(745,500,u));rot(c,"¡arriba!",1300,470,A(1,.22),62,AM)
        else:m.cielo(90+t*.3,14,.6,.8);m.esfera(960,1240,640,0,rot=t*.03+1,T=t,L=(-.2,.6,.8));c=m.lienzo(.5);iman(c,960,170);clip(c,960,345);flecha(c,1080,360,1080,560,CO,A(1,.5),24);flecha(c,840,440,840,250,CI,A(1,.75),24);rot(c,"todo el planeta",1400,480,A(1,.5),56,CO);rot(c,"un imancito",520,360,A(1,.78),56,CI)
    elif t<t3:c=fondo(m,t,(60,50,100),(18,14,34),40,CI);[(caja(c,520+i*600-90,780-h,180,h,14,co,tuple(v*.5 for v in co),A(2,.05+.1*i)),rot(c,s,520+i*600,850,A(2,.05+.1*i),48,co)) for i,(h,co,s) in enumerate(((560,CI,"imán"),(10,CO,"gravedad")))];rot(c,"¿por qué tan débil?",960,970,A(2,.4),60,AM)
    elif t<t5:
        espacio(m,t,80,10,.6);c=m.lienzo(.6);f=lambda u,v:(960+(u-.5)*1500+(v-.5)*-420,600+(v-.5)*330+34*math.sin(u*7+t*1.6)+24*math.cos(v*6+u*4-t))
        P=[f(u,0) for u in np.linspace(0,1,40)]+[f(1,v) for v in np.linspace(0,1,14)]+[f(u,1) for u in np.linspace(1,0,40)]+[f(0,v) for v in np.linspace(1,0,14)];a=A(3,.05);q_=skia.Path();q_.addPoly([skia.Point(*p) for p in P],True);relleno(c,q_,(110,130,240),(60,50,150),.6*a,400,800);[poli(c,[f(u,v) for u in np.linspace(0,1,40)],BL,.3*a,2) for v in np.linspace(0,1,9)];[poli(c,[f(u,v) for v in np.linspace(0,1,14)],BL,.3*a,2) for u in np.linspace(0,1,17)]
        r=np.random.default_rng(3);[(lambda p:circ(c,*p,5+7*r.random(),(255,236,190),a,0,14))(f(r.random(),r.random())) for _ in range(40)];b=A(3,.65);x,y=f(.42,.5);persona(c,x,y+10,.9,CI,b);foton(c,*f(.2+(t*.15)%.6,.75),40,0,AM,b) if False else [circ(c,*f((t*.2+i*.03)%1,.72),7,AM,b*(1-i*.12),0,12) for i in range(7)];rot(c,"nuestro universo",1480,860,A(3,.2),52,(190,200,255));rot(c,"luz: pegada a la tela",560,930,b,46,AM)
        g=A(4,.05);[flecha(c,x+(i-2)*90,y-120 if s<0 else y+80,x+(i-2)*170,y+s*(300 if s<0 else 230),CO,g*(.5+.5*math.sin(t*3-i)),13) for i in range(5) for s in(-1,1)] if g else None;rot(c,"gravedad: se escapa",960,130,A(4,.3),64,CO)
    else:
        c=fondo(m,t,(70,60,90),(26,22,38),0);caja(c,-10,880,1940,210,0,(110,80,66),(76,54,48));caja(c,920,130,90,750,0,(170,150,140),(120,104,98));caja(c,250,560,220,320,14,(60,60,80),(34,34,48));[circ(c,360,y,70+6*abs(math.sin(t*9)),(110,114,140)) or circ(c,360,y,30,(40,42,60)) for y in(650,790)];[c.drawArc(skia.Rect.MakeLTRB(360-d,700-d,360+d,700+d),-60 if d<560 else -20,120 if d<560 else 40,False,pin(AM,.8*(1-d/760),10)) for d in((t*260+i*150)%760 for i in range(5)) if d<560];[flecha(c,360+math.cos(z)*200,600+math.sin(z)*180,360+math.cos(z)*380,600+math.sin(z)*330,AM,.7*A(5,.65),12) for z in(-2.4,-1.9,-1.3)];[c.drawArc(skia.Rect.MakeLTRB(1010-d,700-d,1010+d,700+d),-25,50,False,pin(AM,.35*(1-d/360),6)) for d in((t*200+i*120)%360 for i in range(3))];persona(c,1500,960,2.1,CI,1,.5);rot(c,"casi todo se va",420,200,A(5,.7),52,AM);rot(c,"llega poquito",1500,440,A(5,.35),52,CI)
def paisaje_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(60,40,110),(16,12,36),30,CI);[[poli(c,[(320+i*320+95*math.cos(z)*math.cos(h*1.05+t*.7+i),450+95*math.sin(z)*(.5+.5*math.sin(h*(1+i*.7)+t))) for z in np.linspace(0,2*PI,40)],(AM,CI,CO,VE)[(h+i)%4],.9*A(0,.1+.12*i),5,10) for h in range(2+i)] for i in range(5)];rot(c,"¿de cuántas formas?",960,820,A(0,.5),70,AM)
    elif t<t2:
        c=fondo(m,t,(40,40,80),(12,12,28),0);n=int(500*R(1,.15,1,.55));[texto(c,"0",150+(i+1)%42*39.5,170+(i+1)//42*58,44,(150,170,230),1,"Bold",sombra=False) for i in range(n)];texto(c,"1",150,170,50,AM,1,"ExtraBold");dato(c,"1 y 500 ceros","",960,520,A(1,.55),120,AM)
    elif t<t3:
        c=fondo(m,t,(40,40,80),(12,12,28),50,CI);[(caja(c,300,y,w,110,14,co,tuple(v*.5 for v in co),A(2,p)),texto(c,s,300,y-26,48,BL,A(2,p),"Bold","l"),texto(c,z,300+w+30,y+76,54,co,A(2,p),"ExtraBold","l")) for y,w,co,p,s,z in((330,190,CI,.15,"átomos del universo","80 ceros"),(640,1180,AM,.55,"formas posibles","500 ceros"))]
    else:
        espacio(m,t,80,12,.6);c=m.lienzo(.55);h=lambda x,k:560+k*95+70*math.sin(x*.011+k*1.9)+46*math.sin(x*.023+k*3.1)
        for k in range(5):
            P=[(x,h(x+(t*8*(k+1)),k)) for x in range(-20,1960,24)];co=((90,70,170),(76,60,150),(62,50,130),(48,40,108),(34,30,84))[k];qq=skia.Path();qq.addPoly([skia.Point(*p) for p in P+[(1960,1100),(-20,1100)]],True);relleno(c,qq,co,tuple(v*.4 for v in co),1,h(0,k)-120,1090)
            X=[i for i in range(1,len(P)-1) if P[i][1]>P[i-1][1] and P[i][1]>=P[i+1][1]]
            for j,i in enumerate(X):x,y=P[i];r=18+6*k;co2=(AM,CI,CO,VE,RO)[(j*3+k)%5];circ(c,x,y-r,r,co2,.9*A(3,.1+.1*k),0,18);circ(c,x-r*.3,y-r*1.3,r*.25,BL,.7*A(3,.1+.1*k))
        rot(c,"cada valle, un universo distinto",960,150,A(3,.2,4),60,AM);rot(c,"¿cuál es el nuestro?",960,150,A(4,.05,4,.4),68,CI);
        if t4<=t<t5:
            e=A(4,.4);circ(c,960,390,190,GR,e,16);[(c.save(),c.translate(960,390),c.rotate(i*24+t*8),c.translate(0,190),circ(c,0,26,22,AM if i else CO,e,9),caja(c,-6,46,12,90,3,AM if i else CO,None,e),caja(c,4,106,24,12,2,AM if i else CO,None,e),caja(c,4,84,18,12,2,AM if i else CO,None,e),c.restore()) for i in range(15)]
        rot(c,"¿existen todos?",620,300,A(5,.1),60,VE);rot(c,"¿o es rendirse?",1320,300,A(5,.7),60,CO)
def prueba(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(90,50,60),(28,16,24),30,CO);circ(c,960,400,210,(190,210,240),.18);circ(c,960,400,210,GR,1,26);linea(c,1110,550,1290,740,(150,100,70),1,50);texto(c,"¿?",960,455,150,BL,.6+.4*math.sin(t*3),"ExtraBold");rot(c,"ninguna",960,900,A(0,.8),110,CO,"ExtraBold")
    elif t<t2:
        c=fondo(m,t,(60,60,90),(18,20,34),30,CI);k=R(1,.05,1,.45);[linea(c,260+i*28,440 if i%10 else 390,260+i*28,540,(AM if i<=50*k else (90,96,120)),1,5) for i in range(51)];[texto(c,str(1970+i*10),260+i*280,610,40,BL,1,"Bold") for i in range(6)];dato(c,"+50 años","sin un experimento que decida",960,820,A(1,.25),100,AM)
    elif t<t3:
        c=fondo(m,t,(40,60,90),(10,16,30),0);[circ(c,960,470,r,(110,130,170),1,w) for r,w in((350,34),(250,5))];[circ(c,960+350*math.cos(s*t*3),470+350*math.sin(s*t*3),14,(CI,CO)[s>0],1,0,24) for s in(-1,1)];u=(t%2.1)/2.1;[linea(c,960+60*u*math.cos(z),470+60*u*math.sin(z),960+230*u*math.cos(z),470+230*u*math.sin(z),(AM,CI,VE)[i%3],1-u,5,8) for i,z in enumerate(np.linspace(0,6.2,22))];rot(c,"por ahora, silencio",960,960,A(2,.65),66,CO)
    elif t<t4:
        c=fondo(m,t,(70,50,90),(22,16,34),0);k=R(3,.3,3,.55);y=lerp(-20,130,k);linea(c,560,430-y,1360,430+y,GR,1,18);forma(c,[(900,860),(960,430),(1020,860)],(120,126,150),(70,76,96));[(linea(c,X,430+s*y,X-110,600+s*y,GR,1,5),linea(c,X,430+s*y,X+110,600+s*y,GR,1,5),caja(c,X-140,600+s*y,280,24,10,GR)) for X,s in((570,-1),(1350,1))];cuerda(c,570,520-y,56,5,t,AM,7,1);caja(c,1290,520+y,120,80,8,CI,(50,110,170));rot(c,"belleza",570,760-y,1,54,AM);rot(c,"pruebas",1350,760+y,1,54,CI);rot(c,"la naturaleza no tiene que ser elegante",960,980,A(3,.6),50,BL)
    else:
        c=fondo(m,t,(80,80,60),(28,28,28),0);persona(c,560,960,2.5,CI,1,.5);persona(c,1360,960,2.5,CO,1,.5);a=A(4,.08);caja(c,250,170,640,230,40,BL,(214,222,240),a);texto(c,"es el mejor camino",570,300,54,(40,60,120),a,"ExtraBold",sombra=False);b=A(4,.45);caja(c,1030,170,640,230,40,BL,(240,216,216),b);texto(c,"nos enamoramos",1350,275,54,(140,40,50),b,"ExtraBold",sombra=False);texto(c,"del mapa",1350,340,54,(140,40,50),b,"ExtraBold",sombra=False);forma(c,[(560,396),(620,396),(580,450)],(214,222,240),None,a);forma(c,[(1300,396),(1360,396),(1340,450)],(240,216,216),None,b);rot(c,"la ciencia es una conversación",960,1020,A(5,.65),54,AM)
def carabela(c,x,y,e,t):
    c.save();c.translate(x,y);c.rotate(3*math.sin(t*2));c.scale(e,e);relleno(c,ruta([(-190,-60),(-170,50,-120,60),(0,74,110,60),(180,30,210,-50),(120,-10,0,-10),(-110,-10,-120,-60),(-150,-64,-190,-60)]),(150,96,58),(86,52,34),1,-60,70);[linea(c,-160,8+i*18,176-i*18,8+i*18,(70,42,28),.7,3) for i in range(3)]
    for X,h,w in((-90,210,56),(20,270,80),(120,190,50)):
        linea(c,X,-10,X,-h,(96,62,40),1,9);b=14+5*math.sin(t*2+X);[relleno(c,ruta([(X-w,y0),(X+b,y0+(y1-y0)*.2,X+b,y0+(y1-y0)*.8),(X+b,y1,X-w,y1),(X-w*.4,(y0+y1)/2,X-w,y0)][:1]+[(X+w,y0),(X+w+b*2,(y0+y1)/2,X+w,y1),(X-w,y1),(X-w+b*2,(y0+y1)/2,X-w,y0)]),(250,244,226),(214,200,170),1,y0,y1) for y0,y1 in((-h+14,-60),)]
        if X==20:linea(c,X+b*.6,-h+50,X+b*.6,-90,(210,60,60),1,12);linea(c,X-34,-h*.62,X+54,-h*.62,(210,60,60),1,12)
        forma(c,[(X,-h),(X+44,-h-12),(X,-h-24)],(230,80,70))
    c.restore()
def util(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(60,90,80),(18,30,30),40,VE);cuerda(c,960,430,190,5,t,AM,12,1,.2,26);rot(c,"¿tiempo perdido? tampoco",960,820,A(0,.4),66,VE)
    elif t<t3:
        c=fondo(m,t,(50,60,100),(14,18,34),40,CI)
        ficha(c,380,480,480,560,"matemáticas","nuevas",A(1,.1),AM,lambda c:[poli(c,[(105*math.cos(z)*math.cos(h*.6+t*.6),-40+105*math.sin(z)*(.4+.5*math.sin(h+t*.4))) for z in np.linspace(0,2*PI,40)],AM,.8,3) for h in range(6)]);ficha(c,960,480,480,560,"agujeros negros","qué pasa con lo que cae",A(2,.05),CO,lambda c:(circ(c,0,-40,110,CO,.8,20,20),circ(c,0,-40,84,(4,4,10))));ficha(c,1540,480,480,560,"materiales","rarísimos",A(2,.6),CI,lambda c:[(circ(c,-80+i*54+(j%2)*27,-110+j*46,15,CI if (i+j)%2 else VE)) for i in range(4) for j in range(4)])
    elif t<t4:
        c=fondo(m,t,(40,50,90),(10,14,28),0);k=.5+.5*math.sin(t*1.2-1.2);n=34;r=np.random.default_rng(1);C=r.random((13,n))
        for j in range(13):
            for i in range(n):v=C[j,i]*.35+.45+.2*math.sin(i*.4+j*.5+t*1.5);g=5*A(3,.5);caja(c,280+i*40+g/2,220+j*40+g/2,40-g,40-g,2,(60*v,120*v,255*v))
        rot(c,"¿un espacio hecho de píxeles?",960,860,A(3,.4),64,CI)
    elif t<t5:
        c=fondo(m,t,(90,130,100),(30,56,50),0);caja(c,520,130,880,460,16,(40,84,70),(26,58,50));cuerda(c,760,340,90,4,t,AM,7,.8);[caja(c,1040+i*52,260+j*52,46,46,4,CI,None,.7) for i in range(4) for j in range(3)];texto(c,"¿?",960,370,120,BL,A(4,.5),"ExtraBold");caja(c,-10,880,1940,210,0,(150,110,80),(110,78,58));[(persona(c,400+i*280,900,1.15,(CO,CI,AM,VE,RO)[i],1,.9 if i==2 and t>q(4,.6) else 0),caja(c,400+i*280-80,880,160,90,8,(210,160,110),(160,114,76))) for i in range(5)];rot(c,"quizás está hoy en la escuela",960,1030,A(4,.6),50,AM)
    else:agua(m,t,700,16,.9);c=m.lienzo(.4);k=R(5,.05,5,.6);relleno(c,ruta([(1500,1090),(1450,760,1600,680),(1760,600,1930,620),(1930,1090)]),(120,180,100),(180,150,90),1,600,1090);[arbol(c,1660+i*110,680-i*20,1.2) for i in range(3)];carabela(c,lerp(220,1230,k),715+10*math.sin(t*2),1.5,t);rot(c,"destino: la India",420,250,A(5,.1),54,BL);linea(c,190,240,650,240,CO,A(5,.5),9);rot(c,"¡un continente!",1560,400,A(5,.45),58,AM)
def cierre(m,t,q):c=fondo(m,t,(70,50,110),(18,12,36),50,CI);cuerda(c,1450,460,220,5,t,AM,12,1-sm(t,q(5)-.4,q(5)),.2,28);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):m.cielo(80,10,.6,.8);c=m.lienzo(.6);cuerda(c,1430,540,330,6,2.2,AM,22,1,.2,44);cuerda(c,1430,540,170,4,1,CI,15,1,.2,30);return c
