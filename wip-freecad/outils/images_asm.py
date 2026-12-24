"""Run in a FreeCAD window: pictures of the assemblies. VUES=<list of jobs> (see go)."""
import FreeCAD as App, FreeCADGui as Gui, os, sys, math, traceback
from PySide import QtCore, QtWidgets
O='/Users/paulvincent/PyProg/HEMY/wip-freecad/outils/'; sys.path.insert(0,O); import monture as m
IMG=m.RACINE+'images/assemblage/'; os.makedirs(IMG,exist_ok=True); log=open(os.environ.get('IMGLOG','/tmp/img.log'),'w'); dit=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush())
def calm(n=15):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
def ouvre(f):
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+f+'.FCStd'); calm(20); return d
def cadre(f,b=30):
    """cuts the white margins"""
    from PySide import QtGui; import numpy as np
    q=QtGui.QImage(f).convertToFormat(QtGui.QImage.Format_RGB32); a=np.frombuffer(bytes(q.constBits()),np.uint8).reshape(q.height(),q.bytesPerLine()//4,4)[...,:3].min(2)<250; y,x=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0)); q.copy(max(0,x[0]-b),max(0,y[0]-b),min(q.width(),x[-1]+b)-max(0,x[0]-b),min(q.height(),y[-1]+b)-max(0,y[0]-b)).save(f)
def vue(d,nom,dirv,haut=(0,0,1),t=(2600,2100)):
    """camera looking along dirv, with haut up"""
    v=Gui.getDocument(d.Name).activeView(); z=-App.Vector(*dirv).normalize(); x=App.Vector(*haut).cross(z).normalize(); y=z.cross(x); v.setCameraType('Orthographic'); v.setCameraOrientation(App.Rotation(App.Matrix(x.x,y.x,z.x,0,x.y,y.y,z.y,0,x.z,y.z,z.z,0,0,0,0,1)).Q); calm(5); v.fitAll(); calm(15); v.fitAll(); calm(15); v.saveImage(IMG+nom+'.png',*t,'White'); cadre(IMG+nom+'.png'); dit(nom)
def go():
    try:
        mw=Gui.getMainWindow(); mw.resize(1700,1050); calm(40)
        for w in os.environ['VUES'].split(','):
            if w in('base','tout'):   # axes of these two: X east, Y toward the pole, Z up
                d=ouvre(m.HAUT[w][0]); vue(d,f'{w}-sud-est',(-1,1.15,-.55)); vue(d,f'{w}-sud-ouest',(1,1.15,-.55)); vue(d,f'{w}-nord-ouest',(1,-1.1,-.6))
            elif w.startswith('reglages-'):   # the table at work: latitude, azimuth, AD, DEC
                h=w[9:]; d=ouvre(m.HAUT[h][0]); R=d.getObject('Reglages')
                for nom,v in(('lat20',(20,0,0,0)),('lat65',(65,0,0,0)),('pointe',(48,8,-50,60)) if h=='tout' else ('azimut',(48,8))):
                    for k,x in zip(('Latitude','Azimut','AD','DEC'),v):
                        if hasattr(R,k): setattr(R,k,x)
                    d.recompute(); vue(d,f'{h}-{nom}',(-1,1.15,-.4)); dit(nom,R.lat,R.az,round(R.tours_altitude,2))
            elif w.startswith('fenetre24-'):
                h=w[10:]; d=ouvre(m.HAUT[h][0]); vue(d,'tmp',(-1,1.15,-.55),t=(300,200)); a=d.getObject('Assemblage')
                for t in mw.findChildren(QtWidgets.QTreeWidget):
                    for n in(d.Label,a.Label):
                        L=t.findItems(n,QtCore.Qt.MatchExactly|QtCore.Qt.MatchRecursive)
                        if L: L[0].setExpanded(True); calm(3)
                    if t.topLevelItemCount(): t.setColumnWidth(0,430); t.scrollToTop()
                Gui.Selection.clearSelection(); Gui.Selection.addSelection(d.getObject('Reglages'))
                for _ in range(30): calm(1); QtCore.QThread.msleep(40)
                calm(40); mw.grab().save(IMG+w+'.png'); dit(w)
            elif w in m.HAUT:
                d=ouvre(m.HAUT[w][0]); vue(d,f'{w}-avant',(1,1.1,-.7)); vue(d,f'{w}-arriere',(-1,1.0,-.6)); vue(d,f'{w}-dessous',(-.8,-1,.8))
            if w.startswith('ouvert-'):   # without the plates: what is inside
                h=w[7:]; d=ouvre(m.HAUT[h][0])
                for o in d.Objects:
                    if o.Label.startswith(('A03 ','A05 ','2b ','C14','C21','Visserie - 2 ')) : o.ViewObject.Visibility=False
                vue(d,w+'-cote',(1,1.1,-.7)); vue(d,w+'-arriere',(-1,1.0,-.6))
            if w.startswith('cables-'):   # wiring in place: chassis A, plates and boards hidden, then seen from the top
                h=w[7:]; d=ouvre(m.HAUT[h][0]); n=('A03 ','A05 ','A06 ','2b ','C14','C21','C10','C09','Visserie - 2 ','A04 ','v2.3 Butyle','Kit v2.3 - ')
                for o in d.Objects:
                    if o.Label.startswith(n): o.ViewObject.Visibility=False
                vue(d,w+'-moteurs',(.55,1.1,-.35)); vue(d,w+'-cote-frein',(.75,-1,-.35))
                for o in d.Objects:
                    if o.Label.startswith(('PCB01','B02','B03','C17 Antenne','C13','A02 ','S11','S10','S17','Visserie - 5 ')): o.ViewObject.Visibility=False
                vue(d,w+'-dessus',(.12,.35,-1)); vue(d,w+'-sans-carte',(.4,1,-.75))
            if w.startswith('fenetre-'):
                h=w[8:]; d=ouvre(m.HAUT[h][0]); vue(d,'tmp',(1,1.1,-.7),t=(300,200)); a=d.getObject('Assemblage')
                for t in mw.findChildren(QtWidgets.QTreeWidget):
                    it=QtWidgets.QTreeWidgetItemIterator(t)
                    while it.value():
                        q=it.value(); n=q.text(0)
                        if n==a.Label or n.startswith(('Liaisons','1 Pied','3 Axe AD')) or q.parent() is None: q.setExpanded(True)
                        it+=1
                    if t.topLevelItemCount(): t.setColumnWidth(0,430)
                calm(20); mw.grab().save(IMG+w+'.png'); dit(w)
            if w.startswith('tourne-'):
                h=w[7:]; d=ouvre(m.HAUT[h][0]); V=App.Vector
                for ad,dec,nom in((60,40,'a'),(-60,-70,'b')):
                    T=App.Placement(V(),App.Rotation(V(0,0,1),ad)); D=App.Placement(V(),App.Rotation(V(1,0,0),dec),V(0,0,70))
                    K=[o for o in d.getObject('Assemblage').Group if o.TypeId=='Assembly::AssemblyLink']; P={o.Name:App.Placement(o.Placement) for o in K}
                    for o in K:
                        if o.Name.startswith('SE_pied'): continue
                        o.Placement=T*(D if o.Name.startswith('SE_plat') else App.Placement())*o.Placement
                    r=d.getObject('Assemblage').solve(); vue(d,f'{w}-{nom}',(1,1.1,-.7)); dit('solve',r)
                    for o in K: o.Placement=P[o.Name]
            if w in m.se(): d=ouvre(m.se()[w]['file']); vue(d,'se-'+w,(1,1.1,-.8))
            for n in list(App.listDocuments()): App.closeDocument(n)
        dit('done')
    except Exception: dit(traceback.format_exc())
    for n in list(App.listDocuments()): App.closeDocument(n)
    QtCore.QTimer.singleShot(200,Gui.getMainWindow().close)
QtCore.QTimer.singleShot(1500,go)
