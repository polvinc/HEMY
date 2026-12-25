"""Reads the workshop drawings of the Polar Base (polar-base/cad/drawings.py) and writes down every view, dimension, tolerance,
note and table in base_plans.json, so that base_usinees.py can make the same sheets in FreeCAD.
    python base_releve.py        (a Python with build123d 0.13; writes nothing in polar-base/)"""
import sys, os, json
sys.dont_write_bytecode=True
ICI=os.path.dirname(os.path.abspath(__file__)); HW=os.path.join(ICI,'..','..','..','polar-base','cad'); sys.path.insert(0,HW)
import drawings as D
J={}; F=[]     # F = sheets being read
def uv(v,P): return [round(D.dot(P,v.R),5),round(D.dot(P,v.U),5)] if len(P)==3 else ['papier',round(P[0],3),round(P[1],3)]
S0,V0=D.Sheet.__init__,D.View.__init__
def sheet(s,key,name,material,size='A2',scale='1:1',finish='AS MACHINED, NO COATING',sheet='1 / 1',notes=()):
    s.R=dict(key=key,name=name,material=material,size=size,scale=scale,finish=finish,sheet=sheet,views=[],ops=[]); F.append(s.R); s.muet=1; S0(s,key,name,material,size,scale,finish,sheet,notes); s.muet=0
D.Sheet.__init__=sheet
def view(s,sh,shape,name,at,scale=1.0,label='',origin=(0,0,0),hidden=False,cut=None,width=D.THICK,centres=True,thread_on=True,taps=None,smooth=False,label_at=None,full=None,thin=0,first=9.0):
    sh.muet+=1; V0(s,sh,shape,name,at,scale,label,origin,hidden,cut,width,centres,thread_on,taps,smooth,label_at,full,thin,first); sh.muet-=1
    bb=(full or shape).bounding_box(); s.r=dict(R=list(s.R),U=list(s.U),at=list(at),k=scale,label=label,o=list(origin),cut=list(cut) if cut else None,thin=thin,first=first,label_at=label_at,taps={str(a):b for a,b in (taps or {}).items()},centres=centres,box=[round(q,3) for q in s.box],bb=[round(q,3) for q in (*bb.min,*bb.max)],name=name if isinstance(name,str) else '',ops=[]); sh.R['views'].append(s.r)
D.View.__init__=view
def rec(cls,nom,f):
    o=getattr(cls,nom)
    def g(s,*a,**k):
        sh=s.sh if cls is D.View else s; r=None
        if not sh.muet: r=f(s,*a,**k)
        sh.muet+=1
        try: x=o(s,*a,**k)
        finally: sh.muet-=1
        if r is not None:
            if nom=='dim': r['v']=round(x,4)
            (s.r['ops'] if cls is D.View else sh.R['ops']).append(r)
        return x
    setattr(cls,nom,g)
L=lambda q:list(q) if isinstance(q,tuple) else q
rec(D.View,'dim',lambda s,A,B,side='T',row=None,at=None,pre='',tol='',text=None,h=3.0,shift=0.,check=True,vis=(1,1),datum=None,half=(0,0):dict(op='dim',a=uv(s,A),b=uv(s,B),side=side,row=row,at=at,pre=pre,tol=tol,text=text,h=h,shift=shift,datum=datum,half=list(half)))
rec(D.View,'angle',lambda s,C,r,a0,a1,text=None,h=2.8,legs=(0,0),out=0.:dict(op='angle',c=uv(s,C),r=r,a0=a0,a1=a1,text=text,legs=list(legs)))
rec(D.View,'note',lambda s,P,d,*rows,h=2.8,dot_=False,right=None,check=True,arrow=True,shelf=4.:dict(op='note',p=uv(s,P),d=list(d),rows=list(rows),h=h,dot=dot_,right=right,arrow=arrow,shelf=shelf))
rec(D.View,'radius',lambda s,C,r,a,d,text=None,h=2.8:dict(op='radius',c=uv(s,C),r=r,a=a,d=list(d),text=text))
rec(D.View,'datum',lambda s,P,d,letter,l=5.:dict(op='datum',p=uv(s,P),d=list(d),t=letter))
rec(D.View,'plane',lambda s,axis,at,letter,look,ext=6.,short=None:dict(op='plane',axis=axis,pos=at,t=letter,look=list(look)))
rec(D.View,'plane2',lambda s,A,B,letter,look,ext=6.:dict(op='plane2',a=uv(s,A),b=uv(s,B),t=letter,look=list(look)))
rec(D.View,'axis',lambda s,A,B,over=3.:dict(op='axis',a=uv(s,A),b=uv(s,B),over=over))
rec(D.View,'pitch',lambda s,C,r,a0=0,a1=360:dict(op='pitch',c=uv(s,C),r=r,a0=a0,a1=a1))
rec(D.View,'mark',lambda s,P,t,r=0.,prefer=None,h=2.6:dict(op='mark',p=uv(s,P),t=t,r=r,prefer=prefer,h=h))
rec(D.Sheet,'write_notes',lambda s,x,y,w,h=2.4,pitch=4.2,title='NOTES':dict(op='notes',x=x,y=y,w=w,h=h,L=list(s.notes)))
rec(D.Sheet,'table',lambda s,x,y,title,head,rows,h=2.3,pitch=4.6,widths=None:dict(op='table',x=x,y=y,title=title,head=list(head),rows=[[str(c) for c in r] for r in rows],h=h,pitch=pitch))
T0=D.Sheet.line
def line(s,a,b,w=D.THIN,dash=None,solid=True):       # single lines drawn beside the views (undercut of a thread)
    if not s.muet: s.R['ops'].append(dict(op='line',a=list(a),b=list(b),w=w))
    return T0(s,a,b,w,dash,solid)
D.Sheet.line=line
# outline tables: figure with its numbers, and the table
O0=D.outline_table
def contour(sh,shape,axis,at,name,where,scale,tab,sg=(1,1),title='OUTLINE POINTS',ax=('X','Y'),off=(0,0),h=2.3,pitch=4.4,split=None,mirror=False,label_at=None):
    p0=D.Sheet.poly; vu=[]
    def poly(s,pts,*a,**k): vu.append([list(q) for q in pts]); return p0(s,pts,*a,**k)
    n=len(sh.tags); D.Sheet.poly=poly
    try: x=O0(sh,shape,axis,at,name,where,scale,tab,sg,title,ax,off,h,pitch,split,mirror,label_at)
    finally: D.Sheet.poly=p0
    sh.R['ops'].append(dict(op='contour',name=name,fig=[[round(a,3),round(b,3)] for a,b in vu[0]],label_at=list(label_at) if label_at else None,tags=[[*map(float,c),t] for c,r,t,*_ in sh.tags[n:]],i0=n)); return x
D.outline_table=contour
def marques(s):
    """where the numbers of the outlines were put"""
    n=len(s.texts); t0=D.Sheet.text; pos=[]
    def text(q,x,y,t,*a,**k): pos.append((round(x,2),round(y,2),t)); return t0(q,x,y,t,*a,**k)
    D.Sheet.text=text
    try: P0(s)
    finally: D.Sheet.text=t0
    s.R['pos']=pos
P0=D.Sheet.place_tags; D.Sheet.place_tags=marques
OUT=os.environ.get('RELEVE') or os.path.join(ICI,'base_plans.json')
for k in (sys.argv[1:] or list(D.ALL)):
    F.clear(); f,n=D.ALL[k]; pages=f(); pages=pages if isinstance(pages,list) else [pages]
    for s in pages: s.muet=1; s.place_tags()
    J[k]=dict(file=n,sheets=[s.R for s in pages]); print(k,[(len(q['views']),sum(len(v['ops']) for v in q['views']),len(q['ops'])) for q in J[k]['sheets']],flush=True)
json.dump(J,open(OUT,'w'),ensure_ascii=False,indent=0)
