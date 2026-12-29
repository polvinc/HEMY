"""The page of the exploded views, in both languages: python3 views_page.py <spec> [--pictures <folder of views_labels.py>] [--write]
It checks that every part number of the list is on a view, with the right quantity."""
import sys, os, re, json, importlib
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H); SP=importlib.import_module(sys.argv[1]); from PIL import Image
PG=SP.PAGE; R=os.environ.get('HEMY_REPO') or os.path.normpath(H+'../../..'); D=R+'/'+PG['folder']+'/'; NAMES=SP.names(R)
kind=getattr(SP,'kind',lambda n:'made' if n.startswith('PL-B') else 'printed' if n.startswith('PL-P') else 'bought'); num=lambda s,l:s
T=dict(en=dict(find='Find a number',ref='Number',part='Part',pic='Picture',view='View',qty='Qty',what='What it does',bought='Bought parts: {n} numbers',where='Where it is in the whole',legend='**Blue:** machined aluminium. **Orange:** 3D printed. **Grey:** bought ready made.'),
 fr=dict(find='Trouver un numéro',ref='Numéro',part='Pièce',pic='Image',view='Vue',qty='Qté',what='À quoi ça sert',bought='Pièces achetées : {n} numéros',where="Où c'est dans l'ensemble",legend='**Bleu :** aluminium usiné. **Orange :** imprimé en 3D. **Gris :** acheté tout fait.'))
slug=lambda t:re.sub(r'\s','-',re.sub(r"[^\w\s-]",'',t.lower()))
def page(l):
    t=T[l]; o=[PG[l]['head'],'',PG[l]['intro'],'',PG[l].get('legend',t['legend']),'']; at={}; V=[(i,v,f"{i}. {v[l]}") for i,v in enumerate(SP.VIEWS,1)]
    for i,v,h in V:
        for r,*_ in v['parts']: at.setdefault(r,[]).append(f"[{i}](#{slug(h)})")
    refs=sorted(at,key=lambda r:({'made':0,'printed':1,'bought':2}[kind(r)],r)); o+=[f"## {t['find']}",'',f"| {t['ref']} | {t['part']} | {t['pic']} | {t['view']} |",'|---|---|---|---|']
    extra=PG.get('extra',{})
    for r in refs:
        if kind(r)=='bought': continue
        f=f"pictures/parts/{r}.png"; pic=f"<img src=\"{f}\" width=\"90\" alt=\"{NAMES[l][r]}\">" if os.path.exists(D+f) else ''; o.append(f"| **{r}** | {num(NAMES[l][r],l)} | {pic} | {', '.join(at[r])} |")
    for r,(en,fr,w) in extra.items(): f=f"pictures/parts/{r}.png"; o.append(f"| **{r}** | {dict(en=en,fr=fr)[l]} | <img src=\"{f}\" width=\"90\" alt=\"{NAMES[l][r]}\"> | {at[w][0]} |")
    B=[r for r in refs if kind(r)=='bought']; o+=['','<details>',f"<summary><b>{t['bought'].format(n=len(B))}</b></summary>",'',f"| {t['ref']} | {t['part']} | {t['view']} |",'|---|---|---|']+[f"| {r} | {num(NAMES[l][r],l)} | {', '.join(at[r])} |" for r in B]+['','</details>','']
    for i,v,h in V:
        f='pictures/views/'+v['id']+'.png'; w=Image.open(D+f).width if os.path.exists(D+f) else 1500; k='pictures/views/'+v['id']+'-key.jpg'
        o+=[f"## {h}",'',f"<img src=\"{f}\" width=\"{min(880,round(w*.43))}\" alt=\"{v[l]}\"> <img src=\"{k}\" width=\"250\" alt=\"{t['where']}\">",'']+([v['note_'+l],''] if v.get('note_'+l) else [])
        o+=[f"| {t['ref']} | {t['qty']} | {t['part']} | {t['what']} |",'|---|---|---|---|']+[f"| **{r}** | {q} | {num(NAMES[l][r],l)} | {num(b if l=='fr' else a,l)} |" for r,q,a,b in v['parts']]+['']
    return '\n'.join(o+[PG[l]['end'],''])
if '--pictures' in sys.argv:                          # the labelled pictures and the small keys, made light for the pages
    F=sys.argv[sys.argv.index('--pictures')+1]+'/'; os.makedirs(D+'pictures/views',exist_ok=True)
    for v in SP.VIEWS:
        Image.open(F+v['id']+'.png').convert('RGB').quantize(200,dither=0).save(D+'pictures/views/'+v['id']+'.png',optimize=True); k=Image.open('HEMY_WORK/views/out/'+v['id']+'-key~.png').convert('RGBA'); w=Image.new('RGBA',k.size,'white'); w.alpha_composite(k); w.convert('RGB').save(D+'pictures/views/'+v['id']+'-key.jpg',quality=88,optimize=True)
for q in SP.check(R): print('CHECK',q)
for l in ('en','fr'):
    x=page(l); f=D+('parts.md' if l=='en' else 'parts.fr.md'); print(f.split('/')[-1],len(x.split()),'words')
    if '--write' in sys.argv: open(f,'w').write(x)
