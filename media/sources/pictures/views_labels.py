"""numbers on the exploded views: labels in two columns (or two rows), with a thin line to the part. python3 views_labels.py <spec> <out folder> [id ...]"""
import sys, json, importlib, os, re
from PIL import Image, ImageDraw, ImageFont, ImageChops
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H); SP=importlib.import_module(sys.argv[1]); OUTD=sys.argv[2]; ONLY=sys.argv[3:]; os.makedirs(OUTD,exist_ok=True)
F=lambda s,b=1: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',int(s),index=b); COL=dict(made=(24,84,170),printed=(196,84,0),bought=(62,70,80)); kind=getattr(SP,'kind',lambda n:'made' if n.startswith('PL-B') else 'printed' if n.startswith('PL-P') else 'bought')
def spread(L,gap,lo,hi):
    """places in order, at least gap apart, as near as possible to where they want to be"""
    L=sorted(L); P=[x for x,_ in L]; n=len(P)
    G=gap if isinstance(gap,list) else [min(gap,(hi-lo)/max(n,1))]*max(0,n-1)
    for _ in range(400):
        for i in range(n-1):
            d=G[i]-(P[i+1]-P[i])
            if d>0: P[i]-=d/2; P[i+1]+=d/2
        P[0]=max(P[0],lo) if n else 0
        for i in range(1,n): P[i]=max(P[i],P[i-1]+1e-6)
        P[-1]=min(P[-1],hi)
        for i in range(n-2,-1,-1): P[i]=min(P[i],P[i+1]-1e-6)
    return [(p,k) for p,(_,k) in zip(P,L)]
def side(ref,s): return s
for v in SP.VIEWS:
    if ONLY and v['id'] not in ONLY: continue
    J=json.load(open('HEMY_WORK/views/out/'+v['id']+'.json')); w,h=J['size']; im=Image.open('HEMY_WORK/views/out/'+v['id']+'-p~.png').convert('RGBA').resize((w,h),Image.LANCZOS); PT=J['points']; tb=v.get('side')=='tb'; fs=v.get('font',34); f=F(fs); f2=F(fs*.72); lw=max(2,round(fs/14))
    TX=lambda r,n:r if n<2 else f'{r}  ×{n}'; LB=max(f.getlength(TX(q[0],q[1])) for q in v['parts'])+fs*.9; mx=int(LB+fs*2.2); my=int(fs*3.4)
    W,Hh=(w,h+2*my) if tb else (w+2*mx,h); ox,oy=(0,my) if tb else (mx,0); o=Image.new('RGBA',(W,Hh),'white'); o.alpha_composite(im,(ox,oy)); d=ImageDraw.Draw(o); A=[]
    E=[(ref,(int(x.split('@')[1]) if '@' in x else qty//len(v['two'][ref]) if ref in v.get('two',{}) else qty),x.split('@')[0]) for ref,qty,*_ in v['parts'] for x in v.get('two',{}).get(ref,[''])]      # 'words@2': these words, twice
    for ref,qty,want in E:
        P=[q for q in PT.get(ref,[]) if q[1] and re.search(want,q[2])]
        if not P: print('   no point',v['id'],ref,want); continue
        c=w/2 if not tb else h/2; ax=0 if not tb else 1; force=v.get('put',{}).get(ref+(' '+want if want else ''))
        best=max(P,key=lambda q:(q[0]>.12)*10+q[0]+abs(q[1][ax]-c)/c*.8) if len(P)>1 else P[0]
        if isinstance(force,(list,tuple)): best=next(q for q in P if re.search(force[1],q[2])); s=force[0]
        else: s=force or (('L' if best[1][0]<w/2 else 'R') if not tb else ('T' if best[1][1]<h/2 else 'B'))
        A.append((ref,qty,(best[1][0]+ox,best[1][1]+oy),s))
    WID=lambda a:f.getlength(TX(a[0],a[1]))+fs*.8
    if tb:                                                            # as many labels above as below, when one side is too full
        for _ in range(40):
            full=[s for s in 'TB' if sum(WID(a)+14 for a in A if a[3]==s)>W-30]
            if not full: break
            s=full[0]; j=min((i for i,a in enumerate(A) if a[3]==s),key=lambda i:abs(A[i][2][1]-oy-h/2)); A[j]=(*A[j][:3],'B' if s=='T' else 'T')
    for s in ('L','R') if not tb else ('T','B'):
        G=[a for a in A if a[3]==s]
        if not G: continue
        G.sort(key=lambda a:a[2][1] if not tb else a[2][0]); gap=fs*1.62 if not tb else [(WID(p)+WID(q))/2+14 for p,q in zip(G,G[1:])]
        for p,(ref,qty,pt,_) in spread([((a[2][1] if not tb else a[2][0]),a) for a in G],gap,fs*1.2 if not tb else WID(G[0])/2+10,(Hh-fs*1.2) if not tb else W-WID(G[-1])/2-10):
            k=COL[kind(ref)]; tw=f.getlength(TX(ref,qty)); bw=tw+fs*.8; bh=fs*1.36
            if tb: cx,cy=p,(my*.36 if s=='T' else Hh-my*.36); q=(cx,cy+bh/2 if s=='T' else cy-bh/2); el=(cx,q[1]+(fs*.5 if s=='T' else -fs*.5))
            else: cy=p; cx=(20+bw/2) if s=='L' else W-20-bw/2; q=(cx+bw/2 if s=='L' else cx-bw/2,cy); el=(mx-10 if s=='L' else W-mx+10,cy)
            d.line([q,el,pt],fill='white',width=lw*3,joint='curve'); d.line([q,el,pt],fill=k,width=lw,joint='curve'); r=fs*.2; d.ellipse([pt[0]-r,pt[1]-r,pt[0]+r,pt[1]+r],fill=k,outline='white',width=2)
            d.rounded_rectangle([cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2],radius=bh*.28,fill=k); d.text((cx,cy),TX(ref,qty),font=f,fill='white',anchor='mm')
    o=o.convert('RGB'); bb=ImageChops.difference(o,Image.new('RGB',o.size,'white')).point(lambda x:255 if x>10 else 0).getbbox(); m=24; bb=(max(0,bb[0]-m),max(0,bb[1]-m),min(o.width,bb[2]+m),min(o.height,bb[3]+m)); o=o.crop(bb); o.save(OUTD+'/'+v['id']+'.png'); print(v['id'],o.size)
