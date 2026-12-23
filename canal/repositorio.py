"""Ordena los episodios terminados en ../episodios, listos para subir a YouTube.

Uso: python repositorio.py ep01-agujero-negro ep02-cielo-negro ...
Copia lo que hay en entrega/EPISODIO y rehace el índice con todos los ya copiados.
"""
import json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
FUERA = os.path.join(AQUI, "..", "episodios")
PIEZAS = [("{e}.mp4", "video.mp4"), ("{e}-short1.mp4", "short1.mp4"), ("{e}-short2.mp4", "short2.mp4"),
          ("{e}-short3.mp4", "short3.mp4"), ("{e}-miniatura.jpg", "miniatura.jpg"),
          ("{e}-subtitulos_es.srt", "subtitulos_es.srt"), ("{e}-guion.md", "guion.md")]

def dura(p):
    s = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    return f"{int(s)//60}:{int(s)%60:02d}"

def copia(e):
    num, slug = re.match(r"ep(\d+)-(.+)", e).groups()
    d = os.path.join(FUERA, f"{num}-{slug}"); os.makedirs(d, exist_ok=True); ent = os.path.join(AQUI, "entrega", e)
    for de, a in PIEZAS:
        de, a = os.path.join(ent, de.format(e=e)), os.path.join(d, f"ep{num}-{a}")
        if os.path.exists(a): os.remove(a)
        subprocess.check_call(["cp", "--reflink=auto", de, a])
    t = open(os.path.join(ent, f"{e}-youtube.md"), encoding="utf8").read()
    t = re.sub(r"shorts/(short\d\.mp4)", rf"ep{num}-\1", t)
    t = t.replace("`miniatura.jpg`", f"`ep{num}-miniatura.jpg`").replace("`subtitulos_es.srt`", f"`ep{num}-subtitulos_es.srt`")
    cab, resto = t.split("\n", 1)
    p = f"ep{num}-"
    baja = (f"\n![Miniatura]({p}miniatura.jpg)\n\n## Archivos\n\n| Archivo | Para qué |\n|---|---|\n"
            f"| [{p}video.mp4]({p}video.mp4?raw=true) | Video completo ({dura(os.path.join(d, p+'video.mp4'))}) |\n"
            + "".join(f"| [{p}short{i}.mp4]({p}short{i}.mp4?raw=true) | Short {i} ({dura(os.path.join(d, f'{p}short{i}.mp4'))}) |\n" for i in (1, 2, 3))
            + f"| [{p}miniatura.jpg]({p}miniatura.jpg?raw=true) | Miniatura |\n"
            f"| [{p}subtitulos_es.srt]({p}subtitulos_es.srt?raw=true) | Subtítulos |\n"
            f"| [{p}guion.md]({p}guion.md) | Guion con tiempos |\n")
    open(os.path.join(d, "README.md"), "w", encoding="utf8").write(f"# Episodio {int(num)}: {cab.lstrip('# ')}\n{baja}{resto}")

def indice():
    fil = []
    for c in sorted(os.listdir(FUERA)):
        r = os.path.join(FUERA, c, "README.md")
        if not os.path.exists(r): continue
        t = open(r, encoding="utf8").read(); n = c[:2]
        tit = re.match(r"# Episodio \d+: (.+)", t).group(1); du = re.search(r"Video completo \((.+?)\)", t).group(1)
        fil.append(f'| {int(n)} | <a href="{c}"><img src="{c}/ep{n}-miniatura.jpg" width="200"></a> | [**{tit}**]({c}) | {du} | 3 |')
    open(os.path.join(FUERA, "README.md"), "w", encoding="utf8").write(
        "# Episodios de «Ahora lo sé»\n\nCada carpeta tiene todo lo necesario para publicar un episodio. "
        "Ábrela y su página te muestra el título, la descripción y las etiquetas para copiar, y los archivos para descargar.\n\n"
        f"**Listos: {len(fil)} de 30**\n\n| N.º | Miniatura | Episodio | Duración | Shorts |\n|---|---|---|---|---|\n" + "\n".join(fil) +
        "\n\n## Cómo publicar un episodio\n\n"
        "1. Abre la carpeta y descarga el video, la miniatura y los subtítulos.\n"
        "2. En YouTube Studio, sube el video y copia el título, la descripción y las etiquetas.\n"
        "3. Pon la miniatura y sube los subtítulos en español.\n"
        "4. Añade la pantalla final en los últimos 12 segundos.\n"
        "5. En los días siguientes, sube los shorts y enlaza cada uno con el episodio completo.\n\n"
        "Publícalos por número: están ordenados para alternar temas del espacio y de la Tierra, y cada cierre anuncia el siguiente.\n\n"
        "El logo, la portada y la descripción del canal están en [`canal/marca`](../canal/marca).\n")

if __name__ == "__main__":
    os.makedirs(FUERA, exist_ok=True)
    for e in sys.argv[1:]: copia(e)
    indice()
