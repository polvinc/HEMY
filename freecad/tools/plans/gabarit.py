"""Draws the two sheet templates (A3, A2) with the HEMY title block, for TechDraw. python3 gabarit.py [folder]"""
import sys, os
F='osifont'
def boite(x,y,w,h,titre,champ='',t=2.6,gras=False,val=''):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#000" stroke-width=".25"/>'
    if titre: s+=f'<text x="{x+1.2}" y="{y+3.0}" font-family="{F}" font-size="2.5" fill="#444">{titre}</text>'
    if champ: s+=f'<text freecad:editable="{champ}" x="{x+1.8}" y="{y+(h+2.2)/2+t*.42:.2f}" font-family="{F}" font-size="{t*1.33:.2f}" fill="#000"{" font-weight=%sbold%s"%(chr(34),chr(34)) if gras else ""}><tspan>{val or champ}</tspan></text>'
    return s
def gabarit(nom,W,H):
    s=f'<?xml version="1.0" encoding="UTF-8" standalone="no"?>\n<svg xmlns="http://www.w3.org/2000/svg" version="1.1" xmlns:freecad="https://www.freecad.org/wiki/index.php?title=Svg_Namespace" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n'
    x0,y0,x1,y1=15,10,W-10,H-10
    s+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000" stroke-width=".7"/>\n'
    for a in ((W/2,5,W/2,13),(W/2,H-5,W/2,H-13),(5,H/2,18,H/2),(W-5,H/2,W-13,H/2)): s+='<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="#000" stroke-width=".7"/>\n'%a
    nx,ny=(8,6) if W<500 else (12,8)
    for i in range(nx):   # zones of the sheet, as on the v2.0 drawing
        c=x0+(x1-x0)*(i+.5)/nx
        for y in (y0-1.6,y1+4.2): s+=f'<text x="{c:.2f}" y="{y}" font-family="{F}" font-size="3.4" text-anchor="middle">{nx-i}</text>'
        if i: s+=''.join(f'<line x1="{x0+(x1-x0)*i/nx:.2f}" y1="{a}" x2="{x0+(x1-x0)*i/nx:.2f}" y2="{b}" stroke="#000" stroke-width=".25"/>' for a,b in ((y0-4,y0),(y1,y1+4)))
    for i in range(ny):
        c=y1-(y1-y0)*(i+.5)/ny+1.2
        for x in (x0-3,x1+3): s+=f'<text x="{x}" y="{c:.2f}" font-family="{F}" font-size="3.4" text-anchor="middle">{"ABCDEFGH"[i]}</text>'
        if i: s+=''.join(f'<line x1="{a}" y1="{y1-(y1-y0)*i/ny:.2f}" x2="{b}" y2="{y1-(y1-y0)*i/ny:.2f}" stroke="#000" stroke-width=".25"/>' for a,b in ((x0-4,x0),(x1,x1+4)))
    x,y=x1-180,y1-46
    s+=f'\n<rect x="{x}" y="{y}" width="180" height="46" fill="#fff" stroke="#000" stroke-width=".7"/>\n'
    B=lambda *a,**k: boite(x+a[0],y+a[1],*a[2:],**k)+'\n'
    s+=B(0,0,180,9,'ÉTAT','ETAT',2.7,True)
    s+=B(0,9,118,14,'PIÈCE','TITRE',4.6,True)+B(118,9,62,14,'N° DE PLAN','REF',4.4,True)
    s+=B(0,23,64,11.5,'MATIÈRE','MATIERE',2.5)+B(64,23,42,11.5,'FINITION','FINITION',2.5)+B(106,23,20,11.5,'MASSE','MASSE',2.5)+B(126,23,22,11.5,'ÉCHELLE','ECHELLE',2.8)+B(148,23,32,11.5,'1er DIÈDRE')
    s+=B(0,34.5,46,11.5,'PROJET','PROJET',2.5)+B(46,34.5,60,11.5,'MODÈLE','MODELE',2.2)+B(106,34.5,24,11.5,'DATE','DATE',2.5)+B(130,34.5,28,11.5,'TOL. GÉNÉRALES','TOLERANCES',2.5)+B(158,34.5,22,11.5,'FEUILLE','FEUILLE',2.8)
    cx,cy=x+158,y+29.8   # sign of the first-angle projection
    s+=f'<path d="M{cx-5} {cy-1.5}L{cx+5} {cy-3}V{cy+3}L{cx-5} {cy+1.5}Z" fill="none" stroke="#000" stroke-width=".3"/><circle cx="{cx+14}" cy="{cy}" r="3" fill="none" stroke="#000" stroke-width=".3"/><circle cx="{cx+14}" cy="{cy}" r="1.5" fill="none" stroke="#000" stroke-width=".3"/>'
    s+=''.join('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="#000" stroke-width=".13"/>'%a for a in ((cx-7,cy,cx+7,cy),(cx+9.8,cy,cx+18.2,cy),(cx+14,cy-4,cx+14,cy+4)))
    return s+'\n</svg>\n'
if __name__=='__main__':
    D=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','drawings','templates')
    os.makedirs(D,exist_ok=True)
    for n,W,H in (('A3',420,297),('A2',594,420)): open(f'{D}/HEMY {n}.svg','w',encoding='utf-8').write(gabarit(n,W,H))
