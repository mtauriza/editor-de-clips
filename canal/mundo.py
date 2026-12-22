"""Fondos GLSL extra (paisaje, mar en corte, galaxia) y objetos dibujados para fenómenos terrestres."""
import math,numpy as np,skia,moderngl
import motor
from motor import W,H,VS
from dibujo import *
pi=math.pi
F_PAI="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D noi;uniform float T,dia,oca,tor,aur,nub,hor,mon,mar,fla;uniform vec2 sol,rx;
float n(vec2 p){return texture(noi,p).r;}
float M(float x,float s,float h,float b){return b+h*(.55*n(vec2(x*s*.35,s*.13))+.3*n(vec2(x*s*1.1,s*.37))+.10*n(vec2(x*s*3.7,s*.71)));}
void main(){vec2 p=vec2((uv.x*.5+.5)*1.7778,uv.y*.5+.5);float y=max(p.y-hor,0.)/(1.-hor);vec3 c=vec3(0);float a=max(dia,oca*.96);
 vec3 cd=mix(vec3(.36,.62,.92),vec3(.045,.20,.62),pow(y,.6));
 vec3 co=mix(mix(vec3(1.25,.42,.09),vec3(.62,.20,.24),smoothstep(0.,.28,y)),vec3(.055,.075,.22),smoothstep(.2,.85,y));
 c=mix(cd*dia,co,oca);float ds=length(p-sol);vec3 cs=mix(vec3(1.,.95,.82),vec3(1.,.42,.12),oca);float vis=max(dia,oca);
 c+=vis*cs*(exp(-ds*mix(9.,4.5,oca))*.55+smoothstep(.040,.034,ds)*3.5)*step(hor-.02,p.y);
 for(int i=0;i<3;i++){float f=float(i);float d=p.y-(.70+.07*f+.13*(n(vec2(p.x*.16+.31*f+T*.002,.2+.2*f))-.5)*2.);float v=smoothstep(-.012,.015,d)*exp(-max(d,0.)*9.)*(.35+1.1*n(vec2(p.x*1.6+.1*f+T*.004,.5+.02*p.y)));
  c+=aur*mix(vec3(.08,.85,.45),vec3(.45,.2,.9),smoothstep(0.,.22,d))*v*.42;}
 vec2 q=p*vec2(.42,.8)+vec2(T*.0016,0);float nb=.55*n(q)+.3*n(q*2.3+T*.0008)+.15*n(q*5.1);float sh=.5*n(q+vec2(.012,.02))+.5*n(q*2.3+vec2(.02,.03));
 if(nub>0.){float cl=smoothstep(.56,.70,nb)*nub*smoothstep(hor+.04,hor+.25,p.y);vec3 cc=mix(vec3(.95),vec3(.50,.55,.65),smoothstep(.4,.7,sh))*dia*(1.-oca)+oca*mix(vec3(1.15,.45,.22),vec3(.28,.13,.22),smoothstep(.35,.65,sh));c=mix(c,cc,cl*max(dia,oca));}
 if(tor>0.){float cl=smoothstep(.30,.55,nb+.35*smoothstep(hor+.18,hor+.62,p.y)-.12)*smoothstep(hor+.22,hor+.42,p.y+.16*(nb-.5));float l=exp(-length((p-rx)*vec2(.9,1.3))*2.6)*fla;
  vec3 cc=mix(vec3(.020,.026,.045),vec3(.10,.115,.16),smoothstep(.35,.7,sh))+vec3(.55,.52,1.)*l*(.3+1.3*nb);c=mix(c,cc,cl*tor);a=max(a,cl*tor);c+=vec3(.32,.30,.62)*fla*.10*tor;a=max(a,.75*tor);}
 vec3 am=vec3(.05,.07,.13)+dia*(1.-oca)*vec3(.20,.30,.34)+oca*vec3(.20,.09,.10)+fla*tor*vec3(.16,.15,.30);
 if(mon>0.)for(int i=0;i<3;i++){float f=float(i);float h=hor-.004+mon*(M(p.x+f*.77,1.+.55*f,.24-.05*f,.035-.03*f));float m=smoothstep(h+.0012,h-.0012,p.y)*step(hor-.01,p.y);
  vec3 mc=mix(am*1.25,am*vec3(.45,.55,.5),f*.5);float s=n(p*vec2(1.9,2.6)+f)-n(p*vec2(1.9,2.6)+f+vec2(.004,.006));mc+=max(s,0.)*am*3.2;c=mix(c,mc,m);a=max(a,m);}
 if(p.y<hor){if(mar>0.){float z=.02/(hor+.0015-p.y+.004);vec2 w=vec2((p.x-.89)*z*2.2,z*1.6+T*.012);float k=.5*n(w*.8)+.35*n(w*vec2(1.6,3.)+.3+T*.004)+.15*n(w*vec2(4.,7.));
   vec3 s=mix(vec3(.006,.022,.05),vec3(.03,.17,.27),smoothstep(.38,.66,k))*(1.+1.8*dia)+smoothstep(.60,.78,k)*.38*(vec3(.4)+cd*dia+oca*vec3(1.1,.4,.15));
   s+=vis*cs*exp(-pow((p.x-sol.x)*4.5,2.))*smoothstep(.45,.68,k)*.9;c=s;}
  else{float g=n(vec2((p.x-.89)*.35/(hor+.12-p.y),.05/(hor+.02-p.y)))*.6+.4*n(p*vec2(3.,9.));c=mix(am*vec3(.30,.42,.28),am*vec3(.9,1.15,.7),g*(.35+.65*(1.-p.y/hor)));}a=1.;}
 o=vec4(c,a);}"""
F_AGUA="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D noi;uniform float T,niv,amp,dia;
void main(){vec2 p=vec2(uv.x*960.+960.,540.-uv.y*540.);float s=niv+amp*(sin(p.x*.0075+T*1.1)+.45*sin(p.x*.017-T*1.7)+.2*sin(p.x*.041+T*2.6));float d=p.y-s;vec2 q=p/1080.;
 float cl=smoothstep(.55,.72,.6*texture(noi,q*vec2(.35,.7)+T*.0015).r+.4*texture(noi,q*vec2(.9,1.7)+T*.002).g);
 vec3 c=mix(vec3(.05,.22,.62),vec3(.42,.68,.93),pow(clamp(p.y/niv,0.,1.),1.4));c=mix(c,vec3(.93),cl*.8);
 if(d>0.){float k=clamp(d/(1080.-niv),0.,1.);c=mix(vec3(.03,.36,.52),vec3(.004,.035,.10),pow(k,.75));float r=texture(noi,vec2((p.x+d*.35)*.0011+T*.004,.3)).r;c+=vec3(.12,.40,.45)*smoothstep(.52,.75,r)*exp(-k*2.6)*.55;
  float ca=texture(noi,q*1.7+T*.008).g*texture(noi,q*1.3-T*.007).r;c+=vec3(.2,.5,.5)*smoothstep(.33,.5,ca)*exp(-k*4.)*.4;}
 c+=vec3(.7,.95,1.)*exp(-abs(d)*.35)*.55;o=vec4(c*dia,1);}"""
F_GAL="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D noi;uniform vec2 c;uniform float R,inc,giro,rot,alfa;uniform vec3 tin;
void main(){vec2 p=(uv*vec2(960,540)-c)/R;float cg=cos(giro),sg=sin(giro);p=vec2(cg*p.x+sg*p.y,cg*p.y-sg*p.x);float bz=exp(-dot(p*vec2(1.,1.15),p)*42.);p.y/=max(inc,.06);float r=length(p);if(r>1.6)discard;
 float th=atan(p.y,p.x);float ph=th*2.+7.5*log(r+.09)-rot*2.;float a1=pow(.5+.5*cos(ph),2.2);vec2 q=vec2(cos(th-rot),sin(th-rot))*r;
 float n1=texture(noi,q*.42+.3).r,n2=texture(noi,q*1.5).g;float d=exp(-r*3.1)*1.7;float br=d*(.20+1.3*a1*(.35+1.1*n1));float pol=smoothstep(.5,.75,.5+.5*cos(ph+.9))*smoothstep(.42,.62,n1)*smoothstep(.08,.25,r);
 vec3 col=mix(vec3(1.,.80,.52),mix(vec3(.45,.62,1.),tin,.35),smoothstep(.05,.5,r))*br*(1.-.65*pol);col+=vec3(1.,.35,.5)*smoothstep(.70,.82,n2)*a1*d*.9;
 vec2 g=floor(q*230.);float h=fract(sin(dot(g,vec2(12.99,78.23)))*43758.55);col+=vec3(.9,.95,1.)*step(.985,h)*(a1*.8+.2)*exp(-r*2.1)*1.1;
 col+=vec3(1.,.86,.62)*(bz*1.5+exp(-r*13.)*.9);o=vec4(col*alfa*smoothstep(1.5,.95,r),0);}"""
def _add(m,n,f):
    if n not in m.pr:p=m.x.program(vertex_shader=VS,fragment_shader=f);m.pr[n]=(p,m.x.vertex_array(p,[(m.vb,"2f","p")]))
def _mez(m,n,**u):
    m.x.enable(moderngl.BLEND);m.x.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA);m.run(n,m.hdr,**u);m.x.disable(moderngl.BLEND)
def paisaje(m,T,dia=0.,ocaso=0.,tormenta=0.,aurora=0.,nubes=0.,hor=.21,monte=1.,mar=0.,fla=0.,sol=(1.3,.8),rx=(.9,.6),estrellas=.9,az=200):
    """sol y rx en coordenadas x 0..1.78, y 0..1 (hacia arriba)."""
    _add(m,"pai",F_PAI);m.cielo(az+T*.12,14,.6,estrellas*(1-.97*max(dia,ocaso*.8)))
    _mez(m,"pai",T=T,dia=dia,oca=ocaso,tor=tormenta,aur=aurora,nub=nubes,hor=hor,mon=monte,mar=mar,fla=fla,sol=sol,rx=rx)
def agua(m,T,niv=520.,amp=9.,dia=1.):_add(m,"agu",F_AGUA);m.run("agu",m.hdr,T=T,niv=float(niv),amp=float(amp),dia=dia)
def galaxia(m,x,y,R,inc=.45,giro=.3,rot=0.,alfa=1.,tin=(.6,.7,1.)):_add(m,"gal",F_GAL);_mez(m,"gal",c=(x-W/2,H/2-y),R=float(R),inc=inc,giro=giro,rot=rot,alfa=alfa,tin=tin)
def ola(x,T,niv,amp):return niv+amp*(math.sin(x*.0075+T*1.1)+.45*math.sin(x*.017-T*1.7)+.2*math.sin(x*.041+T*2.6))
# ---------- objetos
def lin(x0,y0,x1,y1,A,B,a=1.):return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[col(A,a),col(B,a)])
def forma(c,P,A,B=None,a=1.,vert=True,borde=None,cerrar=True):
    if a<=.004:return
    q=skia.Path();q.moveTo(*map(float,P[0]));[q.lineTo(float(x),float(y)) for x,y in P[1:]]
    if cerrar:q.close()
    p=pin(A,a);ys=[z[1] for z in P];xs=[z[0] for z in P]
    if B:p.setShader(lin(xs[0] if vert else min(xs),min(ys),xs[0] if vert else max(xs),max(ys) if vert else min(ys),A,B,a))
    c.drawPath(q,p)
    if borde:c.drawPath(q,pin(borde,a,3))
def caja(c,x,y,w,h,r,A,B=None,a=1.):
    if a<=.004:return
    p=pin(A,a)
    if B:p.setShader(lin(x,y,x,y+h,A,B,a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r),p)
def bola(c,x,y,r,co,a=1.,glow=0):
    if a<=.004 or r<=0:return
    if glow:circ(c,x,y,r,co,a*.6,glow=glow)
    p=pin(co,a);p.setShader(skia.GradientShader.MakeRadial(skia.Point(x-r*.35,y-r*.4),r*1.5,[col(tuple(v+(255-v)*.65 for v in co),a),col(co,a),col(tuple(v*.35 for v in co),a)],[0,.45,1]));c.drawCircle(x,y,r,p)
def persona(c,x,y,e=1.,co=AM,a=1.,brazo=0.,mira=0.):
    """Figura sencilla; (x,y) son los pies."""
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);d=(34,40,66)
    for s in(-1,1):c.drawLine(s*9,-62,s*13,-4,pin(d,1,17))
    caja(c,-26,-136,52,82,20,co,tuple(v*.62 for v in co));c.drawLine(-22,-122,-36,-76,pin(tuple(v*.8 for v in co),1,13));u=brazo;c.drawLine(22,-122,lerp(36,60,u),lerp(-76,-172,u),pin(co,1,13))
    bola(c,mira*4,-164,25,(226,176,140));q=skia.Path();q.addArc(skia.Rect.MakeLTRB(-27+mira*4,-195,27+mira*4,-141),188,164);q.close();c.drawPath(q,pin((52,36,34)));[circ(c,s*9+mira*7,-160,3.2,(40,30,34)) for s in(-1,1)];c.restore()
def casa(c,x,y,e=1.,a=1.,luz=1.):
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);caja(c,-80,-100,160,100,3,(148,132,128),(86,78,88));forma(c,[(-100,-98),(0,-170),(100,-98)],(126,56,54),(80,34,42))
    for X in(-52,16):caja(c,X,-76,36,34,3,(int(60+195*luz),int(60+155*luz),int(80+50*luz)))
    caja(c,-14,-50,28,50,2,(62,42,40));c.restore()
def arbol(c,x,y,e=1.,a=1.,co=(44,106,74),mece=0.):
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e);caja(c,-9,-70,18,70,4,(96,66,48),(60,40,34))
    for i,(w,h) in enumerate(((74,-50),(60,-100),(42,-148))):forma(c,[(-w+mece*i,h),(mece*(i+1)*1.4,h-88),(w+mece*i,h)],tuple(v*(1.1+.1*i) for v in co),tuple(v*.6 for v in co))
    c.restore()
def barco(c,x,y,e=1.,a=1.,rot=0.,corte=0.,hum=0.):
    """(x,y) = línea de flotación en el centro. corte: 0 casco cerrado, 1 en corte (se ve hueco)."""
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.rotate(rot);c.scale(e,e)
    for i,(X,k) in enumerate(((-150,(210,96,76)),(-88,(92,150,200)),(-26,(230,178,92)),(36,(96,170,130)))):
        for j in range(2+(i%2)):caja(c,X,-128-j*34,58,32,3,k,tuple(v*.7 for v in k))
    caja(c,140,-206,84,110,8,(240,242,248),(176,184,204));[caja(c,150+i*24,-190,16,16,3,(60,100,150)) for i in range(3)];caja(c,166,-250,30,46,4,(210,80,64),(150,50,44))
    P=[(-300,-96),(290,-96),(248,70),(-236,70)];forma(c,P,(74,86,116),(40,46,66));forma(c,[(-262,20),(262,20),(248,70),(-236,70)],(178,62,54),(110,36,36))
    if corte>0:forma(c,[(-276,-90),(266,-90),(230,54),(-222,54)],(206,226,240),(150,186,214),corte)
    c.restore()
def agujas_lluvia(c,t,a=.4,n=260,ang=.18,y1=H):
    r=np.random.default_rng(9);X=r.random(n)*2200-100;V=1300+700*r.random(n);O=r.random(n)
    if a>.004:
        for i in range(n):y=((O[i]+t*V[i]/1250)%1)*1250-100;x=X[i]-y*ang;c.drawLine(x,y,x-34*ang,y+34,pin((170,190,230),a*(.4+.6*O[i]),1.6)) if y<y1 else None
def rayo_pts(x0,y0,x1,y1,seed,rug=.13):
    r=np.random.default_rng(seed);P=[(x0,y0),(x1,y1)];d=math.hypot(x1-x0,y1-y0)*rug
    for _ in range(7):
        N=[P[0]]
        for a,b in zip(P,P[1:]):N+=[((a[0]+b[0])/2+r.normal()*d,(a[1]+b[1])/2+r.normal()*d*.3),b]
        P=N;d*=.52
    return P
def rayo(c,x0,y0,x1,y1,w=5,seed=1,a=1.,k=1.,ramas=True,co=(130,110,255)):
    """k: fracción ya trazada (de arriba hacia abajo)."""
    if a<=.004 or k<=0:return
    P=rayo_pts(x0,y0,x1,y1,seed);n=max(2,int(len(P)*k));Q=P[:n];poli(c,Q,co,.5*a,w*5,w*7);poli(c,Q,(190,180,255),.85*a,w*1.6,w*2.4);poli(c,Q,(255,255,255),a,w)
    if ramas:
        r=np.random.default_rng(seed+5);L=math.hypot(x1-x0,y1-y0)
        for f in(.2,.35,.5,.64,.78):
            s=1 if r.random()<.5 else -1;l=L*(.42*(1-f)+.08)*(.7+.5*r.random())
            if k>f:rayo(c,*P[int(len(P)*f)],P[int(len(P)*f)][0]+s*l*.75,P[int(len(P)*f)][1]+l*.75,max(1.1,w*.4),seed+int(f*100),a*.9,min(1,(k-f)*2.6),False,co)
def signo(c,x,y,s,r=15,a=1.):
    if a<=.004:return
    co=CO if s>0 else CI;circ(c,x,y,r,co,a,glow=6);c.drawLine(x-r*.5,y,x+r*.5,y,pin((8,12,24),a,r*.26))
    if s>0:c.drawLine(x,y-r*.5,x,y+r*.5,pin((8,12,24),a,r*.26))
def nube(c,x,y,e=1.,a=1.,A=(236,240,248),B=(150,160,184)):
    if a<=.004:return
    q=skia.Path()
    for X,Y,R in((-120,0,62),(-58,-44,76),(22,-60,88),(98,-24,70),(140,8,50)):q=skia.Op(q,skia.Path().addCircle(X,Y,R),skia.PathOp.kUnion_PathOp)
    q=skia.Op(q,skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-176,-10,188,62),36,36)),skia.PathOp.kUnion_PathOp)
    c.save();c.translate(x,y);c.scale(e,e);p=pin(A,a);p.setShader(lin(0,-150,0,62,A,B,a));c.drawPath(q,p);c.restore()
def onda(c,x0,x1,y,amp,lam,fase,co,a=1.,w=5,glow=8,fin=None):
    n=int(abs(x1-x0)/5)+2;poli(c,[(x,y+amp*math.sin(2*pi*x/lam-fase)) for x in np.linspace(x0,x1,n)],co,a,w,glow)
def fila(c,items,y,t,z=46):
    """items: (texto,x,color,t0,t1)"""
    for s,x,k,a,b in items:subir(c,s,x,y,t,a,b,z=z,p="Bold",co=k)
def barra(c,x,y,w,h,k,co,a=1.):
    caja(c,x,y,w,h,h/2,(30,38,62),None,a*.8);caja(c,x,y,max(h,w*k),h,h/2,co,None,a)
def globo_texto(c,s,y,t,t0,t1,z=50,co=BL,sub=None):
    subir(c,s,960,y,t,t0,t1,z=z,p="Bold",co=co)
    if sub:subir(c,sub,960,y+z*1.05,t,t0+.4,t1,z=z*.62,p="Medium",co=(196,206,226))
def arco_iris(i,n=7):return [(255,80,70),(255,150,60),(255,220,80),(110,220,110),(80,190,255),(80,110,255),(170,90,255)][int(i*6.999/max(1,n-1))]
