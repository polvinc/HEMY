"""Pictures of the scenes in colour (zones.py then tells which part is seen where). Needs a real FreeCAD window (OpenGL): SCENES=pied,ad SORTIE=folder gui.sh rendu.py"""
import FreeCAD as App, FreeCADGui as Gui, Part, os, re, sys, json, math, time, traceback, tempfile
from PySide import QtCore, QtGui
ICI=os.environ['ICI_ENS']; sys.path.insert(0,ICI); sys.dont_write_bytecode=True; import scenes as S, monture as m
OUT=os.environ['SORTIE']+'/'; os.makedirs(OUT,exist_ok=True); log=open(OUT+'journal.txt','a'); dit=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush())
V=App.Vector
def calm(n=15):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
def extra(p):
    """a simple solid that is not a part of the model: box (x0,y0,z0,x1,y1,z1) or cylinder (start, axis, radius, length)"""
    if 'boite' in p: a=p['boite']; s=Part.makeBox(a[3]-a[0],a[4]-a[1],a[5]-a[2],V(*a[:3]))
    else: b,z,r,l=p['cyl']; s=Part.makeCylinder(r,l,V(*b),V(*z)); s=s.makeChamfer(min(3,r/8),[e for e in s.Edges if len(e.Vertexes)==1])
    s.transformShape(App.Matrix(*[c for q in p['M'] for c in q],0,0,0,1)); b=s.BoundBox; return dict(se=p['se'],nom=p['se']+'/'+p['label'],label=p['label'],b=(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax),dep=[0,0,0],fant=False,solide=s)
def scene(nom):
    sc=S.S[nom] if nom in S.S else __import__('mouvements').S[nom]; I=S.monte(sc)+[extra(p) for p in sc.get('plus',[])]; t0=time.time(); d=App.newDocument('Scene'); d.saveAs(tempfile.mkdtemp()+'/s.FCStd'); L=[]
    for i in I:
        if 'solide' in i: l=d.addObject('Part::Feature','P'); l.Shape=i['solide']; l.ViewObject.LineColor=(.1,.1,.12); L.append(l); continue
        f=m.RACINE+i['fichier']+'.FCStd'; src=next((x for x in App.listDocuments().values() if x.FileName and os.path.realpath(x.FileName)==os.path.realpath(f)),None) or App.openDocument(f,True)
        M=i['M']; e=i['dep']; o=src.getObject(i['objet'])
        if i['fant']: l=d.addObject('Part::Feature','P'); h=o.Shape.copy(False); h.Placement=App.Placement(); l.Shape=h      # a see-through copy, with light edges
        elif i.get('forme') or sc.get('coul') and sc['coul'](i): l=d.addObject('Part::Feature','P'); h=o.Shape.copy(False); h.Placement=App.Placement(); l.Shape=S.forme(App,Part,h,i); l.ViewObject.ShapeColor=o.ViewObject.ShapeColor; l.ViewObject.LineColor=o.ViewObject.LineColor
        else: l=d.addObject('App::Link','P'); l.LinkedObject=o
        l.Placement=App.Placement(App.Matrix(*[M[r][c]+(e[r] if c==3 else 0) for r in range(3) for c in range(4)],0,0,0,1)); L.append(l)
    App.setActiveDocument(d.Name); d.recompute(); Gui.ActiveDocument=Gui.getDocument(d.Name); v=Gui.getDocument(d.Name).activeView()
    if not hasattr(v,'getCameraNode'): Gui.activateView('Gui::View3DInventor',True); v=Gui.getDocument(d.Name).activeView()
    for i,l in zip(I,L):
        o=l.ViewObject; o.Visibility=True; c=sc.get('coul') and sc['coul'](i)
        if c: o.ShapeColor=c; o.LineColor=(.13,.15,.18)
        if i['fant']: o.ShapeColor=(.72,.76,.82); o.Transparency=91; o.LineColor=(.62,.66,.72); o.LineWidth=1.; o.DisplayMode='Flat Lines'
    n=-V(*sc.get('vue',S.ISO)).normalize(); h=V(*sc.get('haut',(0,0,1))); x=h.cross(n).normalize(); y=n.cross(x); v.setCameraType('Orthographic'); v.setCameraOrientation(App.Rotation(App.Matrix(x.x,y.x,n.x,0,x.y,y.y,n.y,0,x.z,y.z,n.z,0,0,0,0,1)).Q); calm(10); v.fitAll(); calm(10)
    def camera(c,haut_,far):
        q=c+n*far; o=App.Rotation(App.Matrix(x.x,y.x,n.x,0,x.y,y.y,n.y,0,x.z,y.z,n.z,0,0,0,0,1)); a=o.Axis
        v.setCamera(f'#Inventor V2.1 ascii\n\nOrthographicCamera {{ viewportMapping ADJUST_CAMERA position {q.x} {q.y} {q.z} orientation {a.x} {a.y} {a.z} {o.Angle} nearDistance 1 farDistance {2*far+500} aspectRatio 1 focalDistance {far} height {haut_} }}'); calm(12)
    def cadre(f,dep,px):
        # size of the picture: the box of the parts on the screen
        P=[]
        for i in I:
            if re.search('Câble|^Alimentation : Fils',i['label']): continue      # loose boxes
            b=[i['b'][r]+(i['dep'][r%3] if dep else 0) for r in range(6)]; P+=[V(b[p],b[q],b[r]) for p in(0,3) for q in(1,4) for r in(2,5)]
        U=[(p.dot(x),p.dot(y)) for p in P]; g=6 if dep else 2; u0,u1,w0,w1=min(q[0] for q in U)-g,max(q[0] for q in U)+g,min(q[1] for q in U)-g,max(q[1] for q in U)+g; u0,u1,w0,w1=sc.get('cadre') or (u0,u1,w0,w1); W,H=u1-u0,w1-w0; px=min(px/W,px/H); tx,ty=int(W*px)//4*4,int(H*px)//4*4; c=x*((u0+u1)/2)+y*((w0+w1)/2)
        camera(c,min(W,H),max(abs(p.dot(n)) for p in P)+500)
        v.saveImage(f+'~.png',tx,ty,'White'); QtGui.QImage(f+'~.png').scaled(tx//2,ty//2,QtCore.Qt.IgnoreAspectRatio,QtCore.Qt.SmoothTransformation).save(f+'.png'); os.remove(f+'~.png'); return u0,w0,W,H
    u0,w0,W,H=cadre(OUT+nom,True,sc.get('px',5200)); asm=None
    for i,l in zip(I,L):
        if i['fant']: l.ViewObject.Visibility=False
    if sc.get('eclate') and not sc.get('par_se'):      # small picture of the same parts put together
        for i,l in zip(I,L): e=l.Placement; e.Base=e.Base-V(*i['dep']); l.Placement=e
        d.recompute(); asm=cadre(OUT+nom+'-asm',False,2000)[2:]
    json.dump(dict(W=W,H=H,u0=u0,w0=w0,asm=asm),open(OUT+nom+'.json','w')); dit(nom,len(I),'pièces',f'{W:.0f}x{H:.0f} mm',f'{time.time()-t0:.0f} s')
    App.closeDocument(d.Name); calm(5)
def go():
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); p=App.ParamGet('User parameter:BaseApp/Preferences/View'); p.SetBool('ShowNaviCube',False); p.SetBool('CornerCoordSystem',False)
    for k in os.environ['SCENES'].split(','):
        try: scene(k)
        except BaseException: dit('ERREUR',k,traceback.format_exc()[-1800:])
    dit('fin'); os._exit(0)
QtCore.QTimer.singleShot(1500,go)
