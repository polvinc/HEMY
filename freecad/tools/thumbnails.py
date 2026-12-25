"""Run in a FreeCAD window (gui.sh thumbnails.py): one small picture per part, for the order pages.
OUT=<root of the repository>: mount/pictures/parts/A01.png, upgrades/power/pictures/parts/PW-01.png... PARTS=PW-|SD-0 limits the numbers; FROM=1,1,1 changes the side."""
import FreeCAD as App, FreeCADGui as Gui, os, sys, traceback
from PySide import QtCore, QtGui
O=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.environ['HEMY_OUTILS']; sys.path.insert(0,O); import codes
R=os.path.dirname(O)+'/'; OUT=os.environ.get('OUT',os.path.dirname(os.path.dirname(O)))+'/'; W,H=420,315
METAL,DARK,PRINT,BRASS=(.74,.78,.82),(.30,.33,.37),(.95,.55,.20),(.86,.70,.36)
# side from which the part is seen (x, y, z); the others are seen from (1,-1,.8)
SIDE={}
def calm(n=8):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
log=open(os.environ.get('IMGLOG','/tmp/thumbnails.log'),'w')
def dossier(c): d=codes.dossier(c); return OUT+('mount' if d=='mount' else 'upgrades/'+d)+'/pictures/parts/'
def colour(c):
    if c in('PB-B06','PB-B07','PB-B08'): return BRASS
    if c in('PB-B10A','PB-B10B'): return DARK
    return PRINT if c[0]=='B' or c.startswith(('PB-P','HM-')) or c in('PW-02','PW-03','PW-04','PW-05','PW-06','PW-07','PW-08','PW-09','PW-10','PW-11','PW-12','SD-03','SD-04','SD-05') else METAL
def go():
    try:
        mw=Gui.getMainWindow(); mw.resize(1200,900); P=App.ParamGet('User parameter:BaseApp/Preferences/View'); P.SetBool('ShowNaviCube',False); P.SetInt('AntiAliasing',3); P.SetBool('CornerCoordSystem',False); calm(30); L=os.environ.get('PARTS','').split('|')
        for c in codes.PIECES:
            if not c.startswith(tuple(L)): continue
            f=R+codes.fichier(c)+'.FCStd'
            if not os.path.exists(f): log.write('absent '+c+'\n'); continue
            d=App.openDocument(f); g=Gui.getDocument(d.Name); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); v=g.activeView()
            for o in d.Objects:
                if o.TypeId=='App::Origin' or o.TypeId.startswith('Sketcher') or (o.TypeId.startswith('PartDesign::') and o not in(b,b.Tip)): o.ViewObject.Visibility=False
            b.ViewObject.Visibility=True; b.Tip.ViewObject.Visibility=True; q=App.Material(); k=colour(c); q.DiffuseColor=(*k,0.); q.AmbientColor=(*[x*.4 for x in k],0.); q.SpecularColor=(.25,.25,.25,0.); q.Shininess=.3
            for o in(b,b.Tip): o.ViewObject.ShapeAppearance=(q,); o.ViewObject.LineWidth=3; o.ViewObject.Deviation=.1
            D=App.Vector(*map(float,os.environ['FROM'].split(','))) if os.environ.get('FROM') else App.Vector(*SIDE.get(c,(1,-1,.8))); z=D.normalize(); u=App.Vector(0,0,1); x=u.cross(z).normalize(); y=z.cross(x)
            v.setCameraType('Orthographic'); v.setCameraOrientation(App.Rotation(App.Matrix(x.x,y.x,z.x,0,x.y,y.y,z.y,0,x.z,y.z,z.z,0,0,0,0,1)).Q); calm(); v.fitAll(); calm(); n=os.environ.get('SUFFIX',''); p=dossier(c)+c+n+'.png'; os.makedirs(os.path.dirname(p),exist_ok=True)
            v.saveImage(p,W*4,H*4,'White'); I=QtGui.QImage(p).convertToFormat(QtGui.QImage.Format_RGB32).scaled(W,H,QtCore.Qt.KeepAspectRatio,QtCore.Qt.SmoothTransformation); I.convertToFormat(QtGui.QImage.Format_Indexed8).save(p,'PNG',0); codes.propre(p); log.write(c+'\n'); log.flush(); App.closeDocument(d.Name)
        log.write('done\n')
    except Exception: log.write(traceback.format_exc())
    log.close(); [App.closeDocument(n) for n in list(App.listDocuments())]; QtCore.QTimer.singleShot(200,Gui.getMainWindow().close)
QtCore.QTimer.singleShot(1500,go)
