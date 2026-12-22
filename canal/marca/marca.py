"""Genera la marca del canal. Uso (desde canal/): python marca/marca.py logo|portada"""
import sys;sys.path.insert(0,".");import motor
if sys.argv[1]=="portada":motor.W,motor.H=2560,1440
from motor import *;from dibujo import *
m=Motor("ep01-agujero-negro/build")
def guardar(im,n):im.save("marca/"+n);print(n,im.size)
if sys.argv[1]=="logo":
    m.cielo(210,8,.5,.55);X,Y,R=978,846,118;m.esfera(X,Y,R,0,rot=.33,T=3,L=(-.6,.45,.75),luz=1.15);c=m.lienzo(.35)
    img=m.sf.makeImageSnapshot().makeSubset(skia.IRect.MakeXYWH(X-150,Y-150,300,300))
    p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(960,480),620,[col((26,52,104),.75),col((5,8,20),.55)]));c.drawRect(skia.Rect.MakeWH(1920,1080),p)
    f=fuente(960,"ExtraBold");q=f.getPath(f.textToGlyphs("?")[0]);b=q.getBounds()
    # solo el gancho del signo: el punto lo reemplaza la Tierra
    corte=skia.Path();corte.addRect(skia.Rect.MakeLTRB(b.left()-9,b.top()-9,b.right()+9,-225));q=skia.Op(q,corte,skia.PathOp.kIntersect_PathOp);b=q.getBounds()
    k=560/b.height();mt=skia.Matrix();mt.setScale(k,k);q.transform(mt);b=q.getBounds();q.offset(938-b.centerX(),132-b.top())
    c.drawPath(q,pin(AM,.55,blur=34));p=pin(AM);p.setShader(skia.GradientShader.MakeLinear([skia.Point(700,130),skia.Point(1200,690)],[col((255,226,160)),col((255,150,62))]));c.drawPath(q,p)
    cl=skia.Path();cl.addCircle(X,Y,R+22);c.save();c.clipPath(cl,True);c.drawImage(img,X-150,Y-150);c.restore()
    m.sf.flushAndSubmit();guardar(Image.fromarray(m.buf[:,420:1500,:3]).resize((800,800),1),"logo.png")
else:
    m.bh(27,8,20,6.,fov=.42,off=(.80,.10),brillo=.6,skyk=.85)
    x,y,R=330,1130,560;m.esfera(1280+(x-1280)*.75,720+(y-720)*.75,R*.75,0,rot=.32,T=3,L=(.55,.6,.5));c=m.lienzo(.5)
    p=pin(BL);p.setShader(skia.GradientShader.MakeRadial(skia.Point(1280,720),760,[col((4,6,14),.72),col((4,6,14),0)]));c.drawRect(skia.Rect.MakeWH(2560,1440),p)
    f=fuente(178,"ExtraBold");a,b="Ahora ","lo sé";w=f.measureText(a);t=1280-(w+f.measureText(b))/2
    texto(c,a,t,738,178,BL,1,"ExtraBold","l");texto(c,b,t+w,738,178,AM,1,"ExtraBold","l")
    texto(c,"El cielo y la Tierra, explicados simple",1280,822,50,BL,1,"SemiBold");texto(c,"@ahoralose_ciencia",1280,892,36,CI,1,"SemiBold")
    m.sf.flushAndSubmit();im=Image.fromarray(m.buf[...,:3]);guardar(im,"portada.png");im.crop((507,508,2053,931)).save(sys.argv[2])
