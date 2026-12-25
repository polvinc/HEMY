"""Run in a FreeCAD window: pictures of the assemblies. VUES=<list of jobs> (see go)."""
import FreeCAD as App, FreeCADGui as Gui, os, sys, math, traceback
from PySide import QtCore, QtWidgets
O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); O+='/'; sys.path.insert(0,O); import monture as m
IMG=m.RACINE+'pictures/assemblies/'; os.makedirs(IMG,exist_ok=True); log=open(os.environ.get('IMGLOG','/tmp/img.log'),'w'); dit=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush())
def calm(n=15):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
def ouvre(f):
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+f+'.FCStd'); calm(20); return d
def cadre(f,b=30):
    """cuts the white margins"""
    from PySide import QtGui; import numpy as np
    q=QtGui.QImage(f).convertToFormat(QtGui.QImage.Format_RGB32); a=np.frombuffer(bytes(q.constBits()),np.uint8).reshape(q.height(),q.bytesPerLine()//4,4)[...,:3].min(2)<250; y,x=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0)); q.copy(max(0,x[0]-b),max(0,y[0]-b),min(q.width(),x[-1]+b)-max(0,x[0]-b),min(q.height(),y[-1]+b)-max(0,y[0]-b)).save(f); m.codes.propre(f)
def vue(d,nom,dirv,haut=(0,0,1),t=(2600,2100)):
    """camera looking along dirv, with haut up"""
    v=Gui.getDocument(d.Name).activeView(); z=-App.Vector(*dirv).normalize(); x=App.Vector(*haut).cross(z).normalize(); y=z.cross(x); v.setCameraType('Orthographic'); v.setCameraOrientation(App.Rotation(App.Matrix(x.x,y.x,z.x,0,x.y,y.y,z.y,0,x.z,y.z,z.z,0,0,0,0,1)).Q); calm(5); v.fitAll(); calm(15); v.fitAll(); calm(15); v.saveImage(IMG+nom+'.png',*t,'White'); cadre(IMG+nom+'.png'); dit(nom)
def gros(d,nom,dirv,cible,zoom=1.0,cache=()):
    """close view: the camera is set on the objects of cible only, then the rest comes back, but for cache"""
    A=[o for _,o in m.liens(d.getObject('Assemblage')) if o.ViewObject.Visibility]; v=Gui.getDocument(d.Name).activeView()
    for o in A: o.ViewObject.Visibility=o.Name in cible
    z=-App.Vector(*dirv).normalize(); x=App.Vector(0,0,1).cross(z).normalize(); y=z.cross(x); v.setCameraType('Orthographic'); v.setCameraOrientation(App.Rotation(App.Matrix(x.x,y.x,z.x,0,x.y,y.y,z.y,0,x.z,y.z,z.z,0,0,0,0,1)).Q); calm(8); v.fitAll(); calm(15); c=v.getCameraNode(); c.height.setValue(c.height.getValue()*zoom); q=App.Vector(*c.position.getValue().getValue())+z*600; c.position.setValue(q.x,q.y,q.z); c.focalDistance.setValue(c.focalDistance.getValue()+600); c.farDistance.setValue(c.farDistance.getValue()+1500)
    for o in A: o.ViewObject.Visibility=o.Name not in cache
    calm(20); v.saveImage(IMG+nom+'.png',2200,1600,'White'); dit(nom)
    for o in A: o.ViewObject.Visibility=True
def go():
    try:
        mw=Gui.getMainWindow(); mw.resize(1700,1050); App.ParamGet('User parameter:BaseApp/Preferences/View').SetBool('ShowNaviCube',False); calm(40)
        for w in os.environ['VUES'].split(','):
            if w in('base','tout'):   # axes of these two: X east, Y toward the pole, Z up
                d=ouvre(m.HAUT[w][0]); vue(d,f'{w}-south-east',(-1,1.15,-.55)); vue(d,f'{w}-south-west',(1,1.15,-.55)); vue(d,f'{w}-north-west',(1,-1.1,-.6))
            elif w=='switches':   # end switches of the motor kit, close views, then the box
                d=ouvre(m.HAUT['base'][0]); gros(d,'switches-altitude',(1,.45,-.3),('SE_bk5','SE_bk1'),.95,('SE_bk6',)); gros(d,'switches-azimuth',(-.75,1,-.5),('SE_bk4',),.62,('SE_bk6',)); gros(d,'controller-box',(-.6,1,-.35),('SE_bk6',),1.15)
            elif w.startswith('settings-'):   # the table at work: latitude, azimuth, RA, DEC
                h=w[len('settings-'):]; d=ouvre(m.HAUT[h][0]); R=d.getObject('Settings')
                for nom,v in(('lat20',(20,0,0,0)),('lat65',(65,0,0,0)),('pointing',(48,8,-50,60)) if h=='tout' else ('azimuth',(48,8))):
                    for k,x in zip(('Latitude','Azimuth','RA','DEC'),v):
                        if hasattr(R,k): setattr(R,k,x)
                    d.recompute(); vue(d,f'{h}-{nom}',(-1,1.15,-.4)); dit(nom,R.lat,R.az,round(R.altitude_turns,2))
            elif w.startswith('window24-'):
                h=w[len('window24-'):]; d=ouvre(m.HAUT[h][0]); vue(d,'tmp',(-1,1.15,-.55),t=(300,200)); a=d.getObject('Assemblage')
                for t in mw.findChildren(QtWidgets.QTreeWidget):
                    for n in(d.Label,a.Label):
                        L=t.findItems(n,QtCore.Qt.MatchExactly|QtCore.Qt.MatchRecursive)
                        if L: [q.setExpanded(True) for q in L]; calm(3)
                    if t.topLevelItemCount(): t.setColumnWidth(0,430); t.scrollToTop()
                Gui.runCommand('Std_TreeSingleDocument'); K=[k for k in mw.findChildren(QtWidgets.QDockWidget) if any(t.topLevelItemCount() for t in k.findChildren(QtWidgets.QTreeWidget))]; mw.resizeDocks(K,[640]*len(K),QtCore.Qt.Horizontal); calm(10); [t.setColumnWidth(0,600) for k in K for t in k.findChildren(QtWidgets.QTreeWidget)]      # wide enough to read NOT BUILT
                Gui.Selection.clearSelection(); Gui.Selection.addSelection(d.getObject('Settings'))
                for _ in range(30): calm(1); QtCore.QThread.msleep(40)
                calm(40); mw.grab().save(IMG+w+'.png'); dit(w)
            elif w in m.HAUT:
                d=ouvre(m.HAUT[w][0]); vue(d,f'{w}-front',(1,1.1,-.7)); vue(d,f'{w}-back',(-1,1.0,-.6)); vue(d,f'{w}-below',(-.8,-1,.8))
            if w.startswith('open-'):   # without the plates: what is inside
                h=w[5:]; d=ouvre(m.HAUT[h][0])
                for o in d.Objects:
                    if o.Label.startswith(('A03 ','A05 ','Bottom plate','C14','C21','Screws - Main frame')) : o.ViewObject.Visibility=False
                vue(d,w+'-side',(1,1.1,-.7)); vue(d,w+'-back',(-1,1.0,-.6))
            if w.startswith('cables-'):   # wiring in place: main frame A, plates and boards hidden, then seen from the top
                h=w[7:]; d=ouvre(m.HAUT[h][0]); n=('A03 ','A05 ','A06 ','Bottom plate','C14','C21','C10','C09','Screws - Main frame','A04 ','QT Butyl sheet','Damping')
                for o in d.Objects:
                    if o.Label.startswith(n): o.ViewObject.Visibility=False
                vue(d,w+'-motors',(.55,1.1,-.35)); vue(d,w+'-brake-side',(.75,-1,-.35))
                for o in d.Objects:
                    if o.Label.startswith(('PCB01','B02','B03','C17 ','C13','A02 ','S11','S10','S17','Screws - Electronics')): o.ViewObject.Visibility=False
                vue(d,w+'-top',(.12,.35,-1)); vue(d,w+'-without-board',(.4,1,-.75))
            if w.startswith('window-'):
                c=w.startswith('window-cables-'); h=w[len('window-cables-') if c else len('window-'):]; d=ouvre(m.HAUT[h][0])
                for o in d.Objects if c else ():   # window-cables-: without the plates, wiring opened in the tree
                    if o.Label.startswith(('A03 ','A05 ','Bottom plate','C14','C21','Screws - Main frame')): o.ViewObject.Visibility=False
                vue(d,'tmp',(1,1.1,-.7),t=(300,200)); a=d.getObject('Assemblage')
                for t in mw.findChildren(QtWidgets.QTreeWidget):
                    it=QtWidgets.QTreeWidgetItemIterator(t)
                    while it.value():
                        q=it.value(); n=q.text(0)
                        if n==a.Label or n.startswith(('Body','Cables') if c else ('Joints','RA foot','Body','RA drive')) or q.parent() is None: q.setExpanded(True)
                        it+=1
                    if t.topLevelItemCount(): t.setColumnWidth(0,430)
                calm(20); mw.grab().save(IMG+w+'.png'); dit(w)
            if w.startswith('page-'):   # one picture of a complete file, from the front, white background
                h=w[5:]; d=ouvre(m.HAUT[h][0]); vue(d,w,(-1,1.15,-.55) if h in('base','tout') else (1,1.1,-.7),t=(1600,1300))
            if w=='part-saddle':   # the saddle as an example of a part: its features, then a sketch
                d=ouvre(m.codes.fichier('SD-01')); vue(d,'tmp',(-1,1,-.9),t=(300,200))
                for t in mw.findChildren(QtWidgets.QTreeWidget):
                    it=QtWidgets.QTreeWidgetItemIterator(t)
                    while it.value():
                        q=it.value(); n=q.text(0)
                        if n.startswith('SD-01'): q.setExpanded(True)
                        it+=1
                    if t.topLevelItemCount(): t.setColumnWidth(0,560)
                calm(20); mw.grab().save(IMG+'window-SD-01-features.png'); s=next(o for o in d.Objects if o.TypeId=='Sketcher::SketchObject'); Gui.getDocument(d.Name).setEdit(s.Name); calm(20); Gui.SendMsgToActiveView('ViewFit'); calm(30); mw.grab().save(IMG+'window-SD-01-sketch.png'); Gui.getDocument(d.Name).resetEdit(); dit(w)
            if w.startswith('turned-'):
                h=w[7:]; d=ouvre(m.HAUT[h][0]); V=App.Vector
                for ad,dec,nom in((60,40,'a'),(-60,-70,'b')):
                    T=App.Placement(V(),App.Rotation(V(0,0,1),ad)); D=App.Placement(V(),App.Rotation(V(1,0,0),dec),V(0,0,70))
                    K=m.tete(d.getObject('Assemblage')); H=dict(zip([o.Name for o in K],[q[3] for q in m.HAUT[h][1]])); P={o.Name:App.Placement(o.Placement) for o in K}
                    for o in K:
                        if H[o.Name]=='ground': continue
                        o.Placement=T*(D if H[o.Name]=='DEC' else App.Placement())*o.Placement
                    r=d.getObject('Assemblage').solve(); vue(d,f'{w}-{nom}',(1,1.1,-.7)); dit('solve',r)
                    for o in K: o.Placement=P[o.Name]
            if w in m.se(): d=ouvre(m.se()[w]['file']); vue(d,'se-'+w,(1,1.1,-.8))
            for n in list(App.listDocuments()): App.closeDocument(n)
        if os.path.exists(IMG+'tmp.png'): os.remove(IMG+'tmp.png')
        dit('done')
    except Exception: dit(traceback.format_exc())
    for n in list(App.listDocuments()): App.closeDocument(n)
    QtCore.QTimer.singleShot(200,Gui.getMainWindow().close)
QtCore.QTimer.singleShot(1500,go)
