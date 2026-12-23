from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
PIEL=(226,176,140);AN=(255,110,200);MA=CI
_sm=sm
def sm(x,a,b):return _sm(x,a,b) if b>=a else 1-_sm(x,b,a)
def dia_(m,t,**k):paisaje(m,t,dia=1,nubes=.3,monte=0,**k);return m.lienzo(.4)
def part(c,x,y,r,anti=False,s=None,a=1.):
    co=AN if anti else MA;bola(c,x,y,r,co,a,r*.8);s=s or("+" if anti else "-");linea(c,x-r*.45,y,x+r*.45,y,BL,a,r*.16);s=="+" and linea(c,x,y-r*.45,x,y+r*.45,BL,a,r*.16)
def destello(c,x,y,u,R=400,a=1.):
    if u<0 or u>1.6:return
    k=max(0,1-u/1.6);resplandor(c,x,y,R*(.3+u),(255,250,220),k*a);circ(c,x,y,R*u*.8,BL,k*a*.8,10,20);[linea(c,x+math.cos(z)*R*.2*u,y+math.sin(z)*R*.2*u,x+math.cos(z)*R*(.4+u),y+math.sin(z)*R*(.4+u),(255,240,190),k*a,6,14) for z in np.linspace(0,2*PI,13)[:-1]]
def rayos2(c,x,y,u,ang=20,L=1400):
    if u<=0:return
    for s in(0,180):
        d=min(L,u*1100);z=math.radians(ang+s);foton(c,x+d*math.cos(z),y+d*math.sin(z),170,ang+s,(255,240,150),1,20,40,8)
def platano_(c,x,y,e,g=0,a=1.):c.save();c.translate(x,y);c.rotate(g);c.scale(e,e);P=ruta([(-230,-120),(-190,60,-20,130),(120,170,250,60),(262,40,240,26),(130,70,10,30),(-120,-20,-170,-140),(-200,-170,-230,-120)]);relleno(c,P,(255,224,90),(226,172,40),a,-140,150);c.drawPath(ruta([(-200,-120),(-150,30,0,80),(120,110,240,46)]),pin((180,130,30),.5*a,5));caja(c,-222,-176,34,50,8,(120,90,50),None,a);circ(c,250,44,13,(90,66,40),a);c.restore()
def antip(c,x,y,e,a=1.,brazo=0):persona(c,x,y,e,AN,a,brazo)
def bombilla(c,x,y,e,k,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);resplandor(c,0,-90,330,(255,226,140),.9*k*a);relleno(c,ruta([(-46,40),(-50,0,-110,-50),(-150,-220,0,-230),(150,-220,110,-50),(50,0,46,40)]),(255,244,200) if k>.3 else (190,200,220),(255,220,120) if k>.3 else (120,130,156),a*.9,-230,40);poli(c,[(-30,30),(-36,-90),(-14,-120),(0,-90),(14,-120),(36,-90),(30,30)],(200,120,40) if k>.3 else (90,96,116),a,6);[caja(c,-46,44+i*24,92,18,8,(170,176,196),None,a) for i in range(4)];c.restore()
def gancho(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=fondo(m,t,(80,66,40),(24,18,24),30,AM);forma(c,[(420,640),(500,500),(720,500),(800,640)],(255,214,80),(190,130,30));a=A(0,.5);dato(c,"oro","una cena",610,780,A(0,.1),60,AM);x,y=1320,440;forma(c,[(x-150,y),(x-80,y-90),(x+80,y-90),(x+150,y),(x,y+190)],(190,235,255),(110,180,230),a);[poli(c,p,BL,.7*a,4) for p in([(x-150,y),(x+150,y)],[(x-80,y-90),(x-50,y),(x,y+190)],[(x+80,y-90),(x+50,y),(x,y+190)],[(x-50,y),(x,y-90),(x+50,y)])];dato(c,"diamante","una casa",1320,780,a,60,CI)
    elif n==1:c=fondo(m,t,(100,30,90),(22,8,30),60,AN);bola(c,960,360,70+5*math.sin(t*4),AN,1,90);dato(c,"62.500.000.000.000 $","por un gramo",960,660,A(1,.2),120,AN)
    elif n==2:
        c=fondo(m,t,(60,30,80),(14,8,26),40,AN);g=q(2,.32);u=t-g;k=min(1,max(0,(t-T[2])/(g-T[2])));u<0 and (persona(c,lerp(420,840,k),940,2.4,CI,1,.6),c.save(),c.translate(1920,0),c.scale(-1,1),antip(c,lerp(420,840,k),940,2.4,1,.6),c.restore());destello(c,960,620,u*.7,900);u>0 and rot(c,"solo queda luz",960,540,sm(u,.8,1.4),76,AM)
    elif n==3:c=fondo(m,t,(60,40,90),(14,10,28),40,AN);[ficha(c,360+i*600,480,500,460,s,"",A(3,.25+.2*i),co,ic) for i,(s,co,ic) in enumerate((("se fabrica",AM,lambda c:(circ(c,0,-20,110,AM,1,12,10),part(c,110*math.cos(t*3),-20+110*math.sin(t*3),20))),("se guarda",AN,lambda c:(c.drawArc(skia.Rect.MakeLTRB(-120,-130,120,110),20,140,False,pin(CO,1,16)),c.drawArc(skia.Rect.MakeLTRB(-120,-130,120,110),200,140,False,pin(CI,1,16)),part(c,0,-10+6*math.sin(t*3),28,True))),("salva vidas",VE,lambda c:(caja(c,-26,-110,52,190,8,VE),caja(c,-95,-41,190,52,8,VE)))))]
    else:
        c=fondo(m,t,(70,60,50),(20,16,22),40,AM);platano_(c,960,380,1.4,4*math.sin(t));u=(t-T[4])%1.8;destello(c,1010,400,u*1.2,220);titulo(c,t,q.f[4]-.2,"","Antimateria",190)
def espejo(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(40,60,100),(12,14,34),40,CI);atomo(c,960,520,300,t,1,3,CI);[rot(c,s,x,y,A(0,u),52,co) for s,x,y,u,co in(("electrones",1500,300,.45,CI),("protones",420,420,.6,CO),("neutrones",420,640,.72,(200,206,224)))]
    elif n<=2:
        c=fondo(m,t,(60,50,100),(16,12,34),30,VI);part(c,560,480,130);k=R(1,.05,1,.3) if n==1 else 1;part(c,1360,480,130,True,None,k);linea(c,960,220,960,780,BL,.7*k,6,10)
        if n==1:[rot(c,s,960,y,A(1,u),50,co) for s,y,u,co in(("mismo peso",300,.35,VE),("mismo tamaño",420,.45,VE),("carga: al revés",640,.75,CO))]
        else:rot(c,"electrón",560,720,1,60,CI);rot(c,"positrón",1360,720,A(2,.45),60,AN)
    elif n==3:
        c=fondo(m,t,(70,64,90),(22,18,34),0,BL);caja(c,980,120,760,880,24,(196,170,110),(130,100,60));caja(c,1010,150,700,820,14,(190,215,235),(120,150,184));b=.9*R(3,.55,3,.75);persona(c,560,1000,2.7,CI,1,b);c.save();c.translate(1360,0);c.scale(-1,1);persona(c,0,960,2.4,CI,.8,b);c.restore();rot(c,"tú, pero al revés",560,190,A(3,.3),58,AM)
    else:
        c=fondo(m,t,(60,50,100),(16,12,34),40,AN);atomo(c,340,460,170,t,1,1,AN);manz(c,960,480,150,A(4,.35));antip(c,1580,760,2.4,A(4,.5));[rot(c,s,x,850,A(4,u),52,AN) for s,x,u in(("antiátomo",340,.15),("antimanzana",960,.35),("antipersona",1580,.5))];rot(c,"no notarías la diferencia",960,980,A(4,.75),54,BL)
def manz(c,x,y,r,a=1.):circ(c,x-r*.3,y,r*.85,(220,60,60),a);circ(c,x+r*.3,y,r*.85,(220,60,60),a);circ(c,x-r*.45,y-r*.35,r*.2,BL,.5*a);linea(c,x,y-r*.7,x+r*.15,y-r*1.3,(110,74,50),a,r*.14);forma(c,[(x+r*.15,y-r*1.1),(x+r*.8,y-r*1.5),(x+r*.6,y-r*.95)],(100,190,90),None,a)
def pizarra(c,x,y,w,h):caja(c,x-16,y-16,w+32,h+32,12,(140,100,64),(100,70,44));caja(c,x,y,w,h,6,(30,66,58),(22,48,44))
def dirac(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(90,80,66),(30,24,26),20,AM);c.save();c.translate(960,500);c.rotate(-4);caja(c,-330,-300,660,660,8,(246,240,222),(226,214,190));[linea(c,-280,-220+i*70,280-(i*97)%160,-220+i*70,(80,90,130),R(0,.2+.07*i,0,.3+.07*i),7) for i in range(8)];c.restore();rot(c,"primero, en un papel",960,100,A(0,.5),62,AM)
    elif n<=3:
        c=fondo(m,t,(90,80,66),(30,24,26),0,AM);caja(c,-10,900,1940,190,0,(120,86,64),(70,50,40));pizarra(c,820,150,960,620);cientifico(c,460,1000,2.5,t,(70,76,96),(40,32,34),1,.6)
        if n==1:rot(c,"Paul Dirac, 1928",460,260,A(1,.1),52,AM);[part(c,1100+i*400,400,90,bool(i),None,A(1,.7+.12*i)) for i in(0,1)];texto(c,"respuesta 1",1100,600,46,BL,A(1,.7),"Bold");texto(c,"respuesta 2",1500,600,46,BL,A(1,.82),"Bold")
        else:
            texto(c,"? × ? = 4",1300,290,96,BL,1,"Bold");texto(c,"2 × 2 = 4",1300,470,84,VE,A(2,.45) if n==2 else 1,"Bold");texto(c,"(-2) × (-2) = 4",1300,640,84,AN,A(2,.6) if n==2 else 1,"Bold");n==2 and linea(c,960,612,960+680*R(2,.72,2,.8),612,CO,A(2,.72),12)
            n==3 and (c.drawRoundRect(skia.Rect.MakeXYWH(930,556,740,116),20,20,pin(AM,A(3,.25),8,10)),rot(c,"¿y si usa las dos?",1300,850,A(3,.4),60,AM))
    elif n==4:
        c=fondo(m,t,(70,76,84),(20,24,30),0,BL);circ(c,1150,540,430,(16,20,26));circ(c,1150,540,430,(170,176,190),1,16);c.save();p=skia.Path();p.addCircle(1150,540,420);c.clipPath(p,True);caja(c,720,520,860,34,0,(110,118,134))
        def tr(s,k,co):P=[(1150+s*(z*z*230)-0,960-840*z) for z in np.linspace(0,k,40)];[circ(c,x+(i*7%5-2),y+(i*3%5-2),4,co,.9) for i,(x,y) in enumerate(P)];return P[-1]
        r=np.random.default_rng(3);[circ(c,720+860*r.random(),110+860*r.random(),2,BL,.35) for _ in range(160)];tr(-1,1,CI);k=R(4,.6,4,.85);tr(1,max(.02,k),AN);c.restore();rot(c,"electrón",620,190,1,50,CI);rot(c,"¿para el otro lado?",1690,960,A(4,.7),44,AN);dato(c,"1932","Carl Anderson",320,560,A(4,.15),84,AM)
    else:c=fondo(m,t,(60,30,80),(14,8,26),50,AN);part(c,960,440,170+6*math.sin(t*3),True);rot(c,"la respuesta que todos tachaban",960,800,A(5,.3),66,AM)
def choque(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:
        c=espacio(m,t,k=.7);g=q(1,.02);u=t-g;k=min(1,max(0,(t-T[0])/(g-T[0])))**2;d=lerp(640,60,k)
        if u<0:part(c,960-d,520,80);part(c,960+d,520,80,True)
        else:resplandor(c,960,520,420,(255,240,200),.45*min(1,u));destello(c,960,520,u%2.4,520);rayos2(c,960,520,u-.1,18);rot(c,"no queda nada. Solo luz",960,860,A(1,.55),70,AM)
    elif n==2:
        c=fondo(m,t,(40,40,80),(12,12,28),30,AM);L=(("leña","0,00000001 %",CO,.004,.12),("bomba nuclear","menos de 0,1 %",AM,.012,.45),("antimateria","100 %",AN,1,.8))
        for i,(s,v,co,f,u) in enumerate(L):y=280+i*230;a=A(2,u);texto(c,s,220,y,50,co,a,"Bold","l");panel(c,700,y-50,1000,80,a);caja(c,706,y-44,988*max(.006,f)*sm(t,q(2,u),q(2,u)+.8),68,14,co,None,a);texto(c,v,1200,y+3,42,BL,a,"Bold")
        rot(c,"cuánta materia se vuelve energía",960,130,1,52,BL)
    elif n==3:
        c=fondo(m,t,(90,50,40),(26,14,20),0,CO);g=q(3,.5);x,y=480,480;c.save();c.translate(x,y);c.rotate(20);c.drawPath(ruta([(-60,130),(-60,-150),(-60,-200,0,-200),(60,-200,60,-150),(60,110),(60,160,14,160),(-30,160,-30,110),(-30,-110),(-30,-140,4,-140),(32,-140,32,-110),(32,90)]),pin((200,206,224),1,15));c.restore();dato(c,"medio gramo","un clip pequeño",480,820,1,64,AN);a=A(3,.55);k=sm(t,g,g+1.2);resplandor(c,1340,560,620*k,(255,170,70),.8*a);[bruma(c,1340+110*math.cos(i*1.05)*k,lerp(800,350,k)+70*math.sin(i*1.05),120*k+20,((255,190,110),(220,110,60))[i%2],.8*a) for i in range(8)];[bruma(c,1340,800-i*60*k,60,(255,170,90),.8*a) for i in range(7)];rot(c,"como Hiroshima, y más",1340,900,A(3,.8),56,CO)
    else:
        c=fondo(m,t,(70,80,100),(22,26,40),0,BL);caja(c,-10,860,1940,230,0,(160,120,90),(110,80,60));x,y=960,850;relleno(c,ruta([(x-180,y),(x-250,y-150,x-150,y-290),(x+150,y-290),(x+250,y-150,x+180,y)]),CO,(150,40,44),1,y-290,y);c.drawPath(ruta([(x+190,y-130),(x+300,y-160,x+320,y-260)]),pin(CO,1,40));c.drawArc(skia.Rect.MakeLTRB(x-150,y-460,x+150,y-180),180,180,False,pin((60,50,56),1,24));circ(c,x,y-300,20,(60,50,56));rot(c,"ni para una tetera",960,250,A(4,.6),66,AM)
def cocina(m,t):c=fondo(m,t,(150,130,104),(84,64,56),0,AM);caja(c,-10,830,1940,260,0,(196,150,106),(140,100,70));return c
def platano(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=cocina(m,t);c.drawOval(skia.Rect.MakeLTRB(560,740,1360,900),pin((240,242,248)));platano_(c,960,680,1.5,0);manz(c,1230,700,80)
    elif n==1:
        c=fondo(m,t,(90,74,40),(30,22,18),30,AM);platano_(c,520,520,1.5,-8);k=A(1,.15);circ(c,1300,500,330,(26,24,40),k);circ(c,1300,500,330,AM,k,8,10);linea(c,640,520,980,440,AM,.6*k,5,0,[14,12]);j=t*7 if t>q(1,.3) else 0;g=q(1,.78);[nucleo(c,1300+(i%4-1.5)*125,360+(i//4)*130,8,9,10,k,i,t,3 if (i==5 and t>q(1,.35)) else 0) for i in range(12) if abs((i//4)-1)*1+abs((i%4)-1.5)<2.6];texto(c,"potasio",1300,900,50,AM,k,"Bold");u=t-g;(u>0 and (destello(c,1237,490,u,120),part(c,1237+u*260,490-u*160,26,True)));rot(c,"¡un positrón!",1620,170,A(1,.8),52,AN)
    elif n==2:c=cocina(m,t);platano_(c,560,650,1.4);reloj(c,1360,420,230,R(2,0,2,1)*4500*1.,AM,1);dato(c,"cada 75 min","un positrón",1360,800,A(2,.35),76,AN)
    elif n==3:
        c=fondo(m,t,(110,90,40),(40,28,18),0,AM);[circ(c,(i*293)%1920,(i*197)%1080,60+(i*37)%50,(255,224,110),.12) for i in range(26)];g=q(3,.55);u=t-g;k=min(1,max(0,(t-T[3])/(g-T[3])));z=lerp(0,1,k)
        [part(c,X,Y,34) for X,Y in((420,300),(560,860),(1500,260),(1620,800))]
        if u<0:part(c,lerp(200,1000,k),560-90*math.sin(k*6),50,True);part(c,1090+10*math.sin(t*3),560,50)
        else:resplandor(c,1040,560,260,(255,240,200),.5*min(1,u));destello(c,1040,560,u%2.6,460);rayos2(c,1040,560,u-.1,-28);rot(c,"una chispa que nadie ve",960,960,A(3,.75),60,BL)
    else:
        c=cocina(m,t);persona(c,960,960,2.9,CI,1,0);[(lambda u,x,y:(destello(c,x,y,u,110),rayos2(c,x,y,u*.8-.05,37*i,500) if 0 else None))(((t*.7+i*.41)%1.7),960+(i%3-1)*55,560+(i%4)*60) for i in range(5) if t>q(4,.35)];rot(c,"tú también",960,190,A(4,.35),76,AN);rot(c,"varias veces por hora",960,300,A(4,.82),52,BL)
def tormenta(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n in(0,3):
        paisaje(m,t,dia=.35,tormenta=1.,nubes=1.,monte=.7);c=m.lienzo(.6);[nube(c,x,y,e,1,(96,102,124),(44,48,66)) for x,y,e in((500,230,2.2),(1000,190,2.6),(1500,240,2.2))];persona(c,960 if n==0 else 500,1000,1.7,CI);z=t%2.3
        if n==0:rot(c,"encima de tu cabeza",960,640,A(0,.6),60,AM)
        else:
            z<.35 and rayo(c,1300,330,1220,860,9,int(t/2.3)+3,1,min(1,z*8));[part(c,1180+i*80+20*math.sin(t*3+i),200-((t*120+i*50)%160),18,True,None,1) for i in range(5) if z<1.2];k=A(3,.1,3,.6);texto(c,str(1+int((t-T[3])/1.))+"...",500,560,90,AM,k,"ExtraBold");rot(c,"antimateria, por un instante",1240,960,A(3,.65),56,AN)
    else:
        m.cielo(90+t*.2,8,.6,.8);m.esfera(960,1950,1300,0,rot=.1+t*.004,T=t,L=(.2,.5,-.5) if 0 else (-.4,.5,.5));c=m.lienzo(.7);sy=300;X=960;c.save();c.translate(X,230);c.rotate(-6);caja(c,-60,-70,120,140,14,(210,216,232),(140,148,172));[caja(c,s*190-120,-40,240,80,6,(60,80,150),(40,54,110)) for s in(-1,1)];caja(c,-40,-110,80,44,8,(70,76,100));c.restore()
        [nube(c,960+dx,800+dy,e,.95,(214,220,236),(110,118,146)) for dx,dy,e in((-190,20,1.3),(0,-30,1.7),(190,20,1.3))]
        if n==1:[linea(c,960+i*14,640-((t*500+i*90)%340),960+i*14,600-((t*500+i*90)%340),AN,A(1,.5),7,12) for i in(-3,-1,1,3)];destello(c,960,230,(t-q(1,.45)),260);rot(c,"2009: telescopio Fermi",430,180,A(1,.05),50,AM);rot(c,"¿viene de abajo?",1500,420,A(1,.72),60,AN)
        else:z=t%1.4;resplandor(c,960,780,300,(200,210,255),.8 if z<.18 else .15);[(lambda u:part(c,960+(i%5-2)*70*(.4+u),680-u*620,20,True,None,1-u*.6))((t*.7+i*.137)%1) for i in range(12)];rot(c,"un acelerador hecho de nubes",960,1000,A(2,.35),60,AM)
def azucar(c,x,y,e,a=1.,brilla=True):poli(c,[(x+34*e*math.cos(z),y+34*e*math.sin(z)) for z in np.linspace(0,2*PI,7)],BL,a,7*e);brilla and circ(c,x+34*e,y,12*e,AN,a,0,14)
def hospital(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    def sala():c=fondo(m,t,(130,165,180),(60,88,110),0,BL);caja(c,-10,900,1940,190,0,(180,190,206),(130,140,160));return c
    if n<=1:
        c=sala();caja(c,900,200,700,720,90,(236,240,248),(180,188,206));circ(c,1250,540,200,(40,50,76));circ(c,1250,540,200,AN,1,10,14);caja(c,380,610,900,40,14,(200,206,222));caja(c,500,650,80,260,8,(160,168,188));c.save();c.translate(1130 if n==0 else 1130+90*R(1,0,1,1),604);c.rotate(-90);persona(c,0,0,1.5,CI);c.restore()
        n==1 and dato(c,"PET","la P es de positrón",460,330,A(1,.2),120,AN)
    elif n==2:
        c=fondo(m,t,(110,50,60),(40,14,26),0,CO);r=np.random.default_rng(4);C_=[(320+260*i+30*(j%2),330+240*j) for i in range(6) for j in range(3)];tum=[8,11,7]
        for i,(x,y) in enumerate(C_):v=i in tum;circ(c,x,y,100 if not v else 116,(200,90,100) if not v else (120,60,130));circ(c,x,y,34,(130,40,60) if not v else (70,30,90))
        k=R(2,.2,2,.95)
        for i in range(36):
            j=tum[i%3] if i%5 else (i*7)%18;x,y=C_[j];z=i*2.4;u=min(1,max(0,k*1.6-i*.016));azucar(c,lerp(-80-40*(i%5),x+62*math.cos(z),u),lerp(150+(i*83)%800,y+62*math.sin(z),u),.7)
        rot(c,"las más hambrientas comen primero",960,1010,A(2,.45),56,AM)
    elif n==3:
        c=fondo(m,t,(40,60,90),(10,16,32),0,AN);cx,cy,Rr=960,540,400;[c.drawArc(skia.Rect.MakeLTRB(cx-Rr,cy-Rr,cx+Rr,cy+Rr),i*15,12,False,pin((150,160,190),1,56)) for i in range(24)];c.drawOval(skia.Rect.MakeLTRB(cx-230,cy-170,cx+230,cy+170),pin((226,176,140),.35));u=(t-T[3])%1.15;i=int((t-T[3])/1.15);an=(i*67)%180;x,y=cx+80,cy-40;z=math.radians(an)
        for s in(1,-1):
            dx,dy=s*math.cos(z),s*math.sin(z);b=(x-cx)*dx+(y-cy)*dy;L=-b+math.sqrt(b*b-((x-cx)**2+(y-cy)**2-Rr*Rr));d=min(1,u/.6)*L;linea(c,x,y,x+dx*d,y+dy*d,(255,240,150),.9,6,12);u>.6 and circ(c,x+dx*L,y+dy*L,34,(255,240,150),max(0,1-(u-.6)*2),0,30)
        N=min(60,i*6);[linea(c,x+math.cos(j*1.1)*300,y+math.sin(j*1.1)*300,x-math.cos(j*1.1)*300,y-math.sin(j*1.1)*300,AN,.10,3) for j in range(N)];circ(c,x,y,20+N*.3,AN,1,0,30);rot(c,"dos rayos, un punto",960,1020,A(3,.5),52,AM)
    elif n==4:
        c=fondo(m,t,(30,40,60),(6,10,20),0,CI);caja(c,560,90,800,900,30,(20,28,44),(12,16,28));c.save();c.translate(960,930);c.scale(1,1);relleno(c,ruta([(-70,-690),(-90,-800,0,-810),(90,-800,70,-690),(60,-650),(190,-610,210,-540),(230,-300,200,-200),(160,-220),(150,-480),(130,-300,120,0),(20,0),(0,-260),(-20,0),(-120,0),(-130,-300,-150,-480),(-160,-220),(-200,-200),(-230,-300,-210,-540),(-190,-610,-60,-650)]),(90,110,150),(50,64,100),1,-810,0);bruma(c,0,-730,46,(255,190,90),.7);bruma(c,-30,-560,34,(255,170,80),.5);c.restore();a=A(4,.35);p_=.8+.2*math.sin(t*5);circ(c,1010,560,24,(255,250,190),a,0,40);circ(c,1010,560,56,AN,a*p_,8,14);flecha(c,1500,480,1090,550,AN,A(4,.6),14);rot(c,"aquí hay que mirar",1600,430,A(4,.6),52,AN)
    else:c=sala();cientifico(c,620,1000,2.4,t,(240,242,250),(60,44,36),1,.4,True);persona(c,1240,1000,2.3,CI);[part(c,960+130*math.cos(t+i*2.1),420+60*math.sin(t+i*2.1),28,True) for i in range(3)];rot(c,"la más peligrosa, cuidándote",960,200,A(5,.35),62,VE)
def tiempo_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=fondo(m,t,(50,56,96),(14,14,32),0,AM);caja(c,-10,880,1940,210,0,(100,74,60),(56,40,36));persona(c,420,1000,2.4,CI,1,0);cientifico(c,1500,1000,2.4,t,(80,76,90),(120,110,110),1,.9);[caja(c,x-22,560,44,150,20,(30,30,40)) for x in(520,1410)];poli(c,[(x,760+60*math.sin((x-540)/860*PI)+8*math.sin(x*.05+t*8)) for x in range(540,1400,10)],(30,30,40),1,8);rot(c,"Feynman",420,330,A(0,.25),52,CI);rot(c,"Wheeler",1500,330,A(0,.35),52,AM);rot(c,"¡son todos el mismo!",960,480,A(0,.82),64,AM)
    elif n==1:
        c=fondo(m,t,(40,44,90),(10,10,28),0,VI);flecha(c,180,900,180,200,GR,1,10);texto(c,"futuro",180,160,44,BL);texto(c,"pasado",180,970,44,BL);P=[];K=5
        for i in range(K+1):
            x0=360+i*240;P+=[(x0+z*150,(860-z*620) if i%2==0 else (240+z*620)) for z in np.linspace(0,1,16)];i<K and P.extend([(x0+150+90*z,(240-50*math.sin(PI*z)) if i%2==0 else (860+50*math.sin(PI*z))) for z in np.linspace(.1,.9,8)])
        k=R(1,.12,1,.92);N=max(2,int(k*len(P)));[linea(c,*P[j],*P[j+1],CI if P[j+1][1]<=P[j][1] else AN,1,9,8) for j in range(N-1)];dn=P[N-1][1]>P[N-2][1];part(c,*P[N-1],34,dn);rot(c,"hacia atrás: positrón" if dn else "hacia adelante: electrón",1060,1010,1,52,AN if dn else CI)
    elif n==2:c=fondo(m,t,(50,56,96),(14,14,32),0,AM);persona(c,960,1000,2.6,CI);[circ(c,960+150*math.cos(t*2+i*.7),480+44*math.sin(t*2+i*.7),8+i,AM,.2+.1*i) for i in range(8)];rot(c,"no era cierto... pero algo había",960,220,A(2,.35),62,AM)
    else:
        c=fondo(m,t,(40,40,70),(12,12,26),0,AM);u=((t-T[3])*.35)%1
        for x,an,s in((520,0,"electrón, normal"),(1400,1,"positrón = al revés")):
            caja(c,x-340,220,680,500,20,(14,16,28));c.drawRoundRect(skia.Rect.MakeXYWH(x-340,220,680,500),20,20,pin((200,206,224),1,8));[caja(c,x-330+i*48,y,28,20,4,(200,206,224),None,.7) for i in range(14) for y in(232,688)];v=1-u if an else u;f=lambda v_:(x-260+520*v_,620-300*math.sin(v_*PI*.8));poli(c,[f(w) for w in np.linspace(0,1,24)],AN if an else CI,.35,5,0,[12,10]);part(c,*f(v),36,bool(an));rot(c,s,x,810,1,54,AN if an else CI)
        rot(c,"y ganó un Nobel",960,980,A(3,.8),58,AM)
def fabrica(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:c=fondo(m,t,(60,60,90),(16,16,32),40,AN);persona(c,620,1000,2.4,AM,1,.8);caja(c,1020,560,520,380,20,(110,120,150),(60,66,92));[circ(c,1140+i*140,740,54,(200,206,224),1,14) for i in range(3)];[linea(c,1140+i*140,740,1140+i*140+50*math.cos(t+i),740+50*math.sin(t+i),(200,206,224),1,10) for i in range(3)];caja(c,1200,440,80,130,8,(110,120,150));[bruma(c,1240+20*math.sin(t+i),400-((t*50+i*60)%240),46,BL,.35*(1-((t*50+i*60)%240)/240)) for i in range(4)]
    elif n==1:
        c=fondo(m,t,(40,50,90),(10,12,28),0,CI);caja(c,1060,300,150,480,12,(190,198,216),(110,120,146));[linea(c,x,540,x+120,540,CO,1,14,20) for x in[((t*1500+i*300)%1100)-60 for i in range(4)] if x<940];r=np.random.default_rng(4);[(lambda z,v,u:bola(c,1210+u*700*math.cos(z),540+u*700*math.sin(z),8,(CI,AM,VE,VI)[i%4],1-u,8))((r.random()-.5)*1.7,0,(t*1.1+r.random())%1) for i in range(50)];z=(t*.45)%1;k=A(1,.65);part(c,1210+z*600,540-z*260,34,True,"-",k*(1-z*.5));rot(c,"protones",350,450,1,50,CO);rot(c,"antiprotón: muy de vez en cuando",960,930,A(1,.7),54,AN)
    elif n==2:c=fondo(m,t,(60,54,50),(18,16,20),0,AM);k=1 if t<q(2,.9) else 0;bombilla(c,640,680,1.7,k*(.9+.1*math.sin(t*9)));reloj(c,1360,400,190,(t-T[2])*50,CI,1);dato(c,"unos minutos","con toda la que hicieron",1360,760,A(2,.6),76,AN)
    elif n==3:c=fondo(m,t,(100,30,90),(22,8,30),60,AN);part(c,960,300,90,True);dato(c,"+60 billones $","por un gramo",960,580,A(3,.55),150,AN);rot(c,"miles de millones de años de trabajo",960,880,A(3,.2),54,AM)
    else:c=fondo(m,t,(110,90,70),(36,28,28),0,AM);c.save();c.translate(960,500);c.rotate(3);caja(c,-260,-390,520,800,6,(250,248,240),(228,224,212));[texto(c,s,-220,y,40,(40,44,60),1,"Bold","l",False) for s,y in(("CUENTA",-320),("1 g antimateria",-200),("propina",-120),("devoluciones",-40))];[texto(c,s,220-len(s)*0-60,y,40,(40,44,60),1,"Bold","c",False) for s,y in(("...",-200),)];texto(c,"0",190,-120,40,CO,1,"Bold","c",False);texto(c,"NO",190,-40,40,CO,1,"Bold","c",False);linea(c,-220,20,220,20,(40,44,60),1,4,0,[10,8]);texto(c,"62.500.000.000.000 $",0,110,42,(40,44,60),1,"ExtraBold","c",False);[caja(c,-200+i*20,200,(6,10,4)[i%3],120,0,(40,44,60)) for i in range(21)];c.restore()
def trampa(c,x,y,e,t,a=1.,s="-"):
    c.save();c.translate(x,y);c.scale(e,e);[c.drawArc(skia.Rect.MakeLTRB(-230,-190,230,190),z,64,False,pin(co,a,40)) for z,co in((-122,CO),(58,CO),(-32,CI),(148,CI))];[c.drawOval(skia.Rect.MakeLTRB(-40-34*i,-30-26*i,40+34*i,30+26*i),pin(VI,.35*a,4)) for i in range(4)];c.restore();part(c,x+10*e*math.sin(t*2.3),y+8*e*math.cos(t*3.1),30*e,True,s,a)
def botella(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=0:
        c=fondo(m,t,(70,50,90),(20,14,32),30,AN);g=q(0,.62);u=t-g;x,y=960,560
        if u<0:c.drawPath(ruta([(x-160,y+260),(x-160,y-120),(x-150,y-190,x-70,y-220),(x-70,y-300),(x+70,y-300),(x+70,y-220),(x+150,y-190,x+160,y-120),(x+160,y+260),(x-160,y+260)]),pin(BL,1,12));part(c,x+0,lerp(200,y+150,min(1,max(0,(t-T[0])/(g-T[0])))),40,True,"-")
        else:destello(c,x,y+100,u,700);r=np.random.default_rng(3);[(c.save(),c.translate(x+math.cos(z:=r.random()*6.28)*u*700,y+100+math.sin(z)*u*700),c.rotate(r.random()*360+u*200),forma(c,[(-22,-14),(26,-6),(6,24)],BL,None,max(0,1-u*.6)),c.restore()) for _ in range(24)]
    elif n==1:c=fondo(m,t,(50,50,100),(12,12,30),40,VI);trampa(c,960,500,1.5,t);rot(c,"sin tocar nada. Nunca",960,960,A(1,.7),64,AN)
    elif n==2:
        c=fondo(m,t,(130,120,100),(70,56,50),0,AM);caja(c,-10,900,1940,190,0,(170,130,90),(120,86,60))
        for x,h in((200,300),(560,420),(1300,440),(1700,320),(1000,200)):
            co=(80,160,96);caja(c,x-50,900-h,100,h,50,co,(44,104,62));h>250 and [(caja(c,x+s*50-(0 if s>0 else 70),900-h*.55,70,44,20,co),caja(c,x+s*120-22,900-h*.55-110,44,150,22,co,(44,104,62))) for s in(-1,1)];[linea(c,x-30+(i%3)*30,900-h+30+i*28,x-42+(i%3)*42,900-h+16+i*28,BL,.8,3) for i in range(int(h/32))]
        X=960+560*math.sin(t*.7);Y=330+60*math.sin(t*1.6);circ(c,X,Y,70,(200,230,255),.25);circ(c,X,Y,70,BL,.9,5);c.drawArc(skia.Rect.MakeLTRB(X-52,Y-52,X+52,Y+52),200,60,False,pin(BL,.9,8));circ(c,X,Y,58,AN,.35,6)
    elif n==3:c=fondo(m,t,(50,50,100),(12,12,30),20,VI);trampa(c,560,500,1.2,t);k=R(3,.1,3,.95);s,co=("segundos",CO) if t<q(3,.32) else ("minutos",AM) if t<q(3,.5) else ("+1 año",VE);texto(c,s,1380,530,150,co,1,"ExtraBold");rot(c,"atrapados",1380,680,1,54,BL)
    else:
        c=dia_(m,t);caja(c,-10,860,1940,230,0,(84,88,102),(56,60,74));[caja(c,((i*240-t*120)%2160)-120,960,120,14,3,BL) for i in range(9)];[arbol(c,((i*420-t*60)%2300)-160,860,1.3) for i in range(6)];x,y=960,900+2*math.sin(t*3);caja(c,x-480,y-400,680,360,16,(240,242,250),(190,198,216));relleno(c,ruta([(x+215,y-40),(x+215,y-300),(x+340,y-300),(x+420,y-180,x+450,y-160),(x+460,y-40)]),CO,(150,40,44),1,y-300,y-40);forma(c,[(x+250,y-270),(x+335,y-270),(x+395,y-175),(x+250,y-175)],(150,200,235));caja(c,x-490,y-50,960,30,6,(60,64,80));[(circ(c,x+X,y-10,60,(28,30,40)),circ(c,x+X,y-10,24,(160,166,184))) for X in(-360,-220,340)];trampa(c,x-140,y-222,.62,t);rot(c,"FRÁGIL",x-140,170,A(4,.3),70,CO)
def cae(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:c=fondo(m,t,(60,40,90),(14,10,28),30,AN);part(c,960,540+14*math.sin(t*2),90,True,"+");flecha(c,960,410,960,190,CI,.5+.5*math.sin(t*4),24);flecha(c,960,670,960,890,CO,.5-.5*math.sin(t*4),24);rot(c,"¿arriba?",1240,250,A(0,.75),58,CI);rot(c,"¿abajo?",1240,850,A(0,.6),58,CO);n==1 and rot(c,"nadie lo sabía",430,560,A(1,.6),58,AM)
    elif n<=3:
        c=fondo(m,t,(50,60,100),(12,14,32),0,CI);g=q(2,.8);caja(c,820,140,280,800,40,(120,130,160),None,.35);[linea(c,x,140,x,940,(200,208,230),1,12) for x in(820,1100)];ab=t<g;[caja(c,820,y,280,18,6,CO,None,1 if ab else max(0,1-(t-g)*2)) for y in(140,922)];r=np.random.default_rng(6);u=max(0,t-g)
        for i in range(46):
            x=850+220*r.random()+8*math.sin(t*3+i);y=440+200*r.random()+8*math.cos(t*4+i);vy=(r.random()-.42)*260;y2=y+vy*u+90*u*u;a=1 if 120<y2<1000 else 0;circ(c,x,y2,10,AN,a,0,12)
        rot(c,"2023, CERN",400,250,A(2,.03),52,AM);n==3 and (dato(c,"hacia abajo","como todo el mundo",1500,420,1,66,VE),(lambda v:(persona(c,1500,1000,1.7,VI,1),manz(c,1500,min(660,lerp(560,660,1)) if v>1 else lerp(560,665,v*v),30,A(3,.7))))((t-q(3,.75))*2))
    else:
        c=dia_(m,t);x,y=960,640+20*math.sin(t*2);relleno(c,ruta([(x-300,y),(x-290,y-90,x-190,y-100),(x-120,y-200,x,y-200),(x+140,y-200,x+200,y-100),(x+300,y-90,x+300,y)]),CI,(40,110,170),1,y-200,y);[c.drawOval(skia.Rect.MakeLTRB(x+s*180-60,y-10,x+s*180+60,y+26),pin(AM)) for s in(-1,1)];k=A(4,.3);linea(c,x-260,y-260,x+260,y+80,CO,k,24);linea(c,x+260,y-260,x-260,y+80,CO,k,24);cientifico(c,340,1010,1.9,t,(90,80,80),(220,220,226),A(4,.6),1);rot(c,"Einstein tenía razón",960,950,A(4,.65),60,AM)
def mundos(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(5)];n=sum(t>=x for x in T)-1
    if n<=1:m.cielo(90+t*.2,8,.6,.8);galaxia(m,520,500,360,.5,t*.1,.3,1.);galaxia(m,1400,500,360,.5,-t*.1,-.3,1.);c=m.lienzo(.8);n==1 and resplandor(c,1400,500,420,AN,.0);rot(c,"galaxia",520,860,1,54,CI);rot(c,"¿antigalaxia?",1400,860,A(0,.2),54,AN);n==1 and rot(c,"desde lejos, iguales",960,170,A(1,.4),62,AM)
    elif n==2:
        m.cielo(90+t*.2,8,.6,.8);galaxia(m,360,500,330,.5,t*.1,.3,1.);galaxia(m,1560,500,330,.5,-t*.1,-.3,1.);c=m.lienzo(.8);k=A(2,.35,2,.82)+.08;[resplandor(c,960+26*math.sin(i*1.7+t),90+i*82,120,(255,190,240),k*(.6+.3*math.sin(t*5+i*2))) for i in range(12)];poli(c,[(960+26*math.sin(y*.02+t),y) for y in range(-10,1100,12)],(255,230,250),k,7,20);rot(c,"una frontera brillante",960,190,A(2,.4,2,.82),58,AN);rot(c,"no aparece",960,540,A(2,.86),84,CO)
    elif n==3:
        m.cielo(90+t*.3,8,.6,.8);m.esfera(960,1950,1250,0,rot=.3+t*.01,T=t,L=(-.4,.6,.5));c=m.lienzo(.6);c.save();c.translate(960,430);c.rotate(-6);caja(c,-560,-18,1120,36,10,(200,206,222),(140,148,168));[caja(c,s*(430+j*100)-40,-230+i*250,80,210,6,(60,80,150),(40,54,110)) for s in(-1,1) for i in(0,1) for j in(0,1)];caja(c,-190,-60,380,120,30,(220,226,240),(150,158,178));caja(c,220,-150,130,140,16,(250,200,90),(180,130,40));c.restore();[(lambda u:linea(c,1500-u*260,60+u*260,1470-u*260,90+u*260,(AN if i==0 else CI),1-u,6,10))((t*.8+i*.23)%1) for i in range(4)];dato(c,"AMS","7 toneladas, +10 años cazando",1470,640,A(3,.25),76,AM)
    else:c=espacio(m,t);persona(c,620,900,2.3,CI,1,.6);caja(c,955,200,10,700,4,BL,None,.6);rot(c,"¿hola?",620,340,A(4,.2),60,CI);rot(c,"solos, de este lado",960,1000,A(4,.55),58,AM)
def navea(c,x,y,e,t,k):
    c.save();c.translate(x,y);c.scale(e,e);k>0 and (relleno(c,ruta([(-300,-26),(-520-60*math.sin(t*20),0,-300,26)]),AN,BL,k,-26,26),resplandor(c,-330,0,200,AN,.8*k));linea(c,-300,0,220,0,(170,178,200),1,16);[linea(c,-200+i*70,-24,-200+i*70,24,(170,178,200),1,6) for i in range(5)];circ(c,-230,0,62,(150,110,200));circ(c,-230,0,62,AN,1,8,10);relleno(c,ruta([(160,-60),(300,-60,370,0),(300,60,160,60)]),BL,(170,178,200),1,-60,60);[circ(c,210+i*48,-8,13,CI) for i in range(3)];forma(c,[(-150,-24),(-60,-130),(-20,-130),(-40,-24)],(90,120,190));forma(c,[(-150,24),(-60,130),(-20,130),(-40,24)],(90,120,190));c.restore()
def nave_(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(4)];n=sum(t>=x for x in T)-1
    if n<=0:c=espacio(m,t);navea(c,960,500,1.7,t,1);[linea(c,((i*311-t*1400)%2500)-300,(i*97)%1080,((i*311-t*1400)%2500)-180,(i*97)%1080,BL,.4,3) for i in range(14)]
    elif n==1:
        c=espacio(m,t,k=.6);a1=A(1,0);x=480;relleno(c,ruta([(x-90,880),(x-90,300),(x-80,190,x,140),(x+80,190,x+90,300),(x+90,880)]),BL,(180,188,208),1,140,880);caja(c,x-74,330,148,530,10,CO,(170,50,50));forma(c,[(x-90,740),(x-170,900),(x-90,880)],(120,128,150));forma(c,[(x+90,740),(x+170,900),(x+90,880)],(120,128,150));rot(c,"todo esto es combustible",x,970,A(1,.12),50,CO)
        a=A(1,.45);m_=1340;navea(c,m_-40,360,1.05,t,a);bola(c,1340,650,12,AN,a,30);rot(c,"unos miligramos",1340,740,a,56,AN);dato(c,"semanas","hasta Marte",1340,890,A(1,.85),64,VE)
    elif n==2:c=fondo(m,t,(70,40,60),(20,12,24),0,CO);trampa(c,1300,560,1.15,t);persona(c,620,980,2.3,CI if 0 else (150,200,190));[relleno(c,ruta([(700+i*0,470+i*60+((t*90+i*40)%80)),(690,490+i*60+((t*90+i*40)%80),700,500+i*60+((t*90+i*40)%80)),(712,490+i*60+((t*90+i*40)%80),700,470+i*60+((t*90+i*40)%80))]),CI,CI,.9,400,700) for i in range(2)];[rot(c,s,960,y,A(2,u),50,co) for s,y,u,co in(("no la tenemos",130,.15,AM),("no podemos pagarla",225,.3,AM))];rot(c,"no puede fallar ni un segundo",1300,960,A(2,.75),50,CO)
    else:c=dia_(m,t);[(caja(c,x-w/2,880-h,w,h,4,(160,168,190),(110,118,146))) for x,w,h in((200,200,420),(460,220,560),(1500,240,520),(1760,200,380))];caja(c,-10,880,1940,210,0,(120,126,146),(84,90,110));persona(c,960,1000,2.4,CO,1,1.);caja(c,1062,560,40,80,10,(24,28,44));rot(c,"también era de película",960,230,A(3,.45),62,AM)
def misterio(m,t,q):
    A,R=fases(t,q);T=[q(i)-.3 for i in range(6)];n=sum(t>=x for x in T)-1
    r=np.random.default_rng(9)
    if n<=0:c=espacio(m,t);persona(c,960,980,2.7,CI);texto(c,"¿por qué existes?",960,260,110,AM,A(0,.6),"ExtraBold")
    elif n<=2:
        c=espacio(m,t,k=.4);u=min(1,(t-T[1])/2.4) if n==1 else 1;resplandor(c,960,540,900,(255,220,170),(1-u)*.9+.1 if n==1 else .1+.8*R(2,.25,2,.5));k=0 if n==1 else R(2,.1,2,.5)
        for i in range(44):
            z=r.random()*6.28;d=(150+560*r.random())*(1-(1-u)**2);X,Y=960+d*1.3*math.cos(z),540+d*.8*math.sin(z);f=k*1.4-r.random()*.4;s=40*(1-min(1,max(0,f)));f<1 and (part(c,X-s-4,Y,22),part(c,X+s+4,Y,22,True));f>=1 and destello(c,X,Y,min(1.59,(f-1)*3.5),90)
        n==1 and rot(c,"mitad y mitad",960,1000,A(1,.55),60,AM);n==2 and rot(c,"¿solo luz? ¿sin nadie?",960,540,A(2,.6),76,BL)
    elif n==3:c=espacio(m,t,k=.5);dato(c,"1.000.000.000","antimateria",960,330,A(3,.2),120,AN);dato(c,"1.000.000.001","materia",960,640,A(3,.42),120,CI);k=A(3,.72);circ(c,1386,618,64,AM,k,8,16);rot(c,"una de más",1560,860,k,60,AM);linea(c,1420,672,1520,810,AM,k,7)
    elif n==4:
        k=R(4,.35,4,.8);m.cielo(90+t*.3,8,.6,.3+.7*k);k>0 and [galaxia(m,X,Y,R_*k+1,.5,t*.1+X,.3*i,k) for i,(X,Y,R_) in enumerate(((420,300,240),(1520,280,260),(1420,820,180)))];c=m.lienzo(.8);destello(c,960,540,(t-T[4])*.9,900);k<.5 and part(c,960,540,60,False,"+",1-k*2);persona(c,960,980,2.2,CI,A(4,.8));rot(c,"eres lo que sobró",960,330,A(4,.75),66,AM)
    else:c=espacio(m,t);texto(c,"?",960,700,560,AN,1,"ExtraBold");rot(c,"no lo sabemos",960,930,A(5,.35),66,AM)
def cierre(m,t,q):
    c=espacio(m,t);part(c,1420+16*math.sin(t),440,110);part(c,1690-16*math.sin(t),440,110,True);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    m.cielo(90,8,.6,.8);c=m.lienzo(.9);resplandor(c,1420,560,640,(255,230,190),1);resplandor(c,1420,560,300,BL,1);part(c,1130,560,170);part(c,1710,560,170,True);[linea(c,1420+60*math.cos(z),560+60*math.sin(z),1420+(330+90*(i%2))*math.cos(z),560+(330+90*(i%2))*math.sin(z),(255,240,190),1,9,20) for i,z in enumerate(np.linspace(.2,.2+2*PI,15)[:-1])];return c
