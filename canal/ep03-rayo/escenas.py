from comunes import *
from piezas import *
import guion as G
def fl(t,t0):  # destello con parpadeo
    d=t-t0;return 0. if d<0 else math.exp(-d*3.2)*(.72+.28*math.sin(d*42))
def gancho(m,t,q):
    t1=q(1,.0);T=[(t1,.62,640,7),(q(3,.2),1.35,1430,11),(q(3,.7),.3,330,5),(q(5,.3),.95,1010,19)];f=max(fl(t,z[0]) for z in T);k=max(T,key=lambda z:fl(t,z[0]))
    paisaje(m,t,tormenta=1,fla=f,rx=(k[1],.62));c=m.lienzo(.45);casa(c,1250,950,1.0);arbol(c,480,960,1.2,mece=5*math.sin(t*2));arbol(c,300,985,1.5,mece=6*math.sin(t*2+1))
    for t0,_,x,s in T:rayo(c,x,300,x+70*math.sin(s),855,6,s,fl(t,t0)**.6 if t>t0 else 0)
    agujas_lluvia(c,t,.45);subir(c,"5 veces más caliente que el Sol",960,150,t,q(2,.4),q(3),z=60,p="Bold",co=AM);subir(c,"unos 45 rayos por segundo",960,150,t,q(3,.35),q(4),z=60,p="Bold",co=CI)
    subir(c,"¿Tanta energía… de agua?",960,150,t,q(4,.3),q(5),z=60,p="Bold");titulo(c,t,q.f[5]-.2,"¿Cómo se forma","un rayo?",110)
_r=np.random.default_rng(4);_P=_r.random((240,4))
def corte(c,t,a=1.,carga=0.,x0=960,e=1.,hielo=1.):
    """Nube de tormenta en corte: torre con yunque."""
    if a<=.004:return
    c.save();c.translate(x0,0);c.scale(e,e);q=skia.Path()
    for X,Y,R in((-430,190,95),(-250,170,120),(-60,160,135),(130,165,130),(320,180,110),(470,205,80),(-190,330,150),(20,320,170),(200,350,150),(-250,500,160),(-60,520,180),(150,520,175),(290,560,130),(-340,620,110),(-150,650,120),(60,660,120),(250,650,115)):q=skia.Op(q,skia.Path().addCircle(X,Y,R),skia.PathOp.kUnion_PathOp)
    q=skia.Op(q,skia.Path().addRect(skia.Rect.MakeLTRB(-440,560,390,730)),skia.PathOp.kUnion_PathOp);q=skia.Op(q,skia.Path().addRect(skia.Rect.MakeLTRB(-900,-100,900,730)),skia.PathOp.kIntersect_PathOp)
    c.drawPath(q,pin((170,190,235),a*.5,blur=26));p=pin(BL,a);p.setShader(lin(0,60,0,740,(112,126,162),(30,36,58),a*.96));c.drawPath(q,p);c.drawPath(q,pin((170,186,224),a*.6,3));c.save();c.clipPath(q,True)
    for i in range(240):
        u,v,w,z=_P[i]
        if hielo<=0:break
        gr=i%3==0;f=(v+t*(.05+.05*w)*(1 if gr else -1.5))%1;ty=lerp(70,715,f);tx=(u-.5)*(560 if ty>330 else 900)+14*math.sin(t*1.3+i);b=a*hielo*min(1,6*f,6*(1-f))
        if carga>0 and carga>w*.9:
            s=-1 if gr else 1;ty=lerp(ty,(600+110*v) if gr else (90+130*v),sm(carga,w*.9,w*.9+.1));signo(c,tx,ty,s,15,b)
        elif gr:bola(c,tx,ty,10+5*w,(206,218,236),b)
        else:
            for j in range(3):an=j*pi/3+t*.6+i;c.drawLine(tx-9*math.cos(an),ty-9*math.sin(an),tx+9*math.cos(an),ty+9*math.sin(an),pin((190,232,255),b,2.4))
    c.restore();c.restore()
def nube(m,t,q):
    from mundo import nube as nubecita
    t2=q(2)-.3
    if t<t2:
        paisaje(m,t,dia=1,nubes=.25,monte=.5,sol=(.35,.86));c=m.lienzo(.35);capitulo(c,1,"Una fábrica en el cielo",t)
        for i in range(9):
            u=(t*.28+i/9)%1;x=640+(i%3)*300+26*math.sin(u*9+i);y=880-u*470;b=math.sin(pi*u);P=[(x+16*math.sin(j*.8+t*3),y+j*14) for j in range(8)];poli(c,P,(255,140,90) if u<.55 else CI,b*.9,7,8);flecha(c,x+16*math.sin(t*3),y+6,x+16*math.sin(t*3),y-44,(255,140,90) if u<.55 else CI,b,7,6)
        k=sm(t,q(1,.2),q(1,1));nubecita(c,960,330,.5+1.55*k,k);nubecita(c,730,370,.3+1.0*k,k);nubecita(c,1200,365,.3+1.05*k,k);casa(c,360,960);arbol(c,1550,960,1.2)
        subir(c,"aire caliente y húmedo",1240,985,t,q(0,.4),q(1,.3),z=46,p="Bold",co=(255,190,150));subir(c,"se enfría: aparecen gotitas",960,985,t,q(1,.35),t2,z=46,p="Bold",co=BL);return
    paisaje(m,t,dia=.28,monte=.35,hor=.13,estrellas=.2,sol=(3,3));k=sm(t,t2,q(2,.7));z=sm(t,q(6),q(6,.8));c=m.lienzo(.35);velo(c,.25);corte(c,t,1,z,960,lerp(.5,1.12,k),sm(t,q(3,.1),q(3,.5)))
    a=ap(t,q(2,.45),q(3,.2));forma(c,[(1360,975),(1560,430),(1590,470),(1640,400),(1860,975)],(196,206,228),(70,80,110),a);texto(c,"Everest",1610,1030,36,BL,a,"Bold")
    flecha(c,300,930,300,120,BL,ap(t,q(2,.45),q(3)),6);texto(c,"12 km o más",250,90,40,BL,ap(t,q(2,.5),q(3)),"Bold")
    a=ap(t,q(3,.35),q(4,.1));fila_=[("cristales de hielo",330,CI),("granizo blando",1600,(206,218,236))];[texto(c,s,x,500,38,k_,a,"Bold") for s,x,k_ in fila_]
    b=ap(t,q(4,.05),q(5));flecha(c,330,820,330,320,CI,b,12);texto(c,"livianos suben",330,890,36,CI,b,"Bold");flecha(c,1600,320,1600,820,(206,218,236),b,12);texto(c,"pesados caen",1600,890,36,BL,b,"Bold")
    a=ap(t,q(5,.1),q(6),.7);velo(c,a*.72)
    if a>0:
        u=.5+.5*math.sin(t*2.2);X=960+130*(2*u-1);bola(c,X-95,520,88,(206,218,236),a);
        for j in range(3):an=j*pi/3+t*.4;linea(c,960+190*(1-u)+90-80*math.cos(an),520-80*math.sin(an),960+190*(1-u)+90+80*math.cos(an),520+80*math.sin(an),(190,232,255),a,9,8)
        kk=(t*1.1)%1;signo(c,lerp(1110,870,kk),430-60*math.sin(pi*kk),-1,24,a);r=np.random.default_rng(int(t*12))
        for _ in range(7):z_=r.random()*6.28;linea(c,1010,520,1010+60*math.cos(z_),520+60*math.sin(z_),AM,a*max(0,u-.55)*2.2,4,8)
        texto(c,"al chocar, se roban carga",960,760,48,BL,a,"Bold");texto(c,"como un suéter de lana",960,820,34,GR,a,"Medium")
    texto(c,"+",1760,260,150,CO,sm(t,q(6,.5),q(6,.7)),"ExtraBold");texto(c,"−",1760,800,150,CI,sm(t,q(6,.2),q(6,.4)),"ExtraBold");subir(c,"Una batería gigante",960,1010,t,q(7,.1),q.d-.1,z=62,p="ExtraBold",co=AM)
def suelo_cargas(c,t,k,x=960,a=1.):
    r=np.random.default_rng(3)
    for i in range(26):
        X=(i-12.5)*74+960;f=math.exp(-((X-x)/520)**2)
        signo(c,X,905+18*math.sin(i*2.1),1,19,a*k*(.25+.75*f));d=k*260*np.sign(X-x+.1);signo(c,X+d+20,970+14*math.sin(i*1.3),-1,17,a*(1-.55*k)*min(1,1.3-k*.6))
def tension(m,t,q):
    e=sm(t,q(4,.05),q(5,.0));f=.25*(.5+.5*math.sin(t*3.1)*math.sin(t*7.7))*e;paisaje(m,t,tormenta=1,monte=.35,hor=.20,fla=f,rx=(.89,.7));c=m.lienzo(.4);corte(c,t,1,1,960,.72)
    k=sm(t,q(0,.35),q(1,.5));suelo_cargas(c,t,k);caja(c,76,914,760,122,18,(8,16,36),None,.8*ap(t,.4,4.6,.7));capitulo(c,2,"El aire resiste, hasta que no",t);b=ap(t,q(2,.05),q(3,.1))
    for i in range(6):
        x=700+i*105;u=(t*.7+i*.13)%1;flecha(c,x,590+u*50,x,650+u*50,CI,b*math.sin(pi*u),8);flecha(c,x,840-u*50,x,780-u*50,CO,b*math.sin(pi*u),8)
    a=ap(t,q(3,.1),q.d);j=5*math.sin(t*30)*e
    for i in range(3):caja(c,560+j,618+i*62,800,54,8,(120,170,220),(60,96,150),a*(.34+.1*math.sin(t*2+i)))
    texto(c,"AIRE: aislante",960+j,725,50,BL,a,"ExtraBold")
    r=np.random.default_rng(int(t*9));g=sm(t,q(6,.1),q(6,.8))
    for i in range(int(9*g)+0):x=600+r.random()*700;rayo(c,x,622,x+60*(r.random()-.5),800,2.2,int(t*9)+i,.9,1,False)
    a=ap(t,q(4,.02),q(6,.2));v=300*e**1.5;panel(c,1480,330,390,250,a,op=.9);texto(c,"tensión",1675,390,32,GR,a,"Medium");texto(c,f"{v:.0f}",1675,475,84,AM if v<200 else CO,a,"ExtraBold");texto(c,"millones de voltios",1675,530,31,BL,a,"Bold")
    a=ap(t,q(5,.05),q(6,.2));panel(c,50,330,390,250,a,op=.9);texto(c,"tu enchufe",245,390,32,GR,a,"Medium");texto(c,"100–240",245,475,72,CI,a,"ExtraBold");texto(c,"voltios",245,530,31,BL,a,"Bold")
def camino(m,t,q):
    t4=q(4,.35);t5=q(5,.02);t6=q(6)-.2
    f=fl(t,t5)*.9;paisaje(m,t,tormenta=1,monte=.35,hor=.17,fla=max(f,.45*fl(t,t6+1.9) if t>t6 else 0),rx=(.72,.62));c=m.lienzo(.45);capitulo(c,3,"El rayo busca su camino",t);casa(c,1330,950,1.25);arbol(c,820,950,1.75);persona(c,1580,985,1.15,VE);arbol(c,360,965,1.3)
    P=rayo_pts(760,170,815,560,23,.11);x1,y1=P[-1];base=(820,540)
    if t<t6:
        k0=max(0,min(1,(t-.6)/(q.f[3]-.6)));n=22;s=k0*n;k=(math.floor(s)+sm(s%1,0,.22))/n;k*=lerp(.92,1,sm(t,q(4),t4));a=1 if t<t5 else 0
        rayo(c,760,170,815,560,2.6,23,.75*a,k,True,(120,140,255));i=min(len(P)-1,int(len(P)*k));circ(c,*P[i],9*(1+.4*math.sin(t*20)),BL,a,glow=20)
        g=sm(t,q(3,.35),q(3,.95))*a
        for X,Y,h,s in((820,712,150,3),(1330,740,95,5),(1580,790,60,8),(360,770,70,9)):rayo(c,X,Y,X+18*math.sin(t*3+s),Y-h*g*(1.0 if s!=3 else lerp(1,1.02,sm(t,q(4),t4))),2.4,s+int(t*8),.9*g,1,False,(255,150,130))
        if t>t5:b=math.exp(-(t-t5)*.55);rayo(c,760,170,815,560,8,23,b,1);rayo(c,815,560,820,712,8,3,b,1,False);velo(c,.75*math.exp(-(t-t5)*9),(235,235,255))
    else:
        u=((t-t6)%3.4)/3.4;k=sm(u,.12,.62);b=.95*(1-sm(u,.85,1));rayo(c,760,170,815,560,2.,23,.4,1);rayo(c,815,560,820,712,2.,3,.4,1,False)
        c.save();yk=lerp(715,150,k);c.clipRect(skia.Rect.MakeLTRB(0,yk,W,H));rayo(c,760,170,815,560,8,23,b,1);rayo(c,815,560,820,712,8,3,b,1,False);c.restore();flecha(c,560,720,560,220,AM,.9*ap(t,t6,q.d),13);circ(c,815-25*math.sin(yk*.02),yk,16,BL,b*(k<.99),glow=30)
    agujas_lluvia(c,t,.28)
    subir(c,"baja a saltos de 50 metros",1400,240,t,q(0,.6),q(1,.2),z=48,p="Bold");subir(c,"tantea y se ramifica",1400,240,t,q(1,.4),q(3),z=48,p="Bold",co=CI);subir(c,"chispas que suben a su encuentro",1400,240,t,q(3,.35),q(4),z=46,p="Bold",co=CO);subir(c,"¡Conexión!",1400,250,t,t4,q(5,.6),z=78,p="ExtraBold",co=AM)
    subir(c,"100.000 km por segundo",1400,230,t,q(6,.45),q(7),z=56,p="ExtraBold",co=AM);subir(c,"y hacia arriba",1400,290,t,q(6,.45),q(7),z=42,p="Bold");subir(c,"Se enciende de abajo hacia arriba",1390,240,t,q(7,.3),q.d-.2,z=48,p="Bold",co=AM)
def trueno(m,t,q):
    t3=q(3)-.3
    if t<t3:
        m.cielo(0,0,.6,.15);c=m.lienzo(.4);capitulo(c,4,"El grito del aire",t);k=sm(t,q(1,.2),q(1,.8));e=max(0,t-q(2,.3));b=.6+.4*math.sin(t*17)
        for i in range(5):
            u=(e*.55-i*.2);
            if e>0 and u>0:u=u%1;R=60+u*900;[c.drawArc(skia.Rect.MakeLTRB(960-R,540-R*1.6,960+R,540+R*1.6),an,120,False,pin((255,190,130),(1-u)*.8,8,6)) for an in(-60,120)]
        for g,al in((90,.10),(55,.2),(30,.4)):c.drawRect(skia.Rect.MakeXYWH(960-g*(1+k),0,2*g*(1+k),H),pin((255,150,90) if k>.3 else (140,130,255),al*(.5+.5*b),blur=24))
        rayo(c,950,-60,970,1140,10,31,1,1,True,(255,150,110) if k>.5 else (130,110,255))
        a=ap(t,q(0,.4),q(1,.1));linea(c,900,640,900,700,BL,a,4);linea(c,1020,640,1020,700,BL,a,4);linea(c,900,670,1020,670,BL,a,4);texto(c,"2 o 3 cm",1240,685,54,BL,a,"Bold")
        a=ap(t,q(1,.25),q(2,.2));texto(c,f"{fmt_(30000*k)} °C",1440,330,96,AM,a,"ExtraBold");texto(c,"superficie del Sol: 5.500 °C",1440,395,34,BL,a,"Medium");subir(c,"¡TRUENO!",1440,360,t,q(2,.65),t3,z=110,p="ExtraBold",co=CO);return
    t0=q(4,.45);n=9;paisaje(m,t,tormenta=1,monte=.3,hor=.2,fla=max(fl(t,t0),fl(t,q(3,.5)),fl(t,q(6,.3))),rx=(.35,.6));c=m.lienzo(.4);persona(c,1560,980,1.5,CI,mira=-4)
    x=lerp(330,900,sm(t,q(6,.1),q(6,.9)));[rayo(c,x-20,320,x,870,6,s,min(1,fl(t,z)*1.4)) for z,s in((q(3,.5),12),(t0,12),(q(6,.3),15))]
    for z in(q(3,.5),t0):
        d=t-z
        if 0<d<5.2:R=d*225;c.drawArc(skia.Rect.MakeLTRB(x-R,870-R,x+R,870+R),-62,62,False,pin((255,190,130),.9*(1-sm(d,4.3,5.2)),7,5))
    subir(c,"luz: al instante",620,170,t,q(3,.35),q(4),z=46,p="Bold",co=AM);subir(c,"sonido: 340 metros por segundo",620,230,t,q(3,.6),q(4),z=42,p="Bold",co=(255,190,130))
    a=ap(t,t0+.2,q(6),.4);s=min(9,int((t-t0)/(q(5,.75)-t0)*9.99)) if t>t0 else 0;circ(c,1560,480,130,(10,16,34),a*.9);circ(c,1560,480,130,AM,a,6,8);texto(c,str(max(0,s)),1560,530,140,BL,a,"ExtraBold");texto(c,"segundos",1560,660,34,GR,a,"Medium")
    a=ap(t,q(5,.05),q(6));linea(c,330,935,1500,935,BL,a,4)
    for i in range(4):X=330+i*390;linea(c,X,920,X,950,BL,a,4);texto(c,f"{3-i} km" if i<3 else "tú",X,1010,36,BL,a*sm(t,q(5,.1+.1*i),q(5,.2+.1*i)),"Bold")
    subir(c,"9 segundos ÷ 3 = 3 km",800,190,t,q(5,.55),q(6),z=70,p="ExtraBold",co=AM);subir(c,"¿Cuentas menos? Se acerca",900,190,t,q(6,.1),q.d-.2,z=60,p="Bold",co=CO)
def fmt_(v):return f"{v:,.0f}".replace(",",".")
def auto(c,x,y,e=1.,a=1.):
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);q=skia.Path();q.moveTo(-230,-40);q.lineTo(-220,-96);q.lineTo(-130,-112);q.lineTo(-70,-190);q.lineTo(80,-190);q.lineTo(150,-112);q.lineTo(222,-92);q.lineTo(232,-40);q.close();p=pin(CO);p.setShader(lin(0,-190,0,-40,(255,130,110),(170,50,50)));c.drawPath(q,p)
    forma(c,[(-112,-114),(-62,-176),(-4,-176),(-4,-114)],(190,226,246),(110,150,190));forma(c,[(8,-114),(8,-176),(72,-176),(126,-114)],(190,226,246),(110,150,190));circ(c,-40,-138,17,(226,176,140));caja(c,-60,-122,42,20,6,CI)
    for X in(-140,142):circ(c,X,-36,42,(26,28,38));circ(c,X,-36,20,(150,158,176))
    c.restore()
def marca(c,x,y,ok,a,e=1.):
    if a<=.004:return
    co=VE if ok else CO;circ(c,x,y,62*e,co,a,glow=16);w=15*e;P=[(-28,2),(-8,24),(30,-22)] if ok else None
    if ok:poli(c,[(x+u*e,y+v*e) for u,v in P],(8,14,28),a,w)
    else:
        for s in(-1,1):linea(c,x-24*e,y-24*e*s,x+24*e,y+24*e*s,(8,14,28),a,w)
def mitos(m,t,q):
    t2=q(2)-.35;t5=q(5)-.35;S=[(q(1,.1)+i*(q.f[1]-q.i[1])*.13,20+i) for i in range(7)];f=max([fl(t,z) for z,_ in S]+[fl(t,q(3,.1)),fl(t,q(4,.2)),fl(t,q(5,.35))])
    paisaje(m,t,tormenta=1,monte=.25,hor=.16,fla=f*.8,rx=(.89,.7));c=m.lienzo(.4);capitulo(c,5,"Mitos que conviene olvidar",t)
    if t<t2:
        for i,(x,w,h) in enumerate(((420,170,300),(600,130,390),(1290,150,420),(1450,190,310),(1080,120,330),(760,110,300))):
            caja(c,x,920-h,w,h,4,(52,60,92),(24,28,48));[caja(c,x+14+a_*26,945-h+b_*38,13,18,2,(255,214,130) if (a_*7+b_*3+i)%4 else (50,56,80)) for a_ in range(int((w-20)/26)) for b_ in range(int((h-40)/38))]
        for w,y0,y1 in((170,420,920),(124,330,420),(80,270,330)):caja(c,960-w/2,y0,w,y1-y0,3,(92,102,140),(44,50,78))
        linea(c,960,270,960,165,(150,160,190),1,7);[caja(c,890+a_*28,440+b_*36,13,20,2,(255,220,140)) for a_ in range(6) for b_ in range(13)]
        [rayo(c,960+190*math.sin(s*2.3),-30,960,165,7,s,min(1,1.3*fl(t,z))) for z,s in S];n=sum(t>z for z,_ in S);texto(c,"unos 20 al año",1500,260,60,AM,ap(t,q(1,.35),t2),"ExtraBold")
        subir(c,"MITO 1: nunca cae dos veces",420,150,t,q(0,.1),t2,z=48,p="Bold");marca(c,420,290,False,ap(t,q(0,.85),t2))
    elif t<t5:
        auto(c,960,900,1.9);t4=q(4,.1);b=ap(t,t4,t5)
        for z in(q(3,.1),q(4,.2)):rayo(c,820,-30,950,545,8,41,min(1,1.4*fl(t,z)))
        for s in(-1,1):
            P=[(950,540)]+([(820,545),(715,690),(540,720),(520,820),(690,900)] if s<0 else [(1110,545),(1245,690),(1380,725),(1395,820),(1230,900)]);poli(c,P,(150,130,255),b*(.7+.3*math.sin(t*20)),12,16);poli(c,P,BL,b,4)
            for j in range(4):u=((t*.9+j/4)%1)*(len(P)-1);i=int(u);v=u-i;circ(c,lerp(P[i][0],P[i+1][0],v),lerp(P[i][1],P[i+1][1],v),10,BL,b,glow=14)
        subir(c,"MITO 2: te salvan las ruedas",420,150,t,q(2,.1),q(4),z=48,p="Bold");marca(c,420,290,False,ap(t,q(2,.85),q(4)));subir(c,"Te salva la caja de metal",420,170,t,q(4,.1),t5,z=54,p="Bold",co=VE);texto(c,"por fuera, no por ti",420,230,36,BL,ap(t,q(4,.45),t5),"Medium")
    else:
        u=sm(t,q(6)-.3,q(6,.12));arbol(c,560,950,3.0,1);persona(c,640,985,1.3,AM,1-u);rayo(c,480,-30,560,255,8,51,min(1,1.4*fl(t,q(5,.35))));marca(c,560,150,False,ap(t,q(5,.5),q.d),1.1)
        casa(c,1250,950,1.9,u);auto(c,1640,960,.75,u);marca(c,1250,500,True,u*sm(t,q(6,.15),q(6,.25)));marca(c,1640,700,True,u*sm(t,q(6,.35),q(6,.45)),.8);subir(c,"MITO 3: bajo un árbol",1250,150,t,q(5,.1),q(6),z=48,p="Bold")
        subir(c,"Espera 30 minutos",1330,190,t,q(6,.55),q.d-.2,z=66,p="ExtraBold",co=AM);subir(c,"después del último trueno",1330,250,t,q(6,.6),q.d-.2,z=36,p="Medium")
    agujas_lluvia(c,t,.3)
def duende(c,x,y,e,a,s=1):
    if a<=.004:return
    r=np.random.default_rng(s);circ(c,x,y,120*e,(255,60,70),a*.35,glow=60*e)
    for i in range(11):
        u=(i-5)/5;P=[(x+u*90*e,y+40*e*abs(u))];L=210*e*(1-.4*abs(u))*(.7+.5*r.random())
        for j in range(1,9):P.append((x+u*90*e+(u*40+10*math.sin(j*1.3+i))*e*j/8,y+40*e*abs(u)+L*j/8))
        poli(c,P,(255,70,80),a*.8,4*e,10*e)
    for i in range(7):u=(i-3)/3;poli(c,[(x+u*70*e,y),(x+u*130*e,y-110*e*(1-.4*abs(u)))],(255,110,130),a*.7,6*e,14*e)
def misterio(m,t,q):
    t5=q(5)-.35
    if t<t5:
        k=q(3,.45);paisaje(m,t,tormenta=1,monte=.3,hor=.14,fla=.5*fl(t,q(2,.8))+.7*fl(t,q(3,.8)),rx=(.89,.6));c=m.lienzo(.4);capitulo(c,6,"Lo que todavía no sabemos",t);corte(c,t,1,1,960,1.0)
        a=ap(t,q(1,.2),q(3));panel(c,1440,300,420,330,a,op=.92);texto(c,"necesario",1650,360,30,GR,a,"Medium");barra(c,1490,380,320,34,1,CO,a);texto(c,"medido",1650,480,30,GR,a,"Medium");barra(c,1490,500,320,34,.12+.18*sm(t,q(1,.4),q(1,.9)),CI,a);texto(c,"¿?",1650,605,54,AM,a*sm(t,q(2,.1),q(2,.3)),"ExtraBold")
        u=sm(t,q(3,.35),q(3,.62));a=ap(t,q(3,.3),q(4,.1));linea(c,1500,-60,lerp(1500,900,u),lerp(-60,480,u),VE,a,6,16);circ(c,lerp(1500,900,u),lerp(-60,480,u),12,BL,a,glow=24)
        if u>.98:
            r=np.random.default_rng(4)
            for i in range(16):z=r.random()*1.6+1.4;L=60+220*r.random();linea(c,900,480,900+L*math.cos(z),480+L*math.sin(z)*.9,VE,a*.7,3,6)
        rayo(c,900,480,840,905,6,61,min(1,1.4*fl(t,q(3,.8))));texto(c,"rayo cósmico",1690,190,44,VE,a,"Bold")
        a=ap(t,q(4,.05),t5);velo(c,a*.6);forma(c,[(620,540),(880,440),(1300,540),(880,640)],(210,236,255),(110,150,200),a,borde=(230,245,255))
        for i in range(9):z=(i-4)*.22;L=60+90*(.5+.5*math.sin(t*9+i));linea(c,1300,540,1300+L*math.cos(z),540+L*math.sin(z),(170,160,255),a,4,10)
        texto(c,"hielo en punta",920,770,44,BL,a,"Bold");subir(c,"¿Cómo empieza un rayo?",960,1010,t,q(0,.5),q(3),z=50,p="Bold",co=AM)
    else:
        m.cielo(80+t*.4,10,.6,1.);m.esfera(960,3000,2330,0,rot=.42+t*.002,T=t,L=(-.3,-.9,-.35));c=m.lienzo(.6);T=[(q(5,.3),700,1.3,3),(q(5,.55),1180,1.7,5),(q(5,.85),930,1.1,8),(q(6,.25),560,1.,9),(q(6,.55),1300,1.5,3),(q(6,.85),900,1.6,12)]
        for i in range(9):r=np.random.default_rng(i+int(t*1.7)*9);circ(c,400+r.random()*1120,745+30*r.random(),8,(200,200,255),.8*max(0,math.sin((t*1.7%1)*pi)),glow=50)
        for z,x,e,s in T:d=t-z;duende(c,x,430,e,0 if d<0 else min(1,1.6*math.exp(-d*.6)),s)
        subir(c,"Duendes rojos",960,130,t,q(5,.7),q(6),z=72,p="ExtraBold",co=CO);subir(c,"Primera imagen: 1989",960,130,t,q(6,.5),q.d-.2,z=60,p="Bold");texto(c,"Recreación ilustrativa",1700,1030,24,GR,.8,"Medium")
def cierre(m,t,q):
    f=max(fl(t,q(0,.5)),fl(t,q(2,.3)),fl(t,q(4,.6)));paisaje(m,t,tormenta=1,fla=f*.8,rx=(1.3,.62),mar=1);c=m.lienzo(.45);[rayo(c,1400,300,1370,850,6,s,min(1,1.3*fl(t,z))) for z,s in((q(0,.5),7),(q(2,.3),33),(q(4,.6),19))];agujas_lluvia(c,t,.3);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):
    paisaje(m,3,tormenta=1,fla=.75,rx=(1.2,.62),mar=1);c=m.lienzo(.5,.95);rayo(c,1350,180,1300,860,13,7);flecha(c,1690,820,1690,260,AM,1,34,24);return c
# --- ampliación
import mundo
def _nubarron(c,x,y,e,a=1.,luz=0.):mundo.nube(c,x,y,e,a,tuple(lerp(u,v,luz) for u,v in zip((92,100,128),(226,226,255))),tuple(lerp(u,v,luz) for u,v in zip((34,40,60),(130,120,200))))
def _fl(t,per,des=0.):u=(t+des)%per;return max(0,math.exp(-u*7),.8*math.exp(-abs(u-.22)*14))
def formas(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3
    if t<t3:
        k1=_fl(t,2.1,.4);k2=_fl(t,2.6,.2)*R(2,0,2,.15);paisaje(m,t,tormenta=.9,monte=.8,fla=.35*k1+.3*k2);c=m.lienzo(.5)
        _nubarron(c,520,330,2.1,1,k1*(t>q(1)-.2));_nubarron(c,1400,330,2.1,1,.5*k2)
        g=A(0,.35,1,.02);rayo(c,560,460,640,930,6,3+int(t/1.3),g*_fl(t,1.3));rot(c,"a tierra: la minoría",960,600,g,52,AM)
        rot(c,"dentro de la nube: la mayoría",960,1010,A(1,.1,2),52,CI)
        if t>q(1):rayo(c,330,330,760,300,4,11+int(t/2.1),k1*A(1,.0),ramas=True)
        rayo(c,800,340,1150,320,6,31+int(t/2.6),k2);rot(c,"de nube a nube",960,1010,A(2,.1,3),52,CI)
    elif t<t4:
        c=fondo(m,t);panel(c,250,170,1420,720,1,op=.5);k=R(3,.3,3,.75);x0,x1=430,1490
        for i in range(9):linea(c,250+i*177,170,250+i*177,890,(70,100,160),.35,2)
        for i in range(5):linea(c,250,170+i*180,1670,170+i*180,(70,100,160),.35,2)
        for x,s in((x0,"París"),(x1,"Berlín")):circ(c,x,560,16,AM,A(3,.5),glow=10);texto(c,s,x,630,48,BL,A(3,.55),"Bold")
        rayo(c,x0,540,x1,540,7,5,.75+.25*math.sin(t*23),k);dato(c,f"{int(829*k)} km","un solo rayo, récord mundial",960,360,A(3,.15),130)
    else:
        k=R(4,.35,4,.55);f=_fl(t,1.8,.3)*(t>q(4,.4));paisaje(m,t,dia=.75,nubes=.15,monte=.9,sol=(1.3,.8));c=m.lienzo(.4);velo(c,.25*(t>0),(20,30,70));_nubarron(c,330,330,1.9,1,.4*f);_nubarron(c,420,190,1.5,1,.5*f);agujas_lluvia(c,t,.25,120);
        persona(c,1500,960,1.5,CI,mira=-1);P=[(560,170),(900,130),(1180,240),(1330,520),(1360,900)];Q_=[]
        for i,(a,b) in enumerate(zip(P,P[1:])):Q_+=rayo_pts(*a,*b,40+i+int(t/1.8)*7,.08)
        n=max(2,int(len(Q_)*k));poli(c,Q_[:n],(130,110,255),.6*max(f,.25*k),22,24);poli(c,Q_[:n],BL,max(f,.25*k),6);rot(c,"a muchos kilómetros de la tormenta",1130,150,A(4,.55,5),50,AM);rot(c,"si oyes el trueno, estás a su alcance",960,200,A(5,.2),60,CO,"ExtraBold")
def catatumbo(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3
    if t<t2 or t>=t4:
        f=_fl(t,1.5)+.8*_fl(t,2.3,.9);paisaje(m,t,tormenta=.6,mar=1,monte=.9,fla=.3*min(1,f));c=m.lienzo(.5)
        for i,(x,y,e) in enumerate(((420,250,1.7),(980,200,2.1),(1530,260,1.8))):_nubarron(c,x,y,e,1,.7*_fl(t,1.5+.4*i,.3*i))
        for i,(x,p,d) in enumerate(((470,1.5,0),(980,2.3,.9),(1500,1.9,.4))):rayo(c,x,330,x+90*math.sin(i*3+int(t/p)),815,5,int((t+d)/p)*3+i,_fl(t,p,d))
        barco(c,700+t*6,900+4*math.sin(t*1.3),.42,1,1.5*math.sin(t)) if t>=t4 else None
        rot(c,"lago de Maracaibo, Venezuela",960,600,A(0,.5,1),56,AM);dato(c,"140 noches","por año, y hasta 10 horas seguidas",960,600,A(1,.3,2),120,AM);rot(c,"una fábrica de tormentas con horario",960,1010,A(4,.1,5),52,CI);rot(c,"el faro de Maracaibo",960,1010,A(5,.55),70,AM,"ExtraBold")
    else:
        n=R(3,.42,3,.55);c=fondo(m,t,tuple(lerp(u,v,n) for u,v in zip((110,150,200),(22,30,66))),tuple(lerp(u,v,n) for u,v in zip((50,90,150),(6,10,26))));circ(c,1500,170+500*n,70,(255,226,150),1-n,glow=40)
        for s in(-1,1):forma(c,[(960+s*1000,1080),(960+s*1000,300),(960+s*820,240),(960+s*690,420),(960+s*560,380),(960+s*420,700),(960+s*330,860),(960+s*330,1080)],(96,112,120),(44,54,66));forma(c,[(960+s*880,268),(960+s*820,240),(960+s*765,315),(960+s*820,300)],BL)
        forma(c,[(600,860),(1320,860),(1320,1080),(600,1080)],(60,150,210),(20,70,130));poli(c,[(600+i*18,860+5*math.sin(i*.7+t*3)) for i in range(41)],BL,.8,4);a=A(3,.05)
        for i in range(7):x=680+i*95;flujo(c,[(x,850),(x+20*math.sin(i),lerp(600,330,n))],t+i*.17,4,.3,CI,a,6,5)
        for s in(-1,1):flujo(c,[(960+s*820,330),(960+s*560,480),(960+s*330,790),(960+s*120,830)],t,7,.35,AZ,A(3,.5),8,6);
        _nubarron(c,960,250,2.1,R(3,.7,3,1.),_fl(t,.9)*R(3,.8,3,.9));rot(c,"como el fondo de un tazón",960,560,A(2,.45,3),60,AM);rot(c,"vapor",960,720,A(3,.2,3,.55),46,CI);rot(c,"viento frío",430,600,A(3,.55),46,(170,200,255));rot(c,"viento frío",1490,600,A(3,.55),46,(170,200,255))
def franklin(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    if t<t3:
        k=R(1,.05,1,.35);f=_fl(t,1.7);paisaje(m,t,tormenta=.95,monte=.8,fla=.3*f);c=m.lienzo(.5);agujas_lluvia(c,t,.3);_nubarron(c,1330,190,2.3,1,.5*f);cientifico(c,560,985,1.9,t,(120,84,70),(150,140,130),1,.9*k+.05)
        X,Y=1240+22*math.sin(t*1.4),330+16*math.cos(t*1.9);hx,hy=674,690
        if k>.02:
            X,Y=lerp(760,X,k),lerp(700,Y,k);P=[(lerp(hx,X,u),lerp(hy,Y,u)+70*math.sin(PI*u)) for u in np.linspace(0,1,30)];poli(c,P,(230,220,200),1,3);c.save();c.translate(X,Y);c.rotate(20);forma(c,[(0,-90),(62,0),(0,110),(-62,0)],CO,(160,50,60));linea(c,0,-90,0,110,BL,.8,3);linea(c,-62,0,62,0,BL,.8,3);c.restore();x,y=P[5];caja(c,x-5,y+4,10,46,4,AM);circ(c,x,y+8,14,AM,1,6);caja(c,x+2,y+34,18,7,2,AM)
            for i in range(7):z=i*.9+int(t*12);circ(c,x+34*math.cos(z)*((t*3+i*.2)%1),y+26+34*math.sin(z)*((t*3+i*.2)%1),4,CI,R(1,.6,1,.8),glow=9)
            flujo(c,P[::-1],t,6,.5,CI,R(1,.6,1,.8),6,5)
        dato(c,"1752","Benjamin Franklin",420,220,A(0,.5,1,.3),110);rot(c,"¡no lo repitas nunca!",960,140,A(2,.0,2,.5),76,CO,"ExtraBold");rot(c,"el rayo es electricidad",960,140,A(2,.62),70,AM,"ExtraBold")
    elif t<t5:
        b=A(4,.35);f=_fl(t,1.9)*(t>q(4,.35));paisaje(m,t,tormenta=.9,monte=.7,fla=.25*f);c=m.lienzo(.5);_nubarron(c,960,170,2.5,1,.5*f);forma(c,[(-10,940),(1930,940),(1930,1090),(-10,1090)],(84,66,52),(46,36,34));casa(c,960,940,3.1);k=R(3,.3,3,.8);linea(c,960,415,960,300,(220,226,240),R(3,.25,3,.4),12);P=[(960,412),(1275,640),(1275,940),(1275,1040)];n=1+3*k;Q_=[P[0]]
        for i in range(3):
            u=max(0,min(1,k*3-i));Q_.append((lerp(P[i][0],P[i+1][0],u),lerp(P[i][1],P[i+1][1],u)))
        poli(c,Q_,(230,160,90),1,9);[linea(c,1275-60+j*22,1040+j*0,1275-60+j*22+10,1062,(230,160,90),k,5) for j in range(6)];rayo(c,900,300,960,300,7,int(t/1.9)+3,f) if False else rayo(c,1000,230,960,300,8,int(t/1.9)+3,f,ramas=False);flujo(c,P,t,8,.8,CI,b,9,7,14);rot(c,"varilla",780,330,A(3,.3,4),46);rot(c,"cable a tierra",1540,820,A(3,.6,4),46,AM);rot(c,"le ofrece un camino mejor",960,130,A(4,.4),64,AM,"ExtraBold")
    else:
        g=R(5,.6,6,.7);paisaje(m,t,tormenta=.4*(1-g),dia=.15+.6*g,nubes=.4,monte=.8,rx=(.9,.6));c=m.lienzo(.4);f=_fl(t,1.6)*(1-g);_nubarron(c,520,220,2.,1-g*.5,f);rayo(c,560,330,640,900,6,int(t/1.6),f);agujas_lluvia(c,t,.4*A(5,.35,6,.4),200);r=np.random.default_rng(4)
        for i in range(16):
            u=(t*.16+r.random())%1;x=200+1500*r.random();y=300+640*u;a=A(5,.2,6,.5)*min(1,5*u,5*(1-u))
            for s in(-1,1):bola(c,x+s*(13+20*R(5,.2,5,.4)),y,17,AZ,a)
        texto(c,"N",0,0)
        for i in range(19):x=70+i*98;h=(50+190*g)*(.8+.3*math.sin(i*2.3));linea(c,x,1080,x+8*math.sin(t*1.5+i),1050-h,(70,170,90),1,9);[forma(c,[(x,1050-h*w),(x+s*56*g+s*10,1020-h*w),(x+s*20,1056-h*w)],(110,210,110),(50,130,70)) for s,w in((-1,.45),(1,.65),(-1,.85))];circ(c,x+8*math.sin(t*1.5+i),1046-h,14*g,(255,220,110),g)
        rot(c,"el nitrógeno del aire baja con la lluvia",960,140,A(5,.35,6),54,(150,190,255));rot(c,"crecen gracias a las tormentas",960,140,A(6,.35),64,VE,"ExtraBold")
# --- escena extra
def huella(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t6=q(6)-.3
    if t<t3:
        g=q(1,.12);f=fl(t,g);c=fondo(m,t,(40,46,86),(12,14,34),40);caja(c,-10,560,1940,540,0,(226,190,130),(130,96,70));r=np.random.default_rng(4);[circ(c,1920*r.random(),570+500*r.random(),2.5,(150,110,70),.6) for i in range(260)]
        if t>g:rayo(c,960,-10,960,565,8,5,max(0,f)**.6)
        k=sm(t,g,g+.5);ca=lerp(1,0,R(1,.3,1,.6));u=R(2,.0,2,.4);c.save();c.translate(0,-260*u);co=tuple(lerp(a,b,ca) for a,b in zip((206,214,190),(255,170,70)))
        for P,w in(([(960,565),(940,650),(985,740),(950,830),(975,930)],44),([(985,740),(1070,800),(1090,880)],26),([(950,830),(870,880)],22)):poli(c,P,co,k,w,30*ca);poli(c,[(x-w*.18,y) for x,y in P],BL,.5*k,w*.2)
        c.restore();velo(c,.6*f,BL) if t>g else None;rot(c,"arena derretida",1420,760,A(1,.35,1,.7),52,AM);rot(c,"fulgurita",1420,480,A(1,.78),84,CI,"ExtraBold");rot(c,"un rayo congelado",1420,600,A(2,.1),50,BL)
    elif t<t4:
        g=q(3,.62);u=max(0,t-g);f=fl(t,g);paisaje(m,t,tormenta=1,fla=f*.8);c=m.lienzo(.5);arbol(c,960,1000,2.0) if u<.02 else None
        if u<=.02:pass
        else:
            relleno(c,ruta([(910,1000),(930,800),(900,700),(960,760),(985,660),(1000,780),(1040,720),(1010,1000)]),(150,100,64),(80,50,36),1,660,1000);r=np.random.default_rng(3)
            for i in range(60):z=-PI*r.random();v=300+700*r.random();x=960+v*math.cos(z)*min(u,1.6);y=820+v*math.sin(z)*u+420*u*u;c.save();c.translate(x,y);c.rotate(u*400*r.random());caja(c,-22,-5,44,10,3,(176,120,76));c.restore()
            [circ(c,960+(r.random()-.5)*360*min(1,u*1.5),760-260*r.random()*min(1.5,u),60*r.random()+30,BL,.35*math.exp(-u*.5),glow=20) for i in range(24)];velo(c,max(0,.9-u*4),BL)
        rayo(c,1000,-10,965,700,8,9,f**.6) if t>g else None;rot(c,"el agua hierve de golpe",960,200,A(3,.2,3,.6),56,CI);rot(c,"revienta desde adentro",960,200,A(3,.66),60,CO)
    elif t<t6:
        g=q(4,.12);g2=q(5,.2);f=max(fl(t,g),fl(t,g2));paisaje(m,t,tormenta=1,fla=f*.7,monte=0,hor=-.4);c=m.lienzo(.5);y=520+14*math.sin(t*1.4);avion(c,960,y,1.5,0,1,t,BL)
        for g0,sd in((g,3),(g2,8)):
            h=fl(t,g0)
            if t>g0:rayo(c,1560,-20,1300,y-20,7,sd,h**.6);rayo(c,620,y+10,420,1090,7,sd+1,h**.6)
        flujo(c,[(1300,y-30),(1100,y-90),(850,y-86),(620,y+6)],t,7,.7,CI,A(5,.1),11,9);velo(c,.4*f,BL);dato(c,"1 vez al año","le toca a cada avión",960,170,A(4,.5,5),84,AM);rot(c,"la corriente va por fuera",960,170,A(5,.25),58,CI)
    else:
        g=q(6,.1);f=fl(t,g);paisaje(m,t,tormenta=1,fla=f*.7);c=m.lienzo(.5);auto(c,960,960,1.7);rayo(c,1000,-10,960,650,7,6,f**.6) if t>g else None;flujo(c,[(960,650),(1190,760),(1260,960)],t,5,.8,CI,A(6,.1),10,8);flujo(c,[(960,650),(730,760),(660,960)],t,5,.8,CI,A(6,.1),10,8);rot(c,"no son las ruedas: es el metal",960,230,A(6,.5),60,AM)
