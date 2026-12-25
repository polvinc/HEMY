"""Run in the FreeCAD window (freecad images.py): colours, pictures of each part from both sides, tree and one sketch; then quit.
PARTS="Dovetail|Motor Support" limits the parts (English names); the parts are saved with their colours."""
import FreeCAD as App, FreeCADGui as Gui, os, sys, traceback
from PySide import QtCore, QtWidgets
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/' if '__file__' in globals() else os.path.dirname(os.environ['HEMY_OUTILS'])+'/'
sys.path.insert(0,O+'tools'); import codes
METAL,PRINT,STEEL=(.72,.76,.80),(.90,.62,.30),(.45,.62,.82)
COL={'Bottom plate':STEEL,'Top plate':STEEL,'Top plate without antennas':STEEL,'Lateral B':STEEL,'Main frame B':METAL,'Dovetail':METAL,'Dovetail Fix':METAL,'Output DC base':METAL,'Brake support':METAL,'Pulley 70Ts CNC':METAL,'SWB-003-shaft coupling':METAL,'I3D - Antenna Support':PRINT,'I3D - Dovetail PCB cover':PRINT,'I3D - GPS cover':PRINT}
if os.environ.get('PARTS'): COL={k:v for k,v in COL.items() if k in os.environ['PARTS'].split('|')}
def calm(n=12):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
log=open(os.environ.get('IMGLOG',O+'tools/images.log'),'w')
def go():
    try:
        mw=Gui.getMainWindow(); mw.resize(1600,1000)
        calm(60)
        for n,c in COL.items():
            f=codes.modele('2',n); nom=os.path.basename(f); d=App.openDocument(O+f+'.FCStd'); g=Gui.getDocument(d.Name); v=g.activeView(); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body')
            for o in d.Objects:
                if o.TypeId.startswith('PartDesign::') and hasattr(o.ViewObject,'ShapeColor'): o.ViewObject.ShapeColor=c
                if o.TypeId=='App::Origin' or o.TypeId.startswith('Sketcher') or (o.TypeId.startswith('PartDesign::') and o not in(b,b.Tip)): o.ViewObject.Visibility=False
            b.ViewObject.Visibility=True; b.Tip.ViewObject.Visibility=True; b.ViewObject.LineWidth=1.5
            v.viewIsometric(); calm(); q=App.Rotation(*v.getCameraOrientation().Q); v.setCameraOrientation((App.Rotation(App.Vector(1,0,0),180)*q).Q); calm(); v.fitAll(); calm(); v.saveImage(f'{O}pictures/{nom} - dessous.png',1300,1000,'White')
            v.viewIsometric(); calm(40); v.fitAll(); calm(40); v.saveImage(f'{O}pictures/{nom}.png',1300,1000,'White'); d.save(); log.write(n+'\n'); log.flush()
            if n=='Dovetail':
                for t in mw.findChildren(QtWidgets.QTreeWidget):
                    if t.topLevelItemCount(): t.expandAll()
                calm(20); mw.grab().save(O+'pictures/fenetre-queue-aronde.png')
                s=next(o for o in d.Objects if o.Label.startswith('Esquisse 4')); g.setEdit(s.Name); calm(20); Gui.SendMsgToActiveView('ViewFit'); calm(20); mw.grab().save(O+'pictures/fenetre-queue-aronde-esquisse.png'); g.resetEdit(); calm()
            App.closeDocument(d.Name)
        log.write('done\n')
    except Exception: log.write(traceback.format_exc())
    log.close()
    for n in list(App.listDocuments()): App.closeDocument(n)
    QtCore.QTimer.singleShot(200,Gui.getMainWindow().close)
QtCore.QTimer.singleShot(2000,go)
