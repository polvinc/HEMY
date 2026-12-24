"""What each build log says besides the result: references replaced by dimensions, dimensions left aside, failures."""
import sys,json
for k in sys.argv[1:]:
    for l in open(f'/private/tmp/claude-501/s/176021941330/scratchpad/logs/{k}.log'):
        if l.startswith('{"name"'):
            r=json.loads(l); q={i:r[i] for i in('unmatched','pinned','failed','undone','missing_edges','link_failed','linked') if r.get(i)}
            if r.get('moved_mm',0)>1e-4: q['moved']=r['moved_mm']
            if r.get('dof'): q['dof']=(r['dof'],r.get('free'))
            if q: print(k,'|',r['name'],'|',str(q)[:520])
        elif l.startswith("   ('") and "'ok')" not in l: print(k,l.strip()[:260])
