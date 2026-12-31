"""What changed on the machined parts of v2.0 after the Onshape model of 2025: remarks of the builders (GitHub discussion 59), 30 December 2026.
A01, A02   corner relief in the seats of the corner cubes: a round cutter leaves a radius there, and the sharp corner of the cube stood on it
A11        square end for the pocket of the 12 V board PCB08: the round end stopped the two corners of the board
A12        round edges on the centre hole, where the cables pass
parts.py and pulley.py call apply() on a part they have just made.
PIECES=A01,A12 ./fc.sh $PWD/changes.py     puts the changes into the saved parts and writes their STEP files. SAVE_TO=<folder> writes both there instead. A part that has its change already is only exported again.
Then tools/step_names.py and tools/step_colors.py, the groups that hold the part, the colours and properties.py: see README.md."""
import math, os, sys
import FreeCAD as App, Part, Sketcher
V=App.Vector; C=Sketcher.Constraint
SOURCE='GitHub discussion 59. Not in the Onshape model'

def dim(var,*names): return next(f'Dimensions.{n}' for n in names if n in var.PropertiesList)      # parts.py still gives French names, the saved parts have English ones
def var_of(doc): return next(o for o in doc.Objects if o.TypeId=='App::VarSet')
def new_dim(var,name,value,text):
    if name not in var.PropertiesList: var.addProperty('App::PropertyLength',name,'Main dimensions',text)
    setattr(var,name,value)
def sketch(body,label,why,rotation=App.Rotation(),z=None):
    """empty sketch parallel to XY; z = expression of its height"""
    o=body.newObject('Sketcher::SketchObject','Sketch'); o.Label=label; o.Label2=why; o.AttachmentSupport=[(next(f for f in body.Origin.OriginFeatures if f.Role=='XY_Plane'),'')]; o.MapMode='FlatFace'
    o.AttachmentOffset=App.Placement(V(),rotation); o.setExpression('AttachmentOffset.Base.z',z); body.Document.recompute(); return o
def put(o,c,ex=None):
    i=o.addConstraint(c); r=o.solve()
    if r or o.RedundantConstraints or o.ConflictingConstraints: raise RuntimeError(f'{o.Label}: constraint {c.Type} refused ({r})')
    if ex: o.setExpression(f'Constraints[{i}]',ex)
def pocket(body,label,why,sk,depth):
    f=body.newObject('PartDesign::Pocket','Pocket'); f.Label=label; f.Label2=why; f.Profile=sk; f.Type='Length'; f.setExpression('Length',depth) if isinstance(depth,str) else setattr(f,'Length',depth); return f

def relief(doc,body,corners):
    """corners = (x, y, direction of the seat in x, in y). The circle passes through the corner, so the sharp corner of the cube is free and the two walls keep their place"""
    v=var_of(doc); new_dim(v,'relief_diameter',3,'Corner relief of the seats of the corner cubes: diameter of the cutter')
    o=sketch(body,'Sketch - corner relief of the seats',SOURCE,z=dim(v,'thickness','epaisseur')); r=1.5; k=.70710678
    for i,(x,y,a,b) in enumerate(corners):
        o.addGeometry(Part.Circle(V(x+a*r*k,y+b*r*k),V(0,0,1),r),False)
        put(o,C('Equal',0,i)) if i else put(o,C('Diameter',0,2*r),'Dimensions.relief_diameter')
        for t,c,s in(('DistanceX',x,a),('DistanceY',y,b)): put(o,C(t,-1,1,i,3,c+s*r*k),f'{c} mm {"+" if s>0 else "-"} Dimensions.relief_diameter / 2 * {k}')
    return [pocket(body,'Pocket - corner relief of the seats','A cutter of 3 mm reaches the corner: the cube goes down flat, without a file. '+SOURCE,o,dim(v,'cubes_depth','cubes_profondeur'))]
def board_end(doc,body):
    """the board PCB08 is 12 wide and ends 6 beyond the axis, with two corners cut at 1 mm. Seen from the reducer: 0.5 of play all round, R3 for a cutter of 6"""
    v=var_of(doc); o=sketch(body,'Sketch - square end of the board pocket',SOURCE,App.Rotation(V(1,0,0),180),dim(v,'seat_depth','logement_profondeur')); w,h,r=6.5,6.5,3.0
    L=lambda a,b:o.addGeometry(Part.LineSegment(V(*a),V(*b)),False); A=lambda x,y,a0,a1:o.addGeometry(Part.ArcOfCircle(Part.Circle(V(x,y),V(0,0,1),r),a0,a1),False); q=math.pi/2
    base,right,ar,top,al,left=L((-w,0),(w,0)),L((w,0),(w,h-r)),A(w-r,h-r,0,q),L((w-r,h),(r-w,h)),A(r-w,h-r,q,2*q),L((-w,h-r),(-w,0))
    put(o,C('Coincident',base,2,right,1)); put(o,C('Tangent',right,2,ar,1)); put(o,C('Tangent',ar,2,top,1)); put(o,C('Tangent',top,2,al,1)); put(o,C('Tangent',al,2,left,1)); put(o,C('Coincident',left,2,base,1))
    put(o,C('Vertical',right)); put(o,C('Vertical',left)); put(o,C('Horizontal',top)); put(o,C('Equal',ar,al)); put(o,C('Radius',ar,r)); put(o,C('PointOnObject',base,1,-1)); put(o,C('Symmetric',base,1,base,2,-2)); put(o,C('DistanceX',base,1,base,2,2*w)); put(o,C('DistanceY',base,1,top,1,h))
    return [pocket(body,'Pocket - square end of the board pocket','The board PCB08 goes in without a file. '+SOURCE,o,5)]
def round_hole(doc,body):
    v=var_of(doc); new_dim(v,'passage_rounding',.5,'Radius of the two edges of the centre hole'); tip=body.Tip; R=v.getPropertyByName(dim(v,'passage_diameter','diametre_passage').split('.')[1]).Value/2
    e=[f'Edge{n}' for n,x in enumerate(tip.Shape.Edges,1) if type(x.Curve).__name__=='Circle' and abs(x.Curve.Radius-R)<1e-6]; assert len(e)==2,e
    f=body.newObject('PartDesign::Fillet','Fillet'); f.Label='Fillet - edges of the centre hole'; f.Label2='The cables pass here and rub: no sharp edge. '+SOURCE; f.Base=(tip,e); f.setExpression('Radius','Dimensions.passage_rounding'); return [f]

CHANGES={'A01':lambda d,b:relief(d,b,[(x,s*y,a,s*t) for s in(1,-1) for x,y,a,t in((-36,37.7,-1,1),(38,37.7,1,1),(-36,33.3,-1,-1),(-36,20.7,-1,1))]),
         'A02':lambda d,b:relief(d,b,[(x,s*y,a,s) for s in(1,-1) for x,y,a in((-37,37.7,-1),(53,21,1))]),
         'A11':board_end,'A12':round_hole}
def done(body): return any(SOURCE in (getattr(o,'Label2','') or '') for o in body.Group)
def apply(code,doc,body):
    """adds the change of this part, if it has one and does not hold it yet; says how much metal went away"""
    if code not in CHANGES or done(body): return 0
    before=body.Shape.Volume; F=CHANGES[code](doc,body); doc.recompute()
    for o in body.Group:
        if o.TypeId.startswith(('Sketcher','PartDesign')) and o is not body.Tip: o.Visibility=False
    bad=[o.Label for o in doc.Objects if 'Invalid' in o.State or 'Error' in o.State]+[o.Label for o in body.Group if o.TypeId.startswith('Sketcher') and SOURCE in o.Label2 and o.DoF]
    if bad or not body.Shape.isValid() or len(body.Shape.Solids)!=1 or body.Tip is not F[-1]: raise RuntimeError(f'{code}: {bad}')
    return before-body.Shape.Volume
def export(body,code,folder=None):
    """the published STEP file, with a neutral header"""
    os.environ.setdefault('KIT_DONE','1'); import codes, Import; from kitlib import entete,STEPS
    name=codes.simple(codes.label(code)); f=f'{folder}/{name}.step' if folder else STEPS+codes.publie(code); d=App.newDocument('step',hidden=True); o=d.addObject('Part::Feature','x'); o.Label=name; o.Shape=body.Shape.Solids[0].copy()
    Import.export([o],f); App.closeDocument(d.Name); entete(f,name); return f

if os.environ.get('PIECES') and not os.environ.get('CHANGES_DONE'):
    os.environ['CHANGES_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import codes
    def run(code):
        to=os.environ.get('SAVE_TO'); f=f'{os.path.dirname(H)}/{codes.fichier(code)}.FCStd'; d=App.openDocument(f); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); gone=apply(code,d,b)
        d.saveAs(f'{to}/{os.path.basename(f)}') if to else d.save() if gone else None; s=export(b,code,to); r=Part.Shape(); r.read(s); x=b.Shape
        print(f'CHANGED {code} metal removed {gone:.2f} mm3, volume {x.Volume:.3f} STEP {r.Volume:.3f}, faces {len(x.Faces)}/{len(r.Faces)}, solids {len(r.Solids)}, valid {r.isValid()}',flush=True)
    for code in os.environ['PIECES'].split(','):
        try: run(code)
        except Exception as e: print(f'FAIL {code}: {e}',flush=True)
    os._exit(0)
