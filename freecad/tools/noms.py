"""Clear feature names for the v2.0 parts: one number per operation in the order of the tree, the dimension, then what the operation is for.
The Onshape name stays in the description (Label2)."""
import re
GEN={'screws of the reducer':'screws of the reducer','Ø4 holes':'screws of the corner cubes','Ø4 holes of the cubes':'screws of the corner cubes','recesses for the cubes':'recesses for the corner cubes','fixing holes':'fixing screws'}
PAR={'Dovetail':{'profile of the dovetail':'Vixen and Losmandy profile','body':'body','Ø45.1 recess':'Ø45.1 recess, reducer side','Ø3 holes on Ø54':'Ø3 screws of the reducer on Ø54','Ø6 counterbores':'Ø6 counterbores for the reducer screws','clearances from z 31':'flared Losmandy entries (z 31)','clearances from z 24.5':'flared Vixen entries (z 24.5)',
       'bores for the Dovetail Fix':'clamp bores','opening of the bores':'opening of the clamp bores','recess for the PCB cover':'recess for the board cover','pocket 10 x 17':'pocket for the 12 V connector','pocket 9.5 x 11':'pocket for the USB-C connector','passage in the front face':'passage for the USB-C plug in the front face','rainure 10 x 45':'groove for the wires 10 x 45',
       'Ø2 pilot holes':'Ø2 pilot holes for the board cover','M5 threads in the front face':'accessories on the front face','M6 threads of the Dovetail Fix':'clamp knobs','M3 threads of the PCB cover':'screws of the board cover','R2 of the bores':'clamp bores R2'},
     'Dovetail Fix':{'cylindre':'cylindrical body','Ø6 hole':'passage for the Ø6 knob','open counterbore 8.2 mm':'open recess for the spring 8.2 mm'},
     'Output DC base':{'body and Ø3 holes':'body and Ø3 reducer screws','Ø6 counterbores':'Ø6 counterbores for the reducer screws','Ø45.5 recess':'Ø45.5 recess, reducer side','rainure 13 mm':'recess for the 12 V board','four Ø4 holes in line':'pilot holes for the Vixen plate','four Ø4 holes on Ø27':'pilot holes on Ø27','side opening':'opening for the 12 V connector','cloison':'partition next to the 12 V connector','M5 threads':'Vixen plate','M3 threads':'screws of the 12 V board','two Ø2 holes':'Ø2 pilot holes for the 12 V board','R2 of the opening':'opening for the connector R2'},
     'Top plate':{'Ø3.2 holes':'Ø3.2 screws of the main board'},'Top plate without antennas':{'Ø3.2 holes':'Ø3.2 screws of the main board'},'I3D - Antenna Support':{'Ø3.2 holes':'Ø3.2 screws of the GPS cover'},
     'I3D - Dovetail PCB cover':{'Ø3 holes':'Ø3 screws','Ø6 counterbores':'Ø6 counterbores for the screws','pocket and chamfer 3 - 1 mm (45° draft)':'pocket with 1 mm chamfered edges'},'I3D - GPS cover':{'recess for the GPS module':'recess for the GPS antenna','R3 of the lugs (fully rounded pocket)':'end of the lugs R3'},'Brake support':{'lamage Ø16':'Ø16 recess for the bearing'}}
OP={'Pad':'Pad','Pocket':'Pocket','Hole':'Holes','Chamfer':'Chamfer','Fillet':'Fillet','Draft':'Draft','PolarPattern':'Pattern','Mirrored':'Mirror'}
def lieu(piece,t): t=PAR.get(piece,{}).get(t,GEN.get(t,t)); return t
def renomme(body,piece):
    """gives the new names; returns the list (old, new)"""
    R=[]; n=0; nums={}
    for o in body.Group:
        k=o.TypeId.split('::')[1]; q=re.match(r'^[^\d-]*?(?: \d+)?(?: (?:Ø|M)[\d.,x]+)? - (.*)$',o.Label); t=lieu(piece,q[1]) if q else o.Label
        if k in('Pad','Pocket','Hole'):
            sk=o.Profile[0] if o.Profile else None; neuf=sk is None or sk.Name not in nums; n+=neuf
            if neuf and sk is not None: nums[sk.Name]=n
            i=n if neuf else nums[sk.Name]; q2=re.match(r'^(\S+)(?: \d+)?( (?:Ø|M)[\d.,x]+)?',o.Label); d=(q2[2] or '').replace('.',',') if q2 else ''; d=re.sub(r'^ M(\d+)x.*$',r' M\1',d)
            nom=('Threads' if d.startswith(' M') else OP[k]) if not o.Label.startswith('Fillet') else 'Rounded pocket'
            new=f'{nom} {i}{d} - {t}'; R.append((o,new))
            if sk is not None and neuf:
                q3=re.match(r'^[^-]*? - (.*)$',sk.Label); R.append((sk,f'Sketch {i} - '+(lieu(piece,q3[1]) if q3 else sk.Label)))
        elif k in('Chamfer','Fillet','Draft'):
            m=re.match(r'^(?:(.*?),? ?)?(R?\d+(?:,\d+)?)( mm)?( .*)?$',t)
            if m: t2=((m[1] or '')+' '+(m[4] or '')).strip(' ,'); dim=m[2]+(m[3] or ''); t2=re.sub(r' +',' ',t2); t2='edges'+(' '+t2 if t2 else '') if not t2 or t2[0]=='(' else t2; t2=re.sub(r"^(of the|for the|of|for) ",'',t2).strip(); new=f'{OP[k]} {dim}'+(f' - {t2}' if t2 else '')
            else: new=f'{OP[k]} - {t}'
            R.append((o,new))
        elif k in OP: R.append((o,f'{OP[k]} - {t}' if ' - ' in o.Label else o.Label))
    vus={}
    out=[]
    for o,new in R:
        vus[new]=vus.get(new,0)+1; out.append((o,o.Label,new if vus[new]==1 else f'{new} ({vus[new]})'))
    return out
