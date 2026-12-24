"""Clear feature names for the v2.0 parts: one number per operation in the order of the tree, the dimension, then what the operation is for.
The Onshape name stays in the description (Label2)."""
import re
GEN={'vis du réducteur':'vis du réducteur','trous Ø4':'vis des cubes d\'angle','trous Ø4 des cubes':'vis des cubes d\'angle','logements des cubes':'logements des cubes d\'angle','trous de fixation':'vis de fixation'}
PAR={'Dovetail':{'profil de la queue d\'aronde':'profil Vixen et Losmandy','corps':'corps','logement Ø45,1':'logement Ø45,1 côté réducteur','trous Ø3 sur Ø54':'vis du réducteur Ø3 sur Ø54','lamages Ø6':'lamages Ø6 des vis du réducteur','dégagements depuis z 31':'entrées évasées Losmandy (z 31)','dégagements depuis z 24,5':'entrées évasées Vixen (z 24,5)',
       'alésages des Dovetail Fix':'alésages des mâchoires','ouverture des alésages':'ouverture des alésages des mâchoires','logement du PCB cover':'logement du capot de la carte','poche 10 x 17':'poche de la prise 12 V','poche 9,5 x 11':'poche de la prise USB-C','passage en façade':'passage de la fiche USB-C en façade','rainure 10 x 45':'rainure des fils 10 x 45',
       'avant-trous Ø2':'avant-trous Ø2 du capot de la carte','taraudages M5 de façade':'accessoires en façade','taraudages M6 des Dovetail Fix':'molettes des mâchoires','taraudages M3 du PCB cover':'vis du capot de la carte','R2 des alésages':'alésages des mâchoires R2'},
     'Dovetail Fix':{'cylindre':'corps cylindrique','trou Ø6':'passage de la molette Ø6','lamage ouvert 8,2 mm':'logement ouvert du ressort 8,2 mm'},
     'Output DC base':{'corps et trous Ø3':'corps et vis du réducteur Ø3','lamages Ø6':'lamages Ø6 des vis du réducteur','logement Ø45,5':'logement Ø45,5 côté réducteur','rainure 13 mm':'logement de la carte 12 V','quatre trous Ø4 alignés':'avant-trous de la plaque Vixen','quatre trous Ø4 sur Ø27':'avant-trous sur Ø27','ouverture latérale':'ouverture de la prise 12 V','cloison':'cloison à côté de la prise 12 V','taraudages M5':'plaque Vixen','taraudages M3':'vis de la carte 12 V','deux trous Ø2':'avant-trous Ø2 de la carte 12 V','R2 de l\'ouverture':'ouverture de la prise R2'},
     'Top plate':{'trous Ø3,2':'vis de la carte principale Ø3,2'},'Top plate without antennas':{'trous Ø3,2':'vis de la carte principale Ø3,2'},'I3D - Antenna Support':{'trous Ø3,2':'vis du capot GPS Ø3,2'},
     'I3D - Dovetail PCB cover':{'trous Ø3':'vis Ø3','lamages Ø6':'lamages Ø6 des vis','poche et chanfrein 3 - 1 mm (dépouille 45°)':'poche à bords chanfreinés 1 mm'},'I3D - GPS cover':{'logement du module GPS':'logement de l\'antenne GPS','R3 des pattes (enlèvement en arrondi complet)':'bout des pattes R3'},'Brake support':{'lamage Ø16':'logement Ø16 du roulement'}}
OP={'Pad':'Extrusion','Pocket':'Enlèvement','Hole':'Perçages','Chamfer':'Chanfrein','Fillet':'Congé','Draft':'Dépouille','PolarPattern':'Répétition','Mirrored':'Symétrie'}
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
            nom=('Taraudages' if d.startswith(' M') else OP[k]) if not o.Label.startswith('Congé') else 'Enlèvement arrondi'
            new=f'{nom} {i}{d} - {t}'; R.append((o,new))
            if sk is not None and neuf:
                q3=re.match(r'^[^-]*? - (.*)$',sk.Label); R.append((sk,f'Esquisse {i} - '+(lieu(piece,q3[1]) if q3 else sk.Label)))
        elif k in('Chamfer','Fillet','Draft'):
            m=re.match(r'^(?:(.*?),? ?)?(R?\d+(?:,\d+)?)( mm)?( .*)?$',t)
            if m: t2=((m[1] or '')+' '+(m[4] or '')).strip(' ,'); dim=m[2]+(m[3] or ''); t2=re.sub(r' +',' ',t2); t2='arêtes'+(' '+t2 if t2 else '') if not t2 or t2[0]=='(' else t2; t2=re.sub(r"^(du|des|de l'|de la) ?",'',t2).strip(); new=f'{OP[k]} {dim}'+(f' - {t2}' if t2 else '')
            else: new=f'{OP[k]} - {t}'
            R.append((o,new))
        elif k in OP: R.append((o,f'{OP[k]} - {t}' if ' - ' in o.Label else o.Label))
    vus={}
    out=[]
    for o,new in R:
        vus[new]=vus.get(new,0)+1; out.append((o,o.Label,new if vus[new]==1 else f'{new} ({vus[new]})'))
    return out
