"""Inserta escenas nuevas en un episodio. Uso interno: ampliar(EP, [(después_de, escena)…], cambios, codigo)"""
import re
def ampliar(EP,nuevas,cambios=(),codigo=""):
    p=EP+"/guion.py";s=open(p).read()
    for a,b in cambios:assert s.count(a)==1,(EP,a[:60],s.count(a));s=s.replace(a,b)
    for desp,(i,ti,vis,fr) in nuevas:
        if '\n("%s",'%i in s:continue
        k=s.index('\n("%s",'%desp);f=s.index("\n]),",k)+4;s=s[:f]+'\n("%s","%s","%s",[\n%s\n]),'%(i,ti,vis,"\n".join('"%s",'%x.strip().replace('"',"'") for x in fr.strip().split("\n")))+s[f:]
    open(p,"w").write(s);p=EP+"/escenas.py";e=open(p).read()
    if codigo and "# --- ampliación" not in e:
        if "from piezas import *" not in e:e=e.replace("from comunes import *\n","from comunes import *\nfrom piezas import *\n",1)
        open(p,"w").write(e.rstrip("\n")+"\n# --- ampliación\n"+codigo.strip("\n")+"\n")
    g={};exec(compile(s,p,"exec"),g);n=[(x[0],len(" ".join(x[3]).split())) for x in g["ESCENAS"]];N=sum(b for _,b in n);F=sum(len(x[3]) for x in g["ESCENAS"])
    print(EP,"palabras",N,"duración estimada %.1f s"%(N/201*60+F*.12+24+1.4*(len(n)-4)),n)
