"""Read ASM_HEMY2.step with names and colours; one BREP per different component + index.json (path, placement, colour, volume, box)."""
import sys,json,os,re,time,hashlib
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorTool, XCAFDoc_ColorSurf, XCAFDoc_ColorGen
from OCP.TDF import TDF_Label
from OCP.collections import Sequence_TDF_Label as TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.Quantity import Quantity_Color, Quantity_TOC_sRGB
from OCP.BRepTools import BRepTools
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.TopLoc import TopLoc_Location
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); t0=time.time()
doc=TDocStd_Document(TCollection_ExtendedString('x')); r=STEPCAFControl_Reader(); r.SetColorMode(True); r.SetNameMode(True)
print('read',r.ReadFile(src),round(time.time()-t0)); r.Transfer(doc); print('transfer',round(time.time()-t0),flush=True)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); ct=XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
def name(l):
    a=TDataStd_Name()
    return re.sub(r'^(?:PW|SD|HM|CW)-\d+ ','',a.Get().ToExtString()) if l.FindAttribute(TDataStd_Name.GetID_s(),a) else ''      # monture.py looks for the names without the number
def colour(l):
    c=Quantity_Color()
    for t in (XCAFDoc_ColorSurf,XCAFDoc_ColorGen):
        if XCAFDoc_ColorTool.GetColor_s(l,t,c): return [round(x,3) for x in c.Values(Quantity_TOC_sRGB)]
def mat(loc): T=loc.Transformation(); return [[round(T.Value(i,j),9) for j in(1,2,3,4)] for i in(1,2,3)]
index=[]; defs={}
def entry(l):
    from OCP.TCollection import TCollection_AsciiString
    from OCP.TDF import TDF_Tool
    s=TCollection_AsciiString(); TDF_Tool.Entry_s(l,s); return s.ToCString()
def walk(l,loc,path):
    ref=TDF_Label(); d=l
    if st.IsReference_s(l): st.GetReferredShape_s(l,ref); d=ref
    if st.IsAssembly_s(d):
        s=TDF_LabelSequence(); st.GetComponents_s(d,s)
        for i in range(1,s.Length()+1): c=s.Value(i); walk(c,loc.Multiplied(st.GetLocation_s(c)),path+[name(c)])
        return
    e=entry(d)
    if e not in defs:
        sh=st.GetShape_s(d); g=GProp_GProps(); BRepGProp.VolumeProperties_s(sh,g); b=Bnd_Box(); BRepBndLib.Add_s(sh,b)
        fn=hashlib.md5(e.encode()).hexdigest()[:10]+'.brep'; BRepTools.Write_s(sh,os.path.join(out,fn))
        fc=None
        s=TDF_LabelSequence(); st.GetSubShapes_s(d,s); cols=[colour(s.Value(i)) for i in range(1,s.Length()+1)]; cols=[c for c in cols if c]
        defs[e]=dict(name=name(d),file=fn,vol=round(g.Mass(),3),box=[round(x,3) for p in(b.CornerMin(),b.CornerMax()) for x in(p.X(),p.Y(),p.Z())],col=colour(d),sub=cols[:3],type=str(sh.ShapeType()))
    index.append(dict(path=path,defn=e,m=mat(loc),col=colour(l)))
s=TDF_LabelSequence(); st.GetFreeShapes(s)
for i in range(1,s.Length()+1): walk(s.Value(i),TopLoc_Location(),[])
json.dump(dict(defs=defs,index=index),open(os.path.join(out,'index.json'),'w'),ensure_ascii=False)
print('leaves',len(index),'defs',len(defs),round(time.time()-t0))
