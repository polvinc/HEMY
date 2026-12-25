"""Pictures of the scenes in colour, in a real FreeCAD window (OpenGL): SCENES=v2-front,v2-drive OUT=<folder> ../../gui.sh render.py
Each picture comes with a small file .json: its size and its place in mm, for the labels. See render.sh."""
import FreeCAD as App, FreeCADGui as Gui, Part, os, re, sys, json, math, time, traceback, tempfile
from PySide import QtCore, QtGui
sys.path.insert(0,os.environ['HEMY_OUTILS']+'/how-it-works/images'); sys.dont_write_bytecode=True; import engine, scenes, monture as m
OUT=os.environ['OUT']+'/'; os.makedirs(OUT,exist_ok=True); log=open(OUT+'log.txt','a'); say=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush()); V=App.Vector
def settle(n=15):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
def picture(name):
    sc=scenes.S[name]; I=engine.build(sc)+[engine.simple(App,Part,p) for p in sc.get('more',[])]; t0=time.time(); d=App.newDocument('Scene'); d.saveAs(tempfile.mkdtemp()+'/s.FCStd'); L=[]; colour=sc.get('colour') or (lambda i:None)
    for i in I:
        if 'solid' in i: l=d.addObject('Part::Feature','P'); l.Shape=i['solid']; l.ViewObject.LineColor=(.1,.1,.12); L.append(l); continue
        f=m.RACINE+i['file']+'.FCStd'; src=next((x for x in App.listDocuments().values() if x.FileName and os.path.realpath(x.FileName)==os.path.realpath(f)),None) or App.openDocument(f,True); M=i['M']; o=src.getObject(i['object'])
        if i['ghost'] or i['repair'] or colour(i): l=d.addObject('Part::Feature','P'); h=o.Shape.copy(False); h.Placement=App.Placement(); l.Shape=h if i['ghost'] else engine.shape_to_draw(App,Part,h,i); l.ViewObject.ShapeColor=o.ViewObject.ShapeColor; l.ViewObject.LineColor=o.ViewObject.LineColor      # a copy: its colour can change
        else: l=d.addObject('App::Link','P'); l.LinkedObject=o
        l.Placement=App.Placement(App.Matrix(*[M[r][c]+(i['shift'][r] if c==3 else 0) for r in range(3) for c in range(4)],0,0,0,1)); L.append(l)
    App.setActiveDocument(d.Name); d.recompute(); Gui.ActiveDocument=Gui.getDocument(d.Name); v=Gui.getDocument(d.Name).activeView()
    if not hasattr(v,'getCameraNode'): Gui.activateView('Gui::View3DInventor',True); v=Gui.getDocument(d.Name).activeView()
    for i,l in zip(I,L):
        o=l.ViewObject; o.Visibility=True; c=colour(i)
        if c: o.ShapeColor=c; o.LineColor=(.13,.15,.18)
        if i['ghost']: o.ShapeColor=(.72,.76,.82); o.Transparency=91; o.LineColor=(.62,.66,.72); o.LineWidth=1.; o.DisplayMode='Flat Lines'
    n=-V(*sc.get('view',engine.ISO)).normalize(); h=V(*sc.get('up',(0,0,1))); x=h.cross(n).normalize(); y=n.cross(x); turn=App.Rotation(App.Matrix(x.x,y.x,n.x,0,x.y,y.y,n.y,0,x.z,y.z,n.z,0,0,0,0,1)); v.setCameraType('Orthographic'); v.setCameraOrientation(turn.Q); settle(10); v.fitAll(); settle(10)
    # size of the picture: the box of the parts on the screen, or the frame of the scene
    P=[V(b[p],b[q],b[r]) for i in I if not re.search(engine.LOOSE,i['label']) for b in [[i['box'][r]+i['shift'][r%3] for r in range(6)]] for p in(0,3) for q in(1,4) for r in(2,5)]
    U=[(p.dot(x),p.dot(y)) for p in P]; g=6; u0,u1,w0,w1=sc.get('frame') or (min(q[0] for q in U)-g,max(q[0] for q in U)+g,min(q[1] for q in U)-g,max(q[1] for q in U)+g); W,H=u1-u0,w1-w0; px=sc.get('px',5200); px=min(px/W,px/H); tx,ty=int(W*px)//4*4,int(H*px)//4*4
    q=x*((u0+u1)/2)+y*((w0+w1)/2)+n*(far:=max(abs(p.dot(n)) for p in P)+500); a=turn.Axis
    v.setCamera(f'#Inventor V2.1 ascii\n\nOrthographicCamera {{ viewportMapping ADJUST_CAMERA position {q.x} {q.y} {q.z} orientation {a.x} {a.y} {a.z} {turn.Angle} nearDistance 1 farDistance {2*far+500} aspectRatio 1 focalDistance {far} height {min(W,H)} }}'); settle(12)
    f=OUT+name
    def save(f): v.saveImage(f+'~.png',tx,ty,'White'); QtGui.QImage(f+'~.png').scaled(tx//2,ty//2,QtCore.Qt.IgnoreAspectRatio,QtCore.Qt.SmoothTransformation).save(f+'.png'); os.remove(f+'~.png')
    save(f)
    if any(i['ghost'] for i in I):      # again without what is see-through: laid over the first picture, the parts keep a strong colour
        for i,l in zip(I,L): l.ViewObject.Visibility=not i['ghost']
        settle(12); save(f+'~solid')
    json.dump(dict(W=W,H=H,u0=u0,w0=w0),open(f+'.json','w')); say(name,len(I),'parts',f'{W:.0f} x {H:.0f} mm',f'{time.time()-t0:.0f} s'); App.closeDocument(d.Name); settle(5)
def go():
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); p=App.ParamGet('User parameter:BaseApp/Preferences/View'); p.SetBool('ShowNaviCube',False); p.SetBool('CornerCoordSystem',False)
    for k in os.environ['SCENES'].split(','):
        try: picture(k)
        except BaseException: say('ERROR',k,traceback.format_exc()[-1800:])
    say('end'); os._exit(0)
QtCore.QTimer.singleShot(1500,go)
