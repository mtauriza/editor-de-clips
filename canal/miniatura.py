import sys;from motor import *;from dibujo import *
m=Motor("ep01-agujero-negro/build");m.bh(19,9,20,6.,fov=.36,off=(.36,.0),brillo=.7);c=m.lienzo(.6,1.1)
astronauta(c,1090,860,1.05,1.5,24);texto(c,"¿Y SI",90,300,170,BL,1,"ExtraBold","l");texto(c,"CAES",90,470,190,AM,1,"ExtraBold","l");texto(c,"ADENTRO?",90,650,170,BL,1,"ExtraBold","l")
m.sf.flushAndSubmit();Image.fromarray(m.buf[...,:3]).resize((1280,720),1).save("ep01-agujero-negro/miniatura.jpg",quality=93)
