"""Run in a FreeCAD window (freecad couleurs.py): puts the colours in every file, hides sketches and axes, saves. LOT=pieces|se|haut (HAUT=v20,kits,base)."""
import FreeCAD as App, FreeCADGui as Gui, os, sys, json, glob, traceback
from PySide import QtCore
O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); O+='/'; sys.path.insert(0,O); import monture as m, noms, re; sys.path.append(App.getHomePath()+'Mod/Assembly'); import JointObject
def awake():
    """macOS slows down a window that is behind the others: tell it that this one is working"""
    if sys.platform!='darwin': return
    from ctypes import cdll,c_void_p,c_char_p,c_uint64
    o=cdll.LoadLibrary('/usr/lib/libobjc.A.dylib'); o.objc_getClass.restype=o.sel_registerName.restype=c_void_p; o.objc_getClass.argtypes=o.sel_registerName.argtypes=[c_char_p]
    def call(t,name,*a,k=()): f=o.objc_msgSend; f.restype=c_void_p; f.argtypes=[c_void_p,c_void_p,*k]; return f(t,o.sel_registerName(name),*a)
    why=call(o.objc_getClass(b'NSString'),b'stringWithUTF8String:',b'colours of the HEMY files',k=(c_char_p,)); return call(call(call(o.objc_getClass(b'NSProcessInfo'),b'processInfo'),b'beginActivityWithOptions:reason:',0xFF00EFFFFF,why,k=(c_uint64,c_void_p)),b'retain')
awake()
log=open(os.environ.get('IMGLOG','/tmp/couleurs.log'),'w'); dit=lambda *a:(log.write(' '.join(map(str,a))+'\n'),log.flush())
ESSAI={m.codes.fichier(c) for c in('A01','A03','A08','C10')}  # the first four parts: their features already have clear names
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
    d=App.openDocument(m.RACINE+f+'.FCStd'); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); c=m.C[coul]; v20={a:l for a,l,_ in m.P20.values()}|{m.codes.fichier(c):m.codes.label(c) for c in('A05b','A13')}; en=m.codes.ONSHAPE.get(m.codes.code(f),'')
    if f in v20 and b.Label!=v20[f]:
        if f not in ESSAI:
            for o,a,n in noms.renomme(b,en): o.Label=n
        b.Label=v20[f]; b.Label2=('PETG, 3D printed' if coul=='imprime' else 'Bought part, aluminium' if v20[f].startswith('C10') else 'Aluminium 6061-T6, machined')+'. Its name in Onshape: '+en
    if not f.startswith('parts/mount/'):
        for o in d.Objects:
            if o.TypeId=='PartDesign::Body' and o is not b and o!=b: o.Visibility=False; o.ViewObject.Visibility=False   # tool bodies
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
        if o.TypeId in('App::Link','App::Part','Assembly::AssemblyLink','Assembly::AssemblyObject') and not any(e[0]=='Visibility' for e in o.ExpressionEngine): o.Visibility=o.ViewObject.Visibility=o.Name not in getattr(m,'HIDDEN',())   # not the parts that Settings shows or hides. HIDDEN: an option, hidden
        if o.TypeId=='App::Origin': o.ViewObject.Visibility=False
        if hasattr(o,'JointType'): JointObject.ViewProviderJoint(o.ViewObject); o.ViewObject.Visibility=False   # icon and double-click: a joint made without a window has none
        if hasattr(o,'ObjectToGround'): JointObject.ViewProviderGroundedJoint(o.ViewObject); o.ViewObject.Visibility=False
    v=Gui.getDocument(d.Name).activeView(); v.viewIsometric(); Gui.SendMsgToActiveView('ViewFit'); calm(); d.save(); dit(f,'forced colours',n); [App.closeDocument(x) for x in list(App.listDocuments())]
def go():
    try:
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); L=os.environ['LOT']
        FI=Filtre(os.environ.get('FILTRE',''))
        if L=='pieces':
            for a,l,c in list(m.P20.values())+[(m.codes.fichier('A05b'),'','plaque'),(m.codes.fichier('A13'),'','mobile')]:
                if FI.ok(a): piece(a,c); dit(a)
            for a,c in m.PK.values():
                if FI.ok(a): piece(a,c); dit(a)
            for j in sorted(glob.glob(O+'json/couleurs/*.json')):
                if FI.ok(j): biblio(j); dit(j)
        if L=='se':
            for k,s in m.se().items():
                if FI.ok(s['file']): assemblage(s['file'])
        if L=='haut':
            for h,(f,_) in m.HAUT.items():
                if h in os.environ.get('HAUT','v20,kits,base,v21,all').split(','): assemblage(f)
        dit('done')
    except Exception: dit(traceback.format_exc())
    for n in list(App.listDocuments()): App.closeDocument(n)
    QtCore.QTimer.singleShot(200,Gui.getMainWindow().close)
QtCore.QTimer.singleShot(1500,go)
