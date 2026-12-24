"""Build signed watch faces with an existing external key and the official Garmin SDK."""
import argparse,hashlib,shutil,subprocess,tempfile,zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DEVICE='fenix9pro51mm'
APPS=['patagonia-field','peniche-tide','buenos-aires-sector','parc-ferme','signal']
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--sdk',type=Path,required=True,help="Installed Connect IQ SDK root containing bin/")
    ap.add_argument('--key',type=Path,required=True,help="Existing authorized private developer key outside the project")
    ap.add_argument('--out',type=Path,required=True,help="New build directory. Must not exist")
    ap.add_argument('--face',choices=APPS,help="One app only. Defaults to all five")
    args=ap.parse_args()
    tool=shutil.which("monkeyc",path=str(args.sdk.expanduser().resolve()/'bin'))
    if not tool:ap.error("The selected SDK has no executable monkeyc")
    key=args.key.expanduser().resolve()
    if not key.is_file() or ROOT in key.parents:ap.error('Use an existing authorized key outside this folder')
    out=args.out.expanduser().resolve()
    if out.exists():ap.error('Choose an unused output directory')
    apps=[args.face] if args.face else APPS
    with tempfile.TemporaryDirectory(prefix="southbound-") as tmp:
        staging=Path(tmp)
        files=[]
        for slug in apps:
            local=staging/slug
            shutil.copytree(ROOT/'faces'/slug,local,ignore=shutil.ignore_patterns('bin','*.prg*'))
            file=staging/('sb-'+slug+'.prg')
            print("Compiling",slug,flush=True)
            result=subprocess.run([tool,'-d',DEVICE,'-f','monkey.jungle','-o',str(file),'-r','-w','-y',str(key)],cwd=local)
            if result.returncode or not file.is_file() or file.stat().st_size==0:
                raise SystemExit("Compilation failed for "+slug)
            files.append(file)
        assert len({hashlib.sha256(f.read_bytes()).digest() for f in files})==len(apps)
        out.mkdir(parents=True)
        checks=''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n' for f in files)
        (out/'SHA256SUMS.txt').write_text(checks)
        with zipfile.ZipFile(out/('Southbound-'+DEVICE+'-PRGs.zip'),'x',zipfile.ZIP_DEFLATED) as z:
            for f in files:
                shutil.copyfile(f,out/f.name)
                z.write(f,f.name)
            z.writestr('SHA256SUMS.txt',checks)
        print("Built",len(files),"signed app(s) in",out)
if __name__=='__main__':main()

