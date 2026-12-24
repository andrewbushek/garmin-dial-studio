"""Verify an extracted Ride II archive and rebuild expected frames from its shipped resources."""
from pathlib import Path
from PIL import Image,ImageChops
from hashlib import sha256
from xml.etree import ElementTree as ET
import ast,json,re
r=Path(__file__).resolve().parent.parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
assert __debug__, "Run without -O to enable checks"
if (r/'SHA256SUMS.txt').is_file():
 for ln in (r/'SHA256SUMS.txt').read_text().splitlines():
  ref,p=ln.split("  ")
  assert digest(r/p)==ref,p
def field(log):
 m=re.fullmatch(r'power (\S+) pulse (\S+) avg (\S+) dist (.+?)(KM|MI) speed (\S+) avg (.+?)(MPH)',log)
 assert m,log
 return dict(zip('watts pulse avgPulse distance distUnit speed avgSpeed speedUnit'.split(),m.groups()))
def render(info,app):
 a=r/'apps'/app
 plate,atlas,strip=(Image.open(a/'resources'/(n+'.png')).convert("RGB") for n in ['Plate','Digits','Labels'])
 mc=(a/'source/Layout.mc').read_text()
 specs=ast.literal_eval(re.search(r'return (\[\[.*\]\]);',mc).group(1))
 slots=re.findall(r'numerals\(dc, _(\w+), (\d+), (\d+), (\d+), (\d+), (true|false)\);',mc)
 assert sorted(i[0] for i in slots)==['avgPulse','avgSpeed','distance','pulse','speed','watts']
 assert info['speedUnit']=='MPH'
 # Resolve known label rectangles separately from the implementation.
 targets=[(178,131,57,14),(46,266,30,11)] if app=='fuga' else [(11,243,42,10),(193,83,43,21)]
 for (x,y,w,h),sy in zip(targets,[24,72 if info['distUnit']=='MI' else 48]):
  plate.paste(strip.crop((0,sy,w,sy+h)),(x,y))
 for name,x,y,w,index,base in slots:
  x,y,w,index=map(int,[x,y,w,index]);s=info[name]
  assert x>=0 and y>=0 and x+w<=246 and y+specs[index][1]<=322
  for cell,h,dot,top in specs[index:]:
   size=sum(dot if c=='.' else cell for c in s)
   if size<=w:break
  assert size<=w
  divisor=1 if base=='true' and s!='—' else 2
  x+=(w-size)//divisor;y+=(specs[index][1]-h)//divisor
  for c in s:
   i='0123456789.—'.index(c)
   width=dot if c=='.' else cell
   xx=i%6*cell;yy=top+i//6*h
   assert xx+width<=atlas.width and yy+h<=atlas.height
   plate.paste(atlas.crop((xx,yy,xx+width,yy+h)),(x,y));x+=width
 return plate
def delta(a,b):
 return max(hi for lo,hi in ImageChops.difference(a,b).getextrema())
ids=set()
board=Image.open(r/'previews/Edge-540-Ride-II-MPH-Comparison.png').convert('RGB')
for n,(slug,pic) in enumerate([('fuga','Fuga-43-Ride-II-MPH-Preview.png'),('bone','Bone-Endurance-II-MPH-Preview.png')]):
 app=r/'apps'/slug
 root=ET.parse(app/'manifest.xml').getroot()[0]
 assert root.get('type')=='datafield' and root.get('entry')=='RideApp'
 assert [v.get('id') for v in root.iterfind('.//{*}product')]==['edge540']
 ids.add(root.get('id'))
 for mode in ['controlled','live']:
  ev=r/'tests'/slug/mode
  meta=json.loads((ev/'proof.json').read_text())
  assert meta['status']=='pass' and meta['host']=='fenix9pro51mm'
  assert len(meta['frames'])==(15 if mode=='controlled' else 5)
  assert meta['sources']=={str(p.relative_to(app)):digest(p) for p in app.rglob('*') if p.is_file() and 'bin' not in p.parts and 'gen' not in p.parts}
  if mode=='controlled':
   values=[field(meta['cases'][str(i)]['measurements']) for i in range(15)]
   assert values[0]==values[10] and values[0]['watts']=='—' and values[0]['pulse']=='—'
   assert values[1]==dict(watts='218',pulse='147',avgPulse='138',distance='42.7',distUnit='KM',speed='19.4',avgSpeed='16.6',speedUnit='MPH')
   assert values[2]['pulse']=='153' and values[2]['avgPulse']=='139'
   assert values[3]==dict(values[1],distance='26.6',distUnit='MI')
   assert values[12]==dict(values[11],distance='10.0',distUnit='MI')
   assert values[11]['distance']=='16.1' and values[11]['distUnit']=='KM'
   # Independently convert via seconds per hour and meters per mile.
   def mph(ms):
    return '—' if ms is None or ms<0 else f'{ms*3600/1609.344:.1f}'
   pairs=[(None,None),(8.67,7.43),(9.1,7.44),(8.67,7.43),(8.2,7.45),(0.,7.45),
          (16.9,9.63),(8.67,7.43),(8.67,7.43),(12.,9.),(None,None),
          (10.,5.),(10.,5.),(-1.,0.),(4.4704,None)]
   for v,(speed,avg) in zip(values,pairs):
    assert (v['speed'],v['avgSpeed'],v['speedUnit'])==(mph(speed),mph(avg),'MPH'),v
   for left,right in [(1,3),(11,12)]:
    pair=[Image.open(ev/f'case-{case:02d}-field.png').convert('RGB') for case in (left,right)]
    boxes=[(178,131,235,145),(6,84,174,151),(86,285,160,312)] if slug=='fuga' else [(11,243,53,253),(70,224,145,252),(158,224,233,252)]
    for box in boxes: assert delta(pair[0].crop(box),pair[1].crop(box))==0,box
   print(slug,'same mph with KM and MI: 19.4 / 16.6 and 22.4 / 11.2. Missing and zero passed.')
   assert values[4]['watts']=='0' and values[5]['watts']=='—'
   assert values[5]['pulse']=='—' and values[5]['avgPulse']=='138'
   assert values[6]['watts']=='1260' and values[6]['distance']=='186.6'
   assert values[9]['speedUnit']=='MPH' and values[9]['distUnit']=='KM' and values[9]['pulse']=='—'
   assert meta['frames'][0]['field_sha256']==meta['frames'][10]['field_sha256']
  else:
   values=[field(v) for v in (ev/'callbacks.txt').read_text().splitlines()]
   for k in ['watts','pulse','speed','avgSpeed']:
    assert len({v[k] for v in values if v[k]!='—'})>=2,k
  worst=0
  for record in meta['frames']:
   img=Image.open(ev/(record['name']+'-field.png')).convert('RGB')
   assert img.size==(246,322) and sha256(img.tobytes()).hexdigest()==record['field_sha256']
   if 'layout' in record:
    w,h=record['layout'];x=(246-w)//2;y=(322-h)//2
    assert delta(img.crop((x,y,x+w,y+h)),Image.open(ev/(record['name']+'-layout.png')).convert('RGB'))==0
    if slug=='fuga' or w==246:
     small=img.crop((x,y,x+w,y+h))
     top=5 if slug=='fuga' else 85
     x0=w//2-46 if w==122 else 15
     label=Image.open(app/'resources/Labels.png').convert('RGB').crop((0,110,92,124))
     assert delta(small.crop((x0,top,x0+92,top+14)),label)<=8
    continue
   if mode=='controlled':
    error=delta(img,render(values[record['case']],slug))
   else:
    error=min(delta(img,render(item,slug)) for item in values)
   # Allow RGB565 conversion, less than a single red or blue quantization step.
   assert error<=8,(slug,mode,record['name'],error)
   worst=max(worst,error)
  print(slug,mode,len(meta['frames']),'simulator frames verified. Max channel delta',worst)
 original=Image.open(r/'tests'/slug/'controlled/case-01-field.png').convert('RGB')
 assert delta(original,Image.open(r/'previews'/pic).convert('RGB'))==0
 x=36+n*516
 assert delta(board.crop((x,190,x+492,834)),original.resize((492,644),Image.Resampling.NEAREST))==0
assert len(ids)==2
print('Production targets, data cases, native frames, checksums and comparison passed.')

