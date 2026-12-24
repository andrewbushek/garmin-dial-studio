"""Native bitmap type. Use gray RGB masks for the SDK's four-level coverage."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math,re,shutil
ROOT=Path(__file__).resolve().parent
ART=ROOT/'Artwork'
OUT=ROOT.parent/'Screens'
def typeface(name,sz,w=560):
    ft=ImageFont.truetype(str(ART/'Type'/(name+'.ttf')),sz)
    if name=='DMSans':ft.set_variation_by_axes([min(36,max(14,sz)),w])
    if name.startswith('Cormorant'):ft.set_variation_by_axes([w])
    return ft
def make_type(path,key,name,cap,weight,maxdigit,spacing,chars='0123456789:'):
    ft=typeface(name,cap*6,weight)
    # No raster scaling at runtime. Sample the outline once per character.
    features=['lnum','tnum']
    letters={}
    bounds=[]
    for ch in chars:
        a,b,r,d=ft.getbbox(ch,features=features)
        plate=Image.new('L',(r-a+32,d-b+32))
        ImageDraw.Draw(plate).text((16-a,16-b),ch,font=ft,fill=255,features=features)
        if not plate.getbbox():
            letters[ch]=None
            continue
        box=plate.getbbox();im=plate.crop(box);letters[ch]=im
        if ch.isdigit() or ch.isupper():bounds.append(im.size)
    ratio=cap/max(h for w,h in bounds)
    sx=min(ratio*1.03,(maxdigit-spacing)/max(w for w,h in bounds))
    H=cap+4
    im=Image.new('RGB',(sum(maxdigit+4 for i in chars),H+4))
    rows=[]
    x=2
    for ch in chars:
        mask=letters[ch]
        if mask is None:mask=Image.new('L',(max(2,round(cap*.31)),1))
        else:
            w=max(1,round(mask.width*sx));h=max(1,round(mask.height*ratio))
            mask=mask.resize((w,h),Image.Resampling.LANCZOS)
            if ch==':':
                # Draw the colon optically centered with round, separated dots.
                diam=round(cap*.116)
                if name.startswith('Barlow'):diam=round(cap*.120)
                hh=round(cap*.515)
                m=Image.new('L',(diam*5,hh*5));dr=ImageDraw.Draw(m)
                for v in [0,(hh-diam)*5]:dr.ellipse((0,v,diam*5-1,v+diam*5-1),fill=255)
                mask=m.resize((diam,hh),Image.Resampling.LANCZOS)
        w,h=mask.size
        if key=='Calendar':
            advance=w+spacing if ch!=' ' else w
        else:
            # Fixed advance for time digits. The optical axis of one is its stem.
            advance=maxdigit if ch.isdigit() else (w+2*spacing+2)
        dx=(advance-w)//2
        if key!='Calendar' and ch=='1':dx=max(1,dx-round(cap*.063))
        dy=(H-h)//2 if ch==':' else (H-h+1)//2
        im.paste(Image.merge('RGB',(mask,mask,mask)),(x,2))
        rows.append(f'char id={ord(ch)} x={x} y=2 width={w} height={h} xoffset={dx} yoffset={dy} xadvance={advance} page=0 chnl=15')
        x+=w+4
    im=im.crop((0,0,x,H+4));im.save(path/(key+'.png'))
    top=[f'info face="{key}" size={cap} bold=0 italic=0 unicode=1 smooth=1 aa=1 padding=0,0,0,0 spacing=0,0',f'common lineHeight={H} base={H} scaleW={x} scaleH={H+4} pages=1 packed=0',f'page id=0 file="{key}.png"',f'chars count={len(chars)}']
    (path/(key+'.fnt')).write_text('\n'.join(top+rows)+'\n')
class Font:
    def __init__(self,fn):
        self.g={}
        sheet=Image.open(fn.with_suffix('.png')).getchannel('R').point([85*((3*i+127)//255) for i in range(256)])
        for line in fn.read_text().splitlines():
            e={k:int(v) for k,v in re.findall(r'([a-zA-Z]+)=(-?\d+)',line)}
            if line.startswith('common '):self.h=e['lineHeight']
            if not line.startswith('char '):continue
            x,y,w,h=[e[k] for k in ('x','y','width','height')]
            c=chr(e['id'])
            cell=Image.new('L',(e['xadvance'],self.h))
            assert e['xoffset']>=0 and e['xoffset']+w<=cell.width and e['yoffset']>=0 and e['yoffset']+h<=cell.height
            cell.paste(sheet.crop((x,y,x+w,y+h)),(e['xoffset'],e['yoffset']))
            self.g[c]=cell
    def width(self,s):return sum(self.g[c].width for c in s)
    def draw(self,im,x,y,s,col):
        xx=x-self.width(s)//2;yy=y-self.h//2
        for j,c in enumerate(s):
            mask=self.g[c]
            color=col if isinstance(col,str) else col[0 if j<2 else (1 if j==2 else 2)]
            im.paste('#'+color,(xx,yy,xx+mask.width,yy+self.h),mask)
            xx+=mask.width
def setup(face,design):
    r=ROOT/face/'resources'
    r.mkdir(exist_ok=True,parents=True)
    for k in {'Rest'}|{z[3] for z in design['fields']}:
        if k=='TimeFace':make_type(r,k,*design['type'])
        elif k=='Rest':make_type(r,k,'DMSans',59,485,49,5)
        elif k=='Calendar':make_type(r,k,'DMSans',15,655,19,2,'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ')
        else:
            for ext in ['.png','.fnt']:shutil.copyfile(ART/(k+ext),r/(k+ext))
    return {k.stem:Font(k) for k in r.glob('*.fnt')}

