"""Offline 466 px always-on verification. Requires Python 3 and Pillow.
Run from any directory. Only the JSON report is written, to standard output.
"""
from datetime import datetime, timedelta
from functools import reduce
from hashlib import sha256
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
N = 466

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def source(name):
    raw = (ROOT/'Shared'/name).read_text()
    return re.sub(r'\s+', '', re.sub(r'//[^\n]*', '', raw))

def geometry():
    body = source('Studio.mc').split('functiononUpdate(dc){', 1)[1]
    before, idle = body.split('if(_idle){', 1)
    idle = idle.split('return;', 1)[0]
    check('dc.setColor(Graphics.COLOR_BLACK,Graphics.COLOR_BLACK);dc.clear();' in before,
          'Always-on mode must start with a black screen')
    check('Rez.Fonts.Calendar' in before and 'Rez.Fonts.Rest' in idle, 'Unexpected fonts')
    check('varphase=cal.min%4;' in idle and idle.count('center(') == 2 and
          'center(dc,x,y,_rest,clock,ink.REST);' in idle and
          'draw' not in idle and 'paint' not in idle, 'Update the low-power model')
    x = [int(a) for a in re.search(r'varx=\(phase%2==0\)\?(\d+):(\d+);', idle).groups()]
    y = [int(a) for a in re.search(r'vary=\(phase<2\)\?(\d+):(\d+);', idle).groups()]
    dy = int(re.search(r'center\(dc,x,y\+(\d+),_date,date,ink.REST\);', idle)[1])
    return [(x[i % 2], y[i // 2], y[i // 2]+dy) for i in range(4)]

def load_font(folder, key):
    with Image.open(folder/(key+'.png')) as im:
        check(im.mode == 'RGB' and len(set(v.tobytes() for v in im.split())) == 1,
              'Bitmap must use opaque grayscale RGB')
        # Round each coverage value to two bits. All nonzero levels count equally.
        mask = im.getchannel('R').point([255 if (v*3+127)//255 else 0 for v in range(256)])
    glyphs = {}
    for line in (folder/(key+'.fnt')).read_text().splitlines():
        d = {k:int(v) for k,v in re.findall(r'([a-zA-Z]+)=(-?\d+)',line)}
        if line.startswith('common '):
            height = d['lineHeight']
        if not line.startswith('char '):
            continue
        x,y,w,h,dx,dy,adv = [d[t] for t in ('x','y','width','height','xoffset','yoffset','xadvance')]
        check(0 <= dx <= adv-w and 0 <= dy <= height-h, 'Glyph outside cell')
        check(0 <= x <= mask.width-w and 0 <= y <= mask.height-h, 'Glyph outside atlas')
        cell = Image.new('L',(adv,height))
        cell.paste(mask.crop((x,y,x+w,y+h)),(dx,dy))
        glyphs[chr(d['id'])] = cell
    return glyphs

def row(font, text):
    cells = [font[c] for c in text]
    im = Image.new('L',(sum(cell.width for cell in cells), cells[0].height))
    x=0
    for cell in cells:
        im.paste(cell,(x,0))
        x+=cell.width
    return im

def put(dst, im, x, y):
    left,top=x-im.width//2,y-im.height//2
    check(0 <= left <= N-im.width and 0 <= top <= dst.height-im.height, 'Square clipping')
    dst.paste(im,(left,top),im)

def count(img):
    return img.histogram()[255]

def footprint(font, texts):
    out=Image.new('L',(N,next(iter(font.values())).height))
    peak=(-1,'')
    for label in texts:
        sample=row(font,label)
        put(out,sample,N//2,out.height//2)
        peak=max(peak,(count(sample),label))
    # Cropping to an even width keeps the same integer center.
    box=out.getbbox()
    radius=max(N//2-box[0],box[2]-N//2)
    return out.crop((N//2-radius,0,N//2+radius,out.height)),peak

def consecutive(frames,n,wrap=False):
    size=len(frames)
    return [count(reduce(ImageChops.darker,[frames[(i+j)%size] for j in range(n)]))
            for i in range(size if wrap else size-n+1)]

def main():
    paths=sorted(f.parent for f in ROOT.glob('*/resources/Rest.fnt'))
    check(paths and any(p.parent.name=='PPaseo' for p in paths),'Missing one project or fonts')
    check(all((p.parent/'resources/Rest.fnt').exists() for p in ROOT.glob('*/manifest.xml')),
          'A project has no ambient font')
    hashes={}
    for p in paths:
        for name in ['Calendar','Rest']:
            for ext in ['.png','.fnt']:
                f=name+ext
                value=sha256((p/f).read_bytes()).hexdigest()
                check(hashes.setdefault(f,value)==value,'Different ambient resources in '+str(p))
        if (p/'resources.xml').exists():
            fonts={e.get('id'):e for e in ET.parse(p/'resources.xml').iter('font')}
            for name in ['Calendar','Rest']:
                check(fonts[name].get('filename')==name+'.fnt' and fonts[name].get('antialias')=='true',
                      'Ambient font declaration mismatch')
    pos=geometry()
    clock,calendar=[load_font(paths[0],k) for k in ('Rest','Calendar')]
    fmt=source('Readings.mc')
    days,months=[json.loads(re.search(r'var'+name+r'=(\[.*?\]);',fmt)[1]) for name in ('days','months')]
    check(len(days)==7 and len(months)==12 and 'h.format("%02d")+":"+m.format("%02d")' in fmt,
          'Clock/date format changed')
    dates={f'{day} {month} {n:02d}' for day in days
           for month,limit in zip(months,[31,29,31,30,31,30,31,31,30,31,30,31])
           for n in range(1,limit+1)}
    times={f'{h:02d}:{m:02d}' for h in range(24) for m in range(60)}
    # All zero-padded 12-hour labels also occur in 24-hour mode.
    # Using every string in every phase is a conservative overestimate.
    union_time,tmax=footprint(clock,times)
    union_date,dmax=footprint(calendar,dates)
    disk=Image.frombytes('L',(N,N),bytes(255 if (2*x+1-N)**2+(2*y+1-N)**2<=N*N else 0
                                          for y in range(N) for x in range(N)))
    limit=count(disk)
    peak=tmax[0]+dmax[0]
    check(peak*10 < limit,'10% pixel limit exceeded')
    unions=[]
    for x,y,z in pos:
        out=Image.new('L',(N,N))
        put(out,union_time,x,y)
        put(out,union_date,x,z)
        check(not ImageChops.subtract(out,disk).getbbox(),'Lit pixel outside the round display')
        unions.append(out)
    overlap={str(n):consecutive(unions,n,True) for n in [2,3,4]}
    check(not any(overlap['4']),'Four consecutive minutes may share a lit pixel')
    samples=[]
    for mode in (24,12):
        frames=[]
        rows=[]
        for i in range(8):
            dt=datetime(2026,12,31,23,56)+timedelta(minutes=i)
            date=f'{days[(dt.weekday()+1)%7]} {months[dt.month-1]} {dt.day:02d}'
            hour=dt.hour if mode==24 else dt.hour%12 or 12
            label=f'{hour:02d}:{dt.minute:02d}'
            phase=dt.minute%4
            x,y,z=pos[phase]
            out=Image.new('L',(N,N))
            put(out,row(clock,label),x,y)
            put(out,row(calendar,date),x,z)
            check(not ImageChops.subtract(out,unions[phase]).getbbox() and count(out)<=peak,'Sample mismatch')
            rows.append(dict(time=label,date=date,phase=phase,lit=count(out)))
            frames.append(out)
        samples.append(dict(clock_hours=mode,frames=rows,overlap4=consecutive(frames,4)))
    result=dict(status='PASS',scope='Modeled static two-bit masks only. No simulator or physical device.',
                assumption='One uninterrupted update per local minute. Firmware overlays excluded.',
                faces=[p.parent.name for p in paths],shared_resource_sha256=hashes,
                time_labels=len(times),date_labels=len(dates),round_pixels=limit,
                threshold_percent=10,max_lit_pixels=peak,max_percent=round(100*peak/limit,4),
                peak_clock=tmax,peak_date=dmax,phase_coordinates_x_clockY_dateY=pos,
                union_overlap_per_starting_phase=overlap,
                consecutive_lit_minutes_upper_bound=next(n-1 for n in (2,3,4) if not any(overlap[str(n)])),
                midnight_samples=samples)
    print(json.dumps(result,indent=2))
if __name__=='__main__':
    main()

