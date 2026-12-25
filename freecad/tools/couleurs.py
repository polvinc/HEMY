"""Run in a FreeCAD window (freecad couleurs.py): puts the colours in every file, hides sketches and axes, saves. LOT=pieces|se|haut."""
import FreeCAD as App, FreeCADGui as Gui, os, sys, json, glob, traceback
from PySide import QtCore
O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); O+='/'; sys.path.insert(0,O); import monture as m, noms, re; sys.path.append(App.getHomePath()+'Mod/Assembly'); import JointObject
log=open(os.environ.get('IMGLOG','/tmp/couleurs.log'),'w'); dit=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush())
ESSAI={'parts/mount/HEMY2 - Main frame A','parts/mount/HEMY2 - Lateral A','parts/mount/HEMY2 - Motor Support','parts/mount/HEMY2 - Cube M4 12x12x12'}  # the first four parts: their features already have clear names
class Filtre(str):
    """'a|b' in FILTRE: one of the texts is enough"""
    def ok(s,t): return any(x in t for x in s.split('|'))
def calm(n=6):
    for _ in range(n): QtCore.QCoreApplication.processEvents(QtCore.QEventLoop.AllEvents,20)
def mat(c): a=App.Material(); a.DiffuseColor=(*c,0.); a.AmbientColor=(*[x*.35 for x in c],0.); a.SpecularColor=(.35,.35,.35,0.); a.Shininess=.35; return a
def cache(d):
    for o in d.Objects:
        if o.TypeId in('App::Origin',) or o.TypeId.startswith('Sketcher'): o.ViewObject.Visibility=False
def piece(f,coul):
    d=App.openDocument(m.RACINE+f+'.FCStd'); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); c=m.C[coul]; v20={a:l for a,l,_ in m.P20.values()}|{'parts/mount/HEMY2 - Top plate without antennas':'A05 bis Plaque supérieure sans antennes','parts/mount/HEMY2 - SWB-003-shaft coupling':'A13 Accouplement de l\'arbre du frein'}
    if f in v20 and b.Label!=v20[f]:
        if f not in ESSAI:
            for o,a,n in noms.renomme(b,os.path.basename(f)[8:]): o.Label=n
        b.Label=v20[f]; b.Label2='Onshape : '+os.path.basename(f)[8:]+(' · impression 3D' if coul=='imprime' else ' · aluminium, usinage')
    if not f.startswith('parts/mount/'):
        for o in d.Objects:
            if o.TypeId=='PartDesign::Body' and o is not b and o!=b: o.Visibility=False; o.ViewObject.Visibility=False   # tool bodies
            if not o.TypeId.startswith(('PartDesign','Sketcher')): continue
            n=re.sub(r'(\d)\.(\d)',r'\1,\2',o.Label); o.Label=n if n!=o.Label else o.Label
    for o in [b]+[o for o in d.Objects if o.TypeId.startswith('PartDesign::') and hasattr(o,'Shape')]: o.ViewObject.ShapeAppearance=(mat(c),)
    for o in d.Objects:
        if o.TypeId.startswith('PartDesign::') and o not in(b,b.Tip): o.ViewObject.Visibility=False
    b.Visibility=True; b.Tip.Visibility=True; cache(d); Gui.getDocument(d.Name).activeView().viewIsometric(); Gui.SendMsgToActiveView('ViewFit'); d.save(); App.closeDocument(d.Name)
def biblio(j):
    f=os.path.basename(j)[:-5].replace('__','/'); d=App.openDocument(m.RACINE+f+'.FCStd'); T=json.load(open(j))
    for k,c in T.items():
        o=d.getObject(k)
        if isinstance(c[0],list): o.ViewObject.ShapeAppearance=tuple(q for n,x in c for q in [mat(x)]*n)
        else: o.ViewObject.ShapeAppearance=(mat(c),)
    if f in m.CAB:   # cables: only the finished cables are visible, not their paths and sections
        for o in d.Objects: o.ViewObject.Visibility=o.TypeId=='Part::Compound'
        for o in d.Objects:
            if o.TypeId=='Part::Compound': o.ViewObject.Deviation=.5; o.ViewObject.AngularDeflection=28.5   # finer = slow to open
    Gui.getDocument(d.Name).activeView().viewIsometric(); Gui.SendMsgToActiveView('ViewFit'); d.save(); App.closeDocument(d.Name)
def assemblage(f):
    d=App.openDocument(m.RACINE+f+'.FCStd'); n=0
    for o in d.Objects:
        if o.TypeId=='App::Link':
            src=o.getLinkedObject(True); g=os.path.basename(src.Document.FileName)[:-6]
            if g in ESSAI: o.ViewObject.OverrideMaterial=True; o.ViewObject.ShapeAppearance=(mat(m.C[next(c for a,l,c in m.P20.values() if a==g)]),); n+=1
            if g in ESSAI and o.ElementCount: k=mat(m.C[next(c for a,l,c in m.P20.values() if a==g)]); o.ViewObject.OverrideMaterialList=[True]*o.ElementCount; o.ViewObject.MaterialList=[k]*o.ElementCount
        if o.TypeId in('App::Link','App::Part','Assembly::AssemblyLink','Assembly::AssemblyObject'): o.Visibility=o.ViewObject.Visibility=o.Name not in ['SE_'+k for k in m.CACHE24]
        if o.TypeId=='App::Origin': o.ViewObject.Visibility=False
        if hasattr(o,'JointType'): JointObject.ViewProviderJoint(o.ViewObject); o.ViewObject.Visibility=False   # icon and double-click: a joint made without a window has none
        if hasattr(o,'ObjectToGround'): JointObject.ViewProviderGroundedJoint(o.ViewObject); o.ViewObject.Visibility=False
    v=Gui.getDocument(d.Name).activeView(); v.viewIsometric(); Gui.SendMsgToActiveView('ViewFit'); calm(); d.save(); dit(f,'couleurs forcées',n); [App.closeDocument(x) for x in list(App.listDocuments())]
def go():
    try:
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); L=os.environ['LOT']
        FI=Filtre(os.environ.get('FILTRE',''))
        if L=='pieces':
            for a,l,c in list(m.P20.values())+[('parts/mount/HEMY2 - Top plate without antennas','','plaque'),('parts/mount/HEMY2 - SWB-003-shaft coupling','','mobile')]:
                if FI.ok(a): piece(a,c); dit(a)
            for a,c in m.PK.values():
                if FI.ok(a): piece(a,c); dit(a)
            for j in sorted(glob.glob(O+'json/couleurs/*.json')):
                if FI.ok(j): biblio(j); dit(j)
        if L=='se':
            for k,s in m.se().items():
                if FI.ok(s['file']): assemblage(s['file'])
        if L=='haut':
            for f,_,_ in m.HAUT.values():
                if FI.ok(f): assemblage(f)
        dit('done')
    except Exception: dit(traceback.format_exc())
    for n in list(App.listDocuments()): App.closeDocument(n)
    QtCore.QTimer.singleShot(200,Gui.getMainWindow().close)
QtCore.QTimer.singleShot(1500,go)
