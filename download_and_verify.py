"""Download, join and verify the immutable v59 evidence archive (Python stdlib only)."""
import argparse
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile

BASE='https://raw.githubusercontent.com/maxwelllls/rl_training/evidence/s10-low-speed-v59/'
EXPECTED='15be766019a634091f981fddc6f035c3ab9241297c92fb97788ba9dafa53d71d'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--directory',type=Path,default=Path.cwd())
parser.add_argument('--local-parts',type=Path,help='Use an existing evidence Git checkout instead of downloading.')
args=parser.parse_args();args.directory.mkdir(parents=True,exist_ok=True)
if args.local_parts:
    manifest=json.loads((args.local_parts/'manifest.json').read_text())
else:
    with urllib.request.urlopen(BASE+'manifest.json',timeout=30) as response:
        manifest=json.load(response)
assert manifest['archive_sha256']==EXPECTED
output=args.directory/manifest['archive']
digest=hashlib.sha256();total=0
with output.open('wb') as destination:
    for part in manifest['parts']:
        print('Reading',part['name'],flush=True)
        if args.local_parts:
            stream=(args.local_parts/'package'/part['name']).open('rb')
        else:
            request=urllib.request.Request(BASE+'package/'+part['name'],headers={'User-Agent':'S10-v59-evidence'})
            stream=urllib.request.urlopen(request,timeout=120)
        part_digest=hashlib.sha256();size=0
        with stream:
            while block:=stream.read(1024**2):
                destination.write(block);digest.update(block);part_digest.update(block);size+=len(block)
        assert size==part['bytes'] and part_digest.hexdigest()==part['sha256'],part['name']
        total+=size
assert total==manifest['archive_bytes'] and digest.hexdigest()==EXPECTED
with zipfile.ZipFile(output) as archive:assert archive.testzip() is None
print('Verified SHA256:',EXPECTED)
print('Verified ZIP CRC:',output)
