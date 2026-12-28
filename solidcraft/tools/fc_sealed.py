"""Runs inside FreeCAD (see README.md): HEMY v2.1, for convert.py, bought.py and assemble.py.
OUT=<folder> ../../freecad/tools/fc.sh $PWD/fc_sealed.py
Writes hemy-v2.1.json next to this script: the groups, the lines of the two complete files, the file of every part, the colours, the places on the base at 48 degrees, the paths and the plugs of the cables, as freecad/tools/sealed_body_assembly.py describes them. Then the bought parts "SB" and "PL ERB" and the cables as STEP files with their colours, with fc_bought.py. LIBS=<text,text>: only the libraries with this text in their name; LIBS=none only writes the description.
The first sealed body (commit 956c757) is not made here any more: its description stays in sealed.json, its parts in parts/sealed-body."""
import os, sys, json
if not os.environ.get('SEALEDDONE'):
    os.environ['SEALEDDONE']='1'; os.environ['SBADONE']='1'; os.environ['SBCDONE']='1'; T=os.environ['HEMY_OUTILS'].rstrip('/'); sys.path.insert(0,T); H=os.path.dirname(next(os.path.abspath(a) for a in sys.argv if a.endswith('fc_sealed.py')))
    import sealed_body_assembly as A, importlib.util as u; s=u.spec_from_file_location('sc_properties',H+'/properties.py'); q=u.module_from_spec(s); s.loader.exec_module(q); home=q.home
    m=A.m; S={k:v for k,v in A.se().items() if k in A.GROUPS}; K=list(dict.fromkeys(p[0] for q in S.values() for p in q['parts']+q['vis'])); L=lambda h:(m.HAUT[h][0],m.HAUT[h][1])
    import sealed_body_cables as B; plugs={k:[[l,len(s)] for l,s,_ in B.plugs(k)] for k in A.DATA}; m.WIRES={'cable_'+k:len(c['wires']) for k,c in A.DATA.items()}      # a cable = its wires, then the solids of its plugs
    json.dump(dict(files={k:(lambda f,n:[home(f),n])(*m.fichier(k)) for k in K},tops=dict(v21=L('v21'),v21base=L('all')),colours=A.COLOURS,print=A.PRINT,cables=[dict(c,plugs=plugs[k]) for k,c in A.DATA.items()],pose=m.pose27(48,0),groups=S),open(H+'/hemy-v2.1.json','w'),ensure_ascii=False,indent=0)
    print('V21',len(S),'groups',len(K),'files',sum(len(q[2]) for v in S.values() for q in v['parts']+v['vis']),'parts',flush=True)
    for lib in os.environ.get('LIBS','SB Bought,Cables v2.1,PL ERB parts,Connectors v2.1').split(','): os.environ.update(LIB=lib,SETS='v21,all',HERE=H); os.environ.pop('BOUGHTDONE',None); exec(compile(open(H+'/fc_bought.py').read(),'fc_bought.py','exec'),{'__name__':'fc_bought'})
