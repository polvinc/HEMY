"""Licence and warning in every SolidCraft file, the same as in the FreeCAD ones (freecad/tools/properties.py).
python3 properties.py          says which files are wrong. convert.py, bought.py and assemble.py write these texts"""
import glob, json, os, sys, zipfile, importlib.util
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.normpath(os.path.join(HERE,'..'))
_s=importlib.util.spec_from_file_location('freecad_properties',os.path.join(HERE,'..','..','freecad','tools','properties.py')); _p=importlib.util.module_from_spec(_s); _s.loader.exec_module(_p)
def values(path,text='',**more):
    """design properties of a file: licence, description, and the warning for an upgrade"""
    w=_p.wanted(os.path.relpath(path,ROOT)); t=[text.strip()] if text and text.strip() else []
    if 'Comment' in w and w['Comment'] not in text: t.append(w['Comment'])
    return dict(license=w['License'],**(dict(description='. '.join(x.rstrip('.') for x in t)) if t else {}),**more)
if __name__=='__main__':
    n=bad=0
    for p in sorted(glob.glob(os.path.join(ROOT,'**','*.sc*'),recursive=True)):
        if not p.endswith(('.scprt','.scasm')): continue
        M=json.loads(zipfile.ZipFile(p).read('document.json')).get('metadata',{}); w=values(p); n+=1
        if M.get('license')!=w['license'] or w.get('description','') not in M.get('description',''): bad+=1; print('wrong:',os.path.relpath(p,ROOT))
    print(f'{n} files, {bad} to correct'); sys.exit(bad>0)
