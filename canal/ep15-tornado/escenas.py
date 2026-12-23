from comunes import *
from piezas import *
capitulo=capitulo_placa
import guion as G
TG=(150,150,166)
def embudo(c,x,y0,y1,w0,w1,t,a=1.,co=(150,152,170),os=(58,60,78),vel=7.,pol=1.):
    """Tornado de y0 (nube) a y1 (suelo)."""
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));n=46;ce=lambda u:x+46*math.sin(u*3.4+t*.9)*(u)*1.2-60*math.sin(t*.5)*u;wi=lambda u:lerp(w0,w1,u**.55)+10*math.sin(u*14+t*5)
    L=[(ce(u)-wi(u),lerp(y0,y1,u)) for u in np.linspace(0,1,n)];Rr=[(ce(u)+wi(u),lerp(y0,y1,u)) for u in np.linspace(0,1,n)][::-1];q=skia.Path();q.addPoly([skia.Point(*p) for p in L+Rr],True);p=pin(co);p.setShader(lin(x-w0*.6,0,x+w0*.6,0,co,os));c.drawPath(q,p);c.save();c.clipPath(q,True)
    for i in range(64):
        u=(i/64+t*.03)%1;yy=lerp(y0,y1,u);w=wi(u);z=(t*vel*(1+.9*u)+i*2.4);c.drawArc(skia.Rect.MakeLTRB(ce(u)-w,yy-w*.22-6,ce(u)+w,yy+w*.22+6),math.degrees(z)%360,110,False,pin((206,208,224) if i%3 else (40,42,58),.5,3+5*(1-u)))
    c.restore()
    if pol>0:
        r=np.random.default_rng(2);g=min(1,w1/55)
        for i in range(60):z=r.random()*6.28+t*vel*.7;d=(w1+(30+190*r.random())*g);bruma(c,ce(1)+d*math.cos(z),y1-(6+70*r.random())*g+d*.12*math.sin(z),(18+32*r.random())*g,(150,126,104),.42*pol)
    c.restore()
def cielo_t(m,t,**k):paisaje(m,t,tormenta=1,monte=k.get("monte",.3),fla=k.get("fla",0));return m.lienzo(.45)
def vaca(c,x,y,e,ang,a=1.):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);caja(c,-70,-40,140,76,30,(244,244,248),(190,194,206),a);[circ(c,X,Y,R_,(40,38,46),a) for X,Y,R_ in((-30,-14,20),(26,6,24),(46,-24,12))];[caja(c,X,28,16,48,6,(230,230,236),None,a) for X in(-56,-30,20,46)];caja(c,-116,-58,58,48,18,(244,244,248),(200,200,210),a);caja(c,-124,-34,26,24,10,(240,170,170),None,a);circ(c,-92,-42,5,(20,20,26),a);c.restore()
def techo(c,x,y,e,ang,a=1.):c.save();c.translate(x,y);c.rotate(ang);forma(c,[(-90*e,20*e),(0,-46*e),(90*e,20*e)],(180,80,66),(110,44,40),a);c.restore()
def autito(c,x,y,e,ang=0,co=(230,80,76),a=1.):
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);relleno(c,ruta([(-130,0),(-126,-40,-80,-44),(-50,-86,0,-88),(60,-86,86,-44),(130,-40,130,0)]),co,tuple(v*.55 for v in co),a,-88,0);forma(c,[(-62,-46),(-38,-76),(-4,-78),(-4,-46)],(180,220,250),None,a);forma(c,[(6,-46),(6,-78),(44,-74),(68,-46)],(180,220,250),None,a);[circ(c,s*74,2,25,(24,26,34),a) or circ(c,s*74,2,11,GR,a) for s in(-1,1)];c.restore()
def gancho(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t<t2:
        f=max(0,math.sin(t*1.7))**24;c=cielo_t(m,t,fla=f);k=R(0,0,0,.5);embudo(c,1180,-20,lerp(200,930,k),330,70,t,1,pol=k)
        if t<q(1)-.3:e=A(0,.45);panel(c,140,250,560,520,e);caja(c,500,250,150,520,0,(110,76,52),(70,46,34),e);[linea(c,515+i*34,260+(i*37)%60,520+i*34,750,(60,38,28),e,5) for i in range(4)];z=6*math.sin(t*30)*math.exp(-max(0,t-q(0,.62))*3);k2=R(0,.55,0,.62);linea(c,lerp(-100,230,k2),510+z,lerp(170,520,k2),500,(236,210,120),e,9)
        else:
            casa(c,330,950,1.2)
            for i,(f_,w) in enumerate(((lambda x,y,z,a:vaca(c,x,y,.9,z,a),.05),(lambda x,y,z,a:autito(c,x,y,.8,z,(230,80,76),a),.18),(lambda x,y,z,a:techo(c,x,y,1.1,z,a),.3))):z=t*2.2+i*2.1;f_(1150+(330-40*i)*math.cos(z),560-90*i+90*math.sin(z),t*80+i*90,A(1,w))
            rot(c,"unas cuadras de ancho",1180,1010,A(1,.65),50,AM)
    elif t<t3:m.cielo(100+t*.4,8,.6,.7);m.esfera(960,560,440,0,rot=1.2+t*.02,T=t,L=(-.3,.3,.95));c=m.lienzo(.5);espiral(c,900,500,230,t,A(2,.1),fl=.8);rot(c,"grande como un país",960,1010,A(2,.45),60,CI)
    elif t<t4:
        c=fondo(m,t,(50,60,90));panel(c,120,190,800,700,1);panel(c,1000,190,800,700,1);c.save();c.clipRect(skia.Rect.MakeXYWH(120,190,800,700));embudo(c,520,190,770,190,34,t,1);c.restore();espiral(c,1400,500,250,t);rot(c,"tornado: cuchillo",520,960,A(3,.3),52,AM);rot(c,"huracán: aplanadora",1400,960,A(3,.5),52,CI)
    else:c=cielo_t(m,t);embudo(c,960,-20,960,420,90,t,.6);titulo(c,t,q.f[4]-.2,"Tornados","y huracanes",140)
def viento(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t2:
        g=q(1,.42);u=max(0,t-g);c=fondo(m,t,(90,150,210),(40,80,140),0,BL);k=sm(t,q(1),q(1,.25)) if t>q(1) else 0;R_=(60+150*k)*(1-.75*min(1,u/2.2));x=960+(700*math.sin(u*2.6) if u>0 else 0)*min(1,u);y=520-(u*170 if u>0 else 0)+(120*math.sin(u*7) if u>0 else 0);x=max(150,min(1770,x));y=max(160,y)
        if t>=q(1)-.3:
            c.save();c.translate(x,y);c.rotate(u*200);relleno(c,ruta([(0,R_*1.15),(-R_*1.1,R_*.6,-R_,-R_*.1),(-R_*.9,-R_*1.1,0,-R_*1.1),(R_*.9,-R_*1.1,R_,-R_*.1),(R_*1.1,R_*.6,0,R_*1.15)]),(255,110,120),(180,40,60),1,-R_*1.1,R_*1.15);circ(c,-R_*.35,-R_*.45,R_*.18,BL,.5);[circ(c,((i*7)%11-5)*(3+((t*600+i*37)%260)*.05),R_*1.2+10+((t*600+i*37)%260),8,BL,.7*(1-((t*600+i*37)%260)/260)) for i in range(22)] if u>0 else None;c.restore()
            if u<=0:[bola(c,x+R_*.8*math.sqrt((i+.5)/44)*math.cos(i*2.39996+t),y-R_*.1+R_*.8*math.sqrt((i+.5)/44)*math.sin(i*2.39996+t),9,BL,k) for i in range(44)];rot(c,"apretado",960,880,k,54,CO)
        else:rot(c,"¿qué es el viento?",960,540,A(0,.4),80,BL)
    elif t<t3:
        c=fondo(m,t,(60,90,150));caja(c,180,300,640,460,20,(120,60,60),(80,36,44),.55);caja(c,1100,300,640,460,20,(50,90,150),(34,60,110),.55);r=np.random.default_rng(3);[circ(c,200+600*r.random()+5*math.sin(t*9+i),320+420*r.random()+5*math.cos(t*8+i),9,BL,.85) for i in range(130)];[circ(c,1120+600*r.random()+9*math.sin(t*3+i),320+420*r.random()+9*math.cos(t*3+i),9,BL,.7) for i in range(26)];caja(c,810,440,300,180,0,(60,90,150));[circ(c,800+((t*420+i*47)%330),460+(i*53)%140,9,BL) for i in range(18)];[flecha(c,850,y,1070,y,AM,A(2,.2),14) for y in(490,570)];rot(c,"apretado",500,840,1,52,CO);rot(c,"suelto",1420,840,1,52,CI);rot(c,"viento",960,250,A(2,.3),76,AM,"ExtraBold")
    elif t<t5:
        paisaje(m,t,dia=1,nubes=.3,monte=.5,sol=(1.0,.86));c=m.lienzo(.4);caja(c,-10,900,1940,190,0,(200,170,110),(140,110,74));s=t>=q(4)-.3
        for i in range(9):yy=880-((t*170+i*95)%780);x=960+30*math.sin(yy*.014+t+i);circ(c,x+(i%3-1)*66,yy,26,(255,150,90),.55*min(1,(900-yy)/200)*A(3,.3),glow=16)
        flecha(c,960,800,960,330,CO,A(3,.5),20);rot(c,"aire caliente",1240,430,A(3,.5,4),50,CO)
        if not s:caja(c,1440,790,180,120,20,BL,(200,206,220),A(3,.68));circ(c,1640,846,36,BL,A(3,.68),13);[poli(c,[(1480+i*46+12*math.sin(j*.7+t*3+i),780-j*16) for j in range(9)],BL,.6*A(3,.68),7) for i in range(3)]
        if s:[(flecha(c,960+d*(760-160*((t*.8+i*.33)%1)),820-i*70,960+d*(520-160*((t*.8+i*.33)%1)),820-i*70,CI,.9,12)) for d in(-1,1) for i in range(3)];rot(c,"el aire corre a llenar el hueco",960,1000,A(4,.4),54,CI)
    else:
        c=fondo(m,t,(50,60,90));panel(c,120,190,800,700,1);panel(c,1000,190,800,700,1);c.save();c.clipRect(skia.Rect.MakeXYWH(120,190,800,700));playa_=[linea(c,140+((t*120+i*130)%760),360+i*50,220+((t*120+i*130)%760),360+i*50,BL,.6,6) for i in range(6)];caja(c,120,760,800,140,0,(230,200,140));caja(c,120,720,360,180,0,(60,150,210));c.restore();espiral(c,1400,520,250,t);rot(c,"brisa",520,960,1,52,CI);rot(c,"huracán",1400,960,1,52,CO);rot(c,"la misma receta",960,120,A(5,.4),62,AM)
def calesita(c,x,y,R,w,a=1.):
    circ(c,x,y,R+14,(120,80,60),a);
    for i in range(12):p=pin((250,120,110) if i%2 else (250,230,190),a);c.drawArc(skia.Rect.MakeLTRB(x-R,y-R,x+R,y+R),math.degrees(w)+i*30,30,True,p)
    circ(c,x,y,40,AM,a)
def gira(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(40,80,130),(14,30,60),0);espiral(c,960,520,460,t*1.4,1,fl=.9);rot(c,"¿de dónde sale el giro?",960,970,A(0,.4),62,AM);return
    if t<t3:
        f=t>=q(2)-.3 and t>=q(2,.4);w=.8*t;g=q(1,.68) if t<q(2)-.3 else q(2,.02);per=1.7;u=((t-g)%2.6)/per if t>g else -1;c=fondo(m,t,(70,120,90),(30,60,50),0);x,y=960,520;rr=390;calesita(c,x,y,rr,w)
        w0=.8*(g+int(max(0,t-g)/2.6)*2.6);z0=w0+PI/2;P0=(x+300*math.cos(z0),y+300*math.sin(z0));P1=(x-300*math.cos(z0),y-300*math.sin(z0))
        for z,co in((w+PI/2,CI),(w-PI/2,AM)):bola(c,x+320*math.cos(z),y+320*math.sin(z),36,(226,176,140));circ(c,x+320*math.cos(z),y+320*math.sin(z),44,co,1,12)
        if 0<=u<=1.25:
            B=lambda v:(lerp(P0[0],P1[0],v),lerp(P0[1],P1[1],v));linea(c,*P0,*B(min(u,1.25)),BL,.9,6,0,(14,12));
            tr=[];
            for v in np.linspace(0,min(u,1.0),20):b=B(v);d=.8*per*(u-v);dx,dy=b[0]-x,b[1]-y;tr.append((x+dx*math.cos(d)-dy*math.sin(d),y+dx*math.sin(d)+dy*math.cos(d)))
            poli(c,tr,(170,30,60),1,9);bola(c,*B(min(u,1.25)),22,CO,1,10)
        rot(c,"vista desde arriba",330,180,A(1,.1,2),44,GR);rot(c,"la pelota fue derecho",960,980,A(2,.02,2,.4),54,BL);rot(c,"giró la calesita",960,980,A(2,.4,2,.7),54,AM);rot(c,"la Tierra: una calesita gigante",960,980,A(2,.72),54,CI);return
    if t<t4:
        c=fondo(m,t,(30,80,120),(12,30,60),0);circ(c,960,520,50,CO,.5+.3*math.sin(t*4),6,16)
        k=R(3,.1,3,.7)
        for i in range(8):
            z0=i*PI/4;P=[]
            for u in np.linspace(0,1,40):d=lerp(640,110,u);z=z0+(-1)*(1.9*u**1.4)*k*-1*-1;P.append((960+d*math.cos(z),520+d*.8*math.sin(z)))
            poli(c,P,CI,.35,6);flujo(c,P,t+i*.11,6,.4,BL,1,11,10)
        texto(c,"hueco",960,536,38,BL,1,"ExtraBold");rot(c,"se desvía... y da vueltas",960,1000,A(3,.45),56,AM);return
    if t<t5:
        m.cielo(100+t*.3,8,.6,.6);m.esfera(960,540,430,0,rot=t*.05+1.6,T=t,L=(-.2,.2,1));c=m.lienzo(.5);linea(c,530,540,1390,540,AM,1,6,0,(20,14));espiral(c,900,340,120,t*1.6,1,s=-1);espiral(c,1020,750,120,t*1.6,1,s=1);rot(c,"norte: en contra del reloj",1500,300,A(4,.2),46,CI);rot(c,"sur: a favor del reloj",1500,800,A(4,.7),46,AM);return
    c=fondo(m,t,(90,120,140),(40,56,76),0,BL);relleno(c,ruta([(560,330),(560,840,960,860),(1360,840,1360,330)]),(244,246,250),(180,188,206),1,330,860);c.drawOval(skia.Rect.MakeLTRB(540,240,1380,430),pin((226,230,240)));c.drawOval(skia.Rect.MakeLTRB(600,264,1320,410),pin((90,180,230)));[c.drawArc(skia.Rect.MakeLTRB(960-s*330,337-s*62,960+s*330,337+s*62),(t*260+i*70)%360,190,False,pin(BL,.7,6)) for i,s in enumerate((1,.8,.6,.4,.2))];rot(c,"mito",960,640,A(5,.2),100,CO,"ExtraBold");rot(c,"manda la forma del desagüe",960,980,A(5,.65),56,AM)
def huracan(m,t,q):
    A,R=fases(t,q);t2=q(2)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<q(1)-.3 or t2<=t<t4:
        fast=1+1.6*R(3,.1,3,.9);agua(m,t,720,14,.75);c=m.lienzo(.45);k=1 if t>=t2 else A(0,.6);termometro(c,1720,700,420,.80,1 if t<t2 else 0);dato(c,"27 °C","mar caliente",1440,430,1 if t<t2 else 0,96,CO)
        for i in range(46):u=((t*.16*fast+i*.618)%1);x=960+(((i*37)%23)/11-1)*(330*(1-.55*u))+20*math.sin(t*2+i);circ(c,x,740-560*u,14+12*u,(200,230,250) if u<.6 else (255,180,110),k*.6*(1-abs(u-.5)),glow=14)
        if t>=t2:
            [nube(c,960+(i-3)*150,190+12*math.sin(t+i)-(30 if i%2 else 0),1.5,.95,(190,196,216),(100,106,134)) for i in range(7)];resplandor(c,960,230,420,(255,150,80),.55*(.6+.4*math.sin(t*4))*A(2,.6));rot(c,"aquí suelta el calor",1480,330,A(2,.65,3),50,(255,190,130))
            e=A(3,.05);[flecha(c,960+d*(700-120*((t*.9*fast+i*.5)%1)),650-i*70,960+d*(430-120*((t*.9*fast+i*.5)%1)),650-i*70,CI,e,14) for d in(-1,1) for i in range(2)];flecha(c,960,600,960,330,CO,e,24);rot(c,"se alimenta solo",960,980,A(3,.5),62,AM,"ExtraBold")
    elif t<t2:
        paisaje(m,t,dia=1,nubes=.3,monte=.5);c=m.lienzo(.4);caja(c,-10,880,1940,210,0,(210,214,224),(150,156,170));caja(c,120,840,760,250,40,(80,190,230),(40,120,190));persona(c,1200,940,2.2,CO);[circ(c,1140+(i*53)%121,640+(i*97)%223,7,CI,.9) for i in range(16)];[(circ(c,1130+(i*67)%149+14*math.sin(t*2+i),600-((t*110+i*149)%380),9,BL,.6)) for i in range(12)];sh=3*math.sin(t*45);rot(c,"¡brrr!",1420+sh,520,A(1,.4),84,CI,"ExtraBold");rot(c,"el agua se lleva tu calor",1200,1020,A(1,.65),50,AM)
    elif t<t5:
        c=fondo(m,t,(60,40,50),(20,14,26),40,AM);espiral(c,520,480,330,t);texto(c,"=",960,540,140,BL,A(4,.3),"ExtraBold");e=A(4,.4)
        if e>0:[(forma(c,[(1120+(i%6)*105,330+(i//6)*170),(1090+(i%6)*105,400+(i//6)*170),(1116+(i%6)*105,400+(i//6)*170),(1104+(i%6)*105,460+(i//6)*170),(1150+(i%6)*105,376+(i//6)*170),(1124+(i%6)*105,376+(i//6)*170)],AM,None,e*(1 if i<18*R(4,.4,4,.8) else .15))) for i in range(18)]
        dato(c,"×200","toda la electricidad del mundo",1390,900,A(4,.6),100,AM)
    else:
        k=R(5,.05,5,.9);c=fondo(m,t,(40,110,170),(20,60,110),0);relleno(c,ruta([(1000,-10),(900,240,1060,420),(1140,600,980,800),(960,960,1040,1090),(1930,1090),(1930,-10)]),(110,150,90),(80,110,66));espiral(c,lerp(500,1380,k),540,lerp(400,230,k),t*(1-.5*k),1-.65*k);rot(c,"sin mar, se apaga",960,970,A(5,.4),62,AM)
def ojo(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(20,70,120),(10,34,70),0);espiral(c,960,540,560,t,1,ojo=.14);circ(c,960,540,104,AM,A(0,.35),8,16);dato(c,"30 a 50 km","casi sin viento",1480,250,A(0,.6),76,AM)
    elif t<t5:
        g=q(1,.42);v=q(4,.05);calm=sm(t,g,g+1)*(1-sm(t,v,v+.6));dr=-1 if t<g else 1
        paisaje(m,t,dia=1 if calm>.5 else .25,tormenta=0 if calm>.5 else 1,nubes=.15,monte=.2,fla=0);c=m.lienzo(.45)
        if calm>.02:
            for s in(-1,1):
                for i in range(26):yy=(i*41)%900-20;bruma(c,960+s*(900+70*math.sin(i*2+t*.4)-90*((yy/900)**2)),yy,130+30*math.sin(i*3.1),(236,241,250) if i%3 else (184,192,214),.75*calm)
        z=(1-calm);[linea(c,(x:=((i*173+dr*t*1900)%2200)-140),(y:=(i*97)%1000),x-dr*90,y+22,(210,225,245),.55*z,4) for i in range(110)] if z>.02 else None
        sh=(5*math.sin(t*50))*z;casa(c,600+sh,960,1.7);arbol(c,1420,970,1.8,mece=(24*dr+8*math.sin(t*9))*z);e=A(2,.1,4,.1);persona(c,930,1000,1.4,CI,e,brazo=.4);[ (poli(c,[(1040+i*130-14,430+i*30+8*math.sin(t*9+i)),(1040+i*130,440+i*30),(1040+i*130+14,430+i*30+8*math.sin(t*9+i))],(40,50,70),calm*A(1,.75,3),6)) for i in range(4)]
        rot(c,"silencio",960,200,A(1,.5,2),80,CI,"ExtraBold");rot(c,"no ha terminado",960,200,A(2,.5,3),66,CO);rot(c,"falta la otra mitad",960,200,A(3,.55,4,.05),62,AM);rot(c,"y ahora, desde el otro lado",960,200,A(4,.35),62,CO)
        if t3<=t<q(4)-.3:[flecha(c,960+s*560,560,960+s*730,560,CO,A(3,.15),16) for s in(-1,1)];rot(c,"la pared",1500,680,A(3,.2),50,CO)
    else:
        c=fondo(m,t,(70,120,90),(30,60,50),0);w=t*1.9;calesita(c,960,520,400,w);bola(c,960,520,38,(226,176,140));circ(c,960,520,46,CI,1,12);[(bola(c,960+350*math.cos(w+i*2.09),520+350*math.sin(w+i*2.09),34,(226,176,140)),circ(c,960+350*math.cos(w+i*2.09),520+350*math.sin(w+i*2.09),42,CO,1,12)) for i in range(3)];rot(c,"en el centro, casi quieto",400,980,A(5,.35),48,CI);rot(c,"en la orilla, vuelan",1500,980,A(5,.65),48,CO)
def tornado(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t4=q(4)-.3
    def rodillo(c,x,y,L,r_,ang,w,a=1.,co=(170,200,240)):
        c.save();c.translate(x,y);c.rotate(ang);relleno(c,ruta([(-L,-r_),(L,-r_),(L+r_*.5,0,L,r_),(-L,r_),(-L-r_*.5,0,-L,-r_)]),co,tuple(v*.45 for v in co),.55*a,-r_,r_)
        for i in range(int(L/22)):
            x0=-L+i*44+20;c.drawArc(skia.Rect.MakeLTRB(x0-r_*.3,-r_,x0+r_*.3,r_),-90+((w*140)%180)-90,120,False,pin(BL,.7*a,5))
        c.restore()
    if t<t1:c=cielo_t(m,t,fla=max(0,math.sin(t*2))**20);rot(c,"nace de una tormenta",960,240,A(0,.35),64,AM);rodillo(c,960,650,480,70,0,t,A(0,.7)*.8)
    elif t<t2:
        c=fondo(m,t,(90,110,140),(40,50,76),0,BL)
        if t<q(1,.36):
            k=R(1,.1,1,.34);caja(c,-10,760,1940,330,0,(170,120,80),(110,74,50));x=500+800*k;c.save();c.translate(x,722);caja(c,-150,-38,300,76,0,AM,(190,120,40));[linea(c,-150,-38+(y-(k*900)%38)%76,150,-38+(y-(k*900)%38)%76,(120,70,20),.6,4) for y in(0,38)];forma(c,[(150,-38),(230,0),(150,38)],(240,214,180));forma(c,[(204,-13),(230,0),(204,13)],(40,40,50));c.restore();caja(c,x-190,590,300,90,44,(226,176,140),(180,130,100));caja(c,x-420,560,260,120,40,CI,(50,110,180))
        else:
            [flecha(c,200+((t*(620-i*130)+j*640)%1900)-150,270+i*170,200+((t*(620-i*130)+j*640)%1900)+(70-i*18)*1,270+i*170,(CO,AM,CI)[i if i<2 else 2],.9,18-4*i) for i in (0,3) for j in range(3)] if False else None
            for i,(y,v,co) in enumerate(((270,760,CO),(800,190,CI))):[flecha(c,((t*v+j*480)%2200)-240,y,((t*v+j*480)%2200)-240+(210 if i==0 else 90),y,co,1,18) for j in range(5)]
            rodillo(c,960,540,560,120,0,t*2);rot(c,"arriba: rápido",960,170,1,50,CO);rot(c,"abajo: lento",960,920,1,50,CI)
    elif t<t4:
        c=cielo_t(m,t);k=R(2,.45,2,.95) if t<q(3)-.3 else 1;z=R(3,.45,3,.95) if t>=q(3)-.3 else 0;flecha(c,960,1000,960,820,CO,A(2,.05,3),30);rodillo(c,960,540+0*k,lerp(560,390,k)+90*z,lerp(110,150,k)-80*z,-90*k,t*(1+3*z));rot(c,"de pie",1360,560,A(2,.75,3),66,AM);[flecha(c,960+s*430,540,960+s*lerp(330,190,z),540,AM,A(3,.4),18) for s in(-1,1)];rot(c,"se aprieta y se estira",960,130,A(3,.5),58,AM)
    else:
        k=R(5,.05,5,.62);f=max(0,math.sin(t*1.9))**24
        if t<q(5)-.3:
            c=cielo_t(m,t,fla=f);z=R(4,.2,4,.7);embudo(c,1240,-20,560,300-120*z,120-60*z,t*(1+z),1,pol=0);panel(c,170,250,560,620,1);w=t*(3+9*z);[c.drawOval(skia.Rect.MakeLTRB(450-(60+i*36),816-(9+i*5),450+(60+i*36),816+(9+i*5)),pin(BL,.4,3)) for i in range(3)];P_=(226,176,140);s=math.cos(w);ab=1-z;[linea(c,450+d*20*s,520,450+d*(30+100*ab)*s,520+50*z,P_,1,16) for d in(-1,1)];relleno(c,ruta([(424,500),(476,500),(470,600,520,680),(380,680),(430,600,424,500)]),(230,90,150),(140,40,100),1,500,680);bola(c,450,460,34,P_);[linea(c,450+d*14*s,680,450+d*18*s,806,(70,60,110),1,17) for d in(-1,1)];rot(c,"más fino = más rápido",960,980,A(4,.55),60,AM)
        else:c=cielo_t(m,t,fla=f);embudo(c,960,-20,lerp(200,930,k),360,70,t*1.4,1,pol=sm(k,.85,1));rot(c,"tornado",1500,300,A(5,.75),92,AM,"ExtraBold")
def botella(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t5=q(5)-.3
    def bot(c,x,y,s,lv,rem=0.,a=1.):
        """Botella; s=1 boca abajo (superior), -1 boca arriba. lv nivel de agua."""
        c.save();c.translate(x,y);c.scale(1,s);b=ruta([(-120,-430),(-124,-200),(-120,-110,-34,-50),(-30,0),(30,0),(34,-50),(120,-110,124,-200),(120,-430)]);b.close();relleno(c,b,(170,220,250),(90,150,210),.25*a,-430,0);c.save();c.clipPath(b,True)
        if s>0:caja(c,-130,-400*lv-20,260,400*lv+30,0,(70,170,240),(30,100,190),.85*a)
        else:caja(c,-130,-430,260,380*lv,0,(30,100,190),(70,170,240),.85*a)
        if rem>0 and s>0:
            T=-400*lv-20;P=[(-(4+74*((yy-0)/(T))**1.6)*rem,yy) for yy in np.linspace(0,T,24)];Q=P+[(-px,py) for px,py in P[::-1]];qq=skia.Path();qq.addPoly([skia.Point(*p) for p in Q],True);c.drawPath(qq,pin((226,240,252),.9*a))
            for i in range(20):u=(i/20+t*.25)%1;yy=lerp(T,0,u);w=(8+80*(yy/T)**1.6);c.drawArc(skia.Rect.MakeLTRB(-w,yy-w*.2-3,w,yy+w*.2+3),(t*700+i*50)%360,150,False,pin(BL,.7*a,3))
        c.restore();c.drawPath(b,pin(BL,.8*a,6));c.restore()
    c=fondo(m,t,(70,100,130),(26,40,62),40,BL)
    if t<t1:ficha(c,640,520,440,480,"dos botellas","de plástico",A(0,.4),CI,lambda c:[(caja(c,-90+i*100,-120,70,180,18,(150,210,250),(80,140,200)),caja(c,-70+i*100,-160,30,44,6,CO)) for i in range(2)]);ficha(c,1280,520,440,480,"cinta","adhesiva",A(0,.65),AM,lambda c:(circ(c,0,-50,90,AM),circ(c,0,-50,50,(20,26,50))));return
    if t>=t5:
        embudo(c,560,120,900,300,50,t,1);bot(c,1360,540,1,.6,1);bot(c,1360,540,-1,.35);rot(c,"girar: la forma ordenada de pasar",960,1010,A(5,.2),56,AM);return
    s=t>=q(3)-.3;x=960
    if t<q(2)-.3:k=R(1,.75,1,.95);c.save();c.translate(x,540);c.rotate(180*k);c.translate(-x,-540);bot(c,x,540,-1,.75);e=R(1,.25,1,.4);bot(c,x,540-300*(1-e),1,0);caja(c,x-42,505,84,70,10,AM,None,R(1,.5,1,.6));c.restore();return
    lv=.75-.10*R(2,0,2,1) if not s else .65-.5*R(3,.4,4,1.);bot(c,x,540,1,lv,sm(t,q(3,.45),q(3,.75)) if s else 0);bot(c,x,540,-1,.85-lv);caja(c,x-42,505,84,70,10,AM)
    if not s:[circ(c,x+22*math.sin(i*2+t*5),500-((t*160+i*90)%260),16+10*(i%3),(226,240,252),.8) for i in range(4)] if math.sin(t*5)>-.3 else None;flecha(c,x-190,420,x-190,600,CI,A(2,.3),14);flecha(c,x+190,640,x+190,460,BL,A(2,.5),14);rot(c,"agua",x-330,520,A(2,.3),50,CI);rot(c,"aire",x+320,540,A(2,.5),50,BL);rot(c,"se estorban en la puerta",x,1040,A(2,.7),50,CO)
    else:rot(c,"con un giro...",430,300,A(3,.2),58,AM);e=A(4,.35);flecha(c,x,820,x,640,BL,e,12);rot(c,"aire por el centro",1420,460,e,48,BL);rot(c,"agua por los bordes",480,520,A(4,.55),48,CI)
def fuerza(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:
        paisaje(m,t,dia=1,nubes=.4,monte=.7);c=m.lienzo(.4);caja(c,-10,860,1940,230,0,(80,84,100),(46,48,62));[caja(c,((i*420-t*1500)%2300)-200,960,190,16,4,BL) for i in range(6)];autito(c,860,900,3.2);z=3*math.sin(t*30);linea(c,900,690,1010-20,640+z,(226,176,140),1,30);bola(c,985,634+z,26,(226,176,140));[linea(c,1500-((t*1500+i*170)%900),520+i*40,1500-((t*1500+i*170)%900)+110,520+i*40,BL,.6,5) for i in range(6)];dato(c,"100 km/h","",960,230,A(0,.3),92,AM)
    elif t<t3:
        c=fondo(m,t,(50,60,96));L=((100,"tu mano",GR,0),(250,"huracán fuerte",CI,A(1,.05)),(350,"auto de carreras",AM,A(1,.45)),(484,"tornado, Oklahoma",CO,A(2,.3)))
        for i,(v,s,co,a) in enumerate(L):
            a=1 if i==0 else a;y=230+i*180;k=a;caja(c,560,y,980*v/500*k+2,96,14,co,tuple(z*.55 for z in co),a);texto(c,s,530,y+62,42,BL,a,"Bold","r");texto(c,f"{int(v*k)} km/h",580+980*v/500*k,y+64,46,co,a,"ExtraBold","l")
        rot(c,"el viento más rápido medido en el suelo",960,1010,A(2,.7),48,CO)
    elif t<t4:
        c=fondo(m,t,(60,50,90));[caja(c,260+i*820,300,600,480,20,(40,46,80),(26,30,54),.7) for i in range(2)]
        for i,n in enumerate((1,4)):x=560+i*820;caja(c,x+60,420,30,280,6,(170,120,80));b=8*math.sin(t*(4+6*i));[flecha(c,x-250,470+j*(210/max(1,n-1)) if n>1 else 560,x+20+b,470+j*(210/max(1,n-1)) if n>1 else 560,CO if i else CI,A(3,.2+.3*i),16) for j in range(n)];texto(c,("viento","doble de viento")[i],x,370,44,BL,1,"Bold");texto(c,("empuje ×1","empuje ×4")[i],x,860,56,(CI,CO)[i],A(3,.2+.4*i),"ExtraBold")
    elif t<t5:
        c=cielo_t(m,t,monte=.1);caja(c,-10,880,1940,210,0,(96,84,72),(56,48,44));k=R(4,.1,4,.6);embudo(c,lerp(-300,2200,k),-20,960,300,90,t*1.4,1);caja(c,1180,850,360,50,4,(170,170,184),(120,120,134));casa(c,1360,860,1.7,1) if k<.62 else None
        for i in range(10):x0=140+i*92;u=sm(k,(x0+300)/2500-.02,(x0+300)/2500+.05);c.save();c.translate(x0+200*u,960-900*u*u);c.rotate(500*u);caja(c,-42,-14,84,30,3,(60,62,74),None,1-sm(u,.8,1));c.restore()
        rot(c,"arranca el asfalto",480,1040,A(4,.5),48,AM);rot(c,"solo queda el piso",1360,760,A(4,.8),48,CO)
    else:
        c=cielo_t(m,t);persona(c,1560,1000,1.5,CI);r=np.random.default_rng(4)
        for i in range(34):
            x=((r.random()*2300+t*(1300+700*r.random()))%2300)-200;y=180+760*r.random();c.save();c.translate(x,y);c.rotate(12*math.sin(t*5+i)+(t*300 if i%3==0 else 0))
            if i%3==0:caja(c,-60,-30,120,60,3,(170,176,190),(110,116,134))
            elif i%3==1:caja(c,-90,-9,180,18,3,(180,126,78),(120,80,48))
            else:forma(c,[(-40,-14),(50,0),(-30,22)],(190,230,250),None,.85)
            c.restore()
        rot(c,"lo peligroso es lo que lleva adentro",960,150,A(5,.1),58,CO)
def callejon(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t3=q(3)-.3;t4=q(4)-.3
    if t3<=t<t4:
        c=fondo(m,t,(100,70,60),(40,26,28),50,AM);caja(c,420,640,1080,60,28,(70,74,90),(34,36,48));caja(c,1480,640,360,44,20,(40,40,50));g=q(3,.35);r=np.random.default_rng(3);c.drawOval(skia.Rect.MakeLTRB(480,610,1440,670),pin((230,180,70)));k=t-g
        if k<0:circ(c,960,lerp(100,560,R(3,.1,3,.33)),44,(90,180,240))
        else:[circ(c,960+(r.random()-.5)*900*min(1.2,(k*1.6+r.random())%1.2),620-(math.sin(min(1,(k*1.6+r.random())%1.2)*PI))*430*r.random(),7+8*r.random(),((230,180,70),(150,210,250))[i%2]) for i in range(90)]
        rot(c,"¡pssss!",960,260,A(3,.4),90,AM,"ExtraBold");return
    s=t>=t4;lon0=-96 if not s else -60;lat0=38 if not s else -26;m.cielo(100+t*.3,8,.6,.6)
    m.esfera(860,540,470,0,rot=0,T=t,L=(-.2,.2,1)) if False else None
    c=m.lienzo(.5);c2=fondo(m,t,(24,60,110),(8,22,50),0);c=c2
    if t<t1:rot(c,"casi en cualquier lugar",960,320,1,60,BL);[embudo(c,380+i*580,420,850,110,20,t+i,A(0,.1+.15*i)) for i in range(3)];return
    if not s:
        P=[(470,230),(1290,230),(1330,300),(1500,280),(1560,210),(1600,290),(1480,420),(1450,560),(1390,640),(1440,800),(1400,810),(1340,700),(1200,700),(1100,720),(1010,850),(940,760),(840,730),(640,700),(520,640),(450,440)];relleno(c,ruta(P+[P[0]]),(96,130,96),(66,92,72),1,210,850);[forma(c,[(560+i*34,360+j*90),(590+i*34,300+j*90),(622+i*34,360+j*90)],(170,150,130),(110,96,90)) for i in range(4) for j in range(4)]
        e=A(1,.15);resplandor(c,1010,500,210,(255,90,80),.75*e);dato(c,"+1.000","tornados por año",1010,500,A(1,.4,2),84,AM)
        b=A(2,.1);[flecha(c,620,330+i*70,900,430+i*50,CI,b*(.6+.4*math.sin(t*4+i)),20) for i in range(3)];rot(c,"frío y seco",560,250,b,48,CI);d=A(2,.5);[flecha(c,1080+i*70,940,1010+i*50,660,CO,d*(.6+.4*math.sin(t*4+i)),20) for i in range(3)];rot(c,"cálido y húmedo",1200,970,d,48,CO);embudo(c,1010,390,610,90,14,t,A(2,.7));rot(c,"Estados Unidos",1290,170,A(1,.1,2),46,BL)
    else:
        P=[(720,120),(860,90),(960,150),(1120,230),(1320,330),(1300,450),(1230,560),(1140,640),(1080,760),(980,820),(930,920),(900,1040),(850,1060),(800,980),(790,820),(780,640),(700,500),(620,380),(630,260)];relleno(c,ruta(P+[P[0]]),(96,140,96),(66,96,72),1,90,1060);[forma(c,[(x-22,y+18),(x,y-34),(x+22,y+18)],(180,160,140),(110,96,90)) for x,y in((640,320),(650,390),(690,450),(720,510),(760,570),(790,640),(800,710),(804,780),(806,850),(812,920))]
        e=A(4,.55) if t<q(5)-.3 else 1;resplandor(c,980,720,190,(255,90,80),.8*e);embudo(c,980,620,800,80,12,t,e);b=A(5,.1);[flecha(c,900+i*70,340,890+i*50,560,CI,b*(.6+.4*math.sin(t*4+i)),20) for i in range(3)];rot(c,"río de aire húmedo",1300,430,b*1,44,CI);rot(c,"la cordillera: una pared",400,560,b,44,(230,200,170));rot(c,"Argentina, Uruguay, Paraguay y Brasil",1380,860,A(4,.45,5),42,AM);rot(c,"la otra gran zona del mundo",1420,190,A(4,.25),46,BL)
def nombres(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t1:c=fondo(m,t,(40,80,130),(14,30,60),0);panel(c,120,190,800,700,1);panel(c,1000,190,800,700,1);embudo(c,520,200,760,170,30,t,1);espiral(c,1400,470,230,t);rot(c,"minutos",520,840,A(0,.4),64,AM,"ExtraBold");rot(c,"semanas",1400,840,A(0,.6),64,CI,"ExtraBold")
    elif t<t2:c=fondo(m,t,(40,80,130),(14,30,60),0);espiral(c,560,520,320,t);rot(c,"«Viene María»",1330,380,A(1,.15),80,AM,"ExtraBold");rot(c,"«Viene el 402.817»",1330,600,A(1,.55),64,GR);linea(c,1010,590,1650,590,CO,A(1,.75),9)
    elif t<t4:
        c=fondo(m,t,(60,60,100));N=("Ana","Bruno","Clara","Diego","Elena","Fabián","Gloria","Hugo")
        for i,n in enumerate(N):
            x=390+(i%4)*380;y=350+(i//4)*330;a=A(2,.05+.05*i);u=R(3,.45,3,.75) if i==4 and t>=t3 else 0;caja(c,x-160,y-120-60*u,320,240,22,(250,246,236) if i!=4 or u<.5 else (80,84,104),(226,220,206) if i!=4 or u<.5 else (50,54,70),a);texto(c,n[0],x,y-6-60*u,110,((230,90,140) if i%2==0 else (60,120,220)) if u<.5 else GR,a,"ExtraBold",sombra=False);texto(c,n,x,y+76-60*u,46,(60,60,90) if u<.5 else GR,a,"Bold",sombra=False)
        rot(c,"se repiten cada seis años",960,900,A(2,.7,3),56,CI);rot(c,"retirado para siempre",960,900,A(3,.5),58,CO)
    elif t<t5:
        c=fondo(m,t,(24,70,120),(10,30,60),0)
        for i,(s,d,co) in enumerate((("huracán","Atlántico y Pacífico este",CI),("tifón","Pacífico oeste",AM),("ciclón","Índico y Pacífico sur",VE))):a=A(4,.05+.1*i);x=380+i*580;espiral(c,x,470,210,t+i,a,s=-1 if i<2 else 1);texto(c,s,x,800,64,co,a,"ExtraBold");texto(c,d,x,856,32,BL,a,"Bold")
        rot(c,"exactamente lo mismo",960,170,A(4,.4),62,BL)
    else:
        c=fondo(m,t,(110,90,50),(44,34,24),50,AM)
        for i,s in enumerate(("ananá","piña")):
            x=600+i*720;[forma(c,[(x-16+j*22-33,350),(x+(j-1.5)*70,170+abs(j-1.5)*40),(x+10+j*22-33,350)],(80,170,90),(40,110,60)) for j in range(4)];c.drawOval(skia.Rect.MakeLTRB(x-150,330,x+150,760),pin((230,170,60)));c.save();q_=skia.Path();q_.addOval(skia.Rect.MakeLTRB(x-150,330,x+150,760));c.clipPath(q_,True);[linea(c,x-300+j*60,330,x-60+j*60,760,(160,100,30),.8,6) for j in range(9)];[linea(c,x+300-j*60,330,x+60-j*60,760,(160,100,30),.8,6) for j in range(9)];c.restore();rot(c,s,x,870,A(5,.1+.3*i),72,BL,"ExtraBold")
def jupiter(m,t,q):
    A,R=fases(t,q);t4=q(4)-.3;t3=q(3)-.3;t5=q(5)-.3
    if t<t5:
        m.cielo(90+t*.3,8,.6,.7);m.esfera(760,540,440,2,rot=0,T=t*.3,A=(.80,.62,.46),B=(.95,.88,.76),L=(-.3,.3,.9))
        k=1 if t<t4 else 1+1.0*(1-R(4,.35,4,.85))*1.0;ti=t>=q(1)-.3;fall=R(1,.65,1,1.) if ti and t<q(2)-.3 else 0
        if ti and t<t3 or t>=t4:
            n=1 if t<t4 else (3 if k>1.5 else 1);
            for i in range(n):m.esfera(lerp(1500,850,fall) if t<t4 else 1340+i*190-(190 if n>1 else 0)+0,lerp(420,690,fall) if t<t4 else 420,82*(1-.35*fall),0,rot=t*.2,T=t,L=(-.3,.3,.9))
        c=m.lienzo(.5);c.save();c.translate(850,690);w=150*k;h=82*k**.5;[c.drawOval(skia.Rect.MakeLTRB(-w*s,-h*s,w*s,h*s),pin(co,al)) for s,co,al in((1.18,(236,214,190),.8),(1,(206,96,66),1),(.72,(222,120,84),1),(.42,(190,80,56),1))];[c.drawArc(skia.Rect.MakeLTRB(-w*s,-h*s,w*s,h*s),-(t*70*(1.4-s)+i*90)%360,120,False,pin((255,220,196),.6,4)) for i,s in enumerate((.95,.8,.6,.4,.88))];c.restore()
        if t<q(1)-.3:rot(c,"los huracanes del vecindario",1400,300,A(0,.4),46,AM)
        rot(c,"Gran Mancha Roja",1440,760,A(1,.45,2),54,CO);dato(c,"+190 años","sin parar",1500,560,A(2,.4,3),84,AM);rot(c,"sin costa donde morir",1480,600,A(3,.55,4),50,CI);rot(c,"hace un siglo: 3 Tierras",1500,640,A(4,.2,4,.6),48,GR);rot(c,"hoy: 1 y un poco",1500,640,A(4,.62),48,AM)
    else:m.cielo(90+t*.3,8,.6,.7);m.esfera(760,540,380,2,rot=t*.1,T=t*2.4,A=(.14,.30,.80),B=(.35,.60,.98),L=(-.4,.3,.85));c=m.lienzo(.5);[c.drawArc(skia.Rect.MakeLTRB(760-430,540-60+i*70-30,760+430,540-60+i*70+30),20+((t*200+i*60)%130),24,False,pin(BL,.8,6)) for i in range(-3,4)];dato(c,"2.000 km/h","Neptuno",1480,480,A(5,.35),96,CI)
def salvar(m,t,q):
    A,R=fases(t,q);t1=q(1)-.3;t2=q(2)-.3;t3=q(3)-.3;t4=q(4)-.3;t5=q(5)-.3
    if t<t2:
        c=fondo(m,t,(60,66,90),(24,26,40),0);x,y=960,820;caja(c,-10,y,1940,280,0,(96,76,60),(54,42,38));forma(c,[(x-520,300),(x,90),(x+520,300)],(180,80,66),(110,44,40));caja(c,x-460,300,920,y-300,0,(236,224,200),(200,186,164));linea(c,x-460,560,x+460,560,(130,110,96),1,12);[linea(c,x+s*150,560,x+s*150,y,(130,110,96),1,12) for s in(-1,1)];[caja(c,x+s*320-60,k,120,110,4,(150,200,240)) for s in(-1,1) for k in(390,630)];caja(c,x-230,y+20,460,190,0,(60,56,66))
        a=A(1,.15,1,.3);b=A(1,.35);circ(c,x,y+110,120,VE,a,8,16);persona(c,x,y+206,.85,CI,A(1,.12,1,.32));persona(c,x,y-4,1.1,CI,b);circ(c,x,y-110,150,VE,b,8,16);rot(c,"sótano",1360,y+130,A(1,.12),50,VE);rot(c,"habitación interna",1650,700,b*0+A(1,.4),40,VE);[ (linea(c,x+s*320-60,630,x+s*320+60,740,CO,A(1,.62),12),linea(c,x+s*320+60,630,x+s*320-60,740,CO,A(1,.62),12)) for s in(-1,1)];rot(c,"minutos para actuar",400,170,A(0,.2),50,AM)
    elif t<t3:
        c=cielo_t(m,t);caja(c,-10,900,1940,190,0,(90,86,90),(50,48,54));caja(c,300,470,1320,90,8,(150,152,166),(100,102,118));[caja(c,xx,560,90,350,6,(140,142,156),(90,92,108)) for xx in(420,1410)];[linea(c,520+((t*2400+i*160)%860),610+i*34,640+((t*2400+i*160)%860),610+i*34,BL,.8,6) for i in range(8)];e=A(2,.1);circ(c,960,700,190,CO,e,18,14);linea(c,830,570,1090,835,CO,e,18,14);rot(c,"bajo un puente, no",960,250,A(2,.15),64,CO)
    elif t<t5:
        k=R(4,.1,4,.75);s=t>=t4;agua(m,t,(760-250*k) if s else 760,16+16*k,.45);c=m.lienzo(.45);[ (caja(c,1180+i*220,560-(i%2)*120,170,560,6,(160,150,170),(100,94,116)),[caja(c,1206+i*220+a*66,600-(i%2)*120+b*90,44,54,3,(255,226,150)) for a in range(2) for b in range(4)]) for i in range(4)];p=pin(BL);p.setShader(lin(0,700,0,1090,(60,120,150),(16,50,80),.8));y0=(760-250*k) if s else 760;c.drawRect(skia.Rect.MakeLTRB(1000,y0+14,1930,1090),p)
        [linea(c,((t*900+i*150)%2200)-200,140+(i*83)%380,((t*900+i*150)%2200)-60,140+(i*83)%380,BL,.5,5) for i in range(14)]
        if s:flecha(c,760,760,760,y0+30,CO,A(4,.35),16);dato(c,"varios metros","marea de tormenta",480,330,A(4,.4),80,AM)
        else:rot(c,"si te piden evacuar, evacúa",800,180,A(3,.2),58,AM);rot(c,"lo que más mata es el agua",800,330,A(3,.6),58,CO)
    else:
        c=fondo(m,t,(24,60,110),(8,22,50),0);espiral(c,760,560,420,t);caja(c,1500,150,80,60,8,GR,(110,120,140));[caja(c,1540+d*110-50,162,100,36,4,(70,110,190)) for d in(-1,1)];q_=skia.Path();q_.addPoly([skia.Point(1530,215),skia.Point(420,900),skia.Point(1130,900)],True);c.drawPath(q_,pin(CI,.12*A(5,.1)));avion(c,lerp(1500,600,((t*.12)%1)),560+20*math.sin(t*3),.5,180*0,A(5,.3),t,BL) if False else avion(c,lerp(200,1300,((t*.12)%1)),540+20*math.sin(t*3),.55,-4,A(5,.3),t,BL);rot(c,"días de ventaja",1500,520,A(5,.55),60,VE,"ExtraBold")
def cierre(m,t,q):c=fondo(m,t,(30,80,130),(10,30,60),0);espiral(c,1420,430,290,t,1-sm(t,q(5)-.4,q(5)));cierre_comun(c,t,q,G.IDEAS,G.PROX)
def mini(m):paisaje(m,3,tormenta=1,monte=.3,fla=.5);c=m.lienzo(.5);embudo(c,1400,-20,980,430,110,3,1);vaca(c,1010,520,1.5,-24);casa(c,1010,1010,1.5);return c
