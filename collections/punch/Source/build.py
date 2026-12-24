"""Build the Homenaje watch faces for fenix9pro51mm with an authorized local Garmin SDK.
Requires Python 3.9+, Java, the device profile and a private external DER key.
"""
from argparse import ArgumentParser
from pathlib import Path
import hashlib, json, subprocess, tempfile, shutil, xml.etree.ElementTree as ET

source = Path(__file__).resolve().parent
product = 'fenix9pro51mm'
from layouts import D
faces = list(D)
parser = ArgumentParser(description=__doc__)
parser.add_argument('--sdk',required=True,type=Path, help='SDK directory containing bin/monkeybrains.jar')
parser.add_argument('--key',required=True,type=Path, help='external Connect IQ signing key (.der)')
parser.add_argument('--garmin-home',type=Path, help='optional Linux home containing .Garmin/ConnectIQ')
parser.add_argument('--face',choices=faces,help='optional single project')
parser.add_argument('--output',type=Path,default=source.parent/'Builds',help='parent folder for a fresh build')
args = parser.parse_args()
jar = args.sdk.expanduser().resolve()/'bin'/'monkeybrains.jar'
key = args.key.expanduser().resolve()
if not jar.is_file(): parser.error('Select an installed official Garmin SDK folder.')
if not key.is_file() or key.is_relative_to(source.parent):
    parser.error('Specify a private key outside the collection.')
if not shutil.which('java'): parser.error('The Java runtime is missing from PATH.')
cmd = ['java','-Xms128m','-Xmx1g','-Dfile.encoding=UTF-8','-Dapple.awt.UIElement=true']
if args.garmin_home: cmd.append('-Duser.home='+str(args.garmin_home.expanduser().resolve()))
cmd.extend(['-cp',str(jar),'com.garmin.monkeybrains.Monkeybrains'])
out = args.output.expanduser().resolve()
out.mkdir(parents=True,exist_ok=True)
run = Path(tempfile.mkdtemp(dir=out,prefix=product+'-'))
print('Fresh output directory',run,flush=True)
report=[]
for face in ([args.face] if args.face else faces):
    p=source/face
    manifest=ET.parse(p/'manifest.xml')
    assert [n.get('id') for n in manifest.findall('.//{*}product')]==[product]
    work=run/face
    work.mkdir()
    binary=work/(face+'.prg')
    result=subprocess.run(cmd+['-f',str(p/'monkey.jungle'),'-d',product,'-o',str(binary),
                                '-y',str(key),'-w','-r'],cwd=p,stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT,text=True)
    (work/'compiler.log').write_text(result.stdout)
    print(result.stdout,flush=True)
    if result.returncode!=0 or not binary.exists() or not binary.stat().st_size:
        raise SystemExit('Compiler failed for '+face+'. See compiler.log in its build folder.')
    debug=ET.parse(str(binary)+'.debug.xml')
    files={Path(f.get('filename')).resolve() for f in debug.iter() if f.get('filename')}
    dials={x for x in files if x.name=='Dial.mc'}
    # Empty initializers and constant palettes can be folded out of the
    # release line table. The compiler MIR retains their source paths.
    mir=(work/'mir'/'source'/'Dial.mir').read_text()
    import re
    dials.update(Path(n).resolve() for n in re.findall(r'@file = "([^"]*Dial[.]mc)"',mir))
    if not all((source/'Shared'/name) in files for name in ['Readings.mc','Studio.mc']):
        raise SystemExit('Entry point or data source missing from release map.')
    man=debug.find('manifest')
    if man is None or Path(man.get('filename')).resolve()!=p/'manifest.xml' or dials!={p/'source'/'Dial.mc'}:
        raise SystemExit('Source map did not match '+face+'. No releases exported.')
    report.append(dict(face=face,device=product,sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
                       bytes=binary.stat().st_size,compiler_warnings=result.stdout.count('WARNING:'),
                       source_map_verified=True))
release=run/'Watch faces'
release.mkdir()
for row in report:
    face=row['face']
    shutil.copyfile(run/face/(face+'.prg'),release/(face+'.prg'))
    assert hashlib.sha256((release/(face+'.prg')).read_bytes()).hexdigest()==row['sha256']
(run/'build-results.json').write_text(json.dumps(report,indent=2)+'\n')
print('Release folder',release)

