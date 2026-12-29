"""times.json: length of the scenes from the French voice. The scene 'hand' also leaves room for the English one, which is longer there. The other English sentences were written to fit"""
import json,wave,sys
D={}; V={}; [V.update({k:q+'/'+v['file'] for k,v in json.load(open(q+'/voice.json')).items()}) for q in('take','v3/take-fr')]; E={k:'v3/take-uk254/'+v['file'] for k,v in json.load(open('v3/take-uk254/voice.json')).items()}
order=['open','asm','shoot','axes','drive','body','cable','polar','alt','azi','both','hand','room','web','build','own','end']; num=lambda k:int(k.split('.')[1])
def sec(p): w=wave.open(p); return w.getnframes()/w.getframerate()
lead=dict(open=1.6,asm=.7,shoot=1.0,end=1.0,alt=1.5,azi=1.0); tail=dict(open=1.6,asm=2.9,shoot=1.3,end=5.0,room=1.8,axes=1.0,polar=2.2,alt=2.6,azi=2.0,both=1.6,drive=1.4,hand=2.3); gap={'asm.1':1.54,'asm.2':0.20,'alt.2':.7,'alt.3':.9,'azi.1':.6,'azi.2':.8}; t0=0
for k in order:
    S=[]; t=lead.get(k,.7); L=[]
    for n in sorted((x for x in V if x.startswith(k+'.')),key=num): d=sec(V[n]); t+=gap.get(n,0); S.append(round(t,2)); L.append(round(d,2)); t+=max(d,sec(E[n]) if k=='hand' else 0)+.45
    T=round(t-.45+tail.get(k,.9),2); D[k]=dict(T=T,S=S,L=L,at=round(t0,2)); t0+=T
for k in order:                     # an English sentence that is too long would run into the next one
    for i,s in enumerate(D[k]['S']):
        room=(D[k]['S']+[D[k]['T']])[i+1]-s-sec(E[f'{k}.{i}'])
        if room<.3: print('too long in English',f'{k}.{i}',round(room,2))
json.dump(D,open(sys.argv[1] if len(sys.argv)>1 else 'times.json','w'),indent=1); print('film',round(t0,1),'s')
