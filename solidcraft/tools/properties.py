"""Licence and warning in every SolidCraft file, the same as in the FreeCAD ones (freecad/tools/properties.py).
python3 properties.py          says which files are wrong. convert.py, bought.py and assemble.py write these texts"""
import glob, json, os, re, sys, zipfile, importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.normpath(os.path.join(HERE,'..'))
_s=importlib.util.spec_from_file_location('freecad_properties',os.path.join(HERE,'..','..','freecad','tools','properties.py')); _p=importlib.util.module_from_spec(_s); _s.loader.exec_module(_p)
NEVER21='HEMY v2.1: study, drawn and checked in 3D, never built or tested'
def home(f):
    """file or folder of a FreeCAD part -> its place here. The FreeCAD folder sealed-body now holds HEMY v2.1. Here sealed-body stays as it was for "HEMY v2.0 in the sealed body", and v2.1 has its own folder"""
    return re.sub(r'(^|parts/)sealed-body(?=/|$)',r'\1hemy-v2.1',f.replace('parts/cables/Cables v2.1','parts/hemy-v2.1/Cables'))
is21=lambda p:'hemy-v2.1' in p or 'HEMY v2.1' in p
def opened(p):
    """True when the file is open in the SolidCraft window: then nobody writes it"""
    try: os.kill(json.load(open(os.path.join(os.path.dirname(p),'.~'+os.path.basename(p)+'.lock')))['pid'],0); return True
    except (OSError,ValueError,KeyError): return False
def wanted(rel):
    w=dict(_p.wanted(rel)); w.update(dict(Comment=NEVER21) if is21(rel) else {}); return w
def values(path,text='',**more):
    """design properties of a file: licence, description, and the warning for an upgrade"""
    w=wanted(os.path.relpath(path,ROOT)); t=[text.strip()] if text and text.strip() else []
    if 'Comment' in w and w['Comment'] not in text: t.append(w['Comment'])
    return dict(license=w['License'],**(dict(description='. '.join(x.rstrip('.') for x in t)) if t else {}),**more)
if __name__=='__main__':
    n=bad=0
    for p in sorted(glob.glob(os.path.join(ROOT,'**','*.sc*'),recursive=True)):
        if not p.endswith(('.scprt','.scasm')): continue
        M=json.loads(zipfile.ZipFile(p).read('document.json')).get('metadata',{}); w=values(p); n+=1
        if M.get('license')!=w['license'] or w.get('description','') not in M.get('description',''): bad+=1; print('wrong:',os.path.relpath(p,ROOT))
    print(f'{n} files, {bad} to correct'); sys.exit(bad>0)
