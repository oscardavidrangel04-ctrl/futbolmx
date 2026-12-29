#!/usr/bin/env python3
"""Dry run by default. Submit this release's changed canonical URLs only after live verification."""
import argparse, json, hashlib, time, urllib.request, urllib.error, urllib.parse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; HOST='futbolmx.vercel.app'; BASE='https://'+HOST+'/'
KEY=(ROOT/'tools/indexnow-key.txt').read_text().strip()
URLS=json.loads((ROOT/'tools/indexnow-changed.json').read_text())
def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'FutbolMX-Release-Verification/1.0','Accept-Encoding':'identity'})
    with urllib.request.urlopen(req,timeout=20) as r:
        if r.status!=200 or r.geturl()!=url: raise RuntimeError('Unexpected response: '+url)
        return r.read()
def main():
    p=argparse.ArgumentParser();p.add_argument('--submit',action='store_true',help='verify production and submit once');args=p.parse_args()
    if not 8<=len(KEY)<=128 or not KEY.isalnum():raise ValueError('Invalid key')
    if (ROOT/(KEY+'.txt')).read_text().strip()!=KEY:raise ValueError('Missing public key')
    if len(set(URLS))!=len(URLS) or not URLS:raise ValueError('Invalid manifest')
    for u in URLS:
        x=urllib.parse.urlsplit(u)
        if x.scheme!='https' or x.netloc!=HOST or x.query or x.fragment:raise ValueError('Noncanonical URL: '+u)
        if not (ROOT/(x.path.lstrip('/') or 'index.html')).is_file():raise ValueError('Missing local file')
    payload={'host':HOST,'key':KEY,'keyLocation':BASE+KEY+'.txt','urlList':URLS}
    if not args.submit:
        print(json.dumps(payload,ensure_ascii=False,indent=2));print('DRY RUN — no requests sent');return
    receipt=ROOT/'tools/indexnow-receipt.local.json'
    if receipt.exists():raise RuntimeError('Receipt already exists; do not resubmit unchanged URLs.')
    if fetch(payload['keyLocation']).decode().strip()!=KEY:raise RuntimeError('Key not deployed')
    for u in URLS:
        local=ROOT/(urllib.parse.urlsplit(u).path.lstrip('/') or 'index.html')
        if hashlib.sha256(fetch(u)).digest()!=hashlib.sha256(local.read_bytes()).digest():raise RuntimeError('Deployment differs from this release: '+u)
    request=urllib.request.Request('https://api.indexnow.org/indexnow',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json; charset=utf-8'},method='POST')
    try:
        with urllib.request.urlopen(request,timeout=30) as r: status=r.status
    except urllib.error.HTTPError as e:raise RuntimeError(f'IndexNow HTTP {e.code}; review error; do not repeatedly retry') from e
    if status not in (200,202):raise RuntimeError('Unexpected IndexNow response '+str(status))
    receipt.write_text(json.dumps({'status':status,'submitted':URLS,'at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())},indent=2))
    print(f'Accepted HTTP {status}: notification, not indexing confirmation.')
if __name__=='__main__':main()
