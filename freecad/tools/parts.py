"""Settings of each part. Run with PIECE=<name> freecadcmd parts.py ; OUTDIR overrides the output folder."""
import sys, os, json, re, time, codes
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
STEP=lambda n:os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'+codes.publie(codes.onshape(n)); ROOT=os.path.dirname(H)
CFG={k:dict(doc=d,title=t,step=s) for k,d,t,s in (
 ('bottom','Bottom_plate','Bottom plate','Bottom plate'),('brake','Brake_support','Brake support','Brake support'),('dovefix','Dovetail_Fix','Dovetail Fix','Dovetail Fix'),
 ('antenna','Antenna_Support','I3D - Antenna Support','I3D - Antenna Support'),('dove','Dovetail','Dovetail','Dovetail'),('cover','Dovetail_PCB_cover','I3D - Dovetail PCB cover','I3D - Dovetail PCB cover'),
 ('gps','GPS_cover','I3D - GPS cover','I3D - GPS cover'),('latB','Lateral_B','Lateral B','Lateral B'),('latA','Lateral_A','Lateral A','Lateral A'),('frameA','Main_frame_A','Main frame A','Main frame A'),('frameB','Main_frame_B','Main frame B','Main frame B'),
 ('motor','Motor_support','Motor Support','Motor Support'),('output','Output_DC_base','Output DC base','Output DC base'),('coupling','SWB_003_shaft_coupling','SWB-003-shaft coupling','SWB-003-shaft coupling'),
 ('top','Top_plate','Top plate','Top plate'))}
CFG['topna']=dict(CFG['top'],doc='Top_plate_without_antennas',title='Top plate without antennas',step='Top plate without antennas',json='top',skip=('Sketch 5','Extrude 5','Sketch 6','Extrude 6'))
CFG['latB']|={'shift':100,'plane_z':{'Sketch 3':3,'Sketch 1':0,'Sketch 2':3},'dz':100}
CFG['dove']|={'taper':{'Chamfer 4':{'how':'drafts','z':3}},'seam':{'Sketch 14':90}}
CFG['output']|={'seam':{'Sketch 1':90,'Sketch 2':-90},'tol':.04}   # the conic face: areas known to 0.03 mm2 only
CFG['cover']['taper']={'Chamfer 3':{'of':'Extrude 32','how':'draft'}}
CFG['dovefix']|={'seam':{'Sketch 1':90},'half':['Fillet 1'],'more_faces':{'Fillet 1':1}}   # one chamfer stays cut in two by the mirror plane
CFG['frameB']['regions']={'Extrude 3':[1,2,4,5,7,8]}
CFG['gps']|={'text_z':4.3,'round':{'Fillet 3':{'r':3,'y':18}}}
if os.environ.get('SEAM'): CFG[os.environ['PIECE']]['seam']=json.loads(os.environ['SEAM'])

# French names (same text for a sketch and its feature when only one is given), and main dimensions with what they drive
def names(k,**kw):
    L={}
    for n,t in kw.items():
        ty,num=re.match(r'([A-Z])(\d+)',n).groups(); L[{'S':'Sketch ','E':'Extrude ','C':'Chamfer ','F':'Fillet ','H':'Hole '}[ty]+num]=t
    CFG[k]['labels']=L
def sizes(k,**kw):
    CFG[k]['vars']={n:(v[0],v[1]) for n,v in kw.items()}; CFG[k]['links']={n:v[2] for n,v in kw.items()}
ep=lambda v,t,f='Extrude 1':(v,t,[(f,'Length')]); D=lambda v,t,f,*w:(v,t,[(f,('Diameter',v))]); L=lambda v,t,f,w=None,ty='Distance':(v,t,[(f,(ty,v)+((w,) if w else ()))])
names('bottom',S1='outline',E1='plate',S2='fixing holes',E2='fixing holes',S3='openings for the connectors',E3='openings for the connectors',F1='corners of the openings',S4='step',E4='1 mm step')
sizes('bottom',length=L(114,'Length of the plate (Y)','Sketch 1'),width=L(100,'Width of the plate (X)','Sketch 1'),thickness=ep(2,'Thickness of the plate'))
names('brake',S1='outline and holes',E1='support',S2='lamage Ø16',E2='lamage Ø16',C1='corners 2 mm')
sizes('brake',thickness=ep(5,'Thickness of the support'),bore=D(11,'Central bore','Sketch 1'),counterbore_diameter=D(16,'Counterbore: diameter','Sketch 2'),counterbore_depth=ep(3.5,'Counterbore: depth','Extrude 2'),reducer_spacing=D(74,'Bolt circle diameter of the reducer screws','Sketch 1'))
names('coupling',S1='profile',E1='body'); sizes('coupling',epaisseur=ep(3.5,'Thickness'),alesage=D(5,'Bore','Sketch 1'))
names('antenna',S1='profile',E1='body',S2='Ø3.2 holes',E2='Ø3.2 holes',F1='profile',F2='ends')
sizes('antenna',height=ep(10,'Height of the bracket'),screw_spacing=L(35.5,'Hole spacing of the two screws','Sketch 2',None,'DistanceX'))
names('frameB',S1='outline and bore',E1='plate',S2='recess for the reducer',E2='recess for the reducer',H1='screws of the reducer',S3='recesses for the cubes',E3='recesses for the cubes',S4='Ø4 holes of the cubes',E4='Ø4 holes',C1='edge 2 mm',C2='edge 5 mm',C3='corners 0.5 mm')
sizes('frameB',length=L(120,'Length of the plate (X)','Sketch 1'),width=L(100,'Width of the plate (Y)','Sketch 1'),thickness=ep(9,'Thickness of the plate'),bore=D(65,'Central bore','Sketch 1'),counterbore_diameter=D(80.5,'Reducer recess: diameter','Sketch 2'),counterbore_depth=ep(5,'Reducer recess: depth','Extrude 2'),reducer_spacing=D(74,'Bolt circle diameter of the reducer screws','Sketch 1 (constructions)'),cubes_depth=ep(3,'Depth of the recesses of the cubes','Extrude 3'))
names('latB',S1='outline',E4='plate',C1='corners 2 mm',C2='corner 7 mm',S2='fixing holes',E2='fixing holes',S3='step',E5='1 mm step',C3='corner 2 mm',C4='corners 0.5 mm')
sizes('latB',height=L(122,'Height of the plate (Y)','Sketch 1'),width=L(106,'Width of the plate (X)','Sketch 1'),thickness=ep(3,'Thickness of the plate','Extrude 4'),sink=ep(1,'Depth of the step that locates the plate','Extrude 5'))
names('top',S1='outline',E1='plate',S2='fixing holes',E2='fixing holes',S4='Ø3.2 holes',E4='Ø3.2 holes',C1='edge 2 mm',S5='opening and screws of the GPS',E5='opening and screws of the GPS',S6='Ø6.5 hole for the antenna',E6='Ø6.5 hole for the antenna')
sizes('top',width=L(100,'Width of the plate (X)','Sketch 1','H'),length=L(100,'Length of the plate (Y)','Sketch 1','V'),thickness=ep(3,'Thickness of the plate'),fixing_spacing=L(88,'Hole spacing, Ø4 holes (X)','Sketch 2',None,'DistanceX'))
for q in('labels','vars','links'): CFG['topna'][q]=CFG['top'][q]
names('dovefix',S1='cylindre',E1='Ø23 cylinder',S2='rear face',E2='rear face',S3='front face and sloped top',E3='front face and sloped top',S4='Ø6 hole',E4='Ø6 hole',S5='open counterbore 8.2 mm',E5='open counterbore 8.2 mm',S6='cut to length',E6='cut to length',C1='0.5 mm',F1='R2,1')
sizes('dovefix',diameter=D(23,'Diameter of the cylinder','Sketch 1'),hole=D(6,'Clearance hole for the screw','Sketch 4'))
names('cover',S27='outline',E27='plate',S28='rim',E28='rim',S29='cutout',E29='cutout',S31='bosses for the screws',E31='bosses for the screws',S30='Ø3 holes',E30='Ø3 holes',C2='1 mm',S32='pocket',E32='pocket',C3='1 mm',S33='Ø6 counterbores',E33='Ø6 counterbores')
sizes('cover',thickness=ep(2,'Thickness of the plate','Extrude 27'),rim_height=ep(3,'Height of the rim','Extrude 28'),bosses_height=ep(1.4,'Height of the bosses','Extrude 31'))
names('gps',S1='outline and lugs',E1='base and lugs',S2='box',E2='box',S3='clearance for the lugs',E3='clearance for the lugs',F1='R3,5',F2='R1.5 of the top',S4='HEMY 2.0 text (outlines)',E4='engraving of the text',F3='R3 of the lugs',S5='recess for the GPS module',E5='recess for the GPS module',F4='R1 of the recess',F5='R0.5 of the lugs')
sizes('gps',tabs_thickness=ep(2,'Thickness of the lugs'),box_height=ep(2.5,'Height of the box above the lugs','Extrude 2'),recess_depth=ep(3.5,'Depth of the recess','Extrude 5'),engraving_depth=ep(.2,'Depth of the engraved text','Extrude 4'),screw_spacing=L(35.5,'Hole spacing of the two screws','Sketch 1',None,'DistanceY'))
names('output',S1='body and Ø3 holes',E1='Ø64 body',S2='Ø45.5 recess',E2='Ø45.5 recess',S7='flat',E7='flat',S8='Ø6 counterbores',E8='Ø6 counterbores',S9='rainure 13 mm',E9='rainure 13 mm',S10='closing of the central hole',E10='closing of the central hole',S11='two Ø2 holes',E11='two Ø2 holes',S13='four Ø4 holes in line',E12='four Ø4 holes in line',S14='four Ø4 holes on Ø27',E14='four Ø4 holes on Ø27',S16='curved wall',E16='curved wall',S17='side opening',E17='side opening',S19='cloison',E19='cloison',C2='0.5 mm',H1='M5 threads',H2='M3 threads',C3='1,5 mm',C4='0.5 mm',F1='R2 of the opening')
sizes('output',diameter=D(64,'Outer diameter','Sketch 1'),height=ep(19,'Height'),seat_diameter=D(45.5,'Recess: diameter','Sketch 2'),seat_depth=ep(9,'Recess: depth','Extrude 2'),screw_spacing=D(54,'Bolt circle diameter of the Ø3 holes','Sketch 1'))
names('dove',S4='profile of the dovetail',E4='body',S5='Ø45.1 recess',E5='Ø45.1 recess',S3='Ø3 holes on Ø54',E3='Ø3 holes on Ø54',S6='Ø6 counterbores',E6='Ø6 counterbores',S7='corner cuts',E7='corner cuts',S1='clearances from z 31',E1='clearances from z 31',S2='clearances from z 24.5',E2='clearances from z 24.5',S14='bores for the Dovetail Fix',E14='bores for the Dovetail Fix',S20='opening of the bores',E20='opening of the bores',S16='recess for the PCB cover',E16='recess for the PCB cover',S17='pocket 10 x 17',E17='pocket 10 x 17',S18='pocket 9.5 x 11',E18='pocket 9.5 x 11',S19='Ø4 spot holes',E19='Ø4 spot holes',S21='Ø8.2 counterbores',E21='Ø8.2 counterbores',S22='Ø2 pilot holes',E22='Ø2 pilot holes',S23='passage in the front face',E23='passage in the front face',C1='passage 0.5 mm',S24='rainure 10 x 45',E24='rainure 10 x 45',S26='outline of the support pad',E26='clearance around the support pad',C4='appui 3 mm',C5='edges 0.5 mm',H1='M5 threads in the front face',H2='M6 threads of the Dovetail Fix',H3='M3 threads of the PCB cover',F1='R2 of the bores',F2='R2 of the support pad',F3='R2 of the pockets')
sizes('dove',length=ep(100,'Length of the body (X)','Extrude 4'),seat_diameter=D(45.1,'Central recess: diameter','Sketch 5'),seat_depth=ep(9,'Central recess: depth','Extrude 5'),bores_diameter=D(23.1,'Bores for the Dovetail Fix: diameter','Sketch 14'),bores_depth=ep(21,'Bores for the Dovetail Fix: depth','Extrude 14'),bores_spacing=L(60,'Bores for the Dovetail Fix: hole spacing','Sketch 14',None,'DistanceX'))

def half(k,var,feat,ty,v): CFG[k]['links'][var].append((feat,(ty,v,None,f'Dimensions.{var} / 2')))
half('antenna','screw_spacing','Sketch 2','Distance',17.75); half('gps','screw_spacing','Sketch 1','DistanceY',17.75); half('top','fixing_spacing','Sketch 2','DistanceX',44)
half('dovefix','diameter','Sketch 2','Distance',11.5); half('output','screw_spacing','Sketch 8','DistanceY',27)
CFG['dove']['vars']['screw_spacing']=(54,'Bolt circle diameter of the Ø3 holes'); CFG['dove']['links']['screw_spacing']=[('Sketch 3',('Diameter',54)),('Sketch 6',('Diameter',54))]
CFG['gps']['links']['tabs_thickness'].append(('Extrude 2','Length2'))
names('frameA',S1='outline and bore',E1='plate',S2='recess for the reducer',E2='recess for the reducer',H1='screws of the reducer',S4='Ø4 holes of the cubes',E4='Ø4 holes',C1='bore 1 mm',S5='recesses for the cubes',E5='recesses for the cubes',C2='corners 0.5 mm',C3='edge 2 mm')
sizes('frameA',width=L(100,'Width of the plate (X)','Sketch 1','H'),height=L(100,'Height of the plate (Y)','Sketch 1','V'),thickness=ep(9,'Thickness of the plate'),bore=D(65,'Central bore','Sketch 1'),counterbore_diameter=D(80.5,'Reducer recess: diameter','Sketch 2'),counterbore_depth=ep(5,'Reducer recess: depth','Extrude 2'),reducer_spacing=D(74,'Bolt circle diameter of the reducer screws','Sketch 1 (constructions)'),cubes_depth=ep(4,'Depth of the recesses of the cubes','Extrude 5'))
names('latA',S1='outline',E1='plate',C1='corners 2 mm',C2='corner 7 mm',S2='fixing holes',E2='fixing holes',S3='step',E3='1 mm step',C3='2 mm',C4='0.5 mm')
sizes('latA',width=L(106,'Width of the plate (X)','Sketch 1'),height=L(122,'Height of the plate (Y)','Sketch 1'),thickness=ep(3,'Thickness of the plate'),sink=ep(1,'Depth of the step that locates the plate','Extrude 3'))
names('motor',S1='outline, holes and slots',E1='support',S2='Ø6 counterbores',E2='Ø6 counterbores',F1='R4',F2='R4',F3='R3')
sizes('motor',thickness=ep(5,'Thickness of the support'),counterbore_depth=ep(2,'Depth of the Ø6 counterbores','Extrude 2'),motor_spacing=L(31,'Hole spacing of the NEMA 17 motor screws','Sketch 1'),reducer_spacing=D(74,'Bolt circle diameter of the reducer screws','Sketch 1'))

def run():
    os.environ['PIECE_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); import build as B
    k=os.environ['PIECE']; c=CFG[k]; c['texts']=B.outlines(STEP(c['step']),c['text_z'],0) if 'text_z' in c else None; t=time.time(); f=codes.fichier(codes.onshape(c['title'])); out=os.path.join(os.environ.get('OUTDIR',ROOT+'/parts/mount'),os.path.basename(f)+'.FCStd'); c['nom']=codes.titre(f)
    doc,body,rep,steps,bad=B.build(f'{H}/json/{c.get("json",k)}.json',c,out)
    import changes; gone=0 if bad else changes.apply(codes.code(f),doc,body)      # what changed after Onshape
    if gone: doc.save(); print('   change after Onshape: %.2f mm3 of metal less'%gone)
    for r in rep: print(json.dumps(r,ensure_ascii=False))
    for s in steps: print('  ',s)
    print('BILAN',k,'wrong steps',bad,'| ddl',[r['dof'] for r in rep if 'dof' in r],'|',B.compare(body,STEP(c['step']),c.get('dz',0)),'| %.0f s'%(time.time()-t))
if os.environ.get('PIECE') and not os.environ.get('PIECE_DONE'):
    try: run()
    except BaseException: import traceback; print('ARRET Exception',traceback.format_exc()[-900:],flush=True)
