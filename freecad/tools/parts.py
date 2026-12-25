"""Settings of each part. Run with PIECE=<name> freecadcmd parts.py ; OUTDIR overrides the output folder."""
import sys, os, json, re, time, codes
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
STEP=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/mount/step/HEMY2 - %s.step'; ROOT=os.path.dirname(H)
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
names('bottom',S1='contour',E1='plaque',S2='trous de fixation',E2='trous de fixation',S3='ouvertures des connecteurs',E3='ouvertures des connecteurs',F1='angles des ouvertures',S4='décrochement',E4='décrochement 1 mm')
sizes('bottom',longueur=L(114,'Longueur de la plaque (Y)','Sketch 1'),largeur=L(100,'Largeur de la plaque (X)','Sketch 1'),epaisseur=ep(2,'Épaisseur de la plaque'))
names('brake',S1='contour et trous',E1='support',S2='lamage Ø16',E2='lamage Ø16',C1='angles 2 mm')
sizes('brake',epaisseur=ep(5,'Épaisseur du support'),alesage=D(11,'Alésage central','Sketch 1'),lamage_diametre=D(16,'Lamage : diamètre','Sketch 2'),lamage_profondeur=ep(3.5,'Lamage : profondeur','Extrude 2'),entraxe_reducteur=D(74,'Diamètre de perçage des vis du réducteur','Sketch 1'))
names('coupling',S1='profil',E1='corps'); sizes('coupling',epaisseur=ep(3.5,'Épaisseur'),alesage=D(5,'Alésage','Sketch 1'))
names('antenna',S1='profil',E1='corps',S2='trous Ø3,2',E2='trous Ø3,2',F1='profil',F2='extrémités')
sizes('antenna',hauteur=ep(10,'Hauteur du support'),entraxe_vis=L(35.5,'Entraxe des deux vis','Sketch 2',None,'DistanceX'))
names('frameB',S1='contour et alésage',E1='plaque',S2='logement du réducteur',E2='logement du réducteur',H1='vis du réducteur',S3='logements des cubes',E3='logements des cubes',S4='trous Ø4 des cubes',E4='trous Ø4',C1='arête 2 mm',C2='arête 5 mm',C3='angles 0,5 mm')
sizes('frameB',longueur=L(120,'Longueur de la plaque (X)','Sketch 1'),largeur=L(100,'Largeur de la plaque (Y)','Sketch 1'),epaisseur=ep(9,'Épaisseur de la plaque'),alesage=D(65,'Alésage central','Sketch 1'),lamage_diametre=D(80.5,'Logement du réducteur : diamètre','Sketch 2'),lamage_profondeur=ep(5,'Logement du réducteur : profondeur','Extrude 2'),entraxe_reducteur=D(74,'Diamètre de perçage des vis du réducteur','Sketch 1 (constructions)'),cubes_profondeur=ep(3,'Profondeur des logements des cubes','Extrude 3'))
names('latB',S1='contour',E4='plaque',C1='angles 2 mm',C2='angle 7 mm',S2='trous de fixation',E2='trous de fixation',S3='décrochement',E5='décrochement 1 mm',C3='angle 2 mm',C4='angles 0,5 mm')
sizes('latB',hauteur=L(122,'Hauteur de la plaque (Y)','Sketch 1'),largeur=L(106,'Largeur de la plaque (X)','Sketch 1'),epaisseur=ep(3,'Épaisseur de la plaque','Extrude 4'),embrevement=ep(1,'Profondeur du décrochement qui cale la plaque','Extrude 5'))
names('top',S1='contour',E1='plaque',S2='trous de fixation',E2='trous de fixation',S4='trous Ø3,2',E4='trous Ø3,2',C1='arête 2 mm',S5='ouverture et vis du GPS',E5='ouverture et vis du GPS',S6='trou Ø6,5 de l\'antenne',E6='trou Ø6,5 de l\'antenne')
sizes('top',largeur=L(100,'Largeur de la plaque (X)','Sketch 1','H'),longueur=L(100,'Longueur de la plaque (Y)','Sketch 1','V'),epaisseur=ep(3,'Épaisseur de la plaque'),entraxe_fixation=L(88,'Entraxe des trous Ø4 (X)','Sketch 2',None,'DistanceX'))
for q in('labels','vars','links'): CFG['topna'][q]=CFG['top'][q]
names('dovefix',S1='cylindre',E1='cylindre Ø23',S2='face arrière',E2='face arrière',S3='face avant et dessus incliné',E3='face avant et dessus incliné',S4='trou Ø6',E4='trou Ø6',S5='lamage ouvert 8,2 mm',E5='lamage ouvert 8,2 mm',S6='mise à longueur',E6='mise à longueur',C1='0,5 mm',F1='R2,1')
sizes('dovefix',diametre=D(23,'Diamètre du cylindre','Sketch 1'),trou=D(6,'Trou de passage de la vis','Sketch 4'))
names('cover',S27='contour',E27='plaque',S28='rebord',E28='rebord',S29='échancrure',E29='échancrure',S31='bossages des vis',E31='bossages des vis',S30='trous Ø3',E30='trous Ø3',C2='1 mm',S32='poche',E32='poche',C3='1 mm',S33='lamages Ø6',E33='lamages Ø6')
sizes('cover',epaisseur=ep(2,'Épaisseur de la plaque','Extrude 27'),hauteur_rebord=ep(3,'Hauteur du rebord','Extrude 28'),hauteur_bossages=ep(1.4,'Hauteur des bossages','Extrude 31'))
names('gps',S1='contour et pattes',E1='base et pattes',S2='boîtier',E2='boîtier',S3='dégagement des pattes',E3='dégagement des pattes',F1='R3,5',F2='R1,5 du dessus',S4='texte HEMY 2.0 (contours)',E4='gravure du texte',F3='R3 des pattes',S5='logement du module GPS',E5='logement du module GPS',F4='R1 du logement',F5='R0,5 des pattes')
sizes('gps',epaisseur_pattes=ep(2,'Épaisseur des pattes'),hauteur_boitier=ep(2.5,'Hauteur du boîtier au-dessus des pattes','Extrude 2'),profondeur_logement=ep(3.5,'Profondeur du logement','Extrude 5'),profondeur_gravure=ep(.2,'Profondeur du texte gravé','Extrude 4'),entraxe_vis=L(35.5,'Entraxe des deux vis','Sketch 1',None,'DistanceY'))
names('output',S1='corps et trous Ø3',E1='corps Ø64',S2='logement Ø45,5',E2='logement Ø45,5',S7='méplat',E7='méplat',S8='lamages Ø6',E8='lamages Ø6',S9='rainure 13 mm',E9='rainure 13 mm',S10='fermeture du trou central',E10='fermeture du trou central',S11='deux trous Ø2',E11='deux trous Ø2',S13='quatre trous Ø4 alignés',E12='quatre trous Ø4 alignés',S14='quatre trous Ø4 sur Ø27',E14='quatre trous Ø4 sur Ø27',S16='paroi courbe',E16='paroi courbe',S17='ouverture latérale',E17='ouverture latérale',S19='cloison',E19='cloison',C2='0,5 mm',H1='taraudages M5',H2='taraudages M3',C3='1,5 mm',C4='0,5 mm',F1='R2 de l\'ouverture')
sizes('output',diametre=D(64,'Diamètre extérieur','Sketch 1'),hauteur=ep(19,'Hauteur'),logement_diametre=D(45.5,'Logement : diamètre','Sketch 2'),logement_profondeur=ep(9,'Logement : profondeur','Extrude 2'),entraxe_vis=D(54,'Diamètre de perçage des trous Ø3','Sketch 1'))
names('dove',S4='profil de la queue d\'aronde',E4='corps',S5='logement Ø45,1',E5='logement Ø45,1',S3='trous Ø3 sur Ø54',E3='trous Ø3 sur Ø54',S6='lamages Ø6',E6='lamages Ø6',S7='coupe des angles',E7='coupe des angles',S1='dégagements depuis z 31',E1='dégagements depuis z 31',S2='dégagements depuis z 24,5',E2='dégagements depuis z 24,5',S14='alésages des Dovetail Fix',E14='alésages des Dovetail Fix',S20='ouverture des alésages',E20='ouverture des alésages',S16='logement du PCB cover',E16='logement du PCB cover',S17='poche 10 x 17',E17='poche 10 x 17',S18='poche 9,5 x 11',E18='poche 9,5 x 11',S19='pointages Ø4',E19='pointages Ø4',S21='lamages Ø8,2',E21='lamages Ø8,2',S22='avant-trous Ø2',E22='avant-trous Ø2',S23='passage en façade',E23='passage en façade',C1='passage 0,5 mm',S24='rainure 10 x 45',E24='rainure 10 x 45',S26='contour de l\'appui',E26='dégagement autour de l\'appui',C4='appui 3 mm',C5='arêtes 0,5 mm',H1='taraudages M5 de façade',H2='taraudages M6 des Dovetail Fix',H3='taraudages M3 du PCB cover',F1='R2 des alésages',F2='R2 de l\'appui',F3='R2 des poches')
sizes('dove',longueur=ep(100,'Longueur du corps (X)','Extrude 4'),logement_diametre=D(45.1,'Logement central : diamètre','Sketch 5'),logement_profondeur=ep(9,'Logement central : profondeur','Extrude 5'),alesages_diametre=D(23.1,'Alésages des Dovetail Fix : diamètre','Sketch 14'),alesages_profondeur=ep(21,'Alésages des Dovetail Fix : profondeur','Extrude 14'),alesages_entraxe=L(60,'Alésages des Dovetail Fix : entraxe','Sketch 14',None,'DistanceX'))

def half(k,var,feat,ty,v): CFG[k]['links'][var].append((feat,(ty,v,None,f'Cotes.{var} / 2')))
half('antenna','entraxe_vis','Sketch 2','Distance',17.75); half('gps','entraxe_vis','Sketch 1','DistanceY',17.75); half('top','entraxe_fixation','Sketch 2','DistanceX',44)
half('dovefix','diametre','Sketch 2','Distance',11.5); half('output','entraxe_vis','Sketch 8','DistanceY',27)
CFG['dove']['vars']['entraxe_vis']=(54,'Diamètre de perçage des trous Ø3'); CFG['dove']['links']['entraxe_vis']=[('Sketch 3',('Diameter',54)),('Sketch 6',('Diameter',54))]
CFG['gps']['links']['epaisseur_pattes'].append(('Extrude 2','Length2'))
names('frameA',S1='contour et alésage',E1='plaque',S2='logement du réducteur',E2='logement du réducteur',H1='vis du réducteur',S4='trous Ø4 des cubes',E4='trous Ø4',C1='alésage 1 mm',S5='logements des cubes',E5='logements des cubes',C2='angles 0,5 mm',C3='arête 2 mm')
sizes('frameA',largeur=L(100,'Largeur de la plaque (X)','Sketch 1','H'),hauteur=L(100,'Hauteur de la plaque (Y)','Sketch 1','V'),epaisseur=ep(9,'Épaisseur de la plaque'),alesage=D(65,'Alésage central','Sketch 1'),lamage_diametre=D(80.5,'Logement du réducteur : diamètre','Sketch 2'),lamage_profondeur=ep(5,'Logement du réducteur : profondeur','Extrude 2'),entraxe_reducteur=D(74,'Diamètre de perçage des vis du réducteur','Sketch 1 (constructions)'),cubes_profondeur=ep(4,'Profondeur des logements des cubes','Extrude 5'))
names('latA',S1='contour',E1='plaque',C1='angles 2 mm',C2='angle 7 mm',S2='trous de fixation',E2='trous de fixation',S3='décrochement',E3='décrochement 1 mm',C3='2 mm',C4='0,5 mm')
sizes('latA',largeur=L(106,'Largeur de la plaque (X)','Sketch 1'),hauteur=L(122,'Hauteur de la plaque (Y)','Sketch 1'),epaisseur=ep(3,'Épaisseur de la plaque'),embrevement=ep(1,'Profondeur du décrochement qui cale la plaque','Extrude 3'))
names('motor',S1='contour, trous et lumières',E1='support',S2='lamages Ø6',E2='lamages Ø6',F1='R4',F2='R4',F3='R3')
sizes('motor',epaisseur=ep(5,'Épaisseur du support'),lamage_profondeur=ep(2,'Profondeur des lamages Ø6','Extrude 2'),entraxe_moteur=L(31,'Entraxe des vis du moteur NEMA 17','Sketch 1'),entraxe_reducteur=D(74,'Diamètre de perçage des vis du réducteur','Sketch 1'))

def run():
    os.environ['PIECE_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); import build as B
    k=os.environ['PIECE']; c=CFG[k]; c['texts']=B.outlines(STEP%c['step'],c['text_z'],0) if 'text_z' in c else None; t=time.time(); f=codes.modele('2',c['title']); out=os.path.join(os.environ.get('OUTDIR',ROOT+'/parts/mount'),os.path.basename(f)+'.FCStd'); c['nom']=codes.titre(f)
    doc,body,rep,steps,bad=B.build(f'{H}/json/{c.get("json",k)}.json',c,out)
    for r in rep: print(json.dumps(r,ensure_ascii=False))
    for s in steps: print('  ',s)
    print('BILAN',k,'étapes fausses',bad,'| ddl',[r['dof'] for r in rep if 'dof' in r],'|',B.compare(body,STEP%c['step'],c.get('dz',0)),'| %.0f s'%(time.time()-t))
if os.environ.get('PIECE') and not os.environ.get('PIECE_DONE'):
    try: run()
    except BaseException: import traceback; print('ARRET Exception',traceback.format_exc()[-900:],flush=True)
