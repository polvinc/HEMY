"""Moves the joints Latitude and Azimuth of the Polar Base in a complete file, and compares the place of every line of the tree with the calculated one (pose27 of freecad/tools/monture.py).
python3 moves.py "../HEMY Polar Base - NOT BUILT.scasm"      The file is only read: the moves stay in memory."""
import json, os, subprocess, sys, tempfile
F=os.path.abspath(sys.argv[1]); sys.argv=[sys.argv[0],'v21base']; import assemble as A
m=A.m; POSES=[(48,0),(30.5,0),(30.5,6.5),(30.5,-6.5),(40,-3),(47.8,-6.5),(55,3),(60.5,0),(60.5,-6.5),(60.5,6.5),(48,0)]
BODY={n+':1':(g,r) for n,g,_,r in A.BODIES}; MOUNT={q[0]+':1' for q in m.HAUT['v21base'][1] if q[3]!='base'}|{'Telescope and its equipment (turn in DEC):1'}
rows=lambda p:[[p[c][i] for c in 'xyz']+[p['origin'][i]] for i in range(3)]
def main():
    n=len(POSES); t=tempfile.mkdtemp(); key=lambda j,i:dict(joint=j,points=[[s,q[i]] for s,q in enumerate(POSES)])
    cmd=[dict(command='joint.list',params=dict(moving_only=True,dof_free_only=True)),dict(command='motion.study',params=dict(name='check',steps=n-1,keys=[key('Latitude',0),key('Azimuth',1)])),dict(command='motion.export',params=dict(study='check',samples=n))]
    json.dump(dict(commands=cmd),open(t+'/s.json','w')); r=subprocess.run([A.CLI,'run',t+'/s.json','--in',F,'--results','--quiet','--allow-errors','--json-out',t+'/r.json'],capture_output=True,text=True); R=json.load(open(t+'/r.json')); assert isinstance(R,list),(R.get('error'),r.stderr[:400])
    J,_,X=R; print('conflicts:',J['conflicts'] or 'none','| joints that move:',', '.join(j['name'] for j in J['joints'])); bad=bool(J['conflicts']); start={}; P0=m.pose27(48,0)
    for (lat,az),s in zip(POSES,X['samples']):
        P=m.pose27(lat,az); worst=(0,'-'); n=0
        for o in s['positions']:
            name=o['occurrence']
            if name not in BODY and name not in MOUNT or name in BODY and BODY[name][1]=='leads': continue
            T=rows(o['pose']); k=BODY[name][0][0] if name in BODY else 'mount'; E=m.mul(m.mul(P[k],m.inv(P0[k])),start.setdefault(name,T))      # the place in the file at 48 deg is checked by compare.py
            d=max(max(abs(T[x][3]-E[x][3]) for x in range(3)),100*max(abs(T[x][y]-E[x][y]) for x in range(3) for y in range(3))); n+=1; worst=max(worst,(d,name))
        ok=worst[0]<.001; bad+=not ok; print('OK  ' if ok else 'BAD ',f'latitude {lat:g} azimuth {az:g}: {n} lines, largest difference {worst[0]:.6f} mm ({worst[1]})')
    print('no fault' if not bad else f'{int(bad)} faults')
if __name__=='__main__': main()
