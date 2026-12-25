"""Read-only Onshape client. GET only, answers cached on disk, key never printed."""
import base64, hashlib, json, os, pathlib, ssl, sys, urllib.request, urllib.error, urllib.parse
ENV = pathlib.Path.home() / '.config/hemy/onshape.env'
CACHE = pathlib.Path.home() / '.cache/hemy-onshape'
BASE = 'https://cad.onshape.com/api/v10'
TLS = ssl.create_default_context(cafile='/etc/ssl/cert.pem')

def _auth():
    kv = dict(l.split('=', 1) for l in ENV.read_text().splitlines() if '=' in l)
    a, s = (kv.get(k, '').strip().strip('"\'“”') for k in ('ONSHAPE_ACCESS_KEY', 'ONSHAPE_SECRET_KEY'))
    if not a or not s:
        sys.exit('key file incomplete: access %s, secret %s' % (bool(a), bool(s)))
    return 'Basic ' + base64.b64encode(f'{a}:{s}'.encode()).decode()

def get(path, fresh=False, **q):
    url = BASE + path + ('?' + urllib.parse.urlencode(q) if q else '')
    f = CACHE / (hashlib.sha1(url.encode()).hexdigest() + '.json')
    if f.exists() and not fresh:
        return json.loads(f.read_text())
    req = urllib.request.Request(url, headers={'Authorization': _auth(), 'Accept': 'application/json;charset=UTF-8; qs=0.09'})
    try:
        body = urllib.request.urlopen(req, timeout=60, context=TLS).read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f'HTTP {e.code} on {path}: {e.read()[:300]!r}')
    with open(CACHE / 'calls.log', 'a') as log:
        log.write(path + '\n')
    f.write_bytes(body)
    return json.loads(body)
