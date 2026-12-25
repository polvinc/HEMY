"""Names of the kits and of the polar base. Code = letters in the drawing numbers (HEMY-PW-01).
Until December 2026 the kits had numbers, v2.1 to v2.6. The short names inside these scripts still use the last two digits:
k21, pied21 and v21 = Power kit, 22 = Saddle, 23 = Quiet, 24 = Polar Base, 25 = Homing, 26 = Counterweight."""
KITS={'PW':('21','power','Power','kit Alimentation'),'SD':('22','saddle','Saddle','kit Platine'),'QT':('23','quiet','Quiet','kit Silence'),
      'PB':('24','polar-base','Polar Base','base polaire'),'HM':('25','homing','Homing','kit Home'),'CW':('26','counterweight','Counterweight','kit Contrepoids')}
def modele(code,nom): return f'parts/{KITS[code][1]}/HEMY {KITS[code][2]} - {nom}'       # FreeCAD file of a part
def plans(code): return 'drawings/'+('mount' if code=='2' else KITS[code][1])+'/'         # folder of its drawings; '2' = the mount
def nom(code): return KITS[code][3]
DEBUT=r'^(?:(?:Alimentation|Platine|Silence|Home|Contrepoids) : |Polaire )'                      # start of the label of a kit part in FreeCAD
