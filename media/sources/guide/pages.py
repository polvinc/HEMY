"""build.md and build.fr.md from the steps: pages.py mount|base
The texts before and after the steps are in intro-<which>.<en|fr>.txt, with a line <!-- steps --> where the steps go."""
import json, re, sys, os
R=os.path.dirname(os.path.abspath(__file__))+'/'; W=os.path.normpath(R+'../../..')+'/'
sys.path.insert(0,R); from names import name
K=lambda n:(re.match(r'PL-[A-Z]\d+|C06 (RA|DEC) reducer',n) or [n])[0]
T=dict(en=dict(step='Step',part='Part',ref='Ref',qty='Qty',screws='Screws',tools='Tools',check='**Check:**',plus='**+** ',done='(already assembled)'),fr=dict(step='Étape',part='Pièce',ref='Réf.',qty='Qté',screws='Vis',tools='Outils',check='**Vérifiez :**',plus='**+** ',done='(assemblage déjà fait)'))
GROUP={'azimuth unit':'ensemble azimut','altitude unit':'ensemble altitude','mount':'monture','altitude motor':"moteur d'altitude",'azimuth motor':"moteur d'azimut",'drawer':'tiroir électronique','riser unit':'plaque rehausse avec son capot','brake unit':"ensemble du frein",'RA motor':'ensemble du moteur AD','DEC module':'module DEC','fuse board':'carte des fusibles dans son berceau','rear plate':'plaque arrière garnie','top plate':'plaque du dessus garnie','flange':'bride garnie','drawer':'tiroir garni'}
TOOL=[(r'2 spanners (\d+)',r'2 clés plates \1'),(r'spanner for the button','clé pour le bouton'),(r'spanner ([\d.]+)',r'clé plate \1'),(r'hex ([\d.]+), long bit',r'clé Allen \1, embout long'),(r'hex ([\d.]+), ball end',r'clé Allen \1 à bout sphérique'),(r'hex ([\d.]+), short arm',r'clé Allen \1 à bras court'),(r'hex ([\d.]+)',r'clé Allen \1'),('crimping tool for JST','pince à sertir JST'),('crimping tool','pince à sertir'),('caliper','pied à coulisse'),('bench supply','alimentation de labo'),('luggage scale','peson'),('M3 tap','taraud M3'),('small flat screwdriver','petit tournevis plat'),('Phillips screwdriver','tournevis cruciforme'),('torque screwdriver','tournevis dynamométrique'),('screwdriver','tournevis'),('torque wrench','clé dynamométrique'),('pliers','pince'),('neutral silicone','silicone neutre'),('silicone grease','graisse silicone'),('multimeter','multimètre'),(r'two ties ([\d.]+) x (\d+)',r'deux colliers \1 x \2'),(r'tie ([\d.]+)',r'collier \1'),('card 0.5 mm','bande de carton de 0,5 mm'),('strap wrench','clé à sangle'),('stiff dovetail bar','queue d’aronde rigide'),('stiff bar','barre rigide'),('gauges HM-06','cales HM-06'),('soldering iron','fer à souder'),('wooden stick','bâtonnet de bois'),('foam rod','cordon de mousse'),('paint pen','feutre peinture'),('file or grinder','lime ou meule'),('hot air','air chaud'),('soft brush','pinceau')]
def num(s,l): return re.sub(r'(\b1[02]\.9\b|(?<=, )8\.8\b|classe \d+\.\d|V\d\.\d)|(?<=\d)\.(?=\d)',lambda m:m[1] or ',',s) if l=='fr' else s
def tool(t,l):
    if l=='en': return t
    for a,b in TOOL:
        if re.search(a,t): return re.sub(a,b,t)
    return t
def steps(which,l):
    d=json.load(open(R+f'steps-{which}.json')); P_=d.get('parts',{}); TL=d.get('tools',{}) if isinstance(d.get('tools'),dict) else {}; t=T[l]; o=[]; first={}
    for s in d['steps']: first.setdefault(s.get('group'),s['id'])
    chap=None
    for s in d['steps']:
        if s['chapter']!=chap:
            chap=s['chapter']; c=next(c for c in d['chapters'] if c['id']==chap); o+=[f"## {chap}. {c[l]}",'']+([c['note'][l],''] if c.get('note') else [])
        i=f"{s['id']:02d}"; o+=[f"### {s['id']}. {s['title'][l]}",'']
        if (os.path.exists(W+dict(mount='hemy-v2.1',base='polar-base')[which]+f'/build/{i}.jpg')): o+=[f"<img src=\"build/{i}.jpg\" width=\"760\" alt=\"{t['step']} {s['id']}{' :' if l=='fr' else ':'} {s['title'][l]}\">",'']
        if which=='mount' and s['id']==33: o=[x for x in o if 'build/33.jpg' not in x]; o+=[f"<img src=\"pictures/brake-test.svg\" width=\"760\" alt=\"{'Essai du frein, vu de dessus : une barre dans la platine, un peson à 0,30 m' if l=='fr' else 'Brake test seen from above: a bar in the saddle, a luggage scale at 0.30 m'}\">",'']
        rows,order=[],{}
        for n in s['new']:
            k=n.get('item') or K(n['name']); c,e,f=name(n['name'])
            if n.get('item') in P_: e,f=P_[n['item']]['en'],P_[n['item']]['fr']
            if k in order: rows[order[k]][3]+=0 if k.startswith('C06') else int(n.get('qty') or 0); continue
            order[k]=len(rows); rows.append([len(rows)+1,c,num(f,l) if l=='fr' else e,int(n.get('qty') or 1)])
        J=s.get('join') or []; J=[J] if isinstance(J,str) else J
        if rows or J:
            o+=[f"| | {t['part']} | {t['ref']} | {t['qty']} |",'|---|---|---|---|']
            o+=[f"| **+** | {(GROUP.get(j,j) if l=='fr' else j)[0].upper()+(GROUP.get(j,j) if l=='fr' else j)[1:]} {t['done']} | | 1 |" for j in J]
            o+=[f"| **{a}** | {n} | {c} | {q} |" for a,c,n,q in rows]+['']
        if s.get('explain'): o+=[s['explain'][l],'']      # what the step is for, with its own picture
        o+=[f"{k}. {x}" for k,x in enumerate(s['do'][l],1)]+['']
        g=lambda x,k: x.get(k+'_fr') if l=='fr' and x.get(k+'_fr') else ((x.get(k) or '').replace('medium threadlocker','frein-filet moyen').replace(' max',' au plus') if l=='fr' else x.get(k))
        sc=[f"{x.get('qty','')} × {num(x[l],l)}"+(': '+num(', '.join(y for y in (g(x,'torque'),(x.get('turn') or {}).get(l) if isinstance(x.get('turn'),dict) else x.get('turn'),g(x,'thread')) if y),l) if g(x,'torque') or g(x,'thread') or x.get('turn') else '') for x in s.get('screws',[])]
        if l=='fr': sc=[x.replace(': ',' : ',1) for x in sc]
        if sc: o+=[f"*{t['screws']}{' :' if l=='fr' else ':'} "+(' ; ' if l=='fr' else '; ').join(sc)+'.*','']
        if s.get('tools'): o+=[f"*{t['tools']}{' :' if l=='fr' else ':'} "+', '.join(num(TL[x][l] if x in TL else tool(x,l),l) for x in s['tools'])+'.*','']
        if s.get('check',{}).get(l): o+=[f"{t['check']} {s['check'][l]}",'']
        if s.get('after'): o+=[s['after'][l],'']      # what to do when it goes wrong
        if s.get('warn',{}).get(l): o+=['> [!WARNING]',f"> {s['warn'][l]}",'']
    return '\n'.join(o)
if __name__=='__main__':
    which=sys.argv[1]; out=W+dict(mount='hemy-v2.1',base='polar-base')[which]+'/'
    for l in ('en','fr'):
        p=R+f'intro-{which}.{l}.txt'; intro=open(p).read() if os.path.exists(p) else f'# Build\n\n<!-- steps -->\n'
        txt=intro.replace('<!-- steps -->',steps(which,l)); f=out+('build.md' if l=='en' else 'build.fr.md')
        if '--write' in sys.argv: open(f,'w').write(txt.rstrip()+'\n')
        print(f.split('/')[-1],len(txt.split()),'words')
        if '--show' in sys.argv: print(txt[:3500])
