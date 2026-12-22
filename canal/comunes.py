"""Piezas que comparten todos los episodios: título, presentación, llamado a la acción y cierre."""
import math,numpy as np,skia
from motor import W,H
from dibujo import *
from mundo import *
pi=math.pi
def gancho_path():
    f=fuente(960,"ExtraBold");q=f.getPath(f.textToGlyphs("?")[0]);b=q.getBounds();r=skia.Path();r.addRect(skia.Rect.MakeLTRB(b.left()-9,b.top()-9,b.right()+9,-225));q=skia.Op(q,r,skia.PathOp.kIntersect_PathOp)
    b=q.getBounds();k=535/b.height();m=skia.Matrix();m.setScale(k,k);q.transform(m);b=q.getBounds();q.offset(-36-b.centerX(),-718);b=q.getBounds();q.offset(0,-718-b.top());return q
def logo(c,x,y,e,t,a=1.,k=1.,orb=1.):
    """Logo centrado en el átomo. k: cuánto se dibujó el gancho; orb: escala de órbitas."""
    if a<=.004:return
    c.save();c.translate(x,y);c.scale(e,e);O=[(-28,CI,0),(28,VE,2)]
    def el(r,k2,al,w,i,f):
        c.save();c.rotate(r);c.drawArc(skia.Rect.MakeLTRB(-205*orb,-66*orb,205*orb,66*orb),i,f,False,pin(k2,al*.6,w*2,10));c.drawArc(skia.Rect.MakeLTRB(-205*orb,-66*orb,205*orb,66*orb),i,f,False,pin(k2,al,w));c.restore()
    if orb>.02:
        for r,k2,_ in O:el(r,k2,a*.9,13,180,180)
    if k>.001:
        q=gancho_path();c.save();c.clipRect(skia.Rect.MakeLTRB(-400,-760+0,400,-760+600*k));c.drawPath(q,pin((5,9,24),a*.8,26,10));c.drawPath(q,pin(AM,.45*a,blur=30))
        p=pin(AM,a);p.setShader(skia.GradientShader.MakeLinear([skia.Point(-260,-710),skia.Point(240,-150)],[col((255,228,165),a),col((255,150,62),a)]));c.drawPath(q,p);c.restore()
    circ(c,0,0,84,AM,a*.5,glow=30);p=pin(BL,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(-28,-30),130,[col((255,250,232),a),col((255,190,100),a),col((240,120,50),a)],[0,.5,1]));c.drawCircle(0,0,80,p)
    if orb>.02:
        for r,k2,_ in O:el(r,k2,a,13,0,180)
        for r,_,f in O:
            w=t*2.6+f;u,v=205*orb*math.cos(w),66*orb*math.sin(w);z=math.radians(r)
            if math.sin(w)>-.25 or abs(math.cos(w))>.55:circ(c,u*math.cos(z)-v*math.sin(z),u*math.sin(z)+v*math.cos(z),25,BL,a,glow=14)
    c.restore()
def fondo_marca(c,a=1.):
    p=pin(BL,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,500),1150,[col((30,64,128),a),col((8,14,36),a)]));c.drawRect(skia.Rect.MakeWH(W,H),p)
_P=np.random.default_rng(4).normal(size=(260,2));_V=np.random.default_rng(5).random(260)
def intro(m,t,q):
    m.cielo(210,8,.5,0.);c=m.lienzo(0);fondo_marca(c);u=sm(t,0,1.0);sx=lerp(960,470,sm(t,1.75,2.45))
    for i in range(260):  # partículas que forman el átomo
        X,Y=_P[i]*(1-sm(t,0,.75+.35*_V[i]))*620;b=(1-sm(t,.8,1.2))*sm(t,0,.2);circ(c,960+X,760+Y,2+3*_V[i],(AM,CI,VE)[i%3],b*.9)
    f=math.exp(-((t-1.0)/.13)**2);circ(c,960,760,60+500*sm(t,.95,1.5),BL,.5*(1-sm(t,.95,1.6))*(t>.95),6,14)
    y=lerp(760,790,sm(t,1.75,2.45));e=lerp(1.0,.82,sm(t,1.75,2.45));logo(c,sx,y,e,t,sm(t,.7,1.0),sm(t,1.05,1.75),sm(t,.95,1.45))
    k=sm(t,2.0,2.7);c.save();c.clipRect(skia.Rect.MakeLTRB(sx+190,0,W,H));x=830-120*(1-k);w=texto(c,"Ahora ",x,540,150,BL,k,"ExtraBold","l");texto(c,"lo sé",x+w,540,150,AM,k,"ExtraBold","l");c.restore()
    texto(c,"El cielo y la Tierra, explicados simple",836,622,43,BL,sm(t,2.6,3.2),"SemiBold","l");velo(c,f*.5,(255,255,255))
def pulgar(c,x,y,e,co,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);q=skia.Path();q.moveTo(-14,-6);q.cubicTo(2,-22,8,-34,8,-50);q.cubicTo(8,-64,30,-62,30,-40);q.cubicTo(30,-28,26,-20,24,-12);q.lineTo(50,-12);q.cubicTo(64,-12,64,6,54,10);q.cubicTo(62,16,58,30,48,31);q.cubicTo(52,40,46,50,34,50);q.lineTo(4,50);q.cubicTo(-4,50,-8,46,-14,44);q.close()
    p=pin(co,a);c.drawPath(q,p);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-46,-10,24,62),6,6),p);c.restore()
def compartir(c,x,y,e,co,a=1.):
    c.save();c.translate(x,y);c.scale(e,e);q=skia.Path();q.moveTo(8,-46);q.lineTo(58,-4);q.lineTo(8,38);q.lineTo(8,14);q.cubicTo(-22,12,-40,24,-54,46);q.cubicTo(-50,4,-28,-20,8,-22);q.close();c.drawPath(q,pin(co,a));c.restore()
def campana(c,x,y,e,co,a=1.,r=0.):
    c.save();c.translate(x,y);c.rotate(r);c.scale(e,e);q=skia.Path();q.moveTo(-44,28);q.cubicTo(-28,10,-34,-46,0,-48);q.cubicTo(34,-46,28,10,44,28);q.close();c.drawPath(q,pin(co,a));circ(c,0,38,11,co,a);circ(c,0,-50,7,co,a);c.restore()
def botones(c,y,t,t0,a=1.,dt=.45,e=1.):
    """Me gusta, compartir y suscribirse, con un clic animado cada uno."""
    for i,(x,s,k) in enumerate(((960-430*e,"Me gusta",CO),(960,"Compartir",CI),(960+430*e,"Suscríbete",AM))):
        t1=t0+i*dt;b=a*sm(t,t1,t1+.4);cl=t1+1.0;pr=math.exp(-((t-cl)/.12)**2);act=sm(t,cl,cl+.2);z=e*(1-.14*pr)*(.6+.4*sm(t,t1,t1+.45));co=tuple(lerp(u,v,act) for u,v in zip((70,88,128),k))
        circ(c,x,y,(104+110*sm(t,cl,cl+.6))*e,k,b*.7*(1-sm(t,cl,cl+.7))*(t>cl),5,8);circ(c,x,y,100*z,co,b,glow=16 if act>.5 else 0);w=(10,16,34) if act>.5 else BL
        (pulgar if i==0 else compartir if i==1 else campana)(c,x-(4*z if i==0 else 0),y,1.05*z,w,b,*((14*math.sin((t-cl)*18)*math.exp(-max(0,t-cl)*2.2)*(t>cl),) if i==2 else ()))
        texto(c,s,x,y+160*e,40*e,BL,b,"Bold")
def cta(m,t,q):
    m.cielo(120+t*.6,10,.6,.35);c=m.lienzo(.4);fondo_marca(c,.55);a=1-sm(t,q.d-.6,q.d-.1);logo(c,960,300,.36,t,a*sm(t,0,.5));botones(c,560,t,q(0,.18),a,(q.f[0]-q.i[0])*.24,1.15)
    texto(c,"Ayúdanos a llegar a más curiosos",960,890,46,BL,a*sm(t,q(0,.6),q(0,.8)),"Bold")
def titulo(c,t,t0,l1,l2,z=92):
    a=sm(t,t0,t0+.8);velo(c,a*.5);texto(c,l1,960,500+20*(1-a),z,BL,a,"ExtraBold");texto(c,l2,960,500+z*1.22+20*(1-a),z,AM,a,"ExtraBold");y=500+z*1.22+56;linea(c,960-260*a,y,960+260*a,y,AM,a,4,8)
def cierre_comun(c,t,q,ideas,prox,ocultar=0.):
    """Frases: 0 repaso, 1-3 ideas, 4.. reflexión, penúltima llamado, última próximo episodio."""
    n=len(q.i);tc=q(n-2)-.2;tp=q(n-1)-.2;fin=q.f[n-1]+.4
    for i,(A,B) in enumerate(ideas):
        a=ap(t,q(1+i,.02),(q(4) if n>6 else tc)+(q.f[4]-q.i[4])*.12)*(1-ocultar);y=240+i*215;co=(CI,AM,CO)[i]
        if a>0:
            x=90-50*(1-sm(t,q(1+i,.02),q(1+i,.02)+.7));w=max(830,205+max(fuente(42,"Bold").measureText(A),fuente(29,"Medium").measureText(B)));panel(c,x,y,w,170,a,op=.84);circ(c,x+88,y+85,44,co,a);texto(c,str(i+1),x+88,y+104,54,(8,12,24),a,"ExtraBold",sombra=False);texto(c,A,x+165,y+80,42,BL,a,"Bold","l");texto(c,B,x+165,y+126,29,(190,200,220),a,"Medium","l")
    b=ap(t,tc,tp,.6);velo(c,b*.55);botones(c,520,t,tc+.2,b,.8,1.1)
    a=sm(t,tp,tp+.7);velo(c,a*.68);u=sm(t,fin,fin+.9)
    texto(c,"PRÓXIMO EPISODIO",960,lerp(390,150,u),34,AM,a,"Bold");z=lerp(74,52,u)
    for i,s in enumerate(prox):texto(c,s,960,lerp(500,225,u)+i*z*1.2,z,BL,a,"ExtraBold")
    if u>0:  # tarjeta final: huecos para los elementos de pantalla final de YouTube
        for x,s in((150,"Mira el siguiente"),(1050,"También te puede gustar")):
            r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,430,720,405),22,22);c.drawRRect(r,pin((10,18,40),u*.8));c.drawRRect(r,pin(CI,u*.6,3));texto(c,s,x+360,885,32,BL,u,"Bold")
        logo(c,960,690,.15,t,u);texto(c,"Suscríbete",960,745,30,AM,u,"Bold")
        texto(c,"@ahoralose_ciencia",960,1000,36,CI,u,"SemiBold")
class Q:
    """Tiempos de las frases: q(n, x) = instante en la fracción x de la frase n."""
    def __init__(s,ini,fin,dur):s.i,s.f,s.d=ini,fin,dur
    def __call__(s,n,x=0.):return s.i[n]+(s.f[n]-s.i[n])*x
def capitulo_placa(c,n,s,t):
    """Rótulo de capítulo con placa oscura: se lee sobre cualquier fondo."""
    a=ap(t,.4,4.6,.7)
    if a>.004:caja(c,72,912,fuente(46,"Bold").measureText(s)+92,124,18,(8,14,34),None,.62*a)
    capitulo(c,n,s,t)
