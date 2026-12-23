import sys,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained('models/qwen_vd',device_map='cpu',dtype=torch.bfloat16)
T="Imagina que estás flotando en el espacio, solo, en completo silencio. Frente a ti hay un círculo perfectamente negro, rodeado por un anillo de fuego. No es un planeta. No es una estrella apagada. ¡Es un agujero negro! Y estás cayendo hacia él. ¿Qué verías? ¿Qué sentirías? ¿Dolería? Hoy vamos a hacer ese viaje, paso a paso, y sin una sola fórmula. Y te adelanto algo: lo más extraño no es lo que le pasa a tu cuerpo... Es lo que le pasa al tiempo."
B="Hombre colombiano de Bogotá, hispanohablante nativo, dicción latinoamericana neutra y clara, sin ningún acento extranjero. "
D={'n1':B+"38 años, divulgador de ciencia cercano y curioso, voz masculina cálida, ritmo ágil, le cuenta algo asombroso a un amigo, entonación muy viva.",
'n2':B+"45 años, voz masculina grave y profunda de narrador de documentales. Expresivo, misterioso, cambia el ritmo, crea suspenso y se asombra al revelar la sorpresa.",
'n3':B+"30 años, voz masculina joven, clara y con energía, presentador de un canal de ciencia. Espontáneo, entusiasta, con énfasis en las palabras clave y preguntas juguetonas.",
'n4':"Hombre peruano de Lima, de 42 años, hispanohablante nativo, dicción latinoamericana neutra y clara. Voz masculina de barítono, cálida y envolvente, cuentacuentos apasionado, muy melódico, pausas naturales."}
for s in map(int,sys.argv[1:]):
    torch.manual_seed(s);t=time.time()
    w,sr=m.generate_voice_design(text=[T]*4,language=['Spanish']*4,instruct=list(D.values()),max_new_tokens=650)
    for k,a in zip(D,w):sf.write(f't/m_{k}_{s}.wav',a,sr);print(k,s,round(len(a)/sr,1))
    print('tardó',time.time()-t,flush=True)
