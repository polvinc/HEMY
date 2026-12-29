"""times.json: length of the scenes from the voice"""
import json,wave
v=json.load(open('take/voice.json')); say=json.load(open('say.json')); D={}; order=['open','asm','shoot','axes','drive','body','cable','polar','alt','azi','both','room','web','build','own','end']
lead=dict(open=1.6,asm=.7,shoot=1.0,end=1.0,alt=1.5,azi=1.0); tail=dict(open=1.6,asm=2.9,shoot=1.3,end=5.0,room=1.8,axes=1.0,polar=2.2,alt=2.6,azi=2.0,both=1.6,drive=1.4); gap={'asm.1':1.54,'asm.2':0.20,'alt.2':.7,'alt.3':.9,'azi.1':.6,'azi.2':.8}; t0=0
for k in order:
    S=[]; t=lead.get(k,.7); L=[]
    for n in [x for x in say if x.startswith(k+'.')]:
        w=wave.open('take/'+v[n]['file']); d=w.getnframes()/w.getframerate(); t+=gap.get(n,0); S.append(round(t,2)); L.append(round(d,2)); t+=d+.45
    T=round(t-.45+tail.get(k,.9),2); D[k]=dict(T=T,S=S,L=L,at=round(t0,2)); t0+=T
json.dump(D,open('times.json','w'),indent=1); [print(k,q) for k,q in D.items()]; print('film',round(t0,1),'s')
