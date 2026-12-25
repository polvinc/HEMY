"""Tools to lay out the pages of "HEMY - How it works": texts, boxes, arrows, pictures, labels. Everything in mm of paper. Used by how_it_works.py."""
import fitz, io, json, math, os, re, sys, numpy as np
from PIL import Image
from scipy import ndimage as ND
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE+'/images']; sys.dont_write_bytecode=True
import engine, scenes
FOLDER='/tmp/hemy-pictures/'      # where render.sh and zones.sh put their files: see set_folder
def set_folder(f):
    global FOLDER
    FOLDER=f.rstrip('/')+'/'
MM=72/25.4; W,H=297,210; MARGIN=14; RGB=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
INK,GREY,PALE,LINE,WHITE=RGB('#1B2230'),RGB('#5A6472'),RGB('#F3F5F8'),RGB('#CBD2DB'),(1,1,1)
light=lambda c,f=.88:tuple(1-(1-v)*(1-f) for v in c)
def fonts():
    """PT Sans of macOS, or DejaVu Sans elsewhere: {name: bytes}. n = normal, b = bold, i = italic"""
    try:
        from fontTools.ttLib import TTCollection
        c=TTCollection('/System/Library/Fonts/Supplemental/PTSans.ttc'); R={}
        for n,i in(('n',0),('b',7),('i',1)): b=io.BytesIO(); c.fonts[i].save(b); R[n]=b.getvalue()
        return R
    except Exception:
        d='/usr/share/fonts/truetype/dejavu/DejaVuSans'; return {n:open(d+s+'.ttf','rb').read() for n,s in(('n',''),('b','-Bold'),('i','-Oblique'))}
FONT_FILES=fonts(); FONTS={k:fitz.Font(fontbuffer=v) for k,v in FONT_FILES.items()}; width=lambda t,s,f='n':FONTS[f].text_length(t,s)/MM; NBSP='\u00a0'
# ---------------------------------------------------------------- pictures
def shadows(im,name):
    """soft shadows where two parts meet, made from the depth map: a picture without them looks flat"""
    f=FOLDER+name+'.npz'
    if not os.path.exists(f) or 'depth' not in (z:=np.load(f)): return im
    d=z['depth'][::2,::2].astype(np.float32); px=float(z['px'])*2; far=d<-1e8; full=far.shape; r,c=np.flatnonzero(~far.all(1)),np.flatnonzero(~far.all(0)); cut=np.s_[max(r[0]-4,0):r[-1]+5,max(c[0]-4,0):c[-1]+5]; d,far=d[cut],far[cut]; near=np.where(far,d[~far].min()-400,d); total=np.zeros_like(near); R=min(20.,.055*max(near.shape)*px); n,turns=12,24
    I,J=np.arange(near.shape[0]),np.arange(near.shape[1])
    for k,a in enumerate(np.linspace(0,math.pi,turns,endpoint=False)):
        horizon=[]
        for s in(1,-1):
            h=np.full(near.shape,-1.5,np.float32)
            for r in R*((np.arange(n)+1-.5*(k%2))/n)**1.5:
                x,y=int(round(s*r*math.cos(a)/px)),int(round(s*r*math.sin(a)/px)); q=math.hypot(x,y)*px
                if not q: continue
                g=near[np.clip(I+y,0,I[-1])][:,np.clip(J+x,0,J[-1])]-near; t=np.arctan2(g,q); w=np.clip((2-g/R)/1.4,0,1)*(1-.5*r/R)      # a part far in front casts no shadow
                h=np.maximum(h,np.where(t>0,t*w-(1-w)*.6,t))
            horizon.append(h)
        total+=np.clip(horizon[0]+horizon[1]-.1,0,None)
    total=np.where(far,0,total/turns/math.pi); whole=np.zeros(full); whole[cut]=ND.gaussian_filter(total,.45/px); total=whole[::-1]; k=Image.fromarray((np.clip(total*1.15,0,.5)*255).astype(np.uint8)).resize(im.size,Image.BICUBIC)
    a=np.asarray(im,np.float32); return Image.fromarray(np.clip(np.where(a.min(2,keepdims=True)>=254,a,255*(a/255)**.88*(1-np.asarray(k,np.float32)[...,None]/255)),0,255).astype(np.uint8))
def picture(name):
    """the picture of a scene, finished: (image, its size and place in mm)"""
    J=json.load(open(FOLDER+name+'.json')); f=FOLDER+name+'~final.png'; src=[FOLDER+name+e for e in('.png','~solid.png','.npz') if os.path.exists(FOLDER+name+e)]
    if not os.path.exists(f) or os.path.getmtime(f)<max(map(os.path.getmtime,src)):
        im=Image.open(FOLDER+name+'.png').convert('RGB')
        if os.path.exists(FOLDER+name+'~solid.png'):      # a kit: its parts laid over the see-through mount
            a,b=np.asarray(im,np.float32),np.asarray(Image.open(FOLDER+name+'~solid.png').convert('RGB'),np.float32); m=(b.min(2)<250)[...,None]; m=ND.gaussian_filter(m.astype(np.float32),(.6,.6,0)); im=Image.fromarray((a*(1-.62*m)+b*.62*m).astype(np.uint8))
        else: im=shadows(im,name)
        im.save(f)
    return Image.open(f).convert('RGB'),J
# ---------------------------------------------------------------- a page
class Page:
    """a page of paper; y goes down. size: (width, height) in mm"""
    def __init__(s,doc,title=None,under=None,size=(W,H),top=20):
        p=doc.new_page(-1,size[0]*MM,size[1]*MM); s.doc,s.n=doc,p.number
        for k,v in FONT_FILES.items(): p.insert_font(k,fontbuffer=v)
        if title: s.text(MARGIN,top,title,23,f='b')
        if under: s.para(MARGIN,top+8,W-2*MARGIN,under,12.5,GREY)
    @property
    def p(s): return s.doc[s.n]
    def text(s,x,y,t,c=11,col=INK,f='n',al='l'):
        w=width(t,c,f); x=x-w/2 if al=='c' else x-w if al=='r' else x; s.p.insert_text((x*MM,y*MM),t,fontsize=c,fontname=f,color=col); return w
    def lines(s,w,t,c,f='n'):
        """words with **bold** -> lines of (text, font)"""
        W_=[]; bold=False; t=re.sub(r'(\d) (V|A|kg|mm|cm|h|m)\b',r'\1'+NBSP+r'\2',t)      # a number stays with its unit
        for bit in re.split(r'(\*\*)',t):
            if bit=='**': bold=not bold; continue
            W_+=[(x,'b' if bold else f) for x in re.split(r'( )',bit) if x]
        L=[[]]; x=0; word=[]
        for a,b in W_+[(' ',f)]:
            if a!=' ': word.append((a,b)); continue
            l=sum(width(q,c,g) for q,g in word)
            if x+l>w and L[-1]:
                while L[-1] and L[-1][-1][0]==' ': L[-1].pop()
                L.append([]); x=0
            L[-1]+=word; x+=l; word=[]
            if L[-1]: L[-1].append((a,b)); x+=width(a,c,b)
        while L[-1] and L[-1][-1][0]==' ': L[-1].pop()
        return L
    def para(s,x,y,w,t,c=11,col=INK,f='n',step=1.32,al='l',bullet=None):
        """paragraph; y = first baseline; gives back the next free baseline"""
        if bullet: s.dot(x+1.1,y-c*.115,.8,bullet); x+=4.6; w-=4.6
        for l in s.lines(w,t,c,f):
            n=sum(width(q,c,g) for q,g in l); a=x if al=='l' else x-n/2 if al=='c' else x-n
            for q,g in l: s.p.insert_text((a*MM,y*MM),q,fontsize=c,fontname=g,color=col); a+=width(q,c,g)
            y+=c*step/MM
        return y
    def height(s,w,t,c=11,step=1.32): return len(s.lines(w,t,c))*c*step/MM
    def dot(s,x,y,r,fill,edge=None,e=.25): s.p.draw_circle((x*MM,y*MM),r*MM,color=edge,fill=fill,width=e*MM)
    def rect(s,x,y,w,h,fill=None,edge=None,e=.3,r=2.2): s.p.draw_rect(fitz.Rect(x*MM,y*MM,(x+w)*MM,(y+h)*MM),color=edge,fill=fill,width=e*MM,radius=min(.5,r/min(w,h)) if r else None)
    def line(s,P,c=INK,e=.35,dash=None,close=False): s.p.draw_polyline([(a*MM,b*MM) for a,b in P],color=c,width=e*MM,dashes=dash,lineCap=1,lineJoin=1,closePath=close)
    def head(s,a,b,c,l=3.2,g=1.25):
        """arrowhead at b, coming from a"""
        u=np.subtract(b,a); u=u/(np.linalg.norm(u) or 1); n=np.array([-u[1],u[0]]); q=np.array(b)+u*l*.35; P=[q,q-u*l+n*g,q-u*l*.78,q-u*l-n*g]; s.p.draw_polyline([(v[0]*MM,v[1]*MM) for v in P],color=c,fill=c,width=.1,closePath=True)
    def arrow(s,P,c,e=1.,both=False,halo=True,dash=None):
        P=[tuple(q) for q in P]; l,g=3.2+e*1.7,1.1+e*.95
        def shorten(P):      # the line stops inside the arrowhead, which follows the last millimetres of the curve
            Q=list(P); r=l*.62
            while len(Q)>1 and r>0:
                q=math.dist(Q[-1],Q[-2])
                if q>r: Q[-1]=tuple(np.add(Q[-1],np.multiply(np.subtract(Q[-2],Q[-1]),r/q))); r=0
                else: Q.pop(); r-=q
            return Q
        L=shorten(P); L=shorten(L[::-1])[::-1] if both else L
        if halo: s.line(L,WHITE,e+1.1)
        s.line(L,c,e,dash)
        for u,v in((L[-1],P[-1]),(L[0],P[0]))[:1+both]: s.head(u,np.subtract(v,np.multiply(np.subtract(v,u),l*.35/max(math.dist(u,v),1e-6))),c,l,g)
    def image(s,name,x,y,w=0,h=0,al='c',va='c',dpi=230,scale=None):
        """the picture without its white edges, as big as possible in the box; gives back the function: mm of model on the picture -> mm of the page.
        With a scale (mm of paper for 1 mm of model), y is the height of the origin of the model and x the middle
        of the picture: several pictures then stand at the same height"""
        im,J=picture(name); a=np.asarray(im.convert('L'))<250; k=im.width/J['W']; r,c=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0)); B=[c[0],r[0],c[-1]+1,r[-1]+1]
        im=im.crop(B); e=min(w/im.width,h/im.height) if not scale else scale/k; l,t=im.width*e,im.height*e; X=x+(w-l)*dict(l=0,c=.5,r=1)[al]; Y=y+(h-t)*dict(t=0,c=.5,b=1)[va]
        if scale: X,Y=x-l/2,y-((J['w0']+J['H'])*k-B[1])*e
        px=int(l/25.4*dpi)
        if px<im.width: im=im.resize((px,max(1,int(t/25.4*dpi))),Image.LANCZOS)
        b=io.BytesIO(); im.save(b,'JPEG',quality=90,subsampling=0); s.p.insert_image(fitz.Rect(X*MM,Y*MM,(X+l)*MM,(Y+t)*MM),stream=b.getvalue())
        f=lambda u,v:(X+((u-J['u0'])*k-B[0])*e,Y+((J['w0']+J['H']-v)*k-B[1])*e); f.scale=k*e; f.box=(X,Y,l,t); f.back=lambda x,y:(((x-X)/e+B[0])/k+J['u0'],J['w0']+J['H']-((y-Y)/e+B[1])/k); return f
    def box(s,x,y,w,title,text,col,c=11,pad=4.5):
        """coloured box with a title; a list of texts gets bullets. Gives back its bottom"""
        T=text if isinstance(text,list) else [text]; many=len(T)>1; h=pad*2+(5.6 if title else 0)+sum(s.height(w-2*pad-(4.6 if many else 0),t,c) for t in T)+1.3*(len(T)-1)-1.4+(1.2 if many else 0); s.rect(x,y,w,h,light(col,.9)); yy=y+pad+2.8
        if title: s.text(x+pad,yy,title,c+1.2,col,'b'); yy+=5.6+(1.2 if many else 0)
        for t in T: yy=s.para(x+pad,yy,w-2*pad,t,c,bullet=col if many else None)+1.3
        return y+h
    def number(s,x,y,n,col,r=3.6): s.dot(x,y,r,col); s.text(x,y+1.45*r/3.6,str(n),12*r/3.6,WHITE,'b','c')
# ---------------------------------------------------------------- from the model to the paper
def axes(view,up=(0,0,1)):
    n=-np.array(view,float); n/=np.linalg.norm(n); x=np.cross(np.array(up,float),n); x/=np.linalg.norm(x); return x,np.cross(n,x)
def project(name,M=None):
    """(x,y,z) in the axes M -> mm on the picture"""
    v=scenes.S[name]; X,Y=axes(v.get('view',engine.ISO),v.get('up',(0,0,1)))
    def f(q):
        q=np.array(q,float)
        if M is not None: A=np.array([r[:4] for r in M[:3]],float); q=A[:,:3]@q+A[:,3]
        return float(q@X),float(q@Y)
    return f
def arc(o,a,r,g0,g1,n=48):
    """points of an arc in space: centre o, axis a"""
    a=np.array(a,float); a/=np.linalg.norm(a); u=np.cross(a,(0,0,1) if abs(a[2])<.9 else (1,0,0)); u/=np.linalg.norm(u); v=np.cross(a,u); return [np.array(o)+r*(math.cos(t)*u+math.sin(t)*v) for t in np.radians(np.linspace(g0,g1,n))]
def names(name): sc=scenes.S[name]; return [i['name'] for i in engine.build(sc)]+[p['sub']+'/'+p['label'] for p in sc.get('more',[])]
def target(name,what):
    """a point well inside the visible part whose name is given"""
    z=np.load(FOLDER+name+'.npz'); J=json.load(open(FOLDER+name+'.json')); px=float(z['px']); a=np.isin(z['ids'],[k+1 for k,n in enumerate(names(name)) if re.search(what,n)])
    if not a.any(): raise SystemExit(f'{name}: {what} is not visible')
    D=ND.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]; r,c=np.unravel_index(D.argmax(),D.shape); return J['u0']+(c+.5)*px,J['w0']+(r+.5)*px
def spread(E,gap,y0,y1):
    """heights one under the other, as near as possible to the wanted ones. E: [(wanted middle, height)] from top to bottom -> tops"""
    if not E: return []
    gap=min(gap,max(0,(y1-y0-sum(h for _,h in E))/max(1,len(E)-1))); shift=[sum(h+gap for _,h in E[:i]) for i in range(len(E))]; G=[]
    for (m,h),o in zip(E,shift):      # labels that push each other make a group, placed at the mean of the wanted heights
        G.append([m-h/2-o,1])
        while len(G)>1 and G[-2][0]>G[-1][0]: a,b=G.pop(),G.pop(); G.append([(a[0]*a[1]+b[0]*b[1])/(a[1]+b[1]),a[1]+b[1]])
    z=[v for v,n in G for _ in range(n)]; top=y1-shift[-1]-E[-1][1]; return [min(max(v,y0),max(top,y0))+o for v,o in zip(z,shift)]
def labels(pg,name,f,L,xl,xr,y0,y1,wl=52,wr=52,c=10.5):
    """names around a picture. L: (what to point at, title, line under it, side 'l' or 'r', colour).
    What = regular expression on a part, the same with > in front (the end of this part that is nearest to the label), ('page',x,y), or (u,v) on the picture"""
    def end(what,side):
        if not isinstance(what,str): return what[1:] if what[0]=='page' else f(*what)
        if what[0]=='>': return max(points(name,what[1:],f),key=lambda q:(q[0] if side=='r' else -q[0])-6*q[2])[:2]
        return f(*target(name,what))
    for side,x,w in(('l',xl,wl),('r',xr,wr)):
        E=[]
        for q in L:
            if q[3]==side: P=end(q[0],side); E.append((P,q,4.4+(pg.height(w,q[2],c-1.2,1.24) if q[2] else 0)))
        E.sort(key=lambda e:e[0][1])
        for (P,q,h),y in zip(E,spread([(e[0][1],e[2]) for e in E],3.4,y0,y1)):
            col=q[4] if len(q)>4 else INK; a=(x+w+1.5 if side=='l' else x-1.5,y+2.6); pg.line([a,P],WHITE,1.1); pg.line([a,P],GREY,.3); pg.dot(*P,1.,col,WHITE); al='r' if side=='l' else 'l'; X=x+w if side=='l' else x; pg.text(X,y+3.6,q[1],c,col,'b',al)
            if q[2]: pg.para(X,y+7.7,w,q[2],c-1.2,GREY,step=1.24,al=al)
def points(name,what,f):
    """good places for the end of a label: [(x, y on the page, price)], well inside the visible part"""
    z=np.load(FOLDER+name+'.npz'); J=json.load(open(FOLDER+name+'.json')); px=float(z['px']); m=np.isin(z['ids'],[k+1 for k,n in enumerate(names(name)) if re.search(what,n)])
    if not m.any(): raise SystemExit(f'{name}: {what} is not visible')
    D=ND.distance_transform_edt(np.pad(m,1))[1:-1,1:-1]*px*f.scale; top=min(D.max(),2.5); q=np.argwhere(D>=.6*top); q=q[::max(1,len(q)//2500)]; P=[np.unravel_index(D.argmax(),D.shape)]
    while len(P)<9:
        s=np.min([((q-p)**2).sum(1) for p in P],0)
        if math.sqrt(s.max())*px*f.scale<3.5: break
        P.append(tuple(q[s.argmax()]))
    return [(*f(J['u0']+(c+.5)*px,J['w0']+(r+.5)*px),2*(1-min(D[r,c],2.5)/min(D.max(),2.5))) for r,c in P]
def numbered(pg,name,f,L,xl,xr,y0,y1,w=46,c=10.5,row=6.2,tries=9000):
    """names around an exploded view: the program chooses the side, the order and the point of each label, so that few lines cross and few run over other parts.
    L: (what, number, name, colour)"""
    import random
    z=np.load(FOLDER+name+'.npz'); ids=z['ids']; J=json.load(open(FOLDER+name+'.json')); px=float(z['px']); rnd=random.Random(4); N=len(L); C=[points(name,q[0],f) for q in L]; own=[{k+1 for k,n in enumerate(names(name)) if re.search(q[0],n)} for q in L]; memo={}
    def over(i,k,side,y):
        """price of one line: the other parts it runs over, and its length"""
        m=(i,k,side,round(y,1))
        if m not in memo:
            a=C[i][k][:2]; b=(xl+w+1.5 if side==0 else xr-1.5,y); n=math.dist(a,b); t=np.arange(0,n,.4)/n; u,v=f.back(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); q,r=((u-J['u0'])/px).astype(int),((v-J['w0'])/px).astype(int); ok=(q>=0)&(r>=0)&(q<ids.shape[1])&(r<ids.shape[0]); s=ids[r[ok],q[ok]]; hit=[g for g in np.unique(s) if g and g not in own[i]]; memo[m]=.55*len(hit)+.035*np.isin(s,hit).sum()+.012*n+C[i][k][2]
        return memo[m]
    def heights(o,pick): return [p+row/2 for p in spread([(C[i][pick[i]][1],row) for i in o],3.2,y0,y1)]
    def price(order,pick):
        t=0; S=[]
        for side in(0,1):
            if len(order[side])*row>y1-y0: return 1e9
            for i,y in zip(order[side],heights(order[side],pick)): t+=over(i,pick[i],side,y); S.append((*C[i][pick[i]][:2],xl+w+1.5 if side==0 else xr-1.5,y))
        S=np.array(S); A,B=S[:,None],S[None]; cr=lambda ax,ay,bx,by:ax*by-ay*bx; dx,dy=S[:,2]-S[:,0],S[:,3]-S[:,1]; q=cr(dx[:,None],dy[:,None],dx[None],dy[None]); q=np.where(abs(q)<1e-9,1e-9,q); vx,vy=S[None,:,0]-S[:,None,0],S[None,:,1]-S[:,None,1]
        s1,s2=cr(vx,vy,dx[None],dy[None])/q,cr(vx,vy,dx[:,None],dy[:,None])/q; x=(s1>0)&(s1<1)&(s2>0)&(s2<1); np.fill_diagonal(x,False); n2=(dx**2+dy**2)[:,None]; h=np.clip((vx*dx[:,None]+vy*dy[:,None])/n2,0,1); e=np.hypot(vx-h*dx[:,None],vy-h*dy[:,None]); np.fill_diagonal(e,99); return t+4*x.sum()/2+3*np.clip(1-(e-1.4)/1.4,0,1).sum()
    mid=np.median([c_[0][0] for c_ in C]); pick=[0]*N; order=[sorted([i for i in range(N) if (C[i][0][0]>=mid)==s],key=lambda i:C[i][0][1]) for s in(False,True)]; best=now=price(order,pick); keep=([list(o) for o in order],list(pick))
    for n in range(tries):
        i=rnd.randrange(N); o=[[j for j in q if j!=i] for q in order]; p=list(pick); side=0 if i in order[0] else 1
        if rnd.random()<.35: side=1-side
        p[i]=rnd.randrange(len(C[i])) if rnd.random()<.6 else p[i]; at=sum(C[j][p[j]][1]<C[i][p[i]][1] for j in o[side])+rnd.choice((0,0,0,-1,1,-2,2)); o[side].insert(max(0,min(at,len(o[side]))),i); t=price(o,p)
        if t<now or rnd.random()<math.exp(-(t-now)/(1.2*(1-n/tries)**2+1e-3)):
            order,pick,now=o,p,t
            if t<best-1e-6: best,keep=t,([list(q) for q in o],list(p))
    order,pick=keep
    for part in(0,1):      # lines first, then points and words
        for side in(0,1):
            for i,y in zip(order[side],heights(order[side],pick)):
                P=C[i][pick[i]][:2]; a=(xl+w+1.5 if side==0 else xr-1.5,y); col=L[i][3] if len(L[i])>3 else INK
                if not part: pg.line([a,P],WHITE,1.1); pg.line([a,P],GREY,.3); continue
                pg.dot(*P,1.,col,WHITE); n,t=L[i][1],L[i][2]; l=width(n,c,'b')+(1.8+width(t,c) if t else 0); x=xl+w-l if side==0 else xr; x+=pg.text(x,y+c*.12,n,c,col,'b')+1.8
                if t: pg.text(x,y+c*.12,t,c,INK)
    return best
if __name__=='__main__':      # finishes all the pictures of a folder (shadows, kits over the see-through mount) and keeps them: python3 layout.py <folder>
    set_folder(sys.argv[1])
    for n in scenes.S:
        if os.path.exists(FOLDER+n+'.json'): picture(n)
