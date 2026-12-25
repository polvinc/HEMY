"""Cables of the mount: json/cables.json -> parts/cables/*.FCStd, with paths that can be edited in FreeCAD. FICHIER=<text> limits the files. Run with freecadcmd.
Each wire = a path (Draft curve through points), a circle attached to its start, a sweep. Each cable = one compound, used by the sub-assemblies.
Everything is drawn in the axes of the mount, at home."""
import os,sys,json,math,traceback
if not os.environ.get('CABDONE'):
    os.environ['CABDONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, FreeCAD as App, Part, Draft
    V=App.Vector
    def groupe(d,nom,dans=None):
        g=d.addObject('App::DocumentObjectGroup','Groupe'); g.Label=nom
        if dans: dans.addObject(g)
        return g
    def fil(d,g,w):
        """path + section + sweep of one wire"""
        t=Draft.make_bspline([V(*p) for p in w['points']],closed=False,face=False); t.Label='Trajet - '+w['nom']; t.Label2='Double-cliquer pour déplacer les points'; d.recompute()
        c=d.addObject('Part::Circle','Section'); c.Label=f'Section - {w["nom"]} Ø{str(w["d"]).replace(".",",")}'; c.Radius=w['d']/2; c.AttachmentSupport=[(t,'Edge1')]; c.MapMode='NormalToEdge'; c.MapPathParameter=0
        d.recompute(); b=d.addObject('Part::Sweep','Balayage'); b.Sections=[c]; b.Spine=(t,['Edge1']); b.Solid=True; b.Frenet=True; b.Label='Balayage - '+w['nom']
        for o in(t,c,b): g.addObject(o)
        d.recompute(); ec=lambda: abs(b.Shape.Volume/(math.pi*(w['d']/2)**2*t.Shape.Length)-1)   # a good sweep has the volume of the straight wire
        e1=ec()
        if e1>.004:
            b.Frenet=False; d.recompute(); e2=9 if 'Invalid' in b.State or not b.Shape.isValid() else ec()
            if e2>e1: b.Frenet=True; d.recompute()
            if min(e1,e2)>.02: print('   à voir : volume à',round(100*min(e1,e2),1),'% près',b.Label)
        return b
    def collier(d,g,c):
        """cable tie: closed contour, thickness by an offset, width by an extrusion"""
        t=Draft.make_wire([V(x,y,c['z']) for x,y in c['contour']],closed=True,face=False); t.Label='Contour - '+c['label']; t.Label2='Double-cliquer pour déplacer les points'; d.recompute()
        o=d.addObject('Part::Offset2D','Decalage'); o.Source=t; o.Value=c['e']; o.Fill=True; o.Join=0; o.Label=f'Épaisseur {str(c["e"]).replace(".",",")} mm'
        x=d.addObject('Part::Extrusion','Extrusion'); x.Base=o; x.DirMode='Custom'; x.Dir=V(0,0,1); x.LengthFwd=c['b']; x.Solid=True; x.Label=f'Extrusion - largeur {str(c["b"]).replace(".",",")} mm'
        for q in(t,o,x): g.addObject(q)
        d.recompute(); return x
    def ressort(d,g,c):
        """spring C22, compressed between the saddle and the jaw"""
        h=d.addObject('Part::Helix','Helice'); h.Pitch=c['haut']/c['spires']; h.Height=c['haut']; h.Radius=c['r']; h.Label=f'Hélice - {c["spires"]} spires'; h.Label2='Hauteur = longueur du ressort comprimé'
        s=d.addObject('Part::Circle','Section'); s.Radius=c['d']/2; s.Label='Section - fil Ø'+str(c['d']).replace('.',','); s.AttachmentSupport=[(h,'Edge1')]; s.MapMode='NormalToEdge'; s.MapPathParameter=0; d.recompute()
        b=d.addObject('Part::Sweep','Balayage'); b.Sections=[s]; b.Spine=(h,[f'Edge{i+1}' for i in range(len(h.Shape.Edges))]); b.Solid=True; b.Frenet=True; b.Label='Balayage - ressort'
        for q in(h,s,b): g.addObject(q)
        d.recompute(); return b
    try:
        D=json.load(open(O+'/json/cables.json'))
        for f,L in D.items():
            if os.environ.get('FICHIER','') not in f: continue
            p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('Cables'); d.Label=m.codes.titre(f); col={}
            G=groupe(d,'Trajets et balayages (à modifier ici)')
            for c in L:
                g=groupe(d,'Trajets - '+c['label'],G); fc=[]
                if 'fils' in c: P=[fil(d,g,w) for w in c['fils']]; cc=[m.C[w['couleur']] for w in c['fils']]
                elif 'contour' in c: P=[collier(d,g,c)]; cc=[m.C['noir']]
                else: P=[ressort(d,g,c)]; cc=[m.C['acier']]
                k=d.addObject('Part::Compound',c['cle']); k.Links=P; k.Label=c['label']; k.Label2=c['note']; d.recompute()
                col[c['cle']]=[[len(q.Shape.Faces),list(x)] for q,x in zip(P,cc)]
                for q,x in zip(P,cc): col[q.Name]=list(x)
                ko=[(q.Label,q.State,round(q.Shape.Volume,1)) for q in P if not q.Shape.isValid() or q.Shape.Volume<=0 or 'Invalid' in q.State]
                lon=[round(q.Spine[0].Shape.Length) for q in P if hasattr(q,'Spine')]; print('  ','OK' if not ko else 'PROBLEME',c['label'],lon,ko)
            d.recompute(); d.saveAs(p); json.dump(col,open(O+'/json/couleurs/'+f.replace('/','__')+'.json','w')); print('OK',f,round(os.path.getsize(p)/1e6,2),'Mo'); App.closeDocument(d.Name)
    except Exception: traceback.print_exc(file=sys.stdout)
