"""Pictures of the scenes in colour, with the place of every part in the picture. Needs a real FreeCAD window (OpenGL): SCENES=pied,ad SORTIE=folder gui.sh rendu.py"""
import FreeCAD as App, FreeCADGui as Gui, os, re, sys, json, math, time, traceback, tempfile
from PySide import QtCore, QtGui
ICI=os.environ['ICI_ENS']; sys.path.insert(0,ICI); sys.dont_write_bytecode=True; import scenes as S, monture as m
OUT=os.environ['SORTIE']+'/'; os.makedirs(OUT,exist_ok=True); log=open(OUT+'journal.txt','a'); dit=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush())
V=App.Vector
def calm(n=15):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
def scene(nom):
    sc=S.S[nom]; I=S.monte(sc); t0=time.time(); d=App.newDocument('Scene'); d.saveAs(tempfile.mkdtemp()+'/s.FCStd'); L=[]
    for i in I:
        f=m.RACINE+i['fichier']+'.FCStd'; src=next((x for x in App.listDocuments().values() if x.FileName and os.path.realpath(x.FileName)==os.path.realpath(f)),None) or App.openDocument(f,True)
        M=i['M']; e=i['dep']; o=src.getObject(i['objet'])
        if i['fant']: l=d.addObject('Part::Feature','P'); h=o.Shape.copy(False); h.Placement=App.Placement(); l.Shape=h      # a see-through copy, with light edges
        else: l=d.addObject('App::Link','P'); l.LinkedObject=o
        l.Placement=App.Placement(App.Matrix(*[M[r][c]+(e[r] if c==3 else 0) for r in range(3) for c in range(4)],0,0,0,1)); L.append(l)
    App.setActiveDocument(d.Name); d.recompute(); Gui.ActiveDocument=Gui.getDocument(d.Name); v=Gui.getDocument(d.Name).activeView()
    if not hasattr(v,'getCameraNode'): Gui.activateView('Gui::View3DInventor',True); v=Gui.getDocument(d.Name).activeView()
    for i,l in zip(I,L):
        o=l.ViewObject; o.Visibility=True
        if i['fant']: o.ShapeColor=(.72,.76,.82); o.Transparency=91; o.LineColor=(.62,.66,.72); o.LineWidth=1.; o.DisplayMode='Flat Lines'
    n=-V(*sc.get('vue',S.ISO)).normalize(); h=V(*sc.get('haut',(0,0,1))); x=h.cross(n).normalize(); y=n.cross(x); v.setCameraType('Orthographic'); v.setCameraOrientation(App.Rotation(App.Matrix(x.x,y.x,n.x,0,x.y,y.y,n.y,0,x.z,y.z,n.z,0,0,0,0,1)).Q); calm(10); v.fitAll(); calm(10)
    def camera(c,haut_,far):
        q=c+n*far; o=App.Rotation(App.Matrix(x.x,y.x,n.x,0,x.y,y.y,n.y,0,x.z,y.z,n.z,0,0,0,0,1)); a=o.Axis
        v.setCamera(f'#Inventor V2.1 ascii\n\nOrthographicCamera {{ viewportMapping ADJUST_CAMERA position {q.x} {q.y} {q.z} orientation {a.x} {a.y} {a.z} {o.Angle} nearDistance 1 farDistance {2*far+500} aspectRatio 1 focalDistance {far} height {haut_} }}'); calm(12)
    def cadre(f,dep,px):
        # size of the picture: the box of the parts on the screen
        P=[]
        for i in I:
            if re.search('Câble|^v2.1 Fils',i['label']): continue      # loose boxes
            b=[i['b'][r]+(i['dep'][r%3] if dep else 0) for r in range(6)]; P+=[V(b[p],b[q],b[r]) for p in(0,3) for q in(1,4) for r in(2,5)]
        U=[(p.dot(x),p.dot(y)) for p in P]; g=6 if dep else 2; u0,u1,w0,w1=min(q[0] for q in U)-g,max(q[0] for q in U)+g,min(q[1] for q in U)-g,max(q[1] for q in U)+g; W,H=u1-u0,w1-w0; px=min(px/W,px/H); tx,ty=int(W*px)//4*4,int(H*px)//4*4; c=x*((u0+u1)/2)+y*((w0+w1)/2)
        camera(c,min(W,H),max(abs(p.dot(n)) for p in P)+500)
        v.saveImage(f+'~.png',tx,ty,'White'); QtGui.QImage(f+'~.png').scaled(tx//2,ty//2,QtCore.Qt.IgnoreAspectRatio,QtCore.Qt.SmoothTransformation).save(f+'.png'); os.remove(f+'~.png'); return u0,w0,W,H
    u0,w0,W,H=cadre(OUT+nom,True,5200); asm=None
    # which part is seen where: the 3D view itself is asked, at points taken on the faces of every part
    for i,l in zip(I,L):
        if i['fant']: l.ViewObject.Visibility=False
    v.fitAll(); calm(10); nomL={l.Name:k for k,l in enumerate(L)}; R=[]; vues={}
    def qui(px,py):
        f=v.getObjectInfo((int(px),int(py)))
        if not f: return None
        for z in(f.get('ParentObject'),f.get('Object')):
            z=getattr(z,'Name',z)
            if z in nomL: return nomL[z]
        dit('?',f) if len(vues)<2 else None
    ordre=sorted(range(len(I)),key=lambda k:-sum((I[k]['b'][r+3]-I[k]['b'][r])**2 for r in range(3))) if sc.get('par_se') else range(len(I))
    def cherche(k):
        l=L[k]; sh=l.LinkedObject.Shape; best=(0,0,None); T0=l.Placement*sh.Placement.inverse()
        for f in sorted(sh.Faces,key=lambda f:-f.Area)[:14]:
            a,b,c_,e_=f.ParameterRange
            for su,sw in((.5,.5),(.25,.5),(.75,.5),(.5,.2),(.5,.8)):
                q=f.valueAt(a+(b-a)*su,c_+(e_-c_)*sw)
                if not f.isInside(q,.01,True): continue
                q=T0.multVec(q); s=v.getPointOnScreen(q)
                if qui(*s)!=k: continue
                n_=1+sum(qui(s[0]+dx,s[1]+dy)==k for dx,dy in((5,0),(-5,0),(0,5),(0,-5)))
                if (n_,f.Area)>best[:2]: best=(n_,f.Area,q)
                if n_==5: break
            if best[0]==5: break
        return best
    cles=lambda i:sc['num'].get(i['se'],i['se']) if sc.get('par_se') else i['se']+i['label']
    for k in ordre:
        i=I[k]
        if i['fant'] or sc.get('seule'): continue
        r=dict(se=i['se'],label=i['label'],qte=i['qte'],fichier=i['fichier'],objet=i['objet'],note=i['note'],g=i['g'],n=i['n'],k=k); cle=cles(i)
        if vues.get(cle,0)<5:
            best=cherche(k)
            if best[2] is not None: q=best[2]; r.update(x=q.dot(x)-u0,y=q.dot(y)-w0,sur=best[0]); vues[cle]=max(vues.get(cle,0),best[0])
        R.append(r)
    for r in R:       # small parts not found: look again from close by
        i=I[r['k']]; cle=cles(i)
        if cle in vues or sc.get('visibles') and time.time()-t0>70: continue
        b=[i['b'][q]+i['dep'][q%3] for q in range(6)]; c=V(*[(b[q]+b[q+3])/2 for q in range(3)]); g=max(b[q+3]-b[q] for q in range(3)); camera(c,max(3*g,12),abs(c.dot(n))+700); best=cherche(r['k'])
        if best[2] is not None: q=best[2]; r.update(x=q.dot(x)-u0,y=q.dot(y)-w0,sur=best[0]); vues[cle]=best[0]
    if sc.get('eclate') and not sc.get('par_se'):      # small picture of the same parts put together
        for i,l in zip(I,L): e=l.Placement; e.Base=e.Base-V(*i['dep']); l.Placement=e
        d.recompute(); asm=cadre(OUT+nom+'-asm',False,2000)[2:]
    json.dump(dict(W=W,H=H,u0=u0,w0=w0,asm=asm,pieces=R),open(OUT+nom+'.json','w'),ensure_ascii=False); dit(nom,len(I),'pièces',f'{W:.0f}x{H:.0f} mm','cachées:',sorted({r['label'][:30] for r in R if 'x' not in r}-{r['label'][:30] for r in R if 'x' in r}),f'{time.time()-t0:.0f} s')
    App.closeDocument(d.Name); calm(5)
def go():
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); p=App.ParamGet('User parameter:BaseApp/Preferences/View'); p.SetBool('ShowNaviCube',False); p.SetBool('CornerCoordSystem',False)
    for k in os.environ['SCENES'].split(','):
        try: scene(k)
        except BaseException: dit('ERREUR',k,traceback.format_exc()[-1800:])
    dit('fin'); os._exit(0)
QtCore.QTimer.singleShot(1500,go)
