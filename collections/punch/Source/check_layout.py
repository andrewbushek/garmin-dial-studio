"""Static 466 x 466 text layout check. Run with Python 3, Pillow and the shipped source.
Prints JSON only. Also checks field coordinates in generated Dial.mc files when present.
The mask union includes every allowed formatted value, not just examples.
"""
from pathlib import Path
import hashlib
import itertools
import json
import math
import re
from PIL import Image, ImageChops
from layouts import D, SAMPLE, STRESS, EMPTY, ZERO
from typography import Font

ROOT = Path(__file__).resolve().parent
N = 466

def require(ok, message):
    if not ok:
        raise ValueError(message)

def get_samples():
    text = (ROOT/'Shared/Readings.mc').read_text()
    days,months = [json.loads(re.search(r'var\s+'+name+r'\s*=\s*(\[.*?\]);',text)[1])
                   for name in ('days','months')]
    dates = [f'{w} {m} {d:02d}' for w in days
             for m,n in zip(months, (31,29,31,30,31,30,31,31,30,31,30,31))
             for d in range(1,n+1)]
    hm = [(h,m) for h in range(24) for m in range(60)]
    times = [f'{h:02d}:{m:02d}' for h,m in hm]
    twelve = [f'{h%12 or 12:02d}:{m:02d}' for h,m in hm]
    require(len(set(dates))==2562 and len(set(twelve))==720 and
            set(twelve).issubset(times), 'Missing clock or date labels')
    return dict(time=times, hours=[f'{h:02d}' for h in range(24)],
                minutes=[f'{m:02d}' for m in range(60)], date=dates,
                steps=['--']+[f'{n:,}' for n in range(100000)]+[f'{n}k' for n in range(100,1000)],
                miles=['--']+[f'{n//10}.{n%10}' for n in range(10000)]+[str(n) for n in range(1000,10000)],
                battery=['--']+[f'{n}%' for n in range(101)], sunset=times+['--'],
                vo2=['--']+[str(n) for n in range(1,1000)])

def footprint(font, strings):
    """Union the actual glyph placements. This avoids rendering 100,000 full screens."""
    positions=set()
    widest=''
    max_width=0
    widths={c:im.width for c,im in font.g.items()}
    for value in strings:
        w=sum(widths[c] for c in value)
        if w>max_width:
            max_width,widest=w,value
        x=-(w//2)
        for c in value:
            positions.add((x,c))
            x+=widths[c]
    mask=Image.new('L',(max_width,font.h))
    for x,c in positions:
        g=font.g[c]
        require(c==' ' or g.getbbox(),f'Blank glyph {c!r}')
        require(0<=x+max_width//2<=max_width-g.width,'Glyph shift out of bounds')
        mask.paste(255,(x+max_width//2,0,x+max_width//2+g.width,font.h),
                   g.point([0]+[255]*255))
    return mask,widest

def gap(a,b):
    """Conservative blank-pixel separation between inclusive-excluded ink rectangles."""
    return max(0,a[0]-b[2],b[0]-a[2],a[1]-b[3],b[1]-a[3])

def check_face(face,config,values,cache):
    folder=ROOT/face
    source=folder/'source'/'Dial.mc'
    mc=re.sub(r'\s+','',source.read_text()) if source.is_file() else None
    fields={}
    masks={}
    for key,x,y,name,_ in config['fields']:
        require(key not in fields,face+' repeated field '+key)
        if mc is not None:
            method='splitTime' if key=='time' else 'center'
            value={'hours':'clock.substring(0,2)','minutes':'clock.substring(3,5)',
                   'date':'date','time':'clock'}.get(key,'data.'+key)
            require(f'v.{method}(dc,{x},{y},_{name},{value},' in mc,
                    face+' generated coordinates differ for '+key)
        p=folder/'resources'/(name+'.fnt')
        require(p.is_file(),f'Missing font {face}/{name}')
        cache_id=(key,hashlib.sha256(p.read_bytes()+p.with_suffix('.png').read_bytes()).digest())
        if cache_id not in cache:
            font=Font(p)
            cache[cache_id]=(font,*footprint(font,values[key]))
        font,mask,widest=cache[cache_id]
        left,top=x-mask.width//2,y-mask.height//2
        require(0<=left<=N-mask.width and 0<=top<=N-mask.height,face+' square clipping '+key)
        full=Image.new('L',(N,N))
        full.paste(mask,(left,top))
        masks[key]=full
        # Distances are to actual lit pixel centers. Empty font padding is excluded.
        radius=max(math.hypot(left+i%mask.width-232.5,top+i//mask.width-232.5)
                   for i,v in enumerate(mask.tobytes()) if v)
        margin=N/2-radius
        require(margin>=0,face+' round clipping '+key)
        widths={}
        for state,sample in [('normal',SAMPLE),('wide',STRESS),('missing',EMPTY),('zero',ZERO)]:
            label=(sample['time'][:2] if key=='hours' else
                   sample['time'][3:] if key=='minutes' else sample[key])
            require(label in values[key],f'{face} {key} unexpected {label}')
            widths[state]=font.width(label)
            require(widths[state]<=mask.width,face+' width mismatch')
        fields[key]=dict(font=name,widest=widest,max_advance_px=mask.width,
                         example_widths_px=widths,ink_bounds=list(full.getbbox()),
                         edge_clearance_px=round(margin,2))
    gaps=[]
    for a,b in itertools.combinations(masks,2):
        require(not ImageChops.darker(masks[a],masks[b]).getbbox(),f'{face}: {a} overlaps {b}')
        gaps.append((gap(fields[a]['ink_bounds'],fields[b]['ink_bounds']),a,b))
    space,a,b=min(gaps)
    return dict(name=config['name'],dial_coordinates_checked=mc is not None,
                closest_pair=[a,b],min_ink_box_gap_px=space,
                minimum_edge_px=min(row['edge_clearance_px'] for row in fields.values()),
                text_overlap_pixels=0,fields=fields)

def main():
    values=get_samples()
    cache={}
    faces={key:check_face(key,cfg,values,cache) for key,cfg in D.items()}
    require(set(p.parent.name for p in ROOT.glob('*/manifest.xml'))<=set(faces),'Unlisted project')
    print(json.dumps(dict(status='PASS',scope='Modeled static awake text only at 466 x 466. '
        'No simulator or watch capture. Excludes plate artwork, power marks and analog hand occlusion.',
        method='Every two-bit glyph with nonzero coverage. Ink bounds exclude right and bottom coordinates. '
        'Overlap uses the union of placements for every possible value in each field.',
        clock_modes={'24h_minutes':1440,'12h_minutes':1440,'12h_unique_labels':720},
        unique_strings_checked={k:len(v) for k,v in values.items()},
        minimum_edge_px=min(f['minimum_edge_px'] for f in faces.values()),
        min_ink_box_gap_px=min(f['min_ink_box_gap_px'] for f in faces.values()),
        faces=faces),indent=2))

if __name__=='__main__':
    main()
