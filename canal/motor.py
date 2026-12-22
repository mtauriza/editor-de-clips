"""Motor gráfico: fondos GLSL (OpenGL por software o GPU) + capa vectorial Skia."""
import os,numpy as np,moderngl,skia,math
from PIL import Image
W,H=1920,1080
GW,GH=(1920,1080) if os.environ.get('FONDO_COMPLETO') else (1280,720)  # resolución de los fondos; la capa vectorial siempre va a 1080p
AQUI=os.path.dirname(os.path.abspath(__file__))
VS="#version 330\nin vec2 p;out vec2 uv;void main(){uv=p;gl_Position=vec4(p,0,1);}"
SKY="""
uniform sampler2D sky;
vec3 cielo(vec3 d){vec2 q=vec2(atan(d.z,d.x)/6.2831853+.5,asin(clamp(d.y,-1.,1.))/3.14159265+.5);return textureLod(sky,q,0.).rgb;}
"""
F_BH="#version 330\nin vec2 uv;out vec4 o;"+SKY+"""
uniform sampler2D lut,esc,noi;uniform float D,amax,fov,T,disco,brillo,nphi,phimax,rout,skyk;uniform vec2 off;uniform mat3 cam;uniform vec3 cpos;uniform int AA;
vec3 rampa(float x){vec3 a=vec3(.55,.06,.01),b=vec3(1.,.36,.07),c=vec3(1.,.74,.38),d=vec3(1.,.95,.88);
 return x<.35?mix(a,b,x/.35):x<.75?mix(b,c,(x-.35)/.4):mix(c,d,clamp((x-.75)/.6,0.,1.));}
float gas(float r,float th,float t){float w=.9*pow(3./r,1.5)*3.;float s=0.,per=14.;
 for(int k=0;k<2;k++){float f=fract(t/per+.5*float(k));float a=th-w*(f-.5)*per*.35-t*.12;float wt=1.-abs(2.*f-1.);
  vec2 q=vec2(a/6.2831853,r*.11+.37*float(k));
  s+=wt*(.6*textureLod(noi,q*vec2(1.,1.6),0.).r+.4*textureLod(noi,q*vec2(3.,5.),0.).g);}return s;}
vec4 shade(vec2 p){
 vec2 s=(p-off)*vec2(1.7777778,1.)*fov;vec3 rd=normalize(cam*vec3(s,1.));vec3 e1=normalize(cpos);
 float ca=dot(rd,-e1);float al=acos(clamp(ca,-1.,1.));vec3 e2=rd+ca*e1;float l=length(e2);e2=l>1e-6?e2/l:cam[0];
 float ax=clamp(al/amax,0.,1.);vec3 col=vec3(0);float tr=1.;
 float b=D*sin(al)/sqrt(1.-1./D);float Lz=b*dot(cross(e2,e1),vec3(0,1,0));
 if(disco>.001){float p0=atan(-e1.y,e2.y);if(p0<0.)p0+=3.14159265;
  for(int k=0;k<3;k++){float ph=p0+3.14159265*float(k);if(ph>phimax)break;
   float u=textureLod(lut,vec2(ax,(ph/phimax*(nphi-1.)+.5)/nphi),0.).r;if(u>.99||u<.02)continue;float r=1./u;
   if(r<2.9||r>rout)continue;vec3 x=r*(cos(ph)*e1+sin(ph)*e2);
   float g=sqrt(1.-1.5/r)/(1.-sqrt(.5/(r*r*r))*Lz);
   float n=gas(r,atan(x.z,x.x),T);float edge=smoothstep(2.9,3.5,r)*(1.-smoothstep(rout*.5,rout,r));
   float dens=edge*(.25+1.5*smoothstep(.25,.8,n));
   float temp=pow(3.6/r,.8)*g;vec3 c=rampa(temp*.95+.25*(n-.5))*pow(g,2.6)*(.35+2.6*pow(3.4/r,1.5))*brillo;
   float a=clamp(dens*1.05,0.,.97)*disco;col+=tr*c*a*(.45+1.1*n);tr*=1.-a;}}
 float pe=textureLod(esc,vec2(ax,.5),0.).r;
 if(pe>0.)col+=tr*skyk*cielo(cos(pe)*e1+sin(pe)*e2);
 return vec4(col,1);}
void main(){vec4 c=vec4(0);vec2 h=vec2(1./1920.,1./1080.)*.5;
 if(AA==1)c=shade(uv);else{c+=shade(uv+h*vec2(-1,-.4));c+=shade(uv+h*vec2(.4,-1));c+=shade(uv+h*vec2(1,.4));c+=shade(uv+h*vec2(-.4,1));c*=.25;}o=c;}"""
F_SKY="#version 330\nin vec2 uv;out vec4 o;"+SKY+"uniform mat3 cam;uniform float fov,skyk;void main(){o=vec4(skyk*cielo(normalize(cam*vec3(uv*vec2(1.7777778,1.)*fov,1.))),1);}"
F_SPH="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D tex,noc,noi,lun;uniform float luzb;uniform vec2 c;uniform float R,T,rot,tilt,alfa,luz;uniform int modo;uniform vec3 L,A,B;
void main(){vec2 p=(uv*vec2(960,540)-c)/R;float d=length(p);float px=1.9/R;
 if(modo==1){float n0=texture(noi,vec2(atan(p.y,p.x)/6.283*2.+T*.004,.15*d-T*.01)).r;float e=max(d,1.);float g=exp(-(e-1.)*4.5)*.9+.22/(e*e)*(.6+.8*n0);
  vec3 h=vec3(1.,.45,.1)*g*smoothstep(3.6,1.2,d);
  if(d<1.){float z=sqrt(1.-d*d);vec2 q=vec2(atan(p.x,z)/6.283+rot,asin(p.y)/3.1416);
   float n=.5*textureLod(noi,q*4.+T*.004,0.).r+.5*textureLod(noi,q*9.-T*.006,0.).g;vec3 k=mix(vec3(1.,.28,.03),vec3(1.,.85,.5),smoothstep(.3,.75,n));
   h=mix(h,k*(.35+.65*z)*1.15,smoothstep(1.,1.-px,d));}
  o=vec4(h*luz*alfa,(d<1.?alfa:0.));return;}
 if(d>1.35){discard;}
 vec3 atm=modo==0?vec3(.25,.55,1.):A*.4;vec3 l=normalize(L);
 float ld=dot(normalize(vec3(p,.25)),l);vec3 ha=(modo==3?0.:1.)*atm*exp(-(d-1.)*22.)*smoothstep(-.35,.7,ld)*(modo==0?.9:.15)*step(1.,d);
 float m=smoothstep(1.+px,1.-px,d);vec3 col=ha;
 if(d<1.+px){float z=sqrt(max(0.,1.-d*d));vec3 n=vec3(p,z);float ct=cos(tilt),st=sin(tilt);vec3 k=vec3(n.x,ct*n.y+st*n.z,ct*n.z-st*n.y);
  float lon=atan(k.x,k.z)/6.2831853+rot,lat=asin(clamp(k.y,-1.,1.))/3.14159265;float di=dot(n,l),day=smoothstep(-.08,.3,di);vec3 s;
  if(modo==0){vec2 q=vec2(lon,lat+.5);vec3 e=pow(textureLod(tex,q,0.).rgb,vec3(2.0))*1.9;vec3 nq=textureLod(noc,q,0.).rgb;vec3 ng=vec3(1.5)*smoothstep(.25,.9,min(nq.r,nq.g));
   float cl=smoothstep(.52,.78,.65*textureLod(noi,vec2(lon*2.+T*.0006,lat*1.6),0.).r+.35*textureLod(noi,vec2(lon*6.,lat*5.),0.).g);
   e=mix(e,vec3(.95),cl*.75);float sp=pow(max(0.,dot(reflect(-l,n),vec3(0,0,1))),24.)*.10*(1.-cl);
   s=e*max(di,0.)*1.25*day+sp+ng*(1.-day)*(1.-cl*.7)*vec3(1.,.75,.45);s+=atm*pow(1.-z,2.6)*day*.95;}
  else if(modo==3){vec3 e=pow(textureLod(lun,vec2(lon+.5,lat+.5),0.).rgb,vec3(1.7));s=e*(max(di,0.)*1.35+luzb)*mix(vec3(1),A,.0)+vec3(0);}
  else{float bn=textureLod(noi,vec2(lon*.7,lat*2.),0.).r;float ba=.5+.5*sin(lat*42.+bn*5.);s=mix(A,B,mix(bn,ba,.55))*(max(di,0.)*1.1+.015)+A*pow(1.-z,3.)*day*.25;}
  col=mix(col,s,m);}
 o=vec4(col*luz*alfa,m*alfa);}"""
F_RIO="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D noi;uniform float T,oscuro;
float vel(float x){return .035+.34*pow(clamp(x,0.,1.),2.6);}
void main(){vec2 p=vec2(uv.x*.5+.5,uv.y*.5+.5);float ed=.055*(texture(noi,vec2(p.x*.9,.2)).r-.5);
 float ba=.13+ed,bb=.87+.055*(texture(noi,vec2(p.x*.9,.7)).r-.5);float edge=.90+.03*(texture(noi,vec2(p.y*.7,.4)).r-.5);
 float v=vel(p.x/.9);float s=0.,fo=0.;
 for(int k=0;k<2;k++){float f=fract(T/2.4+.5*float(k));float wt=1.-abs(2.*f-1.);vec2 q=vec2(p.x-v*(f-.5)*2.4,p.y);
  float st=mix(1.6,.55,p.x);vec2 a=q*vec2(st,3.2)+.41*float(k);s+=wt*(.55*texture(noi,a).r+.45*texture(noi,a*2.7).g);
  fo+=wt*texture(noi,q*vec2(1.1,9.)+.2*float(k)).g;}
 vec3 deep=vec3(.010,.055,.10),mid=vec3(.02,.21,.31),hi=vec3(.42,.80,.88);
 vec3 c=mix(deep,mid,smoothstep(.3,.65,s));c+=hi*smoothstep(.62,.85,s)*.35;
 c+=vec3(.75,.93,1.)*smoothstep(.60-.12*p.x,.86,fo)*smoothstep(.45,.92,p.x)*.75;
 float fall=smoothstep(edge-.012,edge+.004,p.x);float dr=(p.x-edge)/.1;
 float st2=texture(noi,vec2(p.x*.6-T*.5,p.y*11.)).r;vec3 cas=vec3(.7,.9,1.)*st2*exp(-max(dr,0.)*2.6)*.9;c=mix(c,cas,fall);
 float sh=smoothstep(ba-.004,ba+.05,p.y)*smoothstep(bb+.004,bb-.05,p.y);c*=.35+.65*sh;
 float rk=texture(noi,p*vec2(3.2,1.8)).r,rk2=texture(noi,p*vec2(3.2,1.8)+vec2(.004,-.006)).r;
 vec3 land=mix(vec3(.012,.020,.026),vec3(.05,.075,.072),rk)+vec3(.35)*max(0.,rk-rk2)*.7;
 float isl=max(smoothstep(ba+.003,ba-.003,p.y),smoothstep(bb-.003,bb+.003,p.y));
 float foam=exp(-abs(p.y-ba)*150.)+exp(-abs(p.y-bb)*150.);c+=vec3(.5,.75,.8)*foam*(1.-isl)*fo*.8;
 c=mix(c,land*(1.-fall*.8),isl);c*=1.-.45*pow(length(uv*vec2(.8,.8)),2.5);o=vec4(c*(1.-oscuro),1);}"""
F_BRI="#version 330\nin vec2 uv;out vec4 o;uniform sampler2D a;void main(){vec3 c=texture(a,uv*.5+.5).rgb;float m=max(c.r,max(c.g,c.b));o=vec4(min(c,vec3(6.))*smoothstep(.55,1.5,m),1);}"
F_BLU="#version 330\nin vec2 uv;out vec4 o;uniform sampler2D a;uniform vec2 d;void main(){vec2 q=uv*.5+.5;vec3 c=vec3(0);float w=0.;for(int i=-8;i<=8;i++){float g=exp(-float(i*i)/28.);c+=g*texture(a,q+d*float(i)).rgb;w+=g;}o=vec4(c/w,1);}"
F_POST="""#version 330
in vec2 uv;out vec4 o;uniform sampler2D a,b1,b2;uniform float bloom,expo,seed;
void main(){vec2 q=uv*.5+.5;vec3 c=texture(a,q).rgb+bloom*(.55*texture(b1,q).rgb+.75*texture(b2,q).rgb);c*=expo;
 c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);c=pow(clamp(c,0.,1.),vec3(1./2.2));
 float n=fract(sin(dot(gl_FragCoord.xy+seed,vec2(12.9898,78.233)))*43758.5453);o=vec4(c+(n-.5)/160.,1);}"""

def ruido(n,beta,seed):
    r=np.random.default_rng(seed);f=np.fft.fft2(r.normal(size=(n,n)));k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n));k[0,0]=1
    f*=k**-beta*(k>1.5);x=np.fft.ifft2(f).real;return np.clip(.5+x/x.std()*.17,0,1).astype("f4")
def hacer_cielo():
    w,h=4096,2048;r=np.random.default_rng(7);im=np.zeros((h,w,3),"f4")
    y=(np.arange(h)+.5)/h*np.pi-np.pi/2;x=(np.arange(w)+.5)/w*2*np.pi;n1=np.tile(ruido(1024,1.5,1),(2,4));n2=np.tile(ruido(1024,1.25,2),(2,4))
    band=np.exp(-((y[:,None]-.45*np.sin(x)[None,:])/.27)**2);dust=np.clip((n1-.42)*3,0,1)
    neb=band*(.25+n2)*(1-.75*dust)
    im+=neb[...,None]*np.array([.060,.050,.072],"f4")+((band*dust*n2)[...,None]*np.array([.05,.018,.022],"f4"))
    im+=(np.clip(n1-.5,0,1)*.03)[...,None]*np.array([.2,.4,1.],"f4")
    N=26000;d=r.normal(size=(N,3));ex=int(N*.55);d[:ex,1]=.45*np.sin(np.arctan2(d[:ex,2],d[:ex,0])+np.pi)*np.hypot(d[:ex,0],d[:ex,2])+r.normal(size=ex)*.22
    d/=np.linalg.norm(d,axis=1)[:,None];px=(np.arctan2(d[:,2],d[:,0])/2/np.pi+.5)*w;py=(np.arcsin(d[:,1])/np.pi+.5)*h
    m=.075*r.pareto(1.6,N)+.035;m=np.minimum(m,5);tc=r.random(N)
    for i in range(N):
        s=.62+.22*min(m[i],3);cl=max(.12,math.cos(math.asin(d[i,1])));rx=int(3*s/cl)+2;ry=int(3*s)+2
        X=np.arange(int(px[i])-rx,int(px[i])+rx+1);Y=np.arange(max(0,int(py[i])-ry),min(h,int(py[i])+ry+1))
        g=np.exp(-((X+.5-px[i])*cl)**2/2/s**2)[None,:]*np.exp(-(Y+.5-py[i])**2/2/s**2)[:,None]
        c=np.array([1,.78,.6]) if tc[i]<.3 else np.array([.7,.82,1.]) if tc[i]>.65 else np.ones(3)
        im[Y[:,None],X[None,:]%w]+=(m[i]*g[...,None]*c).astype("f4")
    return im
def mirar(pos,obj=(0,0,0),arriba=(0,1,0)):
    f=np.array(obj,"f8")-pos;f/=np.linalg.norm(f);r=np.cross(f,arriba);r/=np.linalg.norm(r);return np.stack([r,np.cross(r,f),f])

class Motor:
    def __init__(s,cache):
        s.x=x=moderngl.create_standalone_context(backend="egl");s.vb=x.buffer(np.array([-1,-1,3,-1,-1,3],"f4").tobytes());s.pr={}
        for n,f in dict(bh=F_BH,sky=F_SKY,sph=F_SPH,rio=F_RIO,bri=F_BRI,blu=F_BLU,post=F_POST).items():
            p=x.program(vertex_shader=VS,fragment_shader=f);s.pr[n]=(p,x.vertex_array(p,[(s.vb,"2f","p")]))
        ft=lambda w,h,t="f2":x.framebuffer([x.texture((w,h),4,dtype=t)])
        s.hdr=ft(GW,GH);s.b=[ft(W//4,H//4),ft(W//4,H//4),ft(W//16,H//16),ft(W//16,H//16)];s.out=x.framebuffer([x.texture((GW,GH),4)])
        for f in s.b:f.color_attachments[0].repeat_x=f.color_attachments[0].repeat_y=False
        c=cache+"/cielo.npy"
        if not os.path.exists(c):np.save(c+f".{os.getpid()}.npy",hacer_cielo());os.replace(c+f".{os.getpid()}.npy",c)
        k=np.load(c);s.t={};s.t["sky"]=x.texture((4096,2048),3,k.astype("f2").tobytes(),dtype="f2")
        n=np.dstack([ruido(1024,1.45,3),ruido(1024,1.2,4)]);s.t["noi"]=x.texture((1024,1024),2,n.astype("f2").tobytes(),dtype="f2")
        for n,f in (("tex","earth-blue-marble.jpg"),("noc","earth-night.jpg"),("lun","luna.jpg")):
            im=Image.open(AQUI+"/assets/"+f).convert("RGB").transpose(Image.FLIP_TOP_BOTTOM);s.t[n]=x.texture(im.size,3,im.tobytes())
        s.NA,s.NP,s.PM=2048,944,3*np.pi;s.t["lut"]=x.texture((s.NA,s.NP),1,dtype="f4");s.t["esc"]=x.texture((s.NA,1),1,dtype="f4")
        for k in("lut","esc"):s.t[k].repeat_x=s.t[k].repeat_y=False
        s.t["esc"].filter=(moderngl.NEAREST,moderngl.NEAREST)
        s.t["sky"].repeat_y=False;s.Dk=None;s.buf=np.zeros((H,W,4),"u1");s.n=0
    def run(s,n,fbo,tex={},**u):
        p,va=s.pr[n];fbo.use();i=0
        for k in p:
            if k in s.t or k in tex:(tex.get(k) or s.t[k]).use(i);p[k].value=i;i+=1
            elif k in u:
                v=u[k];p[k].value=tuple(np.asarray(v,"f8").ravel()) if isinstance(v,(tuple,list,np.ndarray)) else v
        va.render(vertices=3)
    def lut(s,D,amax):
        if s.Dk==(D,amax):return
        s.Dk=(D,amax);al=np.maximum((np.arange(s.NA)+.5)/s.NA*amax,1e-5);u=np.full(s.NA,1/D);v=u/np.tan(al)*math.sqrt(1-1/D)
        h=s.PM/(s.NP-1);out=np.empty((s.NP,s.NA),"f4");ex=np.full(s.NA,-1.);viv=np.ones(s.NA,bool);f=lambda q:1.5*q*q-q
        for i in range(s.NP):
            out[i]=u;v1=v+.5*h*f(u);n=u+h*v1;v2=v1+.5*h*f(n)
            e=viv&(n<=0);ex[e]=(i+u[e]/(u[e]-n[e]))*h;c=viv&(n>=1);viv&=~(e|c);u=np.where(viv,n,np.where(e,0,np.where(c,2,u)));v=np.where(viv,v2,0)
        s.t["lut"].write(out.tobytes());s.t["esc"].write(ex.astype("f4").tobytes())
    def bh(s,D,el,az,T,fov=.42,off=(0,0),disco=1.,brillo=.62,rout=13.,skyk=1.,AA=4,giro=0.):
        el,az,g=map(math.radians,(el,az,giro));pos=D*np.array([math.cos(el)*math.cos(az),math.sin(el),math.cos(el)*math.sin(az)])
        m=mirar(pos);r,u,f=m;m=np.stack([r*math.cos(g)+u*math.sin(g),u*math.cos(g)-r*math.sin(g),f])
        amax=math.atan(fov*math.hypot((1+abs(off[0]))*16/9,1+abs(off[1])))*1.01;s.lut(round(D,4),amax)
        s.run("bh",s.hdr,D=D,amax=amax,fov=fov,T=T,disco=disco,brillo=brillo,nphi=float(s.NP),phimax=s.PM,rout=rout,skyk=skyk,off=off,cam=m,cpos=pos,AA=AA)
    def cielo(s,az=0,el=10,fov=.6,k=1.):
        a,e=math.radians(az),math.radians(el);s.run("sky",s.hdr,cam=mirar(np.array([math.cos(e)*math.cos(a),math.sin(e),math.cos(e)*math.sin(a)])),fov=fov,skyk=k)
    def esfera(s,x,y,R,modo=0,rot=0.,tilt=.35,T=0.,L=(-.7,.35,.55),A=(1,1,1),B=(1,1,1),alfa=1.,luz=1.,base=.012):
        s.x.enable(moderngl.BLEND);s.x.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA)
        s.run("sph",s.hdr,c=(x-W/2,H/2-y),R=float(R),modo=modo,rot=rot,tilt=tilt,T=T,L=L,A=A,B=B,alfa=alfa,luz=luz,luzb=base);s.x.disable(moderngl.BLEND)
    def rio(s,T,oscuro=0.):s.run("rio",s.hdr,T=T,oscuro=oscuro)
    def lienzo(s,bloom=.5,expo=1.):
        a=lambda f:f.color_attachments[0];b=s.b
        s.run("bri",b[0],{"a":a(s.hdr)});s.run("blu",b[1],{"a":a(b[0])},d=(4/W,0.));s.run("blu",b[0],{"a":a(b[1])},d=(0.,4/H))
        s.run("blu",b[2],{"a":a(b[0])},d=(16/W,0.));s.run("blu",b[3],{"a":a(b[2])},d=(0.,16/H))
        s.n+=1;s.run("post",s.out,{"a":a(s.hdr),"b1":a(b[0]),"b2":a(b[3])},bloom=bloom,expo=expo,seed=float(s.n%64))
        g=np.frombuffer(s.out.read(components=4),"u1").reshape(GH,GW,4);k=skia.Image.frombytes(g.tobytes(),(GW,GH),skia.kRGBA_8888_ColorType,skia.kOpaque_AlphaType)
        s.sf=skia.Surface(s.buf,colorType=skia.kRGBA_8888_ColorType);c=s.sf.getCanvas();c.save();c.translate(0,H);c.scale(W/GW,-H/GH)
        c.drawImage(k,0,0,skia.SamplingOptions(skia.FilterMode.kLinear));c.restore();return c
