"""Restore all original ZIP bytes from the verified archive index. Python 3.10+."""
import argparse, hashlib, json, shutil, tempfile, zipfile
from pathlib import Path
BASE=Path(__file__).resolve().parent
INDEX=json.loads((BASE/"index.json").read_text())
def sha256(path):
    digest=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):digest.update(block)
    return digest.hexdigest()
def restore(record,directory):
    dest=directory/record['name']
    if dest.exists():
        if dest.stat().st_size==record['size_bytes'] and sha256(dest)==record['sha256']:return dest
        raise ValueError(f"Refusing to overwrite unmatched file: {dest}")
    staged=None
    try:
        # Close the temporary handle before verifying, renaming or deleting (Windows-compatible).
        with tempfile.NamedTemporaryFile(dir=directory,prefix='.restore-',delete=False) as tmp:
            staged=Path(tmp.name)
            for part in record['parts']:
                path=(BASE/part['path']).resolve()
                if not path.is_relative_to(BASE) or not path.is_file():raise FileNotFoundError(part['path'])
                if path.stat().st_size!=part['size_bytes'] or sha256(path)!=part['sha256']:raise ValueError(f"Part verification failed: {path.name}")
                with path.open('rb') as f:shutil.copyfileobj(f,tmp)
        if staged.stat().st_size!=record['size_bytes'] or sha256(staged)!=record['sha256']:raise ValueError(f"Archive hash mismatch: {record['name']}")
        with zipfile.ZipFile(staged) as z:
            if z.testzip() is not None:raise ValueError(f"Invalid ZIP: {record['name']}")
        if dest.exists():raise ValueError(f"Destination appeared during restore: {dest}")
        staged.rename(dest)
    except BaseException:
        if staged is not None:staged.unlink(missing_ok=True)
        raise
    return dest
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=BASE/'restored')
    p.add_argument('--name',choices=[r['name'] for r in INDEX['archives']],help='Restore only one original ZIP; omit to restore all.')
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    for r in INDEX['archives']:
        if args.name is None or args.name==r['name']:
            print(restore(r,args.out), 'SHA-256 verified')
if __name__=='__main__':main()
