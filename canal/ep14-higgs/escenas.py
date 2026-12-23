from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
DO=(255,206,110)
_g=np.random.default_rng(21);_I=[( _g.random(),_g.random(),_g.random(),i) for i in range(200)]
def campo(c,t,a=1.,x0=0,y0=0,x1=W,y1=H,n=16,foco=None):
    """Campo de Higgs: malla suave de puntos que respiran."""
    if a<=.004:return
    nx=n;ny=max(2,int(n*(y1-y0)/(x1-x0)))
    for i in range(nx):
        for j in range(ny):
            x=x0+(i+.5)*(x1-x0)/nx;y=y0+(j+.5)*(y1-y0)/ny;s=math.sin(t*1.6+i*.6+j*.8);k=0
            if foco:d=math.hypot(x-foco[0],y-foco[1]);k=math.exp(-(d/foco[2])**2);x+=(foco[0]-x)*.35*k;y+=(foco[1]-y)*.35*k
            circ(c,x+5*s,y+5*math.cos(t*1.3+i+j),4+2*s+4*k,DO,a*(.28+.12*s+.5*k),glow=8 if k>.2 else 0)
def quark(c,x,y,r,t,i=0,a=1.):bola(c,x,y,r,((255,90,90),(90,220,120),(100,150,255))[i%3],a,r)
def proton(c,x,y,R,t,a=1.,v=1.):
    circ(c,x,y,R,(120,150,230),.22*a);circ(c,x,y,R,(170,195,255),.8*a,max(3,R*.03),12);P=[(x+R*.5*math.cos(t*2.6*v+i*2.09+.4*math.sin(t*5*v+i)),y+R*.5*math.sin(t*2.6*v+i*2.09+.4*math.cos(t*4*v+i))) for i in range(3)]
    for i in range(3):
        A_,B=P[i],P[(i+1)%3];L=[(lerp(A_[0],B[0],u)+R*.07*math.sin(u*26+t*14)*(B[1]-A_[1])/R,lerp(A_[1],B[1],u)-R*.07*math.sin(u*26+t*14)*(B[0]-A_[0])/R) for u in np.linspace(0,1,30)];poli(c,L,(255,226,140),.8*a,max(3,R*.035),8)
    for i,p in enumerate(P):quark(c,*p,R*.17,t,i,a)
def invitado(c,x,y,e,i,t,a=1.):persona(c,x,y+4*math.sin(t*2.4+i*1.7),e,((90,130,220),(220,110,90),(110,190,130),(200,150,70),(150,110,210),(90,180,200))[i%6],a,brazo=.25+.2*math.sin(t*1.3+i))
def fila(c,t,X=None,imán=0.,a=1.,y0=700,sal=(640,260)):
    """Salón: tres filas de invitados que se acercan a X con fuerza imán."""
    for f in range(3):
        for i in range(12):
            x=60+i*165+(80 if f==1 else 0)+30*math.sin(i*2.3+f);y=y0+f*130;d=0
            if X is not None:d=imán*math.exp(-((x-X)/300)**2);x+=(X-x)*.55*d
            if X is not None and abs(x-X)<95 and f==1:x=X+(100 if x>X else -100)
            if X is not None and f==2 and imán>0:x+=(1 if x>X else -1)*150*math.exp(-((x-X)/260)**2)*imán*1.6
            invitado(c,x,y+140,.92+.16*f,i*5+f*3,t,a)
        if f==1 and X is not None:yield y0+f*130+160
def salon(m,t):
    c=fondo(m,t,(110,54,110),(34,16,48),60,DO);caja(c,-10,620,1940,480,0,(120,74,70),(60,34,44));[ (linea(c,x,-10,x,120+20*(i%2),GR,.6,3),bola(c,x,140+20*(i%2),24,((255,110,140),CI,AM,VE)[i%4],1,24)) for i,x in enumerate(range(160,1900,230))];[poli(c,[(j*60+k*640,40+34*math.sin(j*PI/10.7)) for j in range(12)],AM,.5,3) for k in range(3)];return c
def gancho(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3
    if t<t2:
        k=R(1,.45,1,.9);c=fondo(m,t,(50,56,90),(16,18,34),30);caja(c,-10,900,1940,190,0,(90,80,96),(46,40,54));caja(c,1300,640,380,260,40,(90,120,180),(50,70,120));caja(c,1270,740,440,130,34,(110,140,200),(60,80,130));campo(c,t,A(0,.1)*(1-k));persona(c,820,1000,2.6,CI,1-k)
        r=np.random.default_rng(5)
        if k>0:
            for i in range(420):z=r.random()*6.28;v=r.random();x,y=820+(r.random()-.5)*190,540+r.random()*440;circ(c,x+math.cos(z)*900*k**2*v,y+math.sin(z)*900*k**2*v,3+4*v,(CI,DO,BL)[i%3],min(1,k*3)*(1-.55*k),glow=10)
        rot(c,"está en toda la habitación",960,150,A(0,.3,1),58,DO)
    elif t<t4:
        k=R(2,.2,3,.2);c=fondo(m,t,(26,34,70));cx,cy=960,520
        for i in range(3):c.drawOval(skia.Rect.MakeLTRB(cx-620+i*26,cy-250+i*12,cx+620-i*26,cy+250-i*12),pin((70,90,150),1,16-4*i))
        for s,co in((1,CI),(-1,CO)):
            for j in range(10):z=s*t*2.4-j*.05*s;circ(c,cx+594*math.cos(z),cy+238*math.sin(z),13-j,co,1-j*.1,glow=16)
        dato(c,"casi 50 años","de búsqueda",cx,cy-20,A(2,.1,3),96,AM);dato(c,"4 de julio de 2012","¡lo encontraron!",cx,cy-20,A(3,.1),84,DO)
        if t>=q(3)-.3:cientifico(c,300,1040,1.7,t,(90,100,130),(220,220,226),A(3,.4));circ(c,316,1040-1.7*156+26*((t*1.2)%1),6,CI,A(3,.6))
    else:c=fondo(m,t,(60,40,90),(12,10,28));campo(c,t,1,foco=(960,430,330));bola(c,960,430,70,DO,1,70);titulo(c,t,q.f[4]-.2,"El bosón","de Higgs",140)
def piezas_(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t5=q(5)-.3
    if t<t3:
        c=fondo(m,t,(40,52,90));f=0 if t<q(1)-.3 else 1+R(1,.02,1,.2)*0
        P=[A(0,.0,1,.02),A(1,.04,1,.22),A(1,.24,1,.42),A(1,.46,2,.1),A(2,.12,2,.45),A(2,.5)];z=lambda i:1
        a=P[0];mesa(c,960,880,2.2,a)
        a=P[1];[(bola(c,960+(i-3)*150+40*(j%2),380+j*120+8*math.sin(t*3+i+j),36,(200,120,80),a),bola(c,960+(i-3)*150+40*(j%2)+44,380+j*120-26+8*math.sin(t*3+i+j),22,BL,a)) for i in range(7) for j in range(3)] if a>0 else 0;rot(c,"moléculas",960,860,a,64,AM)
        a=P[2];atomo(c,960,500,300,t,a,6);rot(c,"átomo",960,900,a,64,CI);a=P[3];nucleo(c,960,500,54,6,6,a,3,t,4);rot(c,"núcleo",960,900,a,64,CO)
        a=P[4];proton(c,960,500,250,t,a);rot(c,"protón",960,900,a,64,AM);a=P[5];[quark(c,660+i*300,500+18*math.sin(t*2+i),96,t,i,a) for i in range(3)];rot(c,"quarks",960,900,a,84,DO,"ExtraBold")
    elif t<t5:
        c=fondo(m,t,(70,52,90),(18,14,32));L=(("quark",(255,90,90)),("quark",(90,220,120)),("electrón",CI),("neutrino",VI),("fotón",AM),("gluon",(255,150,200)))
        for i,(s,co) in enumerate(L):
            a=A(3,.06*i);x=310+i*260;y=300;caja(c,x-90,y-60,180,130,18,co,tuple(v*.55 for v in co),a);[c.drawOval(skia.Rect.MakeLTRB(x-62+j*70,y-82,x-10+j*70,y-52),pin(tuple(min(255,v*1.1) for v in co),a)) for j in range(2)];texto(c,s,x,y+24,32,BL,a,"ExtraBold")
        b=A(4,.05);[ficha(c,390+i*380,700,320,330,s,"",A(4,.1+.13*i),CI,lambda c,f=f:f(c)) for i,(s,f) in enumerate((("tú",lambda c:persona(c,0,60,.95,CI)),("tu perro",lambda c:perro(c,0,40,.8,t)),("el mar",lambda c:[poli(c,[(-120+j*12,-50+k*34+10*math.sin(j*.6+t*3+k)) for j in range(21)],(80,170,240),1,12) for k in range(4)]),("las estrellas",lambda c:[bola(c,x,y,r,AM,1,16) for x,y,r in((-70,-60,18),(40,-90,12),(80,0,22),(-30,20,14),(-100,30,9))])))]
    else:
        c=fondo(m,t,(50,56,96));cel=[(i,j) for j in range(4) for i in range(4)];C=((255,120,110),VE,CI,AM)
        for n,(i,j) in enumerate(cel):caja(c,560+i*170,190+j*170,150,150,18,C[0] if j<2 and i<3 else C[2] if j>=2 and i<3 else C[3],(60,40,70),A(5,.02*n))
        for n,(i,j) in enumerate(cel):texto(c,(("u","c","t","g"),("d","s","b","f"),("e","m","t","Z"),("n","n","n","W"))[j][i],635+i*170,285+j*170,64,BL,A(5,.02*n),"ExtraBold")
        rot(c,"modelo estándar",900,130,A(5,.3),52,CI);e=A(5,.75);caja(c,1310,445,190,190,20,(40,30,50),None,e);circ(c,1405,540,120+8*math.sin(t*4),CO,e,7,16,(16,12));texto(c,"?",1405,590,140,CO,e,"ExtraBold")
def mesa(c,x,y,e,a=1.):
    caja(c,x-190*e,y-170*e,380*e,26*e,8*e,(190,126,76),(130,80,46),a);[caja(c,x+s*150*e-13*e,y-146*e,26*e,146*e,5*e,(160,104,62),(100,60,36),a) for s in(-1,1)]
def perro(c,x,y,e,t,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);w=20*math.sin(t*9);poli(c,[(84,-50),(120,-90-w*.5),(134,-120-w)],(176,120,70),a,14);caja(c,-80,-70,170,74,34,(190,132,80),(140,90,52),a);[caja(c,d,-10,20,66,8,(160,106,62),None,a) for d in(-70,-34,40,68)];bola(c,-92,-92,44,(196,138,84),a);relleno(c,ruta([(-70,-124),(-40,-110,-46,-60),(-62,-70,-70,-124)]),(120,76,44),None,a);circ(c,-104,-100,6,(20,16,20),a);circ(c,-134,-86,9,(30,20,20),a);c.restore()
def problema(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(28,56,52),(10,24,24));cientifico(c,400,1010,2.1,t,(200,120,70),(90,60,40),brazo=.5);texto(c,"masa = 0",1200,560,190,BL,A(0,.4),"ExtraBold");circ(c,1200,500,480,CO,0);rot(c,"¿cero?",1200,760,A(0,.7),70,CO)
    elif t<t2:
        c=espacio(m,t,80,k=.7);[(foton(c,(300+i*520+(t*1700))%2500-300,330+i*150,220,t,((255,226,130),CI,(255,150,190))[i]) if False else [circ(c,(i*520+t*1500)%2400-200-j*16,330+i*170,15-j*.6,((255,226,130),CI,(255,150,190))[i],1-j*.045,glow=14) for j in range(20)]) for i in range(3)];dato(c,"300.000 km/s","obligatorio para quien no tiene masa",960,190,A(1,.35),84,AM);rot(c,"ni frenar, ni parar",960,930,A(1,.72),60,CO)
    elif t<t3:
        c=fondo(m,t,(90,70,80),(34,24,36),40,AM);caja(c,-10,860,1940,230,0,(110,80,70),(60,42,44));caja(c,520,520,880,250,60,(90,140,190),(50,80,130));caja(c,460,640,1000,200,50,(110,160,210),(60,94,150));[caja(c,x,580,120,250,40,(110,160,210),(60,94,150)) for x in(420,1380)];k=(t*1.3)%1;x=lerp(-200,2200,k);[circ(c,x-j*24,610,34-j*1.6,(255,236,150),1-j*.055,glow=26) for j in range(17)];rot(c,"aquí nunca descansa un rayo de luz",960,260,A(2,.4),56,AM)
    elif t<t5:
        k=R(3,.25,3,.8);c=fondo(m,t,(34,40,80));r=np.random.default_rng(3)
        if t<q(4)-.3:
            nucleo(c,960,500,34,6,6,1,2,t,3);[ (circ(c,960,500,200+i*70,CI,.35*(1-k),3,0,(10,12)),bola(c,960+(200+i*70+1500*k**2)*math.cos(t*2+i*2.1),500+(200+i*70+1500*k**2)*math.sin(t*2+i*2.1),20,CI,1,20)) for i in range(4)];rot(c,"sin masa, el electrón se escapa",960,950,A(3,.3),58,CO)
        else:
            for i in range(110):v=900+900*r.random();y=r.random()*H;x=(r.random()*2600+t*v*(1 if i%2 else -1))%2600-300;linea(c,x,y,x-(1 if i%2 else -1)*90,y,(CI,AM,(255,150,190))[i%3],.6,5,8)
            [rot(c,s,480+i*480,520,A(4,.06+.1*i,4,.5),64,GR) or linea(c,370+i*480,500,590+i*480,500,CO,A(4,.12+.1*i,4,.5),8) for i,s in enumerate(("agua","piedras","gente"))];rot(c,"solo partículas corriendo",960,520,A(4,.55),66,CI)
    else:c=fondo(m,t,(70,60,90),(26,20,36));caja(c,-10,900,1940,190,0,(90,70,80),(50,38,48));caja(c,820,620,280,250,30,(200,110,90),(130,60,56));persona(c,960,900,2.0,CI);campo(c,t,A(5,.4));texto(c,"¿?",1360,520,190,DO,A(5,.6),"ExtraBold")
def fiesta(m,t,q):
    A,R=fases(t,q);t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3;c=salon(m,t)
    if t<t3:
        X=None;im=0
        if q(1)-.3<=t<q(2)-.3:X=lerp(-100,2050,R(1,.15,1,.8));im=0
        elif t>=q(2)-.3:X=lerp(-100,820,R(2,.02,2,1.));im=R(2,.15,2,.45)
        g=fila(c,t,X,im)
        for y in g:
            if im>0 or t>=q(2)-.3:persona(c,X,y+6*abs(math.sin(t*3)),1.6,(240,190,60));[circ(c,X+dx,y-1.6*196-46,7,AM,1,glow=16) for dx in(-20,0,20)]
            else:persona(c,X,y,1.15,(150,154,170),brazo=.2)
        if im>.5:
            r=int(t*3);[velo(c,.16*max(0,1-((t*3)%1)*3),BL)]
        rot(c,"nadie la conoce: pasa rápido",960,300,A(1,.25,2),58,CI);rot(c,"todos la rodean: avanza lento",960,300,A(2,.4),58,AM)
    elif t<t5:
        a=1;panel(c,140,250,780,620,a);panel(c,1000,250,780,620,a);x1=200+((t*520)%660);x2=1060+((t*46)%660);persona(c,x1,760,1.7,(150,154,170));persona(c,x2,760,1.7,(240,190,60));[invitado(c,x2+d,770,1.35,i,t) for i,d in enumerate((-130,120,-210,205)) if 1040<x2+d<1740];texto(c,"poca masa",530,840,46,CI,A(4,.0),"ExtraBold");texto(c,"mucha masa",1390,840,46,AM,A(4,.0),"ExtraBold");rot(c,"masa = cuánto cuesta moverse",960,980,A(4,.45),58,DO)
    else:
        c=fondo(m,t,(50,36,80),(14,10,28));campo(c,t,1,foco=(lerp(200,1000,R(5,.6,5,1.)),800,190) if t>q(5,.6) else None)
        for i,(s,v,co,w,r_) in enumerate((("luz",900,(255,240,170),.3,20),("electrón",300,CI,.5,24),("superestrella",44,CO,.7,58))):
            y=300+i*250;a=A(5,w);t0=q(5,w);x=300+((t-t0)*v)%1500 if a>0 else 0
            if a>0:[circ(c,x-j*14*v/300,y,r_*(1-j*.09),co,a*(1-j*.1),glow=16) for j in range(9)] if i<2 else [circ(c,x+(80+20*math.sin(j))*math.cos(j*.52+t),y+(80+20*math.sin(j))*math.sin(j*.52+t),9,DO,a,glow=12) for j in range(12)]+[bola(c,x,y,r_,co,a,26)];rot(c,s,170,y+14,a,40,co) if i<2 else rot(c,s,960,y+170,a,46,co)
        rot(c,"campo de Higgs",960,130,A(5,.2),64,DO,"ExtraBold")
def campo_(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(40,50,90));d=lerp(560,250,.5+.5*math.sin(t*1.5));k=1-(d-250)/310
        for s in(-1,1):x=960+s*d;caja(c,x-(0 if s>0 else 260),440,130,140,8,CO if s<0 else CI,None);caja(c,x-(0 if s>0 else 260)+130,440,130,140,8,CI if s<0 else CO,None);texto(c,"N" if s<0 else "S",x-(0 if s>0 else 260)+65,536,70,BL,1,"ExtraBold");texto(c,"S" if s<0 else "N",x-(0 if s>0 else 260)+195,536,70,BL,1,"ExtraBold")
        [c.drawArc(skia.Rect.MakeLTRB(960+s*0-60-i*50,510-60-i*46,960+60+i*50,510+60+i*46),(90 if s<0 else 270)-0,180,False,pin((190,160,255),A(1,.2)*(.7-.1*i)*(.4+.6*k),5)) for i in range(5) for s in(-1,1)];rot(c,"entre ellos hay algo: un campo",960,930,A(1,.5),60,(200,170,255))
    elif t<t4:
        if t<q(3)-.3:
            c=fondo(m,t,(40,40,80));panel(c,140,200,780,680,1);panel(c,1000,200,780,680,1);iman_campo(c,530,520,60,t,1,VI,0,4);caja(c,470,490,60,60,4,CO);caja(c,530,490,60,60,4,CI);campo(c,t,A(2,.5),1010,210,1770,870,10);rot(c,"imán: solo cerca",530,960,1,48,(200,170,255));rot(c,"Higgs: en todas partes",1390,960,A(2,.5),48,DO)
        else:
            m.cielo(100+t*.4,8,.6,.7);m.esfera(1390,470,150,3,L=(-.4,.3,.8));c=m.lienzo(.5);panel(c,120,220,420,520,A(3,.0));c.save();c.translate(330,500);caja(c,-150,-30,300,180,8,(200,206,220),(130,136,156));caja(c,-120,10,110,110,6,(50,56,76));[circ(c,40+i*50,20,14,CO) for i in range(2)];caja(c,-60,-110,120,80,10,(180,90,70),(120,50,40));c.restore();rot(c,"tu cocina",330,820,1,44,BL);e=A(3,.22);persona(c,830,1080,3.0,CI,e);rot(c,"tu cabeza",830,200,e,44,BL);rot(c,"la Luna",1390,820,A(3,.42),44,BL);campo(c,t,1)
    elif t<t5:
        c=fondo(m,t,(30,110,170),(8,30,70),60,BL);pez(c,960,540+16*math.sin(t*1.4),3.6,t,(255,150,70));[circ(c,700+30*math.sin(t*2+i),(500-((t*110+i*80)%560)),8+i%3*4,BL,.5,4) for i in range(7)];b=A(4,.72);caja(c,330,150,430,150,50,BL,(214,224,240),b);forma(c,[(620,290),(690,290),(720,390)],(214,224,240),None,b);texto(c,"¿qué agua?",545,246,60,(30,50,90),b,"ExtraBold",sombra=False)
    else:
        c=espacio(m,t,100,k=.8);campo(c,t,.7);w=R(5,.1,5,.48);
        if t<q(5,.5):nave(c,lerp(100,1900,w),500,1.4,1,t);rot(c,"moverse: gratis",960,900,A(5,.15,5,.48),62,VE)
        else:
            u=R(5,.5,5,.85);P=[(300,760),(760,760),(1100,700),(1300,480),(1340,200)];x=np.interp(u,[0,.35,.6,.8,1],[p[0] for p in P]);y=np.interp(u,[0,.35,.6,.8,1],[p[1] for p in P]);c.save();c.translate(x,y);c.rotate(-80*sm(u,.35,.85));c.translate(-x,-y);nave(c,x,y,1.4,1,t);c.restore();[rot(c,s,360,300+i*130,A(5,.56+.06*i),54,CO) for i,s in enumerate(("arrancar","frenar","doblar"))];rot(c,"cambiar: cuesta",1500,900,A(5,.6),62,AM)
def hielo(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3
    if t2<=t<t3:
        k=R(2,.45,2,.7);c=fondo(m,t,(40,90,140),(12,26,56),40,BL);
        for i in range(17):
            for j in range(8):
                x0=960+(((i*73+j*131)%97)/97-.5)*1500+50*math.sin(t*3+i*2+j);y0=500+(((i*57+j*91)%89)/89-.5)*720+50*math.cos(t*2.7+i+j*2);x1=960+(i-8)*92+(46 if j%2 else 0);y1=500+(j-3.5)*88;u=sm(k,abs(i-8)/14,abs(i-8)/14+.4);x,y=lerp(x0,x1,u),lerp(y0,y1,u)
                if u>.9 and i<16:linea(c,x1,y1,x1+92,y1,(200,235,255),(u-.9)*8,4)
                bola(c,x,y,17,tuple(lerp(a,b,u) for a,b in zip((80,160,240),(214,240,255))),1,8)
        rot(c,"agua" if k<.4 else "hielo",960,990,1,72,CI if k<.4 else BL,"ExtraBold");return
    f=(1-.9*R(1,.05,1,.6)) if t<t2 else .1;on=R(3,.12,3,.3) if t>=t3 else 0
    c=fondo(m,t,tuple(lerp(a,b,f) for a,b in zip((40,30,80),(255,150,70))),tuple(lerp(a,b,f) for a,b in zip((10,8,26),(170,40,30))),0);campo(c,t,on,n=22);r=np.random.default_rng(6);w=(t if t<q(3,.12) else q(3,.12)+(t-q(3,.12))*.10)
    if t<q(4)-.3:
        for i in range(120):
            z=r.random()*6.28;v=1100;x=(r.random()*2300+w*v*math.cos(z))%2300-190;y=(r.random()*1400+w*v*math.sin(z))%1400-160;co=(CI,AM,(255,140,190),VE)[i%4]
            if on<.5:linea(c,x,y,x-70*math.cos(z),y-70*math.sin(z),co if f<.4 else BL,.7,5,8)
            circ(c,x,y,7+7*on,co if f<.4 else BL,1,glow=12)
        dato(c,"todo a la velocidad de la luz","",960,170,A(0,.5,1),66,BL);dato(c,"0,000 000 000 01 s","el universo se enfría",960,190,A(1,.25,2,.1),84,CI);rot(c,"el campo se enciende",960,170,A(3,.15,3,.55),66,DO,"ExtraBold");rot(c,"y empiezan a pesar",960,170,A(3,.6),66,AM)
    else:
        k=R(4,.45,4,.8);m.cielo(100+t*.4,8,.6,.3+.6*k);m.esfera(1300,430,130*k+1,1,T=t);m.esfera(720,600,150*k+1,0,rot=t*.1,T=t,L=(.8,.3,.5));c=m.lienzo(.6);campo(c,t,.8,n=22);rot(c,"gracias a esa helada",960,950,A(4,.6),62,DO)
def carta(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3
    if t<t3:
        c=fondo(m,t,(100,80,64),(34,24,24),40,AM);caja(c,-10,800,1940,290,0,(120,80,56),(64,42,34))
        if t<t2:
            cientifico(c,420,1010,2.1,t,(90,110,90),(70,50,36),brazo=.4);dato(c,"1964","",420,250,A(0,.1,1),100,AM);k=R(0,.6,0,.9);c.save();c.translate(1200,520);c.rotate(-4);caja(c,-260,-330,520,660,10,(252,248,236),(230,222,204),k);[linea(c,-200,-250+i*46,200-(i%3)*50,-250+i*46,(130,130,140),k,7) for i in range(9)];b=A(1,.0);c.save();c.translate(0,-60);c.rotate(-16);caja(c,-240,-60,480,120,12,CO,None,b*.92);texto(c,"RECHAZADO",0,22,62,BL,b,"ExtraBold");c.restore();e=A(1,.25);[linea(c,-200,190+i*40,200-i*80,190+i*40,(40,110,220),e,9) for i in range(3)];c.restore();rot(c,"un párrafo más",1590,730,e,46,CI);flecha(c,1560,750,1430,760,CI,e,7)
        else:
            [cientifico(c,300+i*265,1010,1.45,t+i,((90,110,90),(150,90,90),(90,110,170),(170,130,70),(120,100,160),(90,140,150))[i],((70,50,36),(40,36,40),(110,80,50),(60,50,50),(150,140,130),(30,30,34))[i],A(2,.05+.06*i),.3) for i in range(6)];rot(c,"seis personas, la misma idea",960,250,A(2,.2),58,CI);circ(c,300,860,190,DO,A(2,.65),7,16)
    else:
        c=fondo(m,t,(90,60,70),(30,18,30),40,AM);k=R(3,.72,3,.86);x,y=960,520;caja(c,x-290,y-370,580,740,16,(60,40,110),(24,16,54));caja(c,x-290,y-370,40,740,8,(40,26,80));texto(c,"LA PARTÍCULA",x+18,y-120,58,BL,1,"ExtraBold");b=A(3,.35);texto(c,"MALDITA",x+18,y-20,84,CO,b*(1-.7*k),"ExtraBold");linea(c,x-190,y-46,x+220,y-52,BL,k,10);texto(c,"DE DIOS",x+18,y+90,90,AM,k,"ExtraBold");bola(c,x+18,y+230,40,DO,1,40)
        e=A(4,.1);rot(c,"a los físicos no les gusta",1500,960,e,50,CO);cientifico(c,350,1040,1.9,t,(90,100,130),(220,220,226),A(4,.4));rot(c,"a él tampoco",350,560,A(4,.6),46,CO)
def golpe(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(60,40,90),(14,10,30));campo(c,t,.25+.5*(1-R(0,.2,0,.5)));texto(c,"¿?",960,600,240,DO,A(0,.35),"ExtraBold")
    elif t<t3:
        g=q(1,.88);h=q(2)-.1;paisaje(m,t,dia=.9,ocaso=.4,nubes=.2,monte=.8,estrellas=0);c=m.lienzo(.4);relleno(c,ruta([(0,720),(1920,720),(1920,1090),(0,1090)]),(150,196,224),(50,96,140),.94,720,1080);persona(c,330,790,1.5,CI,brazo=.9 if t>g-.3 else .3);u=sm(t,g,h)
        if g<t<h:x,y=lerp(400,1150,u),560-700*u*(1-u)+290*u;circ(c,x,y,20,(90,90,104))
        if t>=h:
            for i in range(7):r=(t-h)*230-i*70;[c.drawOval(skia.Rect.MakeLTRB(1150-r,850-r*.24,1150+r,850+r*.24),pin(BL,max(0,.9-r/1400),7))] if r>0 else 0
            v=t-h;[circ(c,1150+(i-6)*46*v,850-420*v*(1-.1*abs(i-6))+520*v*v,9,BL,max(0,1-v*.7)) for i in range(13)]
        rot(c,"¿hay agua?",1150,480,A(1,.35,2),60,CI);rot(c,"¡una ola! Hay agua",1150,480,A(2,.05,2,.4),60,VE);rot(c,"el bosón es la ola",1150,480,A(2,.45),64,DO,"ExtraBold")
    elif t<t4:
        g=q(3,.7);c=fondo(m,t,(60,40,90),(14,10,30));v=t-g
        for i in range(30):
            for j in range(16):
                x,y=(i+.5)*64,(j+.5)*68;d=math.hypot(x-960,y-520);w=(math.sin(d*.03-v*9)*math.exp(-abs(d-v*420)/190)) if v>0 else 0;circ(c,x,y-60*w,5+9*max(0,w),DO,.35+.6*abs(w),glow=10 if abs(w)>.2 else 0)
        if v<0:[bola(c,960+s*lerp(900,20,sm(t,q(3,.3),g)),520,26,CO if s<0 else CI,1,30) for s in(-1,1)]
        else:bola(c,960,520,60*math.exp(-v*1.4)+2,BL,math.exp(-v),60);velo(c,max(0,.7-v*3),BL)
        rot(c,"golpear el vacío hasta que salpique",960,980,A(3,.2),56,DO)
    elif t<t5:
        k=R(4,.3,4,.9);c=fondo(m,t,(50,40,90),(12,10,28));z=lerp(1,.05,k);circ(c,960,500,360*(1),CI,.25,3,0,(12,12));[flecha(c,960+math.cos(a)*(420+40*math.sin(t*4)),500+math.sin(a)*(420+40*math.sin(t*4))*.95,960+math.cos(a)*(90+230*z),500+math.sin(a)*(90+230*z),AM,1,15) for a in np.linspace(0,2*PI,13)[:-1]];bola(c,960,500,16+190*z,(255,220,130),1,70);rot(c,"muchísima energía, en casi nada de lugar",960,1000,A(4,.35),52,AM)
    else:
        g=q(5,.12);c=fondo(m,t,(40,34,80),(10,8,24));v=((t-g)%2.6) if t>g else -1
        if v>=0:
            bola(c,960,500,80,DO,max(0,1-v*6),60);r=np.random.default_rng(8)
            for i in range(9):z=i*.698+.2;L=min(620,v*1500);P=[(960+s*L*math.cos(z+s*.5*(1 if i%2 else -1)),500+s*L*.8*math.sin(z+s*.5*(1 if i%2 else -1))) for s in np.linspace(0,1,24)];poli(c,P,(CI,AM,(255,140,190))[i%3],max(0,1-max(0,v-1.9)*1.5),6,12)
        rot(c,"no ves la ola: ves las gotas",960,1000,A(5,.6),58,CI)
def maquina(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        m.cielo(0,0,.6,0);c=m.lienzo(.5);p=pin(BL);p.setShader(lin(0,0,0,430,(120,180,236),(200,224,244)));c.drawRect(skia.Rect.MakeWH(W,430),p);relleno(c,ruta([(0,360),(200,240,420,330),(620,200,860,330),(1200,220,1420,320),(1660,190,1920,330),(1920,430),(0,430)]),(150,166,196),(110,130,160),1,200,430);caja(c,-10,410,1940,690,0,(110,86,70),(44,34,38));caja(c,-10,400,1940,34,0,(90,160,90));[casa(c,x,408,.55) for x in(300,420,1500,1610)];linea(c,960,150,960,400,BL,.7,4,0,(16,14));rot(c,"Suiza",1240,130,A(0,.7),44,BL);rot(c,"Francia",680,130,A(0,.7),44,BL);cx,cy=960,730
        c.drawOval(skia.Rect.MakeLTRB(cx-700,cy-190,cx+700,cy+190),pin((30,30,44),1,56));c.drawOval(skia.Rect.MakeLTRB(cx-700,cy-190,cx+700,cy+190),pin((90,130,220),1,26));linea(c,150,434,150,730,AM,A(0,.35,1),6);rot(c,"100 m",240,590,A(0,.35,1),44,AM);dato(c,"27 km","de pista",cx,cy-10,A(0,.15,1),96,CI);b=A(1,.0)
        for s,co in((1,CI),(-1,CO)):
            for j in range(16):z=s*(t*3.2-j*.035)+.4;circ(c,cx+700*math.cos(z),cy+190*math.sin(z),15-j*.7,co,b*(1-j*.055),glow=16)
        dato(c,"11.000 vueltas","por segundo",cx,cy-10,A(1,.35),92,AM)
    elif t<t3:c=fondo(m,t,(50,90,140),(12,22,50),80,BL);x=960;circ(c,x,500,330,(60,110,200));circ(c,x,500,300,(30,50,100));[circ(c,x+215*math.cos(z),500+215*math.sin(z),52,(190,110,70)) for z in np.linspace(0,2*PI,9)[:-1]];[(circ(c,x+s*70,500,52,(200,206,224)),circ(c,x+s*70,500,38,(10,14,28)),circ(c,x+s*70,500,12+3*math.sin(t*9),CI if s>0 else CO,1,glow=20)) for s in(-1,1)];termometro(c,1560,760,420,.06,A(2,.2));dato(c,"−271 °C","más frío que el espacio",330,470,A(2,.4),92,CI)
    elif t<t4:
        g=q(3,.24);v=t-g;c=fondo(m,t,(70,50,70),(22,14,28),40,AM)
        if v<0:k=sm(t,t3,g);[reloj(c,960+s*lerp(760,150,k**2),500,140,t*40,AM if s<0 else CI,1) for s in(-1,1)]
        else:
            r=np.random.default_rng(3);u=1-math.exp(-v*1.1)
            for i in range(44):
                z=r.random()*6.28;d=(150+700*r.random())*u;x,y,R_=960+d*math.cos(z)*1.2,500+d*math.sin(z)*.8,16+34*r.random();co=(AM,CI,GR,(200,140,80))[i%4]
                [linea(c,x+R_*.7*math.cos(w+t*(1 if i%2 else -1)*2),y+R_*.7*math.sin(w+t*(1 if i%2 else -1)*2),x+R_*1.25*math.cos(w+t*(1 if i%2 else -1)*2),y+R_*1.25*math.sin(w+t*(1 if i%2 else -1)*2),co,1,R_*.35) for w in np.linspace(0,2*PI,9)[:-1]];circ(c,x,y,R_,co);circ(c,x,y,R_*.4,(30,20,34))
            e=A(3,.62);[(bola(c,960+240*(i-1),500+20*math.sin(t*3+i),46,(DO,(255,120,200),VE)[i],e,50)) for i in range(3)];rot(c,"piezas que no estaban",960,900,e,60,DO);velo(c,max(0,.9-v*3),BL)
    else:
        c=fondo(m,t,(120,170,220),(210,190,140),0,BL);caja(c,-10,760,1940,330,0,(190,170,90),(120,100,50));r=np.random.default_rng(4);n=int(30*R(5,.1,5,.5))+1 if t>=q(5)-.3 else int(1+20*R(4,.4,4,.9))
        for i in range(n):
            x,y=(960,900) if i==0 else (100+1720*r.random(),760+290*r.random());e=(1.5 if i==0 else .7+.5*r.random());relleno(c,ruta([(x-190*e,y),(x-150*e,y-190*e,x,y-230*e),(x+150*e,y-190*e,x+190*e,y)]),(236,200,90),(170,126,40),1,y-230*e,y);[linea(c,x+(r.random()-.5)*280*e,y-150*e*r.random(),x+(r.random()-.5)*280*e,y-150*e*r.random(),(150,110,40),.6,3) for _ in range(9)]
        [linea(c,(x:=(2100*r.random()+t*600)%2100-80),(y:=300+600*r.random()),x+60,y-8,(236,200,90),.8*A(5,.6),5) for _ in range(60)];dato(c,"1 entre miles de millones","",960,220,A(4,.5),76,(40,60,120) if False else AM);rot(c,"...con viento",960,400,A(5,.7),56,BL)
def senal(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    def plot(c,x0,y0,w,h,k,b,co,a=1.):
        linea(c,x0,y0,x0+w,y0,GR,a,5);linea(c,x0,y0,x0,y0-h,GR,a,5);f=lambda u:h*(.86*math.exp(-1.7*u)+b*.16*math.exp(-((u-.5)/.045)**2));poli(c,[(x0+u*w,y0-h*.86*math.exp(-1.7*u)) for u in np.linspace(0,max(.01,k),50)],(150,160,190),a*.8,5,0);r=np.random.default_rng(int(w));[circ(c,x0+u*w,y0-f(u)-h*.012*r.normal(),8,co,a*(u<k)) for u in np.linspace(.02,.98,36)]
    if t<t2:
        c=fondo(m,t,(30,38,80));plot(c,360,860,1200,620,R(1,.05,1,.4),R(1,.7,1,.9),AM,A(0,.3));e=A(1,.75);circ(c,960,560,100,CO,e,7,16);rot(c,"¡un bultito!",1240,430,e,64,CO);texto(c,"energía",1500,930,36,GR,A(0,.3),"Bold")
    elif t<t3:
        paisaje(m,t,dia=1,nubes=.4,monte=.4);c=m.lienzo(.4);H_=[3,3,4,3,4,3,9,3,4,3,3,2];k=R(2,.1,2,.5);[ [persona(c,240+i*130,1010-j*88,.42,(CO if i==6 else (90,130,220)),1 if j<n*k*1.2 else 0) for j in range(n)] for i,n in enumerate(H_)];[texto(c,str(i+1),240+i*130,1060,36,BL,1,"Bold") for i in range(12)];b=A(2,.75);rot(c,"¡hay un cumpleaños!",1390,330,b,60,AM);[ (linea(c,900+i*60,150+10*math.sin(t*2+i)+44,1000,260,GR,b*.6,3),circ(c,900+i*60,150+10*math.sin(t*2+i),36,(CO,AM,CI,VE)[i],b)) for i in range(4)]
    elif t<t4:c=fondo(m,t,(30,38,80));[(panel(c,120+i*880,220,800,620,A(3,.05+.15*i)),plot(c,200+i*880,760,640,420,1,1,(CI,CO)[i],A(3,.05+.15*i)),texto(c,"equipo "+"AB"[i],520+i*880,285,44,(CI,CO)[i],A(3,.05+.15*i),"ExtraBold"),circ(c,520+i*880,560,76,AM,A(3,.6),6,14)) for i in range(2)];rot(c,"el mismo lugar",960,960,A(3,.6),64,AM)
    else:
        c=fondo(m,t,(60,50,90),(18,14,34),50,DO);nb=t>=q(5)-.3
        if not nb:
            caja(c,560,130,1240,440,16,(230,236,250),(190,200,226));plot(c,680,520,1000,340,1,1,(200,60,50));[persona(c,120+i*150+(j%2)*70,1120+j*40,.95,(60,66,96)) for j in range(2) for i in range(13)];cientifico(c,330,900,1.9,t,(90,100,130),(224,224,230));k=A(4,.72);[circ(c,318+i*18,900-1.9*158+((t*60+i*40)%80),7,CI,k*(1-((t*60+i*40)%80)/80)) for i in range(2)];dato(c,"4 de julio de 2012","",330,280,A(4,.05),52,DO)
        else:
            for i,(x,s,pe) in enumerate(((620,"Peter Higgs",(224,224,230)),(1300,"François Englert",(210,210,214)))):cientifico(c,x,960,2.2,t+i,((90,100,130),(110,80,70))[i],pe,A(5,.1+.15*i),.3,False,i==1);texto(c,s,x,1040,46,BL,A(5,.1+.15*i),"ExtraBold")
            e=A(5,.5);circ(c,960,360,120,(255,206,90),e,glow=40);circ(c,960,360,96,(214,160,50),e);texto(c,"NOBEL",960,376,44,(110,70,10),e,"ExtraBold",sombra=False);texto(c,"2013",960,540,50,AM,e,"ExtraBold")
def peso(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2 or t4<=t<t5:
        c=fondo(m,t,(50,60,96));caja(c,420,900,420,56,16,(210,216,230),(130,138,160));circ(c,630,928,22,BL);persona(c,630,900,2.3,CI);k=1 if t>=t4 else A(1,.35);x,y=1330,520;c.drawArc(skia.Rect.MakeLTRB(x-250,y-250,x+250,y+250),-90,360*(1 if t>=t4 else 1),False,pin((90,100,140),A(0,.6) if t<t4 else 1,70));z=R(4,.4,4,.8) if t>=t4 else 0;c.drawArc(skia.Rect.MakeLTRB(x-250,y-250,x+250,y+250),-86.4,356.4*z,False,pin((255,150,70),1,70));c.drawArc(skia.Rect.MakeLTRB(x-250,y-250,x+250,y+250),-90,3.6,False,pin(DO,k,90));dato(c,"1 %","Higgs",x,y-60,k*(1 if t<q(4,.45) else 0),120,DO);dato(c,"99 %","energía encerrada",x,y-60,A(4,.5),120,(255,150,70));rot(c,"¿y el resto?",x,900,A(1,.75,2),64,CO)
    elif t<t3:c=fondo(m,t,(60,40,80),(16,12,30));proton(c,960,480,330,t,1,2.2);rot(c,"la energía también pesa",960,960,A(2,.6),64,AM);texto(c,"E = mc²",1560,300,90,BL,A(2,.62),"ExtraBold")
    elif t<t4:
        c=fondo(m,t,(120,150,190),(60,70,100),0,BL);k=R(3,.65,3,.85);dy=30*k;caja(c,560,840+dy*.4,800,60,16,(210,216,230),(130,138,160));sh=7*math.sin(t*40);caja(c,660+sh,320+dy,600,510,20,(230,220,190),(190,170,130),.45);c.drawRoundRect(skia.Rect.MakeXYWH(660+sh,320+dy,600,510),20,20,pin((150,110,60),1,12))
        for i in range(20):x=960+250*math.sin(t*(3+i%5*.8)+i*1.9);y=575+dy+200*math.cos(t*(3.4+i%4*.9)+i*2.7);c.save();c.translate(x,y);c.rotate(40*math.sin(t*5+i));[c.drawOval(skia.Rect.MakeLTRB(-10+s*6,-34,8+s*8,-6),pin(BL,.7)) for s in(-1,1)];c.drawOval(skia.Rect.MakeLTRB(-26,-15,26,15),pin((255,200,50)));[c.drawRect(skia.Rect.MakeXYWH(-12+j*14,-14,6,28),pin((40,30,20))) for j in range(2)];c.restore()
        rot(c,"¡el alboroto también pesa!",960,200,A(3,.65),64,AM)
    else:
        c=fondo(m,t,(110,80,60),(40,26,26),50,AM);k=R(5,.72,5,.95);atomo(c,480,480,230*1,t,A(5,.05),6);rot(c,"sin ese 1 %, no hay átomos",480,850,A(5,.2),50,CO);b=A(5,.62);x=1340;h=120+190*k;caja(c,x-300,760,600,40,10,(120,80,56),None,b);relleno(c,ruta([(x-240,760),(x-270,760-h*1.2,x,760-h*1.3),(x+270,760-h*1.2,x+240,760)]),(224,160,90),(160,96,44),b,760-h*1.3,760);[poli(c,[(x-90+i*90,760-h*.88),(x-60+i*90,760-h*.62)],(250,206,140),b,14) for i in range(3)];rot(c,"como la levadura",x,900,b,54,AM)
def falta(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(50,36,80),(14,10,28));campo(c,t,.6)
        if t<q(1)-.3:rot(c,"¿todo resuelto?",960,540,A(0,.1),90,CI,"ExtraBold");rot(c,"para nada",960,700,A(0,.55),64,CO)
        else:bola(c,560,520,10,CI,1,14);rot(c,"electrón",560,880,1,50,CI);bola(c,1260,480,300*R(1,.35,1,.7)+4,CO,1,40);rot(c,"el quark más pesado",1260,880,A(1,.35),50,CO);dato(c,"×340.000","",560,300,A(1,.6),92,AM)
    elif t<t3:c=espacio(m,t,120,k=.8);panel(c,240,300,640,440,A(2,.05));texto(c,"materia oscura",560,680,48,(190,160,255),A(2,.05),"ExtraBold");resplandor(c,560,480,190,(150,110,255),A(2,.05));panel(c,1040,300,640,440,A(2,.45));texto(c,"la gravedad",1360,680,48,AM,A(2,.45),"ExtraBold");y=380+200*(((t*.8)%1)**2);bola(c,1360,y,34,CO,A(2,.45));[texto(c,"?",x,440,100,BL,A(2,w),"ExtraBold") for x,w in((800,.1),(1600,.5))]
    elif t<t4:
        c=fondo(m,t,(40,60,90));k=A(3,.4);bola(c,460,480,30,CI,1,40);circ(c,460,480,150,CI,.4,4,0,(12,12));rot(c,"1897: ¿para qué sirve?",460,760,A(3,.05),46,GR);flecha(c,700,480,900,480,AM,k,14)
        caja(c,1010,250,230,440,30,(30,34,50),None,k);caja(c,1026,286,198,360,10,(90,170,250),(120,80,220),k);caja(c,1300,330,460,300,16,(30,34,50),None,k);caja(c,1318,348,424,264,8,(255,170,90),(220,80,140),k);caja(c,1480,630,100,50,4,(60,66,86),None,k);[circ(c,1040+((i*61+t*120)%170),310+((i*97)%320),5,BL,k*.8) for i in range(16)];rot(c,"hoy, en cada pantalla",1390,800,k,50,AM)
    elif t<t5:
        c=fondo(m,t,(40,50,86));k=A(4,.72);caja(c,460,170,1000,660,20,(230,234,244),(200,206,222));caja(c,460,170,1000,80,20,(150,160,186));[circ(c,510+i*44,210,13,(CO,AM,VE)[i]) for i in range(3)];caja(c,660,188,740,44,20,BL);texto(c,"http://",690,221,32,(60,80,120),1,"Bold","l",sombra=False);texto(c,"La página web",960,400,92,(40,60,130),k,"ExtraBold",sombra=False);[linea(c,560,490+i*60,1360-(i%3)*180,490+i*60,(150,160,186) if i!=2 else (40,100,230),A(4,.3),12) for i in range(5)];rot(c,"nació en ese laboratorio",960,940,A(4,.75),58,AM)
    else:
        paisaje(m,t,ocaso=.7,dia=.5,monte=.6,nubes=.4);c=m.lienzo(.5);P=[(0,1000),(500,900),(800,960),(1150,850),(1500,880),(1920,760)];poli(c,P,(220,190,140),1,46);k=R(5,.0,5,1.)*.8;x=200+k*1500;y=np.interp(x,[p[0] for p in P],[p[1] for p in P]);persona(c,x,y+8,1.3,CI);[(texto(c,"?",xx,yy-90+8*math.sin(t*2+i),90,(DO,CI,(255,150,200))[i],1,"ExtraBold")) for i,(xx,yy) in enumerate(((640,900),(1200,820),(1740,780))) if xx>x+70]
def cierre(m,t,q):c=fondo(m,t,(60,40,90),(14,10,30));campo(c,t,.7,foco=(1420,430,260));bola(c,1420,430,60,DO,1-sm(t,q(5)-.4,q(5)),70);cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):c=fondo(m,3,(90,50,130),(16,10,34),0);campo(c,3,1,n=20,foco=(1370,540,380));persona(c,1370,1060,3.6,CI);resplandor(c,1370,520,430,DO,.45);return c
