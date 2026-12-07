"""Download public inference/simulation artifacts and verify every portable file."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,urllib.request,zipfile
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
base='https://raw.githubusercontent.com/maxwelllls/rl_training/evidence/s10-sim-v179/'
manifest=json.loads(urllib.request.urlopen(base+'manifest.json').read())
for name,row in manifest['files'].items():
    assert Path(name).name==name
    dest=a.output/name
    if not dest.exists() or hashlib.sha256(dest.read_bytes()).hexdigest()!=row['sha256']:urllib.request.urlretrieve(base+name,dest)
    assert dest.stat().st_size==row['bytes'] and hashlib.sha256(dest.read_bytes()).hexdigest()==row['sha256'],name
archive=a.output/'S10_Task1_v179_simulation_submission.zip'
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for entry in z.infolist():
        path=PurePosixPath(entry.filename);assert not path.is_absolute() and '..' not in path.parts and '\\' not in entry.filename and path.parts[0]=='S10_Task1_v179'
    z.extractall(a.output)
root=a.output/'S10_Task1_v179';inside=json.loads((root/'MANIFEST.json').read_text(encoding='utf-8'))
for name,row in inside['files'].items():
    file=root/name;assert file.stat().st_size==row['bytes'] and hashlib.sha256(file.read_bytes()).hexdigest()==row['sha256'],name
print(json.dumps({'archive_sha256':manifest['files'][archive.name]['sha256'],'model_sha256':inside['model_sha256'],'portable_files':len(inside['files'])+1,'verified':True},indent=2))
