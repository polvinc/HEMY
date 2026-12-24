"""joins the sheets "name~1.pdf", "name~2.pdf" into "name.pdf" and removes the pieces and FreeCAD's .FCBak of the drawings. python3 fusion.py folder or file~1.pdf ..."""
import sys, glob, os, re, pypdf
for r in sys.argv[1:]:
    for f in ([r] if r.endswith('.pdf') else glob.glob(r+'/**/*~1.pdf',recursive=True)):
        b=f[:-6]; w=pypdf.PdfWriter(); i=1
        while os.path.exists(f'{b}~{i}.pdf'): w.append(f'{b}~{i}.pdf'); i+=1
        w.write(b+'.pdf'); [os.remove(f'{b}~{j}.pdf') for j in range(1,i)]
    for f in [] if r.endswith('.pdf') else glob.glob(r+'/**/*.FCBak',recursive=True): os.remove(f)
