"""times.json: length of the scenes from the voice"""
import json,wave
v=json.load(open('take/voice.json')); D={}; order=['open','axes','drive','body','cable','polar','web','build','own','end']; lead=dict(open=1.6,end=1.0); tail=dict(open=1.6,end=5.0,polar=2.2,axes=1.0)
t0=0
for k in order:
    S=[]; t=lead.get(k,.7)
    for n in sorted(x for x in v if x.startswith(k+'.')):
        w=wave.open('take/'+v[n]['file']); d=w.getnframes()/w.getframerate(); S.append(round(t,2)); t+=d+.45
    T=round(t-.45+tail.get(k,.9),2); D[k]=dict(T=T,S=S,at=round(t0,2)); t0+=T
json.dump(D,open('times.json','w'),indent=1); print(D,'film',round(t0,1),'s')
