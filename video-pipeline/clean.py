# limpa a narração: RNNoise + silencia tudo fora da fala (máscara por palavras + cauda de energia)
import json,subprocess,sys,wave,numpy as np
K=sys.argv[1]; out=f'mcmv/clean/{K}.wav'
DRY=len(sys.argv)>2 and sys.argv[2]=='dry'
subprocess.run(['ffmpeg','-v','error','-y','-i',f'mcmv/aud/{K}.ogg','-af','highpass=f=80','-ac','1','-ar','16000',f'mcmv/clean/{K}_in.wav'],check=True)
# 1) dereverb WPE (tira o eco da sala)
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft, istft
wi=wave.open(f'mcmv/clean/{K}_in.wav');x=np.frombuffer(wi.readframes(wi.getnframes()),np.int16).astype(np.float64)/32768
Y=stft(x[None],size=512,shift=128).transpose(2,0,1)
Z=wpe(Y,taps=12,delay=3,iterations=4).transpose(1,2,0)
z=istft(Z,size=512,shift=128)[0][:len(x)]
wo=wave.open(f'mcmv/clean/{K}_dr.wav','w');wo.setnchannels(1);wo.setsampwidth(2);wo.setframerate(16000);wo.writeframes((z*32767).clip(-32768,32767).astype(np.int16).tobytes());wo.close()
# 2) RNNoise (ruído externo)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'mcmv/clean/{K}_dr.wav' if not DRY else f'mcmv/clean/{K}_in.wav','-af','arnndn=m=models/sh.rnnn','-ar','48000',f'mcmv/clean/{K}_rn.wav'],check=True)
w=wave.open(f'mcmv/clean/{K}_rn.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
words=json.load(open('mcmv/tv.json'))[K]['words']
hop=sr//100;n=len(a)//hop
r=20*np.log10(np.sqrt((a[:n*hop].reshape(n,hop)**2).mean(1))+1e-9)
spk=np.median(r[[int(((s+e)/2)*100) for s,e,_ in words if int(((s+e)/2)*100)<n]])
m=np.zeros(n,bool)
for s,e,_ in words: m[max(0,int((s-0.10)*100)):min(n,int((e+0.12)*100))]=True
thr=spk-20
for _ in range(15):   # estende até 150 ms enquanto o nível continuar de voz (sílabas finais/iniciais)
    g=m.copy(); g[1:]|=m[:-1]&(r[1:]>thr); g[:-1]|=m[1:]&(r[:-1]>thr); m=g
# suaviza: fecha buracos < 0.25 s dentro da fala
i=0
while i<n:
    if not m[i]:
        j=i
        while j<n and not m[j]: j+=1
        if 0<i and j<n and (j-i)<25: m[i:j]=True
        i=j
    else: i+=1
env=np.repeat(m.astype(np.float32),hop); env=np.pad(env,(0,len(a)-len(env)))
# 3) rampas assimétricas: entra em 15 ms, sai em 110 ms (a cauda some suave, sem corte seco)
att=np.exp(-1/(0.015*sr)); rel=np.exp(-1/(0.110*sr))
from scipy.signal import lfilter
up=lfilter([1-att],[1,-att],env)        # subida
dn=lfilter([1-rel],[1,-rel],env)        # descida
env=np.maximum(np.minimum(up*1.02,1)*(env>0.5),dn)
env=np.minimum(env,1)
env=0.003+0.997*env   # fora da fala: -50 dB
o=(a*env*32767).clip(-32768,32767).astype(np.int16)
ww=wave.open(out,'w');ww.setnchannels(1);ww.setsampwidth(2);ww.setframerate(sr);ww.writeframes(o.tobytes());ww.close()
print(K,'speech dB',round(float(spk),1),'masked %',round(100*(1-m.mean()),1))
