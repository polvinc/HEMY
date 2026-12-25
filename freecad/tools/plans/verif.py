"""checks of finished PDF sheets: text on text, line through a text, text outside the frame. python3 verif.py *.pdf"""
import sys, fitz, re, math
MM=25.4/72
def seg_boite(b,p,q):
    t0,t1=0.,1.; d=(q[0]-p[0],q[1]-p[1])
    for i in (0,1):
        lo,hi=b[i],b[i+2]
        if abs(d[i])<1e-9:
            if p[i]<lo or p[i]>hi: return False
        else:
            u,v=sorted(((lo-p[i])/d[i],(hi-p[i])/d[i])); t0,t1=max(t0,u),min(t1,v)
            if t0>t1: return False
    return True
def morceaux(s):
    """numbers beside each other can come as one text: cut again where the base line changes"""
    M=[[]]
    for c in s['chars']:
        d=M[-1][0] if M[-1] else c; e=s['dir']; u=(c['origin'][0]-d['origin'][0],c['origin'][1]-d['origin'][1])
        if abs(u[1]*e[0]-u[0]*e[1])>.15*s['size']:
            while M[-1] and M[-1][-1]['c']==' ': M[-1].pop()
            M.append([])
        M[-1].append(c)
    return [{**s,'chars':m} for m in M]
def page(p):
    R=[]; T=[]
    for b in p.get_text('rawdict')['blocks']:
        for l in b.get('lines',()):
            for s in (q for z in l['spans'] for q in morceaux({**z,'dir':l['dir']})):
                t=''.join(c['c'] for c in s['chars']); 
                if not t.strip(): continue
                x0=min(c['bbox'][0] for c in s['chars'] if c['c'].strip()); x1=max(c['bbox'][2] for c in s['chars'] if c['c'].strip()); y0=min(c['bbox'][1] for c in s['chars'] if c['c'].strip()); y1=max(c['bbox'][3] for c in s['chars'] if c['c'].strip())
                if s['color'] in(0xcc0000,0xffffff): continue
                h=s['size']; ox,oy=s['chars'][0]['origin']   # box from the base line: the font box is much taller than the letters
                if abs(l['dir'][0])>.9: y0,y1=oy-h*.62,oy+h*.02
                elif abs(l['dir'][1])>.9: x0,x1=(ox-h*.62,ox+h*.02) if l['dir'][1]<0 else (ox-h*.02,ox+h*.62)
                else: continue
                T.append(((x0,y0,x1,y1),t))
    S=[]; B=[]
    for d in p.get_drawings():
        if d.get('fill')==(1.,1.,1.) and d['rect'].width<60: B.append((d['rect'],d['seqno']))      # hides what was drawn before it
        o=d['seqno']
        if d.get('color') and (min(d['color'])>.95 or d['color'][0]>.7 and max(d['color'][1:])<.1): continue      # white edge of a letter, red axes
        if d['type']=='f' and not d.get('width'): continue
        w=d.get('width') or 0
        for i in d['items']:
            if i[0]=='l': S.append((i[1],i[2],w,o))
            elif i[0]=='c':
                P=[(i[1]*(1-t)**3+i[2]*3*t*(1-t)**2+i[3]*3*t*t*(1-t)+i[4]*t**3) for t in (0,.2,.4,.6,.8,1)]; S+=[(a,b,w,o) for a,b in zip(P,P[1:])]
            elif i[0]=='re': r=i[1]; S+=[(r.tl,r.tr,w,o),(r.tr,r.br,w,o),(r.br,r.bl,w,o),(r.bl,r.tl,w,o)]
    W,H=p.rect.width,p.rect.height; e=.25/MM
    for i,(b,t) in enumerate(T):
        c=(b[0]*MM,(H-b[3])*MM)
        for b2,t2 in T[i+1:]:
            if b[0]+.4<b2[2] and b2[0]+.4<b[2] and b[1]+.4<b2[3] and b2[1]+.4<b[3]: R.append(f'textes superposés : « {t} » et « {t2} » en ({c[0]:.0f}, {c[1]:.0f})')
        q=(b[0]+e,b[1]+e,b[2]-e,b[3]-e)
        cache=max([n for r,n in B if r.x0<=b[0]+.5 and r.x1>=b[2]-.5 and r.y0<=b[1]+.5 and r.y1>=b[3]-.5],default=-1); n=[s for s in S if s[3]>=cache and seg_boite(q,s[0],s[1])]
        if n and not re.match(r'0,\d+ [A-Z]$',t): R.append(f'{len(n)} trait(s) sur « {t} » en ({c[0]:.0f}, {c[1]:.0f})')
        if b[0]<5/MM or b[2]>W-5/MM or b[1]<3/MM or b[3]>H-3/MM: R.append(f'hors de la feuille : « {t} »')
    return R
if __name__=='__main__':
    n=0
    for f in sys.argv[1:]:
        for i,p in enumerate(fitz.open(f)):
            r=page(p); n+=len(r); print(f.split('/')[-1],i+1,'propre' if not r else f'{len(r)} remarques'); [print('    ',q) for q in r]
    print('TOTAL',n)
