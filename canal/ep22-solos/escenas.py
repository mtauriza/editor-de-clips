from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140);MA=dict(A=(.62,.22,.10),B=(.80,.38,.20))
def noche(m,t,**k):paisaje(m,t,dia=0,monte=k.pop("monte",.5),estrellas=1.2,**k);return m.lienzo(.6)
def plato(c,x,y,e,ang=0,a=1.,t=0):
    c.save();c.translate(x,y);c.scale(e,e);forma(c,[(-70,260),(70,260),(26,0),(-26,0)],(150,156,178),(90,96,120),a);c.save();c.rotate(ang);relleno(c,ruta([(-230,-90),(-150,60,0,64),(150,60,230,-90),(0,-20,-230,-90)]),(226,230,242),(130,138,164),a,-90,64);c.drawOval(skia.Rect.MakeLTRB(-230,-122,230,-58),pin((90,98,126),a));[linea(c,X,-90,0,-230,(190,196,214),a,6) for X in(-150,150)];circ(c,0,-234,16,CO,a);c.restore();c.restore()
def gancho(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=noche(m,t);[plato(c,x,y,e,18,1) for x,y,e in((500,760,.55),(1450,760,.55),(960,800,1.15))];k=A(0,.45);[c.drawArc(skia.Rect.MakeLTRB(1250-r,180-r,1250+r,180+r),110,60,False,pin(AM,k*(1-r/700),8)) for r in ((t*260+i*140)%700 for i in range(5))];dato(c,"72 segundos","15 de agosto de 1977",400,260,A(0,.7),84,AM)
    elif t<t2:
        c=fondo(m,t,(120,96,80),(50,38,40),0,AM);caja(c,260,80,1400,920,6,(246,244,232),(226,222,206));[caja(c,260,80+i*92,1400,46,0,(206,230,210),None,.6) for i in range(10)];r=np.random.default_rng(5)
        for i in range(15):
            for j in range(26):
                s="6EQUJ5"[i-5] if j==9 and 5<=i<=10 else (str(r.integers(1,4)) if r.random()<.35 else "");texto(c,s,360+j*48,150+i*56,38,(50,54,70),1,"Bold",sombra=False) if s else None
        k=R(1,.45,1,.6);c.drawArc(skia.Rect.MakeLTRB(738,380,846,780),-90,360*k,False,pin((220,40,50),1,9));k=A(1,.75);c.save();c.translate(560,600);c.rotate(-12);texto(c,"Wow!",0,0,150,(220,40,50),k,"ExtraBold",sombra=False);c.restore();linea(c,1100,900,1100+300,760,(200,40,50),A(1,.4),26);forma(c,[(1100,900),(1078,926),(1086,884)],(250,220,180),None,A(1,.4))
    elif t<t3:c=espacio(m,t);poli(c,[(300+i*13.2,540+3*math.sin(i*1.7+t*20)-(260*math.exp(-((i-50)/3.5)**2) if i<100 else 0)*max(0,1-(t-t2)*.35)) for i in range(101)],VE,1,6,12);rot(c,"nunca más se repitió",960,800,A(2,.05),64,BL)
    elif t<t4:c=noche(m,t,monte=.9);persona(c,960,960,1.7,CI);rot(c,"¿hay alguien ahí?",960,300,A(3,.02),90,AM,"ExtraBold")
    else:c=noche(m,t,monte=.9);persona(c,960,1010,1.5,CI,1,1);titulo(c,t,q.f[4]-.2,"¿Estamos solos?","la pregunta más grande",140)
def cuentas(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:m.cielo(90+t*.2,8,.6,.4);galaxia(m,960,560,620,.42,.3,t*.05);c=m.lienzo(.7);dato(c,"100.000.000.000","de estrellas, por lo menos",960,190,A(0,.4),90,AM);dato(c,"%s"%f"{int((t-t1)*1):,}".replace(",","."),"una por segundo...",420,850,A(1,.05),64,CI) if t>=t1 else None;dato(c,"3.000 años","sin dormir",1480,850,A(1,.55),76,CO)
    elif t<t3:
        m.cielo(90,8,.6,.3);r=np.random.default_rng(3);[galaxia(m,1920*r.random(),1080*r.random(),30+70*r.random()**2,.3+.6*r.random(),6*r.random(),t*.05,.9,((.6,.7,1.),(1.,.8,.6))[i%2]) for i in range(26)];c=m.lienzo(.6);rot(c,"cientos de miles de millones más",960,540,A(2,.35),62,AM)
    elif t<t4:paisaje(m,t,dia=0,ocaso=.7,monte=0,estrellas=1.2);c=m.lienzo(.6);caja(c,-10,820,1940,90,0,(40,70,120),(30,50,90));playa(c,t,880,.6);r=np.random.default_rng(4);[circ(c,1920*r.random(),930+150*r.random(),2+2*r.random(),(255,226,170),.6) for _ in range(500)];rot(c,"más estrellas que granos de arena",960,300,A(3,.2),62,AM)
    else:
        c=fondo(m,t,(70,50,60),(16,12,26),40,AM);relleno(c,ruta([(300,1090),(420,860,760,820),(960,800,1160,820),(1500,860,1620,1090)]),PIEL,(170,120,96),1,800,1090);k=R(4,.3,4,.9);circ(c,960,780,20,AM,1,0,40+60*k);resplandor(c,960,780,260,AM,.3+.4*k);rot(c,"el Sol",960,690,A(4,.35),50,AM);a=A(4,.6);circ(c,960,780,220,CI,.5*a,3,0,[8,10]);bola(c,960+220*math.cos(t),780+220*math.sin(t)*.4,7,CI,a,24);rot(c,"¿el único con alguien?",960,300,A(5,.1),70,CI)
def estrella_(c,x,y,R,co=(255,220,150),br=1.):resplandor(c,x,y,R*2.4,co,.55*br);circ(c,x,y,R,tuple(v*(.75+.25*br) for v in co));circ(c,x-R*.1,y-R*.1,R*.8,(255,240,206),.5*br)
def mundos(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=espacio(m,t,k=.6);n=0 if t<t1 else int(6000*R(1,0,1,.5)**2);r=np.random.default_rng(8)
        for i in range(min(260,n//23)):a_=i*2.4;d=250+430*math.sqrt(i/260);bola(c,960+d*1.35*math.cos(a_),540+d*.75*math.sin(a_),7+13*r.random(),(CI,AM,CO,VE,VI,GR)[i%6],1,10)
        dato(c,("+"+f"{n:,}".replace(",",".")) if n>5900 else f"{n:,}".replace(",","."),"planetas conocidos fuera del sistema solar",960,540,1,150,AM);rot(c,"1992" if t<t1 else "hoy",960,790,1,56,CI)
    elif t<t3:
        c=espacio(m,t,k=.6);u=((t-t2)*.22)%1;x=lerp(300,1620,u);d=abs(x-960)<250;estrella_(c,960,420,230,br=.88 if d else 1);circ(c,x,430,34,(10,12,26));panel(c,460,770,1000,240,1);P=[(490+i*9.4,820+(70 if abs(lerp(300,1620,i/100)-960)<230 else 0)+3*math.sin(i*2.)) for i in range(max(2,int(u*100)))];poli(c,P,AM,1,6,8);texto(c,"luz",410,860,44,AM,1,"Bold")
    elif t<t4:
        c=noche(m,t);relleno(c,ruta([(-10,1090),(-10,980),(700,930,1100,1000),(1930,1090)]),(60,60,80),(30,30,46),1,930,1090);u=(t-t3)*.5;br=.72 if (u%1)>.42 and (u%1)<.58 else 1;forma(c,[(520,960),(720,960),(680,460),(560,460)],BL,(190,196,214));[caja(c,532+i*5,820-i*130,176-i*10,60,0,CO) for i in range(3)];caja(c,540,380,160,90,8,(60,66,90));forma(c,[(530,380),(710,380),(620,300)],CO);resplandor(c,620,424,330,(255,230,150),br);forma(c,[(700,424),(1930,220),(1930,560)],(255,236,170),None,.35*br);circ(c,620,424,34,(255,246,200),br);x=lerp(1000,300,u%1);w=math.sin(t*30);[relleno(c,ruta([(x,424),(x+s*30,424-30*abs(w),x+s*34,424-6)]),(180,160,140),(120,100,90),1,380,430) for s in(-1,1)];circ(c,x,424,8,(130,110,96));rot(c,"no ves la polilla: ves que baja la luz",1300,850,A(3,.55),50,AM)
    elif t<t5:
        c=espacio(m,t);r=np.random.default_rng(6)
        for i in range(12):x=230+(i%4)*490;y=230+(i//4)*310;estrella_(c,x,y,34,((255,220,150),(255,150,110),(170,200,255))[i%3]);n=2+i%3;[(c.drawOval(skia.Rect.MakeLTRB(x-60-j*34,y-(60+j*34)*.4,x+60+j*34,y+(60+j*34)*.4),pin(BL,.25,2)),bola(c,x+(60+j*34)*math.cos(t*(1.4-.3*j)+i+j),y+(60+j*34)*.4*math.sin(t*(1.4-.3*j)+i+j),9,(CI,CO,VE)[j%3],A(4,.1+.02*i),12)) for j in range(n)]
        rot(c,"más planetas que estrellas",960,540,A(4,.55),72,AM,"ExtraBold")
    else:
        m.cielo(90+t*.3,8,.6,.6);W3=((360,.08,((.05,.16,.55),(.35,.55,.95)),"lluvia de vidrio"),(960,.35,((.75,.50,.30),(.95,.80,.55)),"dos soles"),(1560,.62,((.01,.01,.02),(.05,.04,.06)),"más negro que el carbón"))
        for i,(x,u,(A_,B_),s) in enumerate(W3):
            if A(5,u)>.02:m.esfera(x,520,200,2,rot=t*.1,T=t*.2,A=A_,B=B_,L=(-.5,.4,.75),luz=A(5,u))
        c=m.lienzo(.6);r=np.random.default_rng(2);[linea(c,(xx:=180+360*r.random()+((t*500)%80)),(yy:=330+380*r.random()),xx+34,yy+6,(200,236,255),.8*A(5,.08),4) for _ in range(30)];[estrella_(c,x,y,R_,co,A(5,.35)) for x,y,R_,co in((840,170,44,(255,220,150)),(980,140,30,(255,150,110)))] if A(5,.35)>.02 else None;[rot(c,s,x,850,A(5,u),48,(CI,AM,GR)[i]) for i,(x,u,_,s) in enumerate(W3)]
def bol(c,x,y,co,t,hum=0,hielo=0):
    relleno(c,ruta([(x-190,y),(x-165,y+170,x,y+176),(x+165,y+170,x+190,y)]),BL,(180,186,206),1,y,y+176);c.drawOval(skia.Rect.MakeLTRB(x-190,y-34,x+190,y+34),pin((214,218,230)));c.drawOval(skia.Rect.MakeLTRB(x-170,y-27,x+170,y+27),pin(co));[bruma(c,x+(i%3-1)*70+20*math.sin(t*2+i),y-30-((t*110+i*50)%260),24+((t*110+i*50)%260)*.14,BL,hum*.6*(1-((t*110+i*50)%260)/260)) for i in range(9)];[(c.save(),c.translate(x-90+i*60,y-8+(i%2)*8),c.rotate(i*30+12),caja(c,-26,-26,52,42,8,(220,242,255),(150,200,240),hielo),c.restore()) for i in range(4)] if hielo else None
def ricitos(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(130,96,76),(56,36,34),0,AM);caja(c,-10,800,1940,290,0,(150,104,70),(96,64,44));bol(c,440,650,(230,90,50),t,1*A(0,.4));bol(c,960,650,(150,190,220),t,0,A(0,.6));bol(c,1480,650,(240,180,90),t,.25);[rot(c,s,x,950,A(0,u),54,co) for s,x,u,co in(("caliente",440,.42,CO),("fría",960,.64,CI),("justo",1480,.8,VE))]
    elif t<t3:
        c=espacio(m,t,k=.7);sx,sy=60,540;[c.drawArc(skia.Rect.MakeLTRB(sx-r,sy-r,sx+r,sy+r),-60,120,False,pin(co,a,w)) for r,co,a,w in((560,CO,.16,300),(960,VE,.22+.12*A(2,.02),380),(1480,CI,.14,520))];estrella_(c,sx,sy,190);D=((560,-14,CO,.15,"hierve"),(960,4,VE,.62,"agua líquida"),(1480,-7,CI,.35,"se congela"))
        for r,g,co,u,s in D:x=sx+r*math.cos(math.radians(g));y=sy+r*math.sin(math.radians(g));bola(c,x,y,64,((190,100,70),(80,170,220),(210,232,250))[(CO,VE,CI).index(co)],1,20);rot(c,s,x,y+130,A(1,u),46,co)
        [bruma(c,sx+560*.97+20*math.sin(t+i),sy-135-60-((t*70+i*40)%120),20,BL,.4*A(1,.15)) for i in range(4)];rot(c,"zona habitable",1020,180,A(2,.05),66,VE)
    elif t<t4:m.cielo(90,8,.6,.4);galaxia(m,960,540,640,.5,.3,t*.05);c=m.lienzo(.7);r=np.random.default_rng(7);[(lambda z,d:bola(c,960+d*math.cos(z)*math.cos(.3)-d*.5*math.sin(z)*math.sin(.3),540+d*math.cos(z)*math.sin(.3)+d*.5*math.sin(z)*math.cos(.3),6,VE,A(3,.3)*(.5+.5*math.sin(t*3+z*9)),18))(r.random()*6.28,560*r.random()**.6) for _ in range(120)];dato(c,"cientos de millones","de candidatos, quizás",960,930,A(3,.4),76,VE)
    else:c=fondo(m,t,(120,110,120),(50,46,60),0,AM);caja(c,-10,850,1940,240,0,(190,180,176),(130,122,124));caja(c,660,520,600,340,16,(90,96,116),(56,60,78));caja(c,720,600,480,220,10,(24,24,32));[circ(c,780+i*120,560,18,(200,204,216)) for i in range(4)];[c.drawOval(skia.Rect.MakeLTRB(740+i*250,500,940+i*250,530),pin((40,42,54))) for i in(0,1)];caja(c,770,410,140,100,12,(200,70,60));caja(c,380,520,240,340,10,(210,214,226),(160,166,184));persona(c,1500,1010,2.3,(80,84,110),.18);texto(c,"?",1500,620,220,AM,A(4,.5),"ExtraBold");rot(c,"habitable ≠ habitado",960,190,A(4,.05),72,AM,"ExtraBold")
def tardi(c,x,y,e,t,a=1.):
    c.save();c.translate(x,y);c.rotate(6*math.sin(t));c.scale(e,e);co=(214,176,140);[c.drawPath(ruta([(-130+i*84,50),(-140+i*84+10*math.sin(t*4+i),110,-120+i*84+16*math.sin(t*4+i),130)]),pin((176,136,106),a,34)) for i in range(4)];relleno(c,ruta([(-210,20),(-220,-90,-90,-110),(60,-130,160,-80),(250,-60,240,10),(220,70,60,76),(-160,84,-210,20)]),co,(150,108,84),a,-120,80);[c.drawPath(ruta([(-120+i*76,-108),(-140+i*76,-20,-120+i*76,72)]),pin((150,108,84),.7*a,6)) for i in range(4)];circ(c,236,-14,26,(120,80,66),a);circ(c,238,-14,12,(50,30,30),a);circ(c,186,-48,9,(30,24,30),a);c.restore()
def terca(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1:c=fondo(m,t,(70,80,80),(24,28,34),0,VE);caja(c,-10,800,1940,290,0,(120,116,120),(76,72,80));poli(c,[(300,830),(620,860),(930,830),(1200,880),(1600,850)],(40,38,46),1,14);k=R(0,.1,0,.8);c.drawPath(ruta([(930,836),(900,836-200*k,950,836-380*k)]),pin((90,180,90),1,16));[relleno(c,ruta([(925+i*6,836-(150+i*110)*k),(925+s*140*k,836-(230+i*110)*k,925+s*170*k,836-(170+i*110)*k),(925+s*90*k,836-(130+i*110)*k,925+i*6,836-(150+i*110)*k)]),(110,200,100),(60,140,70),1,400,836) for i,s in((0,-1),(1,1))];k2=A(0,.75);[circ(c,950+50*math.cos(z)*k2,836-380*k+50*math.sin(z)*k2,30*k2,AM) for z in np.arange(0,6.2,1.05)];circ(c,950,836-380*k,24*k2,(180,100,50));rot(c,"la vida es terca",960,200,A(0,.3),70,VE)
    elif t<t2:
        D=(("chorros a 300 °C",.03,CO),("hielo",.45,CI),("lagos de ácido",.55,AM),("dentro de la roca",.72,GR));c=fondo(m,t,(16,34,60),(4,8,20),0,CI);[(caja(c,60+i*455,170,420,640,20,A_,B_,A(1,u)),rot(c,s,270+i*455,880,A(1,u),40,co)) for i,((s,u,co),(A_,B_)) in enumerate(zip(D,(((14,30,56),(6,12,26)),((190,226,250),(110,160,210)),((220,200,60),(120,150,40)),((110,96,90),(60,52,52)))))]
        relleno(c,ruta([(190,810),(210,600,230,520),(310,520),(330,600,350,810)]),(90,70,64),(50,40,42),A(1,.03),520,810);[bruma(c,270+16*math.sin(t+i),510-((t*110+i*40)%300),20+((t*110+i*40)%300)*.12,(60,60,70),.7*(1-((t*110+i*40)%300)/300)) for i in range(9)];[linea(c,140+i*24+(i>4)*60,800,140+i*24+(i>4)*60+8*math.sin(t*2+i),720,(236,226,220),A(1,.1),9) or circ(c,140+i*24+(i>4)*60+8*math.sin(t*2+i),714,9,CO,A(1,.1)) for i in range(9)];r=np.random.default_rng(3);[c.drawOval(skia.Rect.MakeXYWH(560+j*455+300*r.random(),240+500*r.random(),34,16),pin((VE,CO,CI)[j],A(1,(.5,.6,.78)[j]))) for j in range(3) for _ in range(14)]
    elif t<t3:c=espacio(m,t);tardi(c,960,540,2.1,t);dato(c,"½ milímetro","oso de agua",380,220,A(2,.15),72,AM);dato(c,"10 días","en el espacio, sin traje",1500,880,A(2,.55),84,CO)
    elif t<t4:
        c=fondo(m,t,(90,50,40),(24,14,26),40,AM);linea(c,160,600,1760,600,BL,.7,8);X=lambda ma:160+1600*(4540-ma)/4540;[circ(c,X(v),600,18,co,A(3,u),0,20) or rot(c,s,X(v)+dx,600+dy,A(3,u),44,co) for v,s,u,co,dy,dx in((4540,"nace la Tierra",.05,CO,100,120),(3700,"¡ya hay vida!",.5,VE,-90,60),(0,"hoy",.05,CI,-90,-20))];linea(c,X(3700),600,X(3700)+1300*A(3,.6),600,VE,A(3,.6),12,10);rot(c,"apareció rápido",960,300,A(3,.1),66,AM)
    else:c=fondo(m,t,(50,60,110),(14,16,40),50,CI);persona(c,960,980,2.4,CI);[rot(c,s,x,420,A(4,u),58,co) for s,x,u,co in(("¿es fácil?",470,.1,VE),("¿pura suerte?",1450,.35,AM))];rot(c,"con un solo ejemplo no se puede saber",960,200,A(4,.65),54,BL)
def vecinos(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        m.cielo(90+t*.3,8,.6,.7);m.esfera(400,500,200,2,rot=t*.1,T=t*.1,L=(-.5,.3,.8),**MA);m.esfera(960,500,180,2,rot=t*.1,T=t*.05,A=(.70,.62,.55),B=(.95,.93,.90),L=(-.5,.3,.8));m.esfera(1520,500,140,2,rot=t*.1,T=t*.05,A=(.82,.88,.95),B=(1.,1.,1.),L=(-.5,.3,.8));c=m.lienzo(.6);[rot(c,s,x,820,A(0,u),58,co) for s,x,u,co in(("Marte",400,.35,CO),("Europa",960,.5,AM),("Encélado",1520,.65,CI))]
    elif t<t2:
        c=fondo(m,t,(220,150,110),(150,80,56),0,BL);w=1-R(1,.32,1,.55);relleno(c,ruta([(-10,1090),(-10,620),(500,560,900,640),(1400,720,1930,600),(1930,1090)]),(180,96,64),(100,46,34),1,560,1090);P=ruta([(700,640),(560,760,860,820),(1200,900,900,1090),(1300,1090),(1500,880,1120,780),(860,720,860,645)]);relleno(c,P,(140,72,50),(90,40,32),1,640,1090);relleno(c,P,(90,180,220),(30,90,150),w,640,1090);resplandor(c,960,300,900,(120,190,240),.5*w);k=A(1,.75);caja(c,1300,800,200,70,12,(220,222,232),(150,154,170),k);[circ(c,1320+i*80,890,30,(50,52,66),k) for i in range(3)];linea(c,1460,800,1460,690,(200,204,216),k,10);caja(c,1430,650,70,46,8,(220,222,232),None,k);dato(c,"hace 3.500 millones de años" if w>.5 else "hoy","ríos y lagos" if w>.5 else "desierto helado",960,220,1,70,CI if w>.5 else CO)
    elif t<t4:
        en=t>=t3;m.cielo(90+t*.2,8,.6,.7);m.esfera(1560,250,190 if not en else 170,2,rot=t*.1,T=t*.1,A=(.70,.45,.30) if not en else (.82,.70,.48),B=(.95,.85,.70) if not en else (.96,.88,.68),L=(-.6,.2,.7));c=m.lienzo(.6);
        if en:c.save();c.translate(1560,250);c.rotate(-16);[c.drawArc(skia.Rect.MakeLTRB(-w,-w*.2,w,w*.2),0,180,False,pin((226,206,160),.9,14)) for w in(230,266)];c.restore()
        y=520;relleno(c,ruta([(-10,1090),(-10,y+30),(960,y-50,1930,y+30),(1930,1090)]),(30,100,170),(6,24,60),1,y,1090);relleno(c,ruta([(-10,y+170),(-10,y+30),(960,y-50,1930,y+30),(1930,y+170),(960,y+90,-10,y+170)]),(230,242,252),(160,200,236),1,y-20,y+170);relleno(c,ruta([(-10,1090),(-10,1000),(500,960,960,1010),(1500,1050,1930,980),(1930,1090)]),(80,66,64),(50,40,44),1,960,1090);[poli(c,[(x,y+(-6 if 400<x<1500 else 20)),(x+30,y+50),(x-10,y+110)],(190,110,80) if not en else (110,170,220),.8,8) for x in range(140,1900,220)];rot(c,"hielo",300,630,1,48,(60,110,170) if 0 else CI);rot(c,"océano",300,830,A(2+en,.3),58,CI)
        if not en:dato(c,"más agua","que toda la Tierra",960,830,A(2,.55),76,AM);rot(c,"Europa",400,300,A(2,.05),72,AM)
        else:
            r=np.random.default_rng(3);[(lambda u,s:circ(c,860+s*300*u,y-10-560*u*(1-.35*u),4+7*r.random(),(226,242,255),.9*(1-u),0,8))((t*.35+r.random())%1,r.random()*2-1) for _ in range(150)];rot(c,"Encélado",330,250,A(3,.02),72,CI);[rot(c,s,960+i*460-80,880,A(3,.6+.15*i),50,co) for i,(s,co) in enumerate((("sal",BL),("moléculas orgánicas",VE)))]
    elif t<t5:
        m.cielo(90+t*1.,8,.6,.9);m.esfera(1560,540,230,2,rot=t*.1,T=t*.05,A=(.70,.62,.55),B=(.95,.93,.90),L=(-.6,.3,.7));c=m.lienzo(.6);x=360+(t-t4)*40;y=560;[caja(c,x-300+s*0+(0 if s<0 else 360),y-34,240,68,4,(70,100,190),(40,56,120)) for s in(-1,1)];[linea(c,x-300+j*48+(0 if s<0 else 360),y-34,x-300+j*48+(0 if s<0 else 360),y+34,(150,176,230),.8,3) for s in(-1,1) for j in range(6)];caja(c,x-60,y-60,120,120,10,(220,190,110),(150,120,60));circ(c,x,y-84,44,BL);circ(c,x,y-84,34,(200,206,222));dato(c,"Europa Clipper","llega en 2030",620,250,A(4,.2),76,AM)
    else:c=fondo(m,t,(40,80,80),(10,24,34),40,VE);circ(c,960,470,300,(20,40,50));circ(c,960,470,300,BL,.8,10);c.save();c.translate(960,470);c.rotate(t*12);relleno(c,ruta([(-120,0),(-120,-60,-60,-60),(60,-60),(120,-60,120,0),(120,60,60,60),(-60,60),(-120,60,-120,0)]),(130,226,150),(60,150,90),A(5,.05),-60,60);[c.drawPath(ruta([(120,0),(170,-40+j*40+14*math.sin(t*5+j),220,(-30+j*30)+20*math.sin(t*5+j))]),pin((130,226,150),A(5,.05),6)) for j in range(3)];c.restore();rot(c,"una sola bacteria lo cambia todo",960,900,A(5,.25),62,VE)
def aire(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=espacio(m,t,k=.6);estrella_(c,240,470,260);x,y=900,470;circ(c,x,y,150,(120,200,255),.35);circ(c,x,y,112,(40,70,110));[flujo(c,[(420,y+s*132),(1300,y+s*90)],t,4,.4,(255,236,170),1,11,14,40) for s in(-1,1)];[linea(c,430,y+i*30,x-115,y+i*30,(255,236,170),.4,5) for i in(-3,-2,-1,0,1,2,3)]
        if t>=t1:
            for i in range(140):caja(c,1300+i*3.6,y-120,4.2,240,0,arco_iris(int(i/20)),None,A(1,.1))
            [caja(c,1300+x_,y-120,16,240,0,(10,10,20),None,A(1,.45+.08*j)) for j,x_ in enumerate((60,190,236,400))];[texto(c,s,1308+x_,y+180,40,BL,A(1,.5+.08*j),"Bold") for j,(x_,s) in enumerate(((60,"agua"),(213,"metano"),(400,"CO₂")))];rot(c,"como una huella digital",1500,850,A(1,.72),52,AM)
        else:rot(c,"no podemos ir, pero sí «olerlos»",960,900,A(0,.45),58,CI)
    elif t<t3:
        paisaje(m,t,dia=1,nubes=.3,monte=.9);c=m.lienzo(.4);k=1-R(2,.55,2,.7)*(1-R(2,.85,2,.95));[arbol(c,x,950,2.2*max(.01,k)) for x in(220,480,1500,1760)];r=np.random.default_rng(5);[bola(c,(r.random()*1920+t*40)%1920,200+620*r.random(),13,CI,.9*(1 if i<60*(.25+.75*k) else 0),12) for i in range(60)];persona(c,960,980,2.3,AM);rot(c,"oxígeno: alguien lo repone",960,130,A(2,.15),60,CI)
    elif t<t4:m.cielo(90+t*.3,8,.6,.8);m.esfera(960,520,290,2,rot=t*.1,T=t*.1,A=(.10,.35,.45),B=(.55,.80,.70),L=(-.6,.3,.7));c=m.lienzo(.6);circ(c,960,520,310,CI,.5,14,30);rot(c,"si allí también hay...",960,950,A(3,.2),60,VE)
    elif t<t5:
        c=fondo(m,t,(90,80,80),(34,28,36),0,AM);[(c.save(),c.translate(x,y),c.rotate(g),caja(c,-330,-230,660,460,6,(248,244,232),(224,218,202),a),caja(c,-300,-200,600,50,0,(40,44,60),None,a),texto(c,s,0,-60,62,(30,32,44),a,"ExtraBold",sombra=False),texto(c,s2,0,20,62,(30,32,44),a,"ExtraBold",sombra=False),[caja(c,-300,70+i*36,600-(i%2)*120,14,4,(180,174,164),None,a) for i in range(4)],c.restore()) for x,y,g,s,s2,a in((560,480,-6,"¿SEÑALES","DE VIDA?",A(4,.1)),(1330,520,5,"MUNDO K2-18b","SORPRENDE",A(4,.3)))];k=A(4,.72);c.save();c.translate(960,600);c.rotate(-12);caja(c,-380,-80,760,150,14,(200,40,50),None,k);texto(c,"SIN CONFIRMAR",0,22,84,BL,k,"ExtraBold",sombra=False);c.restore()
    else:c=fondo(m,t,(40,50,90),(12,14,34),40,CI);[(circ(c,480+i*480,470,150,CI,A(5,.1+.2*i),14),circ(c,480+i*480,470,140,(120,200,240),.18*A(5,.1+.2*i)),linea(c,590+i*480,580,690+i*480,690,CI,A(5,.1+.2*i),26),texto(c,("1","2","3")[i],480+i*480,510,120,BL,A(5,.1+.2*i),"ExtraBold")) for i in range(3)];rot(c,"noticia más grande = más revisiones",960,880,A(5,.4),58,AM)
def oreja(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        c=noche(m,t);[plato(c,x,y,e,-14+6*math.sin(t*.3),1) for x,y,e in((360,800,.8),(1560,800,.8))];[c.drawArc(skia.Rect.MakeLTRB(960-r,150-r,960+r,150+r),40,100,False,pin(CI,(1-r/800)*.9,7)) for r in ((t*220+i*160)%800 for i in range(5))]
        if t>=t1:panel(c,500,470,920,330,1);r=np.random.default_rng(int(t*14));poli(c,[(530+i*8.6,700-26*r.random()-(190*math.exp(-((i-62)/1.6)**2))*A(1,.45)) for i in range(101)],VE,1,5,8);rot(c,"un silbido entre la lluvia",960,890,A(1,.65),54,AM)
    elif t<t3:
        paisaje(m,t,dia=1,nubes=.3,monte=1.);c=m.lienzo(.4);relleno(c,ruta([(-10,1090),(-10,560),(960,470,1930,560),(1930,1090)]),(80,130,80),(40,76,50),1,470,1090);c.drawOval(skia.Rect.MakeLTRB(260,540,1660,960),pin((120,126,140)));g=skia.Path();g.addOval(skia.Rect.MakeLTRB(290,556,1630,944));relleno(c,g,(130,138,158),(214,218,228),1,556,944);[c.drawOval(skia.Rect.MakeLTRB(960-670*k,750+40*(1-k)-194*k,960+670*k,750+40*(1-k)+194*k),pin((90,98,120),.6,3)) for k in(.25,.5,.75)];[linea(c,960+670*math.cos(z),750+194*math.sin(z),960,800,(90,98,120),.4,2) for z in np.linspace(0,6.28,25)];[linea(c,960+760*math.cos(z),720+250*math.sin(z)-160,960,520,(70,74,90),1,4) for z in np.arange(.5,6.5,1.047)];caja(c,920,500,80,50,8,(240,240,246));b=A(2,.55);[(caja(c,720+(i%6)*82,700+(i//6)*44,72,36,3,(70,170,90),None,.95*b),linea(c,756+(i%6)*82,700+(i//6)*44,756+(i%6)*82,736+(i//6)*44,BL,.8*b,2)) for i in range(24)];dato(c,"500 metros","FAST, China",960,230,A(2,.15),92,AM)
    else:
        c=fondo(m,t,(80,54,46),(30,20,24),0,AM);caja(c,360,280,1200,560,40,(140,92,60),(90,56,40));caja(c,420,340,700,220,16,(250,236,190),(230,206,150));[linea(c,440+i*13.2,360,440+i*13.2,360+(60 if i%5==0 else 34),(90,60,50),1,3) for i in range(51)];x=770+310*math.sin(t*.7);linea(c,x,350,x,550,CO,1,7);texto(c,"¿...?",770,500,60,(120,80,60),1,"Bold",sombra=False);c.save();c.translate(1330,470);c.rotate(200*math.sin(t*.7));circ(c,0,0,120,(60,40,36));circ(c,0,0,100,(200,170,130));linea(c,0,0,0,-90,(60,40,36),1,12);c.restore();[caja(c,430+i*60,620,34,170,8,(60,40,36)) for i in range(12)];rot(c,"la estrella, el canal y el momento",960,170,A(3,.15),56,AM);dato(c,"+60 años","girando la perilla",960,950,A(4,.15),70,CI)
def roca(c,x,y,e,ang,co=(130,96,84)):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);relleno(c,ruta([(-230,10),(-200,-46,-90,-40),(60,-60,170,-34),(240,-20,230,14),(180,46,40,40),(-140,56,-230,10)]),co,tuple(v*.45 for v in co),1,-60,56);[circ(c,X,Y,r,tuple(v*.6 for v in co)) for X,Y,r in((-120,-4,16),(20,-14,22),(130,4,12),(-40,18,10))];c.restore()
def visita(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2 and not(t>=q(1,.45)):
        c=espacio(m,t);estrella_(c,960,560,54);[(c.drawOval(skia.Rect.MakeLTRB(960-r,560-r*.45,960+r,560+r*.45),pin(BL,.3,3)),bola(c,960+r*math.cos(t*200/r+i),560+r*.45*math.sin(t*200/r+i),12+3*i,co,1,12)) for i,(r,co) in enumerate(((170,GR),(270,CI),(390,CO),(620,AM)))];P=[(lerp(1800,960,u)+(960-1800)*0+(-0),0) for u in()];f=lambda u:(1000+380*(u*u)*1.9-130,560+780*u);H=[f(u) for u in np.linspace(-.8,.8,81)];poli(c,H,VE,.7,5,8,[16,12]);k=(t/9)%1 if t<t1 else R(1,0,1,.5);p=H[int(80*min(1,k))];roca(c,*p,.28,t*60);rot(c,"de otra estrella",1560,200,A(0,.4),54,VE)
    elif t<t4:
        c=espacio(m,t);roca(c,960+(t-t1)*6,540,2.,t*14,(150,96,80));
        if t<t2:dato(c,"Oumuamua","2017 · «el mensajero»",960,190,1,90,AM)
        elif t<t3:[flecha(c,300+i*40,920,560+i*40,920,CI,A(2,.1),14) for i in(0,)];rot(c,"aceleró un poquito",560,1000,A(2,.1),52,CI);rot(c,"¿una nave?",1400,220,A(2,.6),70,CO)
        else:[bruma(c,960-((t*130+i*50)%420),560+30*math.sin(i+t),30+((t*130+i*50)%420)*.16,(190,220,240),.4*(1-((t*130+i*50)%420)/420)) for i in range(10)];rot(c,"casi seguro: natural, soltando gas",960,190,A(3,.15),58,VE);rot(c,"nadie lo vio de cerca",960,930,A(3,.65),52,BL)
    else:
        c=espacio(m,t)
        for i,(x,y,s,u) in enumerate(((560,420,"Borísov, 2019",.1),(1330,560,"ATLAS, 2025",.3))):
            a=A(4,u);r=np.random.default_rng(i)
            for j in range(80):z=r.random();w=(r.random()-.5)*160*z;circ(c,x-430*z+w*.3,y-250*z+w,14*(1-z)+4,(150,220,255),a*.28*(1-z))
            resplandor(c,x,y,130,(170,230,255),a);bola(c,x,y,26,BL,a,40);rot(c,s,x+40,y+130,a,50,AM)
        rot(c,"piedras de otros soles",960,930,A(4,.6),62,VE)
def ovnis(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    pl=lambda c,x,y,e,a=1.:(c.save(),c.translate(x,y),c.scale(e,e),relleno(c,ruta([(-80,-20),(-70,-110,0,-110),(70,-110,80,-20)]),(170,230,250),(90,150,190),.8*a,-110,-20),c.drawOval(skia.Rect.MakeLTRB(-200,-46,200,40),pin((170,176,200),a)),c.drawOval(skia.Rect.MakeLTRB(-200,-46,200,10),pin((210,216,232),a)),[circ(c,-140+i*70,14,12,(AM,CO,VE)[(i+int(t*4))%3],a,0,16) for i in range(5)],c.restore())
    if t<t1:c=noche(m,t,monte=.9);pl(c,960+120*math.sin(t*1.3),360+20*math.sin(t*2),1.2);persona(c,960,980,1.6,CI,1,1)
    elif t<t2:c=fondo(m,t,(40,46,90),(12,14,34),50,CI);[(texto(c,l,560,300+i*170,170,AM,A(1,.18+.06*i),"ExtraBold"),texto(c,s,700,290+i*170,72,BL,A(1,.18+.06*i),"Bold","l")) for i,(l,s) in enumerate((("O","bjeto"),("V","olador"),("N","o"),("I","dentificado")))];rot(c,"= no sabemos qué es",1330,900,A(1,.75),60,CO)
    elif t<t3:
        c=noche(m,t,monte=.9);a=A(2,.32);resplandor(c,360,330,120,(255,244,210),a);bola(c,360,330,16,BL,a,50);rot(c,"Venus",360,470,a,46,AM);a=A(2,.42);relleno(c,ruta([(800,420),(700,330,720,240),(800,140,880,240),(900,330,800,420)]),(220,226,240),(150,156,180),a,170,420);linea(c,800,420,800,500,BL,a,3);rot(c,"globo",800,570,a,46,AM);a=A(2,.5);x,y=1220,330;[linea(c,x,y,x+dx*90,y-30,(70,74,96),a,12) or c.drawOval(skia.Rect.MakeLTRB(x+dx*90-60,y-44,x+dx*90+60,y-30),pin(BL,.4*a)) for dx in(-1,1)] if a else 0;caja(c,x-44,y-24,88,44,14,(60,64,86),None,a);circ(c,x,y+16,9,CO,a,0,20);rot(c,"dron",1220,470,a,46,AM);a=A(2,.62);[bola(c,1180+i*46+(t*30)%46,690-i*16,6,BL,a,20) for i in range(15)];rot(c,"tren de satélites",1480,800,a,46,AM);persona(c,500,1000,1.5,CI,1,1)
    elif t<t4:c=fondo(m,t,(70,66,80),(24,22,32),0,AM);caja(c,460,180,1000,680,8,(246,242,232));caja(c,500,220,920,540,0,(46,60,90),(90,90,110));[bruma(c,960+70*(i-2)*.8,470+14*math.sin(i*2),70,(210,214,220),.5) for i in range(5)];texto(c,"foto borrosa n.º 4.512",960,825,44,(90,84,90),1,"Bold",sombra=False);rot(c,"faltan datos",960,950,A(3,.5),56,CO)
    else:
        c=fondo(m,t,(40,50,90),(12,14,34),40,AM);g=lerp(-13,-13,0)+1.5*math.sin(t);c.save();c.translate(960,420);c.rotate(g);linea(c,-520,0,520,0,(200,176,120),1,18);c.restore();linea(c,960,420,960,860,(200,176,120),1,22);caja(c,800,850,320,40,12,(200,176,120),(140,110,70));e=math.sin(math.radians(g))*520
        for s,ti,co in((-1,"afirmación enorme",CO),(1,"prueba",VE)):X=960+s*510;Y=420+s*e;[linea(c,X,Y,X+d*130,Y+190,(200,176,120),1,5) for d in(-1,1)];relleno(c,ruta([(X-150,Y+190),(X-110,Y+260,X,Y+262),(X+110,Y+260,X+150,Y+190)]),(220,196,140),(150,120,76),1,Y+190,Y+262);(bola(c,X,Y+110,86,CO,1,20) if s<0 else circ(c,X,Y+130,60,VE,.5+.4*math.sin(t*3),5,0,[12,12]));rot(c,ti,X,Y+340 if s<0 else Y+340,A(4,.4+.15*(s>0)),50,co)
        rot(c,"todavía no llegó",960,170,A(4,.82),62,AM)
def silencio_(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        c=fondo(m,t,(130,104,86),(54,40,42),0,AM);caja(c,-10,940,1940,150,0,(100,74,60));[persona(c,340+i*400,960,2.1,co) for i,co in enumerate((CI,(230,230,236),AM,VE))];caja(c,200,800,1520,40,8,(150,104,70),(110,74,50));[caja(c,250+i*1400,840,36,200,4,(110,74,50)) for i in(0,1)];[(c.drawOval(skia.Rect.MakeLTRB(300+i*400,776,460+i*400,806),pin(BL)),circ(c,360+i*400,776,24,(200,120,60)),circ(c,400+i*400,778,18,(110,180,90))) for i in range(4)];b=A(0,.72);caja(c,470,170,820,170,40,BL,(226,230,240),b);forma(c,[(720,335),(800,335),(760,440)],(226,230,240),None,b);texto(c,"¿Y dónde está todo el mundo?",880,273,45,(30,34,50),b,"ExtraBold",sombra=False);rot(c,"Enrico Fermi, 1950",960,1010,A(0,.6),50,AM)
    elif t<t3:
        k=R(2,.15,2,.95);m.cielo(90,8,.6,.4);galaxia(m,960,540,640,.6,.0,0);c=m.lienzo(.7);r=np.random.default_rng(9);P=[(960+560*(u:=r.random()**.6)*math.cos(z:=r.random()*6.28),540+560*u*.6*math.sin(z)) for _ in range(420)];o=(640,640);D=[math.hypot(x-o[0],(y-o[1])*1.5) for x,y in P];lim=k*1000;[bola(c,x,y,6,VE,.95,12) for (x,y),d in zip(P,D) if d<lim];bola(c,*o,14,AM,1,40);rot(c,"de estrella en estrella",960,130,A(2,.2),58,VE);rot(c,"llena en unos millones de años",960,980,A(2,.75),54,AM)
    elif t<t4:c=noche(m,t,monte=.9);persona(c,960,980,1.6,CI,1,.0);[rot(c,s,480+i*480,360,A(3,u),62,GR) for i,(s,u) in enumerate((("ni una nave",.45),("ni un saludo",.62),("nada",.8)))]
    else:c=fondo(m,t,(40,40,90),(12,12,32),50,AM);[ficha(c,560+i*800,470,620,420,ti,su,A(4,.25+.35*i),co,(lambda s,co:lambda c:texto(c,s,0,10,110,co,1,"ExtraBold"))(s,co)) for i,(ti,su,s,co) in enumerate((("las cuentas","debería haber mucha gente","SÍ",VE),("el silencio","no se oye a nadie","NO",CO)))];rot(c,"la paradoja de Fermi",960,860,A(4,.05),68,AM)
def razones(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=max(0,sum(t>=x for x in T)-1);N=lambda c,i,s:(circ(c,150,130,64,AM),texto(c,str(i),150,158,84,(30,30,50),1,"ExtraBold",sombra=False),rot(c,s,960,140,A(i,.08),62,AM))
    if n==0:c=noche(m,t,monte=.7);[(caja(c,300+i*270,420,230,300,24,(50,54,100),(26,28,60),A(0,.2+.1*i)),texto(c,str(i+1),415+i*270,620,150,(AM,CI,VE,CO,VI)[i],A(0,.2+.1*i),"ExtraBold")) for i in range(5)];rot(c,"elige la tuya",960,250,A(0,.6),64,BL)
    elif n==1:c=fondo(m,t,(30,80,70),(8,24,32),0,VE);r=np.random.default_rng(4);[(c.save(),c.translate(r.random()*1920+20*math.sin(t+i),230+r.random()*800+16*math.cos(t*.8+i)),c.rotate(r.random()*360+t*10),c.drawRoundRect(skia.Rect.MakeXYWH(-34,-14,68,28),14,14,pin((110,200,130),.75)),c.restore()) for i in range(90)];circ(c,960,600,150,(16,40,46));persona(c,960,720,1.2,AM);circ(c,960,600,150,AM,A(1,.4),8,14);N(c,1,"la inteligente es rarísima")
    elif n==2:
        c=espacio(m,t);u=R(2,.2,2,1);[bola(c,x,560,54,co,1,30) for x,co in((230,CI),(1690,CO))];x=lerp(300,1000,u);[c.drawArc(skia.Rect.MakeLTRB(x-60-i*40,560-60-i*20,x+60-i*40,560+60+i*20),-60,120,False,pin(AM,1-.25*i,9)) for i in range(4)];b=A(2,.25);texto(c,"hola",x-20,460,60,BL,b,"Bold");texto(c,"año %s"%f"{int(u*4000):,}".replace(",","."),960,820,70,AM,1,"ExtraBold");N(c,2,"demasiado lejos")
    elif n==3:
        c=noche(m,t,monte=.4);casa(c,960,900,4.,1,0 if 0 else 1);c.save();c.restore();a1=.95 if (t-T[3])%3<1.4 else .12;a2=.95 if (t-T[3])%3>1.6 else .12;persona(c,560,980,2.4,CI,a1);persona(c,1370,980,2.4,CO,a2);N(c,3,"a destiempo")
    elif n==4:
        c=espacio(m,t);r=np.random.default_rng(6);[(lambda x,y,f:(lambda k:(resplandor(c,x,y,90,AM,k),bola(c,x,y,10,AM,k,30),texto(c,"",x,y,10)))(max(0,math.sin(t*1.1+f))**3))(120+1700*r.random(),260+700*r.random(),r.random()*20) for i in range(38)];N(c,4,"no duran: se encienden y se apagan")
    else:
        paisaje(m,t,dia=1,nubes=.3,monte=0);c=m.lienzo(.4);relleno(c,ruta([(-10,1090),(-10,620),(1930,620),(1930,1090)]),(50,140,190),(8,40,80),1,620,1090);poli(c,[(x,620+8*math.sin(x*.02+t*2)) for x in range(-10,1940,20)],BL,.8,6);k=R(5,.15,5,.5);y=lerp(700,460,k);persona(c,560,640,2.1,AM,1,.6);P=ruta([(700,y-120),(716,y+20),(804,y+20),(820,y-120)]);relleno(c,P,(120,200,240),(60,130,200),.85,y-120,y+20);c.drawPath(P,pin(BL,1,6));c.save();c.translate(1300,900);relleno(c,ruta([(-300,0),(-260,-130,0,-130),(240,-120,300,0),(240,90,0,96),(-260,90,-300,0)]),(70,100,140),(40,60,96),.9*A(5,.55),-130,96);relleno(c,ruta([(270,0),(360,-20,420,-100),(430,0),(420,90),(350,20,270,0)]),(70,100,140),(40,60,96),.9*A(5,.55),-100,90);circ(c,-220,-20,9,BL,A(5,.55));c.restore();b=A(5,.6);caja(c,40,330,430,100,34,BL,None,b);texto(c,"No hay ballenas",255,396,46,(30,34,50),b,"Bold",sombra=False);N(c,5,"casi no hemos buscado")
def voyager(c,x,y,e,ang=0):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);linea(c,60,0,420,60,(170,176,196),1,7);linea(c,-60,10,-330,110,(170,176,196),1,9);caja(c,-370,90,70,56,6,(120,126,146));caja(c,-80,-20,160,80,8,(196,170,110),(130,106,60));c.drawOval(skia.Rect.MakeLTRB(-190,-140,190,-20),pin((236,238,246)));c.drawOval(skia.Rect.MakeLTRB(-150,-124,150,-40),pin((190,196,214)));[linea(c,X,-60,0,-190,(220,224,236),1,5) for X in(-110,110)];circ(c,0,-192,13,BL);circ(c,0,22,26,AM,1,0,16);circ(c,0,22,8,(150,110,40));c.restore()
def disco(c,x,y,R_,t):
    resplandor(c,x,y,R_*1.6,AM,.35);circ(c,x,y,R_,(240,196,90));[circ(c,x,y,R_*k,(180,130,50),.6,3) for k in np.arange(.36,.97,.05)];circ(c,x,y,R_*.30,(200,150,60));circ(c,x,y,R_*.05,(40,30,30));c.save();c.translate(x,y);c.rotate(t*40);[relleno(c,ruta([(0,0),(R_*.9*math.cos(z-.16),R_*.9*math.sin(z-.16)),(R_*.9*math.cos(z+.16),R_*.9*math.sin(z+.16)),(0,0)]),BL,BL,.22,-R_,R_) for z in(0,PI)];c.restore();texto(c,"SONIDOS DE LA TIERRA",x,y-R_*.14,R_*.055,(90,60,30),1,"Bold",sombra=False)
def mensaje(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t1 or t2<=t<t3:
        m.cielo(90+t*1.2,8,.6,1.1);
        c=m.lienzo(.6)
        if t>=t2:estrella_(c,330,640,20);circ(c,330,640,230,AM,.35,4,0,[14,14]);voyager(c,1180+(t-t2)*14,440,1.,-8);dato(c,"40.000 años","hasta acercarse a otra estrella",1330,850,A(2,.35),84,AM);rot(c,"el Sol",330,730,1,44,AM)
        else:voyager(c,960,560,1.5,-8+3*math.sin(t*.6));rot(c,"un mensaje, por si acaso",960,190,A(0,.3),62,AM)
    elif t<t2:
        c=espacio(m,t,k=.6);disco(c,960,540,330,t);D=(("55 saludos",300,260,.35,CI),("una ballena",300,540,.55,VE),("una tormenta",300,820,.63,VI),("un bebé",1620,260,.7,CO),("Bach",1620,540,.8,AM),("Chuck Berry",1620,820,.86,BL));[rot(c,s,x,y,A(1,u),50,co) for s,x,y,u,co in D];[texto(c,"♪" if 0 else "",0,0,10)];rot(c,"Voyager, 1977",960,130,A(1,.05),56,AM)
    elif t<t4:c=fondo(m,t,(110,84,76),(44,32,38),0,AM);caja(c,-10,940,1940,150,0,(90,66,56));[persona(c,440+i*350,970,2.2,co) for i,co in enumerate((CI,(230,230,236),VE,AM))];caja(c,280,830,1360,36,8,(150,104,70),(110,74,50));disco(c,960,300,150,t);[(caja(c,340+i*250,800,120,28,4,BL,(220,220,214))) for i in range(6)];rot(c,"¿qué le contamos a un desconocido?",960,505,A(3,.5),58,AM)
    else:
        c=espacio(m,t);disco(c,960,470,250,t)
        for i in range(16):u=(t*.13+i/16)%1;z=i*2.4;x=960+(280+620*u)*math.cos(z);y=470+(280+500*u)*math.sin(z)*.8;a=min(1,u*5)*(1-u);circ(c,x,y,16,(AM,CI,VE,CO)[i%4],a);linea(c,x+15,y,x+15,y-64,(AM,CI,VE,CO)[i%4],a,6);linea(c,x+15,y-64,x+40,y-48,(AM,CI,VE,CO)[i%4],a,8)
        rot(c,"casi todo fue música",960,910,A(4,.25),72,AM)
def cierre(m,t,q):c=noche(m,t,monte=.7);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    paisaje(m,3,dia=0,monte=.8,estrellas=1.4);c=m.lienzo(.8);plato(c,1420,700,1.7,20);[c.drawArc(skia.Rect.MakeLTRB(1640-r,110-r,1640+r,110+r),100,80,False,pin(VE,1-r/520,14,20)) for r in(120,220,320,420)];persona(c,1010,1040,1.6,AM,1,1);return c
