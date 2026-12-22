# Producción de videos de «Ahora lo sé»

Cada episodio es una carpeta con `guion.py` (texto, título, descripción, shorts) y `escenas.py` (animación). La animación se sincroniza sola con la duración de cada frase.

| Archivo de cada episodio | Qué es |
|---|---|
| `build/EPISODIO.mp4` | Video final, 1080p |
| `miniatura.jpg`, `youtube.md`, `subtitulos_es.srt` | Todo lo necesario para publicar |
| `shorts/short1.mp4` a `short3.mp4` | Shorts verticales con subtítulos |
| `guion.md` | Guion con tiempos |

## Preparar el equipo (Linux)

```bash
sudo apt-get install -y ffmpeg libegl1 libgl1-mesa-dri libegl-mesa0 fonts-montserrat
pip install piper-tts soundfile moderngl skia-python scipy pillow numpy
```

La voz es Piper `es_MX-claude-high` (licencia Apache 2.0), un archivo `.onnx` más su `.json`.

## Producir un episodio

```bash
./armar.sh ep02-cielo-negro /ruta/es_MX-claude-high.onnx   # voz, música, animación y montaje
python publicar.py ep02-cielo-negro                        # miniatura, descripción y guion
python cortos.py ep02-cielo-negro                          # los tres shorts
./verificar.sh ep02-cielo-negro                            # control de calidad
./hoja.sh ep02-cielo-negro prueba.png                      # vista previa: un cuadro por frase
```

`armar.sh` se puede interrumpir: al volver a lanzarlo conserva las partes terminadas. **Si cambias el texto o las escenas, vacía antes `build/partes` de ese episodio**, o reutilizará las viejas.

Los fondos se calculan a 720p y el resto a 1080p; con `FONDO_COMPLETO=1` todo va a 1080p y tarda más. En un equipo de 4 núcleos, un episodio tarda unos 20 a 30 minutos.

`marca/` tiene el logo, la portada y la descripción del canal. Los videos no se guardan en git por su tamaño.
