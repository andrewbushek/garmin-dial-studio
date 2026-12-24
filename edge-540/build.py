"""Compile only for the official Edge 540 profile. No hardware access or upload."""
import argparse, tempfile, subprocess, hashlib, sys, shutil, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT = Path(__file__).resolve().parent
TARGET = "edge540"
FILES = {"fuga":"FUGA43V2.PRG", "bone":"BONEV2.PRG"}

def build():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--compiler",default="monkeyc",help="Path to the official monkeyc compiler or monkeyc.bat")
    p.add_argument("--key",required=True,type=Path,help="Local Connect IQ developer key")
    p.add_argument("--out",type=Path,default=Path("edge540-release"),help="New output folder")
    args=p.parse_args()
    exe=shutil.which(args.compiler)
    if not exe: p.error("Set --compiler to the official Connect IQ SDK compiler.")
    exe=str(Path(exe).resolve())
    if not args.key.is_file(): p.error("Supply a local developer key with --key.")
    if args.out.exists(): p.error("Use a new output folder.")
    data={}
    with tempfile.TemporaryDirectory() as scratch:
        for app,name in FILES.items():
            project=Path(scratch)/app
            shutil.copytree(ROOT/"apps"/app,project)
            xml=ET.parse(project/"manifest.xml")
            products=[e.attrib["id"] for e in xml.iterfind(".//{*}product")]
            if products!=[TARGET] or xml.getroot()[0].get('type')!='datafield':
                raise ValueError("Expected an Edge 540 data field.")
            prg=project/'bin'/name
            prg.parent.mkdir()
            cmd=[exe,"-f","monkey.jungle","-d",TARGET,"-r","-w","-y",str(args.key.resolve()),"-o",str(prg)]
            r=subprocess.run(cmd,cwd=project)
            if r.returncode or not prg.is_file() or not prg.stat().st_size:
                sys.exit("No release written. Verify that the Edge 540 profile and fonts are installed in SDK Manager.")
            data[name]=prg.read_bytes()
    data["Ride-setup.txt"]=(ROOT/"docs"/"Ride-setup.txt").read_bytes()
    for path in sorted((ROOT/"docs"/"licenses").glob("*.txt")):
        data["licenses/"+path.name]=path.read_bytes()
    data["SHA256SUMS.txt"]="".join(hashlib.sha256(b).hexdigest()+"  "+n+"\n" for n,b in data.items()).encode("utf-8")
    args.out.mkdir(parents=True,exist_ok=False)
    for name,raw in data.items():
        output=args.out/name
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_bytes(raw)
    bundle=args.out/"Edge-540-Ride-II-Install.zip"
    with zipfile.ZipFile(bundle,"x",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for n,b in data.items(): z.writestr(n,b)
    with zipfile.ZipFile(bundle) as z:
        assert z.testzip() is None and all(z.read(n)==v for n,v in data.items())
    print("Compiled for Edge 540 and verified bundle", bundle)
if __name__=="__main__":build()
