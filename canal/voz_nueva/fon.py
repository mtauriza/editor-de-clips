import sys,json,torch,soundfile as sf,torchaudio
from transformers import Wav2Vec2ForCTC
torch.set_num_threads(4)
m=Wav2Vec2ForCTC.from_pretrained('models/fon').eval();V=json.load(open('models/fon/vocab.json'));I={v:k for k,v in V.items()}
ING=[i for i,k in I.items() if any(z in k for z in('ɹ','ɚ','ɜ','ɪ','ʊ','ə','ɐ','æ','ʌ','ɔ','ɑ','ɾ̃','ʒ','v','z','h')) and k not in('x',) or k in('eɪ','oʊ','aɪ','aʊ','iː','uː','ɔː','ɑː','ɡʰ','tʰ','kʰ','pʰ')]
for p in sys.argv[1:]:
    a,sr=sf.read(p,dtype='float32');a=torch.tensor(a if a.ndim==1 else a.mean(1))[:sr*32];a=torchaudio.functional.resample(a,sr,16000);a=(a-a.mean())/a.std()
    with torch.no_grad():P=m(a[None]).logits[0].softmax(-1)
    y=P.argmax(-1);o=[];q=-1;mass=0;n=0
    for t,i in enumerate(y.tolist()):
        if i!=q and i>3:o.append(I[i]);mass+=P[t,ING].sum().item();n+=1
        q=i
    print(f"{p.split('/')[-1]:22} rasgos ingleses {100*mass/n:4.1f}%  θ:{o.count('θ')}  {' '.join(o)[:230]}")
