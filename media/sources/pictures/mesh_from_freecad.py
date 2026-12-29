"""meshes and colours for the pictures, from "HEMY v2.1 on the Polar Base - NOT BUILT.FCStd", latitude 48, azimuth 0, RA and DEC at home. base.npz: axes of the base (X east, Y north, Z up, 0 = top of the tripod). mount.npz: axes of the mount (Z = RA axis, 0 = flange, X = DEC axis)"""
import json,zipfile,re,glob,os,pickle,numpy as np,html
R='HEMY_REPO/freecad/'; CJ=R+'tools/json/couleurs/'; LAB={}
for f in glob.glob(CJ+'*.json'):
    n=os.path.basename(f)[:-5].replace('__','/'); d=json.load(open(f)); x=zipfile.ZipFile(R+n+'.FCStd').read('Document.xml').decode()
    for m in re.finditer(r'<Object name="([^"]+)">\s*<Properties(.*?)</Object>',x,re.S):
        l=re.search(r'name="Label"[^>]*>\s*<String value="([^"]*)"',m[2])
        if l and m[1] in d: LAB[(os.path.basename(n)+'.FCStd',html.unescape(l[1]))]=d[m[1]]
ANY={}
for (f,l),c in LAB.items(): ANY.setdefault(l,c)
def flat(c):
    if c is None: return None
    if isinstance(c[0],list): return [q[1] if isinstance(q[0],int) else q for q in c]
    if isinstance(c[1],list): return [q[1] for q in c[1]]
    return c
M48=np.vstack([np.array(json.load(open('pose.json'))['48']['mount']),[0,0,0,1]]); INV=np.linalg.inv(M48)
def go(k,sel,out,mount=False):
    D=pickle.load(open(f'mesh_{k}.pkl','rb')); L=json.load(open(f'geo/{k}/index.json')); P=[];T=[];K=[];N=[];C=[];n=0; miss=set()
    for q in L:
        if not sel(q): continue
        v,f=D[q['i']]; v=np.array(v,'f4'); f=np.array(f,'i4')
        if not len(f): continue
        if mount: v=(v.astype(float)@INV[:3,:3].T+INV[:3,3]).astype('f4')
        c=flat(LAB.get((q['file'],q['target'])) or ANY.get(q['target'])); s=q['sol']
        if c is None: miss.add(q['label']); c=[-1,-1,-1]
        elif isinstance(c[0],list): c=c[s] if s<len(c) else c[-1]
        cab=q['chain'][0].startswith('Cable') or q['label'].startswith('Lead of'); name=q['label']+(f" @{s}" if cab else '')
        P.append(v);T.append(f+n);K.append(np.full(len(f),len(N)));N.append(f"{name}|{q['part']}|{s}");C.append(c);n+=len(v)
    np.savez(out,P=np.concatenate(P),T=np.concatenate(T),K=np.concatenate(K),N=np.array(N),C=np.array(C,'f4')); print(out,len(N),'solids',n,'points',sum(map(len,T)),'triangles; no colour:',sorted(miss))
O='HEMY_WORK/mesh/'; B=lambda q:q['chain'][0].startswith(('Polar','Cable of')); go('all',B,O+'base.npz'); go('all',lambda q:not B(q),O+'mount.npz',True)
