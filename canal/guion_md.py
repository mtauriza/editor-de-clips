"""Exporta el guion a Markdown con marcas de tiempo. Uso: guion_md.py EPISODIO"""
import sys,json;EP=sys.argv[1];sys.path.insert(0,EP)
from guion import ESCENAS,TITULO
T=json.load(open(EP+"/build/tiempos.json"));m=lambda x:"%d:%02d"%(x//60,x%60)
o=[f"# {TITULO}\n",f"Duración: {m(T[-1]['t0']+T[-1]['dur'])}\n"]
for t,(i,tit,vis,L) in zip(T,ESCENAS):
    o.append(f"## {m(t['t0'])} · {tit}\n\n**En pantalla:** {vis}\n")
    o+= [f"- `{m(t['t0']+a)}` {x}" for a,x in zip(t["ini"],L)]+[""]
open(EP+"/guion.md","w").write("\n".join(o))
print("\n".join(f"{m(t['t0'])} {e[1]}" for t,e in zip(T,ESCENAS)))
