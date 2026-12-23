# tomas de un párrafo completo con la voz elegida. clon.py SEMILLA SALIDA
import sys,re,time,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4);m=Qwen3TTSModel.from_pretrained('models/qwen_b17',device_map='cpu',dtype=torch.bfloat16)
R=re.search(r'T="(.*?)"\n',open('vd.py').read()).group(1);B=open('t/bloques.txt').read().split('\n');K=3;TT=[b for b in B for _ in range(K)];s=int(sys.argv[1]);torch.manual_seed(s);t=time.time()
p=m.create_voice_clone_prompt(ref_audio='t/ref.wav',ref_text=R)
w,sr=m.generate_voice_clone(text=TT,language=['Spanish']*len(TT),voice_clone_prompt=p*len(TT),max_new_tokens=300,temperature=1.1,top_p=.97,subtalker_temperature=1.0)
for i,a in enumerate(w):sf.write(f't/b_{i//K}_{s}{i%K}.wav',a,sr);print(i,round(len(a)/sr,1))
print('tardó',time.time()-t)
