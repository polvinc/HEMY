import sys, os, json, time
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import build as B
STEP='/Users/paulvincent/PyProg/HEMY/hardware/step/v2.0/HEMY2 - %s.step'; OUT=os.path.dirname(H)+'/%s.FCStd'
CFG={
'A':dict(doc='Main_frame_A',title='Main frame A',vars={
  'largeur':(100,'Largeur de la plaque (X)'),'hauteur':(100,'Hauteur de la plaque (Y)'),'epaisseur':(9,'Epaisseur de la plaque'),
  'alesage':(65,'Alésage central'),'lamage_diametre':(80.5,'Logement du réducteur : diamètre'),'lamage_profondeur':(5,'Logement du réducteur : profondeur'),
  'entraxe_reducteur':(74,'Diamètre de perçage des vis du réducteur'),'cubes_profondeur':(4,'Profondeur des logements des cubes')},
 labels={'Sketch 1':'Esquisse 1 - contour et alésage','Extrude 1':'Extrusion 1 - plaque','Sketch 2':'Esquisse 2 - logement du réducteur','Extrude 2':'Enlèvement 2 - logement du réducteur','#featureName':'Perçages Ø3 - vis du réducteur',
  'Sketch 4':'Esquisse 4 - trous Ø4 des cubes','Extrude 4':'Enlèvement 4 - trous Ø4','Chamfer 1':'Chanfrein 1 - alésage 1 mm','Sketch 5':'Esquisse 5 - logements des cubes','Extrude 5':'Enlèvement 5 - logements des cubes','Chamfer 2':'Chanfrein 2 - angles 0,5 mm','Chamfer 3':'Chanfrein 3 - arête 2 mm'},
 overlap=('Extrude 5',),split={'Sketch 1':True},holes={'#featureName':dict(sketch='Sketch 1',sketch_label='Esquisse 3 - vis du réducteur',r=1.5,to_root=['oBJypfMiEwlx.center'])},
 links={'largeur':[('Sketch 1',('Distance',100,'H'))],'hauteur':[('Sketch 1',('Distance',100,'V'))],'entraxe_reducteur':[('Sketch 1 (constructions)',('Diameter',74))],'epaisseur':[('Extrude 1','Length')],'alesage':[('Sketch 1',('Diameter',65))],'lamage_diametre':[('Sketch 2',('Diameter',80.5))],'lamage_profondeur':[('Extrude 2','Length')],'cubes_profondeur':[('Extrude 5','Length')]}),
'L':dict(doc='Lateral_A',title='Lateral A',vars={'largeur':(106,'Largeur de la plaque (X)'),'hauteur':(122,'Hauteur de la plaque (Y)'),'epaisseur':(3,'Epaisseur de la plaque'),'embrevement':(1,'Profondeur du décrochement qui cale la plaque')},
 labels={'Sketch 1':'Esquisse 1 - contour','Extrude 1':'Extrusion 1 - plaque','Chamfer 1':'Chanfrein 1 - angles 2 mm','Chamfer 2':'Chanfrein 2 - angle 7 mm','Sketch 2':'Esquisse 2 - trous de fixation','Extrude 2':'Enlèvement 2 - trous de fixation','Sketch 3':'Esquisse 3 - décrochement','Extrude 3':'Enlèvement 3 - décrochement 1 mm','Chamfer 3':'Chanfrein 3 - 2 mm','Chamfer 4':'Chanfrein 4 - 0,5 mm','Sketch 4':'Esquisse 4 - fentes et trous','Extrude 6':'Enlèvement 6 - fentes et trous'},
 skip=('Extrude 4','Extrude 5'),links={'largeur':[('Sketch 1',('Distance',106))],'hauteur':[('Sketch 1',('Distance',122))],'epaisseur':[('Extrude 1','Length')],'embrevement':[('Extrude 3','Length')]}),
'M':dict(doc='Motor_support',title='Motor support',vars={'epaisseur':(5,'Epaisseur du support'),'lamage_profondeur':(2,'Profondeur des lamages Ø6'),'entraxe_moteur':(31,'Entraxe des vis du moteur NEMA 17'),'entraxe_reducteur':(74,'Diamètre de perçage des vis du réducteur')},
 labels={'Sketch 1':'Esquisse 1 - contour, trous et lumières','Extrude 1':'Extrusion 1 - support','Sketch 2':'Esquisse 2 - lamages Ø6','Extrude 2':'Enlèvement 2 - lamages Ø6','Fillet 1':'Congé 1 - R4','Fillet 2':'Congé 2 - R4','Fillet 3':'Congé 3 - R3'},
 links={'epaisseur':[('Extrude 1','Length')],'lamage_profondeur':[('Extrude 2','Length')],'entraxe_moteur':[('Sketch 1',('Distance',31))],'entraxe_reducteur':[('Sketch 1',('Diameter',74))]})}
CFG['C']=dict(doc='Cube_M4',title='Cube M4 12x12x12',vars={'cote':(12,'Côté du cube')},labels={'Sketch 1':'Esquisse 1 - carré et trou','Extrude 1':'Extrusion 1 - cube','Sketch 2':'Esquisse 2 - trou M4','Extrude 2':'Enlèvement 2 - trou M4','Sketch 3':'Esquisse 3 - trou M4','Extrude 3':'Enlèvement 3 - trou M4','Chamfer 1':'Chanfrein 1 - 0,5 mm'},links={'cote':[('Extrude 1','Length'),('Sketch 1',('Distance',12))],'cote/2':[('Sketch 2',('DistanceY',6)),('Sketch 3',('DistanceY',6))]})
NAMES={'C':'Cube M4 12x12x12','A':'Main frame A','L':'Lateral A','M':'Motor Support'}
if os.environ.pop('PIECE_RUN','1')=='1' and not os.environ.get('PIECE_DONE'):
    os.environ['PIECE_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    k=os.environ['PIECE']; t=time.time()
    doc,body,rep,order=B.build(f'{H}/{k}.json',CFG[k],OUT%('HEMY2 - '+NAMES[k]),scope={'A':'JHD','L':'JHD'}.get(k))
    for r in rep: print(json.dumps(r,ensure_ascii=False))
    for o in order: print('  ',o)
    print('COMPARE',B.compare(body,STEP%NAMES[k] if k!='C' else 1348.788),'| %.0f s'%(time.time()-t))
