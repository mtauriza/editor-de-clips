"""Genera la marca del canal. Uso (desde canal/): python marca/marca.py logo|portada [recorte.png]"""
import sys;sys.path.insert(0,".");import motor
if sys.argv[1]=="portada":motor.W,motor.H=2560,1440
from motor import *;from dibujo import *
def guardar(im,n):im.save("marca/"+n);print(n,im.size)
def elipse(c,x,y,a,b,rot,co,al,w,glow=0,ini=0,fin=360):
    c.save();c.translate(x,y);c.rotate(rot);r=skia.Rect.MakeLTRB(-a,-b,a,b)
    if glow:c.drawArc(r,ini,fin-ini,False,pin(co,al*.6,w*2,glow))
    c.drawArc(r,ini,fin-ini,False,pin(co,al,w));c.restore()
PAISAJE="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D noi;
float n(vec2 p){return texture(noi,p).r;}
float monte(float x,float s,float h,float b){return b+h*(.55*n(vec2(x*s*.35,s*.13))+.3*n(vec2(x*s*1.1,s*.37))+.10*n(vec2(x*s*3.7,s*.71)));}
void main(){vec2 p=vec2((uv.x*.5+.5)*1.7778,uv.y*.5+.5);vec3 c=vec3(0);float a=0.;
 // aurora
 for(int i=0;i<3;i++){float f=float(i);float base=.70+.07*f+.13*(n(vec2(p.x*.16+.31*f,.2+.2*f))-.5)*2.;float d=p.y-base;
  float ray=.35+1.1*n(vec2(p.x*1.6+.1*f,.5+.02*p.y));float v=smoothstep(-.012,.015,d)*exp(-max(d,0.)*9.)*ray;
  float m=smoothstep(.25,.6,p.x)*smoothstep(1.5,1.05,p.x);c+=mix(vec3(.08,.85,.45),vec3(.45,.2,.9),smoothstep(0.,.22,d))*v*m*.42;}
 // tormenta a la izquierda
 vec2 q=p*vec2(.55,.95);float nb=.55*n(q+vec2(.1,.3))+.3*n(q*2.3)+.15*n(q*5.1);
 float zona=smoothstep(.78,.12,p.x+.35*abs(p.y-.80));float cl=smoothstep(.36,.62,nb+zona*.35-.22)*smoothstep(0.,.35,zona)*smoothstep(.55,.70,p.y+.12*(nb-.5));
 float luz=exp(-length((p-vec2(.42,.66))*vec2(1.,1.3))*3.6);vec3 cc=mix(vec3(.022,.028,.055),vec3(.24,.21,.52),luz*(.35+.9*nb))+vec3(.02);
 c=mix(c,cc,cl);a=max(a,cl);c+=vec3(.30,.26,.62)*luz*.22;
 // resplandor del horizonte
 c+=vec3(.95,.42,.20)*exp(-abs(p.y-.30)*13.)*.30*smoothstep(.2,1.5,p.x)+vec3(.12,.22,.45)*exp(-abs(p.y-.30)*8.)*.35;
 // montañas
 for(int i=0;i<3;i++){float f=float(i);float h=monte(p.x+f*.77,1.+.55*f,.24-.05*f,.245-.03*f);float lado=.55+.45*smoothstep(.15,.95,abs(p.x-.89)*1.1);h=.21+(h-.21)*lado;
  float m=smoothstep(h+.0012,h-.0012,p.y)*step(.2,p.y);vec3 mc=mix(vec3(.075,.10,.19),vec3(.012,.018,.04),f*.5);
  float s=n(p*vec2(1.9,2.6)+f)-n(p*vec2(1.9,2.6)+f+vec2(.004,.006));mc+=max(s,0.)*vec3(.5,.55,.8)*.35+vec3(.2,.17,.4)*luz*.5;c=mix(c,mc,m);a=max(a,m);}
 // mar con olas
 if(p.y<.21){float z=.02/(.2115-p.y+.004);vec2 w=vec2((p.x-.89)*z*2.2,z*1.6);float k=.5*n(w*.8)+.35*n(w*vec2(1.6,3.)+.3)+.15*n(w*vec2(4.,7.));
  vec3 s=mix(vec3(.006,.022,.05),vec3(.03,.17,.27),smoothstep(.38,.66,k));s+=vec3(.75,.9,1.)*smoothstep(.60,.78,k)*.38;
  s+=vec3(.55,.45,1.)*exp(-pow((p.x-.40-.05*(k-.5))*9.,2.))*smoothstep(.45,.68,k)*.9+vec3(1.,.55,.2)*exp(-pow((p.x-1.43)*5.,2.))*smoothstep(.45,.7,k)*.75;c=s;a=1.;}
 o=vec4(c,a);}"""
def rayo(c,x0,y0,x1,y1,w,seed,ram=True):
    r=np.random.default_rng(seed);P=[(x0,y0),(x1,y1)];d=math.hypot(x1-x0,y1-y0)*.13
    for _ in range(7):
        N=[P[0]]
        for a,b in zip(P,P[1:]):N+=[((a[0]+b[0])/2+r.normal()*d,(a[1]+b[1])/2+r.normal()*d*.3),b]
        P=N;d*=.52
    poli(c,P,(130,110,255),.55,w*5,w*7);poli(c,P,(190,180,255),.9,w*1.6,w*2.4);poli(c,P,(255,255,255),1,w)
    if ram:
        for k in(.22,.38,.55,.7):
            i=int(len(P)*k);s=1 if r.random()<.5 else -1;L=(1-k)*300+60;rayo(c,*P[i],P[i][0]+s*L*.75,P[i][1]+L*.8,max(1.2,w*.4),seed+i,False)
def iconos(c,x,y,e,co=BL,a=.95):
    w=3.4;D=112*e
    for i in range(6):
        c.save();c.translate(x+(i-2.5)*D,y);c.scale(e,e);k=(AM,CI,BL,CO,VE,AM)[i]
        if i==0:q=skia.Path();[q.moveTo(8,-30) if j==0 else q.lineTo(*p) for j,p in enumerate([(8,-30),(-16,5),(-2,5),(-8,30),(16,-7),(2,-7)])];q.close();c.drawPath(q,pin(k,a))
        elif i==1:
            for s in(-13,0,13):poli(c,[(u,s+6*math.sin(u*.21)) for u in range(-30,31)],k,a,w)
        elif i==2:
            for r in(0,60,120):elipse(c,0,0,30,11,r,k,a,w-.6)
            circ(c,0,0,5.5,AM,a)
        elif i==3:
            q=skia.Path();q.moveTo(-18,24);q.lineTo(-18,-4);q.arcTo(skia.Rect.MakeLTRB(-18,-22,18,14),180,180,False);q.lineTo(18,24);p=pin(k,a,11);p.setStrokeCap(skia.Paint.kButt_Cap);c.drawPath(q,p)
            for s in(-1,1):c.drawRect(skia.Rect.MakeXYWH(s*18-5.5,15,11,10),pin(BL,a))
        elif i==4:
            q=skia.Path();q.moveTo(0,-26);q.lineTo(26,20);q.lineTo(-26,20);q.close();c.drawPath(q,pin(BL,a,w));linea(c,-42,8,-13,-1,BL,a,w-.6)
            for j,z in enumerate((CO,AM,VE,CI)):linea(c,14,-1+j*3,42,-2+j*7,z,a,w-.6)
        else:circ(c,0,0,16,k,a);elipse(c,0,0,32,9,-20,BL,a,w-.4,0,-20,200)
        c.restore()
m=Motor("ep01-agujero-negro/build")
if sys.argv[1]=="logo":
    m.cielo(210,8,.5,0.);c=m.lienzo(0);X,Y=978,846
    p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,470),640,[col((34,72,140)),col((9,16,40))]));c.drawRect(skia.Rect.MakeWH(1920,1080),p)
    # átomo que también es un sistema planetario: parte trasera, núcleo, parte delantera
    O=[(-28,CI),(28,VE)]
    for r,k in O:elipse(c,X,Y,205,66,r,k,.95,13,10,180,360)
    f=fuente(960,"ExtraBold");q=f.getPath(f.textToGlyphs("?")[0]);b=q.getBounds()
    corte=skia.Path();corte.addRect(skia.Rect.MakeLTRB(b.left()-9,b.top()-9,b.right()+9,-225));q=skia.Op(q,corte,skia.PathOp.kIntersect_PathOp);b=q.getBounds()
    k=535/b.height();mt=skia.Matrix();mt.setScale(k,k);q.transform(mt);b=q.getBounds();q.offset(942-b.centerX(),128-b.top())
    c.drawPath(q,pin((5,9,24),.8,26,10));c.drawPath(q,pin(AM,.45,blur=30));p=pin(AM);p.setShader(skia.GradientShader.MakeLinear([skia.Point(700,130),skia.Point(1200,690)],[col((255,228,165)),col((255,150,62))]));c.drawPath(q,p)
    circ(c,X,Y,84,AM,.5,glow=30);p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(X-28,Y-30),130,[col((255,250,232)),col((255,190,100)),col((240,120,50))],[0,.5,1]));c.drawCircle(X,Y,80,p)
    for r,k in O:elipse(c,X,Y,205,66,r,k,1,13,8,0,180)
    for r,t in((-28,10),(28,172)):
        t=math.radians(t);u,v=205*math.cos(t),66*math.sin(t);r=math.radians(r);circ(c,X+u*math.cos(r)-v*math.sin(r),Y+u*math.sin(r)+v*math.cos(r),25,BL,1,glow=14)
    m.sf.flushAndSubmit();guardar(Image.fromarray(m.buf[:,420:1500,:3]).resize((800,800),1),"logo.png")
else:
    p=m.x.program(vertex_shader=VS,fragment_shader=PAISAJE);m.pr["pai"]=(p,m.x.vertex_array(p,[(m.vb,"2f","p")]))
    m.bh(52,9,20,6.,fov=.42,off=(.655,.17),brillo=.6,skyk=.8,giro=-10);m.x.enable(moderngl.BLEND);m.x.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA);m.run("pai",m.hdr);m.x.disable(moderngl.BLEND)
    c=m.lienzo(.5);rayo(c,600,440,560,1105,6,12)
    p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(1280,720),720,[col((4,6,14),.70),col((4,6,14),0)]));c.drawRect(skia.Rect.MakeWH(2560,1440),p)
    f=fuente(164,"ExtraBold");a,b="Ahora ","lo sé";w=f.measureText(a);t=1280-(w+f.measureText(b))/2
    texto(c,a,t,684,164,BL,1,"ExtraBold","l");texto(c,b,t+w,684,164,AM,1,"ExtraBold","l")
    texto(c,"El cielo y la Tierra, explicados simple",1280,758,47,BL,1,"SemiBold");iconos(c,1280,826,.92);texto(c,"@ahoralose_ciencia",1280,904,32,CI,1,"SemiBold")
    m.sf.flushAndSubmit();im=Image.fromarray(m.buf[...,:3]);guardar(im,"portada.png");im.crop((507,508,2053,931)).save(sys.argv[2])
