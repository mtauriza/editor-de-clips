"""Piezas visuales reutilizables para las escenas (se suman a dibujo.py, mundo.py y comunes.py)."""
from comunes import *
PI=pi;VI=(176,130,255);RO=(255,90,80);NA=(255,150,60);AZ=(80,140,255);NE=(8,14,34)
def fases(t,q):
    """A(i,x,j,y): visible desde la fracción x de la frase i hasta la fracción y de la j. R(i,x,j,y): rampa 0..1 entre ambos instantes."""
    return (lambda i,x=0.,j=None,y=0.,d=.45:ap(t,q(i,x),q(j,y) if j is not None else 1e9,d)),(lambda i,x,j,y:sm(t,q(i,x),q(j,y)))
def fondo(m,t,A=(26,44,92),B=(8,12,30),n=60,co=CI,cy=480,bloom=.35,az=None):
    """Fondo degradado con motas que derivan: nunca queda quieto. Devuelve el lienzo."""
    m.cielo(0,0,.6,0);c=m.lienzo(bloom);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960+120*math.sin(t*.21),cy+60*math.cos(t*.17)),1250,[col(A),col(B)]));c.drawRect(skia.Rect.MakeWH(W,H),p);r=np.random.default_rng(7)
    for i in range(n):a,b,d,f=r.random(4);circ(c,(a*W+t*(8+22*d)*(1 if f>.5 else -1))%W,(b*H-t*(6+16*f))%H,1.5+2.8*d,co,.10+.14*(.5+.5*math.sin(t*1.4+i)))
    return c
def espacio(m,t,az=100,el=8,k=.8,bloom=.5,v=.5):m.cielo(az+t*v,el,.6,k);return m.lienzo(bloom)
def rot(c,s,x,y,a,z=54,co=BL,p="Bold",op=.66):
    """Rótulo con placa oscura, legible sobre cualquier fondo."""
    if a<=.004:return
    w=fuente(z,p).measureText(s)+64;yy=y+18*(1-a);caja(c,x-w/2,yy-z*.98,w,z*1.42,z*.38,NE,None,op*a);texto(c,s,x,yy,z,co,a,p)
def dato(c,g,s,x,y,a,z=120,co=AM,zs=42):
    """Número grande con explicación debajo."""
    if a<=.004:return
    w=max(fuente(z,"ExtraBold").measureText(g),fuente(zs,"Bold").measureText(s) if s else 0)+80;caja(c,x-w/2,y-z*.95,w,z*1.25+(zs*1.35 if s else 0),30,NE,None,.6*a);e=.86+.14*a;c.save();c.translate(x,y);c.scale(e,e);texto(c,g,0,0,z,co,a,"ExtraBold");texto(c,s,0,zs*1.45,zs,BL,a,"Bold") if s else None;c.restore()
def grafica(c,x,y,w,h,f,k,co=AM,a=1.,ex="",ey="",n=120,gr=7,marco=True):
    """Ejes y curva f(0..1)->0..1 trazada hasta k. (x,y) esquina inferior izquierda."""
    if a<=.004:return
    if marco:panel(c,x-60,y-h-60,w+120,h+130,a,op=.72);flecha(c,x,y,x+w+20,y,GR,a,4,0);flecha(c,x,y,x,y-h-20,GR,a,4,0);texto(c,ex,x+w,y+44,30,GR,a,"Bold","r");texto(c,ey,x+14,y-h-22,30,GR,a,"Bold","l")
    P=[(x+w*u,y-h*f(u)) for u in np.linspace(0,max(.001,k),max(2,int(n*k)+2))];poli(c,P,co,a,gr,10)
    if k>.01:circ(c,*P[-1],gr*1.5,BL,a,glow=10)
def columnas(c,items,x,y,w,h,k,a=1.,z=36):
    """items: (nombre, valor 0..1, color, rótulo)."""
    n=len(items);g=w/n
    for i,(s,v,co,l) in enumerate(items):
        u=sm(k,i/(n+1.),(i+2)/(n+1.));X=x+g*(i+.5);H_=h*v*u;caja(c,X-g*.29,y-h,g*.58,h,18,(30,38,62),None,.55*a);caja(c,X-g*.29,y-max(8,H_),g*.58,max(8,H_),min(18,H_/2+4),tuple(min(255,q_*1.15) for q_ in co),tuple(q_*.6 for q_ in co),a);texto(c,s,X,y+z*1.35,z,BL,a,"Bold");texto(c,l,X,y-H_-18,z*1.1,co,a*u,"ExtraBold")
def ficha(c,x,y,w,h,ti,sub,a,co=CI,ic=None):
    """Tarjeta centrada en (x,y) con ícono dibujado por ic(c)."""
    if a<=.004:return
    e=.9+.1*a;c.save();c.translate(x,y);c.scale(e,e);panel(c,-w/2,-h/2,w,h,a,op=.86,borde=co);caja(c,-w/2+26,-h/2+18,w-52,6,3,co,None,a)
    if ic:c.save();c.translate(0,-h*.12);c.saveLayer(None,pin(BL,a));ic(c);c.restore();c.restore()
    texto(c,ti,0,h/2-(66 if sub else 36),40,BL,a,"ExtraBold");texto(c,sub,0,h/2-26,27,GR,a,"SemiBold") if sub else None;c.restore()
def flujo(c,P,t,n=10,v=.3,co=CI,a=1.,r=6,cola=5,glow=8):
    """Puntos que recorren la polilínea P."""
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];T=L[-1]
    for i in range(n):
        u=(t*v+i/n)%1
        for j in range(cola):
            s=(u-j*.009)*T
            if s>0:circ(c,np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1]),r*(1-j*.13),co,a*(1-j/cola)*min(1,6*u,6*(1-u)),glow=glow if j==0 else 0)
def atomo(c,x,y,R,t,a=1.,n=3,co=CI,nuc=6,e=1.):
    if a<=.004:return
    r=np.random.default_rng(nuc);G=[(r.normal()*R*.075*nuc**.33,r.normal()*R*.075*nuc**.33,i%2) for i in range(nuc)]
    for i in range(n):
        g=i*180/n+12;c.save();c.translate(x,y);c.rotate(g);c.drawOval(skia.Rect.MakeLTRB(-R,-R*.34,R,R*.34),pin(co,a*.55,max(2,R*.014)));w=t*(2.2+.3*i)*e+i*2;circ(c,R*math.cos(w),R*.34*math.sin(w),R*.055,co,a,glow=R*.05);c.restore()
    for X,Y,k in G:bola(c,x+X,y+Y,R*.085,CO if k else (150,170,210),a)
def nucleo(c,x,y,r,Z,N,a=1.,sem=1,t=0.,vib=0.):
    """Montón de protones (rojos) y neutrones (azulados)."""
    g=np.random.default_rng(sem);n=Z+N;K=[0]*N+[1]*Z;g.shuffle(K)
    for i in range(n):
        d=r*1.02*math.sqrt((i+.5)/n)*n**.5*.95;z=i*2.39996;bola(c,x+d*math.cos(z)+vib*math.sin(t*31+i*7),y+d*math.sin(z)+vib*math.cos(t*27+i*5),r,CO if K[i] else (140,164,214),a)
def ruta(P):
    q=skia.Path();q.moveTo(*P[0])
    for z in P[1:]:(q.lineTo if len(z)==2 else q.quadTo if len(z)==4 else q.cubicTo)(*z)
    return q
def relleno(c,q,A,B=None,a=1.,y0=0,y1=H,w=0,horiz=False):
    p=pin(A,a,w)
    if B:p.setShader(lin(y0,0,y1,0,A,B,a) if horiz else lin(0,y0,0,y1,A,B,a))
    c.drawPath(q,p)
def perfil_ala(L=520,g=.13):
    """Perfil de ala centrado en el cuarto de cuerda, borde de ataque a la izquierda."""
    q=ruta([(-L*.27,0),(-L*.27,-L*g*.75,-L*.02,-L*g*.95,L*.12,-L*g*.82),(L*.36,-L*g*.6,L*.62,-L*.02,L*.73,L*.012),(L*.5,L*.018,L*.2,L*g*.30,-L*.08,L*g*.30),(-L*.2,L*g*.30,-L*.27,L*g*.18,-L*.27,0)]);q.close();return q
def ala(c,x,y,L,ang,a=1.,co=((236,240,248),(118,132,164))):
    c.save();c.translate(x,y);c.rotate(ang);relleno(c,perfil_ala(L),co[0],co[1],a,-L*.12,L*.05);c.drawPath(perfil_ala(L),pin((60,72,104),a,3));c.restore()
def avion(c,x,y,e=1.,ang=0.,a=1.,t=0.,co=AM,helice=False):
    """Avión de perfil mirando a la derecha."""
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.rotate(ang);c.scale(e,e)
    relleno(c,ruta([(-190,-14),(-236,-104),(-196,-104),(-136,-26)]),co,tuple(v*.6 for v in co),1,-104,-10)
    q=ruta([(-226,-12),(-150,-40,40,-44,120,-40),(176,-36,214,-14,216,4),(214,26,150,38,60,40),(-40,42,-170,22,-226,-12)]);q.close();relleno(c,q,(250,251,255),(140,152,184),1,-44,44);c.save();c.clipPath(q,True);c.drawRect(skia.Rect.MakeLTRB(-240,6,230,16),pin(co));c.restore()
    for i in range(9):caja(c,-112+i*26,-22,13,16,5,(60,96,150))
    relleno(c,ruta([(150,-32),(178,-28,196,-14,198,-8),(160,-8),(150,-32)]),(50,84,136))
    relleno(c,ruta([(36,10),(-60,66),(-104,66),(-40,10)]),(206,214,232),(120,132,164),1,8,68);relleno(c,ruta([(-176,-6),(-220,20),(-242,20),(-214,-8)]),(206,214,232),(120,132,164),1,-8,22)
    if helice:c.drawOval(skia.Rect.MakeLTRB(214,-58,224,64),pin(BL,.35+.2*math.sin(t*50)));circ(c,218,3,9,(90,100,124))
    else:caja(c,-30,44,74,30,14,(170,180,206),(90,100,128))
    c.restore()
def tierra_corte(c,x,y,R,a=1.,g0=-60,g1=60,capas=None):
    """Porción de la Tierra en corte: corteza, manto, núcleo externo e interno."""
    if a<=.004:return
    for f,A,B in capas or ((1.,(120,150,96),(120,96,70)),(.985,(214,92,52),(170,54,34)),(.55,(255,170,60),(240,120,40)),(.2,(255,246,200),(255,214,120))):
        r=R*f;p=pin(A,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),r,[col(B,a),col(A,a)]));c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),g0-90,g1-g0,True,p)
def iman_campo(c,x,y,R,t,a=1.,co=CI,ang=0.,n=5,puntos=True):
    """Líneas de campo de un dipolo."""
    if a<=.004:return
    c.save();c.translate(x,y);c.rotate(ang)
    for i in range(n):
        L=R*(1.35+i*.75)
        for s in(-1,1):
            P=[(s*L*math.sin(z)**3,-L*math.sin(z)**2*math.cos(z)) for z in np.linspace(.02,PI-.02,50) if L*math.sin(z)**2>R*.98]
            if len(P)<3:continue
            poli(c,P,co,a*(.75-.1*i),3.5,6);flujo(c,P[::-1] if s>0 else P,t+i*.3,3,.16,BL,a*.8,4,3,4) if puntos else None
    c.restore()
def termometro(c,x,y,h,k,a=1.,co=CO):
    if a<=.004:return
    caja(c,x-26,y-h,52,h+20,26,(226,232,246),None,.9*a);circ(c,x,y+34,48,(226,232,246),.9*a);circ(c,x,y+34,36,co,a);caja(c,x-12,y-(h-34)*k,24,(h-34)*k+34,12,co,None,a);[linea(c,x+32,y-h*i/8+10,x+(58 if i%2==0 else 46),y-h*i/8+10,GR,a,3) for i in range(8)]
def ciudad_(c,y,t,a=1.,luz=1.,sem=3,x0=0,x1=W,e=1.):
    r=np.random.default_rng(sem);x=x0
    while x<x1:
        w=(60+80*r.random())*e;h=(120+260*r.random())*e;k=26+18*r.random();caja(c,x,y-h,w-6,h+4,3,(k+14,k+20,k+52),(k,k+4,k+26),a)
        for i in range(int((w-20)/22/e)):
            for j in range(int((h-24)/30/e)):
                on=r.random()<.45;caja(c,x+(10+i*22)*e,y-h+(14+j*30)*e,11*e,15*e,2,(255,214,130) if on else (44,52,84),None,a*(luz if on else 1))
        x+=w
def fogata(c,x,y,e,t,v=1.,a=1.):
    r=np.random.default_rng(1);resplandor(c,x,y-90*e,(180+240*v)*e,(255,130,50),.6*a*v)
    for k in range(70):f=(t*(.6+.5*r.random())+r.random())%1;circ(c,x+(r.random()-.5)*230*e*(1-f*.72)+9*e*math.sin(t*5+k)*f,y-f*380*e*v,(38*(1-f)+4)*e,(255,int(205-135*f),int(95*(1-f))),a*.5*(1-f)*min(1,v*1.8),glow=14*e)
    for s in(-1,1):c.save();c.translate(x,y+16*e);c.rotate(s*14);caja(c,-160*e,-18*e,320*e,36*e,16*e,(112,72,48),(62,38,28),a);c.restore()
def linea_tiempo(c,items,y,k,a=1.,x0=170,x1=1750,co=CI):
    """items: (fracción, rótulo, sub). k: hasta dónde avanzó."""
    if a<=.004:return
    linea(c,x0,y,x1,y,(60,76,116),a,8);linea(c,x0,y,lerp(x0,x1,k),y,co,a,8,10);circ(c,lerp(x0,x1,k),y,15,BL,a,glow=14)
    for i,(f,s,u) in enumerate(items):
        b=a*sm(k,f-.03,f+.02);X=lerp(x0,x1,f);d=-1 if i%2==0 else 1;linea(c,X,y,X,y+d*70,co,b,3);circ(c,X,y,11,AM,b);texto(c,s,X,y+d*70+(-52 if d<0 else 50),42,BL,b,"ExtraBold");texto(c,u,X,y+d*70+(-14 if d<0 else 88),29,GR,b,"SemiBold")
def cientifico(c,x,y,e,t,co=(240,242,250),pelo=(52,36,34),a=1.,brazo=0.,fem=False,barba=False):
    """Persona de bata; fem agrega melena, barba la agrega."""
    if a<=.004:return
    if fem:caja(c,x-32*e,y-196*e,64*e,84*e,28*e,pelo,None,a)
    persona(c,x,y,e,co,a,brazo)
    if not fem:q=skia.Path();q.addArc(skia.Rect.MakeLTRB(x-27.5*e,y-195.5*e,x+27.5*e,y-141*e),187,166);q.close();c.drawPath(q,pin(pelo,a))
    if fem:q=skia.Path();q.addArc(skia.Rect.MakeLTRB(x-30*e,y-198*e,x+30*e,y-138*e),180,180);q.close();c.drawPath(q,pin(pelo,a))
    if barba:q=skia.Path();q.addArc(skia.Rect.MakeLTRB(x-24*e,y-176*e,x+24*e,y-134*e),10,160);q.close();c.drawPath(q,pin(pelo,a))
def foton(c,x,y,L,ang,co=AM,a=1.,amp=14,lam=44,w=6,fase=0.):
    """Paquete de onda con flecha, centrado en (x,y)."""
    if a<=.004:return
    c.save();c.translate(x,y);c.rotate(ang);P=[(u,amp*math.exp(-(u/(L*.32))**2)*math.sin(u*2*PI/lam-fase)) for u in np.linspace(-L/2,L/2,70)];poli(c,P,co,a,w,10);flecha(c,L/2-14,0,L/2+22,0,co,a,w,6);c.restore()
def reventar(c,x,y,t,t0,co=AM,R=300,n=26,sem=2):
    """Destello con chispas a partir de t0."""
    u=t-t0
    if u<0 or u>1.6:return
    r=np.random.default_rng(sem);circ(c,x,y,20+R*.7*u,BL,max(0,1-u*2.6),glow=60);circ(c,x,y,R*sm(u,0,.9),co,.7*max(0,1-u*1.2),6,12)
    for i in range(n):z=r.random()*6.28;d=R*(.4+.8*r.random())*(1-math.exp(-u*3));circ(c,x+d*math.cos(z),y+d*math.sin(z),3+5*r.random(),(co,BL)[i%2],max(0,1-u*.7),glow=6)
def cta_rapido():pass
def playa(c,t=0.,y=930,oc=0.,a=1.):
    """Orilla de arena en primer plano, para apoyar personajes frente al mar."""
    A=tuple(lerp(u,v,oc) for u,v in zip((232,206,150),(96,62,84)));B=tuple(lerp(u,v,oc) for u,v in zip((176,142,96),(40,24,48)));q=ruta([(0,y+30),(480,y-26+5*math.sin(t*.9),960,y+4),(1440,y+34+5*math.sin(t*.9+1),1920,y-10),(1920,1090),(0,1090)]);c.drawPath(q,pin(BL,.55*a,14));relleno(c,q,A,B,a,y-20,1090)
def resplandor(c,x,y,R,co,a=1.):
    """Luz difusa sin borde."""
    if a<=.004:return
    p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x,y),R,[col(co,a),col(co,a*.35),col(co,0)],[0,.45,1]));c.drawCircle(x,y,R,p)
_HU={}
def _ruido(n,k,sem,wx=True):
    """Ruido fractal suave n×n, periódico en x."""
    r=np.random.default_rng(sem);S=np.zeros((n,n),"f4");a=1.;y,x=np.mgrid[0:n,0:n]/n
    for o in range(6):
        g=r.random((k+1,k),"f4");u,v=x*k,y*k;i,j=u.astype(int),v.astype(int);fu,fv=u-i,v-j;fu=fu*fu*(3-2*fu);fv=fv*fv*(3-2*fv);A=lambda jj,ii:g[np.minimum(jj,k),ii%k];S+=a*((A(j,i)*(1-fu)+A(j,i+1)*fu)*(1-fv)+(A(j+1,i)*(1-fu)+A(j+1,i+1)*fu)*fv);a*=.52;k*=2
    S-=S.min();return S/S.max()
def _huracan(s,ojo):
    k=(s,round(ojo,3))
    if k not in _HU:
        n=1000;N=_ruido(1024,6,7);N2=_ruido(1024,14,9);y,x=(np.mgrid[0:n,0:n]-n/2+.5)/(n/2);d=np.hypot(x,y);z=np.arctan2(y,x);lo=np.log(np.maximum(d,.02));g=z+s*2.6*lo
        T=lambda M,u,v:M[(np.clip(v,0,.999)*1023).astype(int),((u%1)*1023).astype(int)]
        f=T(N,g/(2*np.pi)*1,(d*.9))*.6+T(N2,g/(2*np.pi)*2,(d*.95))*.4;br=.5+.5*np.cos(3*g+1.2*f*3);nuc=np.clip(1-(d/.52)**2,0,1);D=nuc*1.25+br*np.clip(1.05-d,0,1)*1.1+(f-.5)*1.5-.18
        D=np.clip(D,0,1)*np.clip((1-d)/.16,0,1);e=np.clip((d-ojo)/(ojo*.35+.01),0,1);e=e*e*(3-2*e);D*=e
        gy,gx=np.gradient(f*D);L=np.clip(.86+(-gx-gy)*16+.10*(1-e)*-2,.45,1.);L*=.80+.20*np.clip(d*2.2,0,1);al=np.clip(D*1.35,0,1);im=np.zeros((n,n,4),"u1")
        for q,co in enumerate((246,249,255)):im[...,q]=np.clip(co*L*al,0,255)
        im[...,3]=al*255;_HU[k]=skia.Image.fromarray(im,colorType=skia.kRGBA_8888_ColorType,copy=True) if False else skia.Image.fromarray(np.ascontiguousarray(im))
    return _HU[k]
def espiral(c,x,y,R,t,a=1.,ojo=.07,s=-1,fl=1.,vel=.35):
    """Huracán visto desde arriba; s=-1 gira en contra del reloj (norte)."""
    if a<=.004:return
    im=_huracan(s,ojo);c.save();c.translate(x,y);c.scale(1,fl);c.rotate(math.degrees(t*vel*s));R*=1.16;c.drawImageRect(im,skia.Rect.MakeLTRB(-R,-R,R,R),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),pin(BL,a));c.restore()
def bruma(c,x,y,r,co,a):
    """Bocanada de nube con borde difuso."""
    p=pin(co,a);p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,r*.35));c.drawCircle(x,y,r,p)
def aurora(c,t,a=1.,y=560.,alto=430.,x0=-60.,x1=1980.,n=3,fuerza=1.,cols=None,rosa=.5,sem=0.,paso=9.):
    """Cortinas de aurora: verde abajo, rojo-violeta arriba, pliegues que ondulan. y = borde inferior medio."""
    if a<=.004:return
    ve,al,ro=cols or ((70,255,150),(60,200,190),(200,60,130))
    for k in range(n):
        s=sem+k*2.7;w=t*(.22+.05*k)*(.6+.8*fuerza);x=x0
        while x<x1:
            u=x*.0021+s;f=math.sin(u*2.1+w)+.55*math.sin(u*4.7-w*1.4)+.3*math.sin(u*11+w*2.1);yb=y-k*70+f*62
            i=(.55+.45*math.sin(u*3.1-w*1.1+k))*(.62+.38*math.sin(x*.045+f*5+t*1.7*fuerza+k));i=max(0,i)*a*(.75-.15*k)*(.45+.55*min(1,fuerza))
            if i>.01:
                h=alto*(.75+.3*math.sin(u*5.3+w*.7))*(.8+.2*math.sin(x*.09+t*2));xx=x+f*22;p=pin(BL);p.setBlendMode(skia.BlendMode.kPlus)
                p.setShader(skia.GradientShader.MakeLinear([skia.Point(xx,yb+26),skia.Point(xx,yb-h)],[col((255,90,170),0),col((255,110,180),i*rosa),col(ve,i),col(al,i*.42),col(ro,i*.20),col(ro,0)],[0,.045,.13,.42,.74,1]));c.drawRect(skia.Rect.MakeLTRB(xx,yb-h,xx+paso+1.5,yb+26),p)
            x+=paso
def cohete(c,x,y,e,a,t,f=1.,ang=0.):
    """Nave aerodinámica hacia la derecha, con llama de intensidad f."""
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.rotate(ang);c.scale(e,e)
    if f>0:
        L=(150+26*math.sin(t*37)+16*math.sin(t*61))*f;resplandor(c,-150-L*.3,0,120+L*.5,(255,150,60),.55*f);relleno(c,ruta([(-138,-26),(-170-L*.4,-34,-150-L,0),(-170-L*.4,34,-138,26)]),(255,190,90),(255,110,50),.95,-30,30);relleno(c,ruta([(-138,-13),(-160-L*.2,-16,-146-L*.55,0),(-160-L*.2,16,-138,13)]),BL,(255,240,190),1,-14,14)
    forma(c,[(-120,-40),(-60,-44),(-96,-112),(-150,-118)],CO,(150,50,50));forma(c,[(-120,40),(-60,44),(-96,112),(-150,118)],(200,76,70),(120,40,40));forma(c,[(-142,-30),(-116,-40),(-116,40),(-142,30)],(110,116,136),(56,60,78))
    relleno(c,ruta([(-120,-42),(-20,-66,60,-52),(130,-38,178,0),(130,38,60,52),(-20,66,-120,42)]),(248,250,255),(140,150,178),1,-58,58);relleno(c,ruta([(92,-44),(140,-30,178,0),(140,30,92,44),(108,0,92,-44)]),CO,(160,56,54),1,-44,44)
    for X in(-64,-6,52):circ(c,X,-4,19,(90,100,126));circ(c,X,-4,14,(130,215,255));circ(c,X-4,-9,4,BL,.9)
    forma(c,[(-110,-5),(-20,-2),(-20,8),(-110,10)],(190,70,66),None,0)
    c.restore()
def hora(c,x,y,r,h,co=AM,a=1.):
    """Reloj que marca la hora h (decimal)."""
    if a<=.004:return
    circ(c,x,y,r,(8,13,26),a*.94);circ(c,x,y,r,co,a,5,9)
    for i in range(12):q=i*PI/6;linea(c,x+math.sin(q)*r*.76,y-math.cos(q)*r*.76,x+math.sin(q)*r*.88,y-math.cos(q)*r*.88,BL,a*.8,5 if i%3==0 else 3)
    for q,l,w,cc in((h/12*2*PI,.46,9,BL),(h%1*2*PI,.7,6,co)):linea(c,x,y,x+math.sin(q)*r*l,y-math.cos(q)*r*l,cc,a,w)
    circ(c,x,y,8,co,a)
