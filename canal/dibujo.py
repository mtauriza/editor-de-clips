"""Utilidades vectoriales: texto, flechas, relojes, astronauta, etc."""
import skia,math,numpy as np
from motor import W,H
BL,AM,CI,CO,GR,VE=(242,244,250),(255,184,92),(111,211,255),(255,112,96),(150,162,186),(128,232,176)
FD="/usr/share/fonts/opentype/montserrat/Montserrat-%s.otf";_tf={}
def fuente(z,p="SemiBold"):
    if p not in _tf:_tf[p]=skia.Typeface.MakeFromFile(FD%p)
    f=skia.Font(_tf[p],z);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);return f
def col(c,a=1.):return skia.Color(*[int(max(0,min(255,v))) for v in c],int(255*max(0,min(1,a))))
def pin(c,a=1.,w=0,blur=0,dash=None):
    p=skia.Paint(AntiAlias=True,Color=col(c,a))
    if w:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if dash:p.setPathEffect(skia.DashPathEffect.Make(list(dash),0))
    return p
def sm(t,a,b):
    if b<=a:return float(t>=a)
    x=max(0,min(1,(t-a)/(b-a)));return x*x*x*(x*(6*x-15)+10)
def ap(t,a,b=1e9,d=.6):return sm(t,a,a+d)*(1-sm(t,b-d,b))
def lerp(a,b,x):return a+(b-a)*x
def texto(c,s,x,y,z=44,co=BL,a=1.,p="SemiBold",al="c",sombra=True):
    if a<=.004:return 0
    f=fuente(z,p);w=f.measureText(s);x-=w/2 if al=="c" else w if al=="r" else 0
    if sombra:c.drawString(s,x,y,f,pin((0,0,0),a*.85,blur=z*.22+3))
    c.drawString(s,x,y,f,pin(co,a));return w
def subir(c,s,x,y,t,t0,t1=1e9,**k):
    a=ap(t,t0,t1);texto(c,s,x,y+26*(1-sm(t,t0,t0+.7)),a=a*k.pop("a",1),**k)
def linea(c,x0,y0,x1,y1,co=BL,a=1.,w=3,glow=0,dash=None):
    if a<=.004:return
    if glow:c.drawLine(x0,y0,x1,y1,pin(co,a*.6,w*2.2,glow))
    c.drawLine(x0,y0,x1,y1,pin(co,a,w,dash=dash))
def poli(c,P,co=BL,a=1.,w=3,glow=0,dash=None):
    if a<=.004 or len(P)<2:return
    q=skia.Path();q.moveTo(*map(float,P[0]));[q.lineTo(float(x),float(y)) for x,y in P[1:]]
    if glow:c.drawPath(q,pin(co,a*.6,w*2.4,glow))
    c.drawPath(q,pin(co,a,w,dash=dash))
def flecha(c,x0,y0,x1,y1,co=AM,a=1.,w=7,glow=10):
    L=math.hypot(x1-x0,y1-y0)
    if a<=.004 or L<4:return
    ux,uy=(x1-x0)/L,(y1-y0)/L;h=min(w*3.6,L*.7);bx,by=x1-ux*h,y1-uy*h
    q=skia.Path();q.moveTo(x1,y1);q.lineTo(bx-uy*h*.55,by+ux*h*.55);q.lineTo(bx+uy*h*.55,by-ux*h*.55);q.close()
    if glow:c.drawLine(x0,y0,bx,by,pin(co,a*.5,w*1.8,glow));c.drawPath(q,pin(co,a*.5,blur=glow))
    p=pin(co,a,w);p.setStrokeCap(skia.Paint.kButt_Cap);c.drawLine(x0,y0,bx+ux*2,by+uy*2,p);c.drawPath(q,pin(co,a))
def circ(c,x,y,r,co=BL,a=1.,w=0,glow=0,dash=None):
    if a<=.004 or r<=0:return
    if glow:c.drawCircle(x,y,r,pin(co,a*.7,w*2.4 if w else 0,glow))
    c.drawCircle(x,y,r,pin(co,a,w,dash=dash))
def etiqueta(c,s,px,py,tx,ty,t,t0,t1=1e9,co=CI,z=36,sub=None):
    a=ap(t,t0,t1)
    if a<=.004:return
    k=sm(t,t0,t0+.7);d=1 if tx>px else -1
    circ(c,px,py,7,co,a,glow=8);poli(c,[(px,py),(lerp(px,tx,k),lerp(py,ty,k)),(lerp(px,tx,k)+d*46*k,lerp(py,ty,k))],co,a,2.5)
    al="l" if d>0 else "r";texto(c,s,tx+d*62,ty+z*.34,z,BL,a*sm(t,t0+.35,t0+.9),"Bold",al)
    if sub:texto(c,sub,tx+d*62,ty+z*.34+38,26,GR,a*sm(t,t0+.5,t0+1.1),"Medium",al)
def panel(c,x,y,w,h,a=1.,co=(9,14,28),op=.78,borde=(70,90,130)):
    if a<=.004:return
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),26,26);c.drawRRect(r,pin(co,a*op));c.drawRRect(r,pin(borde,a*.55,2))
PARTE=[None,False]
def capitulo(c,n,s,t):
    n=PARTE[0] or n;PARTE[1]=True
    a=ap(t,.4,4.6,.7)
    if a<=.004:return
    k=sm(t,.4,1.2);c.drawRect(skia.Rect.MakeXYWH(96,934,6,78*k),pin(AM,a));texto(c,"PARTE %d"%n,126,958,24,AM,a,"Bold","l");texto(c,s,126,1008,46,BL,a,"Bold","l")
def velo(c,a,co=(3,5,12)):
    if a>.004:c.drawRect(skia.Rect.MakeWH(W,H),pin(co,a))
def reloj(c,x,y,r,seg,co=CI,a=1.):
    if a<=.004:return
    circ(c,x,y,r,(8,13,26),a*.94);circ(c,x,y,r,co,a,5,glow=9)
    for i in range(12):
        q=i*math.pi/6;l=.80 if i%3 else .72;c.drawLine(x+math.sin(q)*r*l,y-math.cos(q)*r*l,x+math.sin(q)*r*.88,y-math.cos(q)*r*.88,pin(BL,a*.8,3 if i%3 else 5))
    m=seg/60*2*math.pi/5;q=seg/60*2*math.pi*4
    c.drawLine(x,y,x+math.sin(m)*r*.45,y-math.cos(m)*r*.45,pin(BL,a,8));c.drawLine(x-math.sin(q)*r*.14,y+math.cos(q)*r*.14,x+math.sin(q)*r*.68,y-math.cos(q)*r*.68,pin(co,a,5));circ(c,x,y,8,co,a)
def astronauta(c,x,y,e=1.,est=1.,rot=0.,a=1.,saludo=0.,tinte=None,pies=1.):
    """Centro en el torso, pies hacia +y. est = estiramiento vertical."""
    if a<=.004:return
    lay=pin(BL,a)
    if tinte is not None:
        k,br=tinte;lay.setColorFilter(skia.ColorFilters.Matrix([br,0,0,0,0, 0,br*(1-k),0,0,0, 0,0,br*(1-k)**1.6,0,0, 0,0,0,1,0]))
    c.save();c.translate(x,y);c.rotate(rot);an=1/math.sqrt(est);c.scale(e*an,e*est);c.saveLayer(None,lay)
    def g(x0,y0,x1,y1,A,B):return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[col(A),col(B)])
    LU,SO=(240,244,252),(128,142,172)
    def rr(X,Y,w,h,r,A=LU,B=SO):
        p=pin(BL);p.setShader(g(X,Y,X+w,Y+h*.35,A,B));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X,Y,w,h),r,r),p)
    def miembro(P,w):
        q=skia.Path();q.moveTo(*P[0]);q.quadTo(*P[1],*P[2]) if len(P)==3 else q.lineTo(*P[1])
        c.drawPath(q,pin((84,96,124),1,w+3));p=pin(BL,1,w);p.setShader(g(-60,0,60,20,LU,SO));c.drawPath(q,p)
    rr(-50,-58,100,104,22,(150,160,186),(70,80,106))
    miembro([(-17,44),(-25,86),(-23,124)],29);miembro([(17,44),(27,86),(25,124)],29)
    for s in(-1,1):rr(s*24-19,122,38,24,10,(255,190,110),(190,110,50))
    miembro([(-38,-34),(-74,-8),(-70,34)],25);circ(c,-70,40,14,(255,184,92))
    sx,sy=lerp(72,84,saludo),lerp(34,-98,saludo);miembro([(38,-34),(lerp(76,86,saludo),lerp(-8,-34,saludo)),(sx,sy)],25);circ(c,sx,sy+lerp(6,-6,saludo),14,(255,184,92))
    rr(-40,-52,80,104,28);rr(-22,-16,44,32,7,(44,58,90),(26,36,60));circ(c,-10,-4,5,CO);circ(c,4,-4,5,VE);c.drawRect(skia.Rect.MakeXYWH(-14,5,28,4),pin(CI))
    c.drawRect(skia.Rect.MakeXYWH(-39,30,78,7),pin(AM))
    circ(c,0,-88,43,(108,120,150));p=pin(BL);p.setShader(g(-40,-120,40,-60,(255,255,255),(150,162,190)));c.drawCircle(0,-88,40,p)
    p=pin(BL);p.setShader(g(-26,-112,26,-66,(70,120,190),(8,14,34)));c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-29,-112,58,46),22,22),p)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-29,-112,58,46),22,22),pin(AM,.9,3));c.drawArc(skia.Rect.MakeXYWH(-22,-106,30,26),190,70,False,pin(BL,.8,4))
    c.restore();c.restore()
def nave(c,x,y,e=1.,a=1.,t=0.):
    if a<=.004:return
    c.saveLayer(None,pin(BL,a));c.translate(x,y);c.scale(e,e)
    for s in(-1,1):
        p=pin(BL);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,s*40),skia.Point(0,s*150)],[col((60,96,170)),col((24,40,84))]))
        c.drawRect(skia.Rect.MakeXYWH(-34,40 if s>0 else -150,68,110),p)
        for i in range(1,5):c.drawLine(-34,s*(40+22*i),34,s*(40+22*i),pin(CI,.45,2))
        c.drawLine(0,s*20,0,s*42,pin(GR,1,8))
    p=pin(BL);p.setShader(skia.GradientShader.MakeLinear([skia.Point(0,-32),skia.Point(0,32)],[col((246,248,252)),col((104,116,146))]))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-112,-32,190,64),26,26),p);q=skia.Path();q.moveTo(70,-30);q.quadTo(128,-18,134,0);q.quadTo(128,18,70,30);q.close();c.drawPath(q,p)
    for i in range(3):circ(c,-62+i*42,-3,12,(255,214,140),glow=6)
    c.drawRect(skia.Rect.MakeXYWH(-126,-18,16,36),pin((90,100,124)));fl=30+9*math.sin(t*23)
    q=skia.Path();q.moveTo(-126,-12);q.lineTo(-126-fl,0);q.lineTo(-126,12);q.close();c.drawPath(q,pin(CI,.8,blur=6));c.restore()
def pez(c,x,y,e,t,co=AM,a=1.,rot=180):
    if a<=.004:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(e,e);w=math.sin(t*11)*7
    q=skia.Path();q.moveTo(46,0);q.cubicTo(24,-26,-14,-22,-36,w*.3);q.lineTo(-64,-20+w);q.lineTo(-56,w);q.lineTo(-64,20+w);q.lineTo(-36,w*.3);q.cubicTo(-14,22,24,26,46,0);q.close()
    c.drawPath(q,pin(co,a*.8,blur=14));p=pin(co,a);p.setShader(skia.GradientShader.MakeLinear([skia.Point(46,0),skia.Point(-60,0)],[col((255,246,220),a),col(co,a)]));c.drawPath(q,p);circ(c,26,-6,4,(20,20,30),a);c.restore()
