# Producción de videos

Cada episodio es una carpeta con `guion.py` (texto) y `escenas.py` (animación). La animación se sincroniza sola con la duración de cada frase.

```bash
sudo apt-get install -y ffmpeg libegl1 libgl1-mesa-dri libegl-mesa0 fonts-montserrat
pip install kokoro-onnx soundfile moderngl skia-python scipy pillow numpy
# modelos de voz: kokoro-v1.0.onnx (guardar como kokoro.onnx) y voices-v1.0.bin (como voices.bin)
# https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
cd canal/ep01-agujero-negro && VOZ=em_alex VEL=0.9 python voz.py CARPETA_MODELOS && cd ..   # ef_dora = voz femenina
python render.py ep01-agujero-negro tiempos
python audio.py ep01-agujero-negro
python render.py ep01-agujero-negro cuadros prueba.png tiempo:5,.9        # vista previa
python render.py ep01-agujero-negro video salida.mp4 0 99999              # sin audio; se puede dividir por rangos
ffmpeg -i salida.mp4 -i ep01-agujero-negro/build/audio.wav -c:v copy -c:a aac -b:a 256k final.mp4
```

Los videos y audios quedan en `build/`, fuera de git por su tamaño.
