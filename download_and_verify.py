"""Join or download the immutable factory fine-tuning evidence, then verify."""
import argparse,hashlib,json,urllib.request,zipfile
from pathlib import Path
BASE='https://raw.githubusercontent.com/maxwelllls/rl_training/evidence/s10-factory-finetune-v110/'
EXPECTED='2969fe8f4096b726c83a37f74a865ad98d19adb7d53776da29af73ff9b452c28'
p=argparse.ArgumentParser();p.add_argument('--local-parts',type=Path);p.add_argument('--directory',type=Path,default=Path.cwd());a=p.parse_args()
a.directory.mkdir(parents=True,exist_ok=True)
if a.local_parts:manifest=json.loads((a.local_parts/'manifest.json').read_text())
else:
 with urllib.request.urlopen(BASE+'manifest.json',timeout=30) as stream:manifest=json.load(stream)
assert manifest['archive_sha256']==EXPECTED
output=a.directory/manifest['archive'];digest=hashlib.sha256();total=0
with output.open('wb') as destination:
 for part in manifest['parts']:
  print('Reading',part['name'],flush=True);part_digest=hashlib.sha256();size=0
  stream=(a.local_parts/'package'/part['name']).open('rb') if a.local_parts else urllib.request.urlopen(BASE+'package/'+part['name'],timeout=120)
  with stream:
   while block:=stream.read(1024**2):destination.write(block);digest.update(block);part_digest.update(block);size+=len(block)
  assert size==part['bytes'] and part_digest.hexdigest()==part['sha256'];total+=size
assert total==manifest['archive_bytes'] and digest.hexdigest()==EXPECTED
with zipfile.ZipFile(output) as z:assert z.testzip() is None
print('Verified archive SHA256',EXPECTED)
