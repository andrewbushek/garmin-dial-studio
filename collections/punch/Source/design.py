from typography import *
from layouts import *
from math import sin,cos,pi,radians
from io import BytesIO
import numpy as np
import cairosvg
from PIL import ImageFilter
import random
def label(im,x,y,text,size,col,wt=660,track=1.15,font='DMSans'):
    f=typeface(font,round(size*5),wt)
    m=Image.new('L',(1800,300))
    d=ImageDraw.Draw(m)
    xx=10
    for ch in text:
        d.text((xx,1),ch,fill=255,font=f);xx+=f.getlength(ch)+5*track
    m=m.crop(m.getbbox())
    m=m.resize((round(m.width/5),round(m.height/5)),Image.Resampling.LANCZOS)
    l=x-m.width//2;t=y-m.height//2
    im.paste('#'+col,(l,t,l+m.width,t+m.height),m)
def svg(im,body):
    y='<svg xmlns="http://www.w3.org/2000/svg" width="466" height="466" viewBox="0 0 466 466">'+body+'</svg>'
    z=Image.open(BytesIO(cairosvg.svg2png(bytestring=y.encode(),output_width=1864,output_height=1864))).convert('RGBA').resize(im.size,Image.Resampling.LANCZOS)
    im.paste(z,(0,0),z.getchannel('A'))
def sunset(x,y,col,scale=1.0):
    return f'<path d="M-12 4H12M-8 8H8M-7 1A7 7 0 0 1 7 1M-11 -4L-13 -6M11 -4L13 -6M0 -9V-12" transform="translate({x} {y}) scale({scale})" stroke="#{col}" stroke-width="2.1" stroke-linecap="round" fill="none"/>'
def vo(im,x,y,col):
    label(im,x-4,y,'VO',16,col,640,.25);label(im,x+12,y+5,'2',11,col,680,.2)
def stamp(s):return f'<path d="{s}"/>'
def indexed(im,n=240):
    return im.convert('RGB').quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
def render(face,vals=SAMPLE,phase=None,frame=0):
    cfg=D[face]
    r=ROOT/face/'resources'
    fonts={p.stem:Font(p) for p in r.glob('*.fnt')}
    if phase!=None:
        out=Image.new('RGB',(466,466))
        x=229 if phase%2==0 else 237;y=156 if phase<2 else 257
        fonts['Rest'].draw(out,x,y,vals['time'],cfg['rest'])
        fonts['Calendar'].draw(out,x,y+53,vals['date'],cfg['rest'])
        return out
    out=Image.open(r/'Plate.png').convert('RGB')
    for k,x,y,font,col in cfg['fields']:
        text=vals['time'][:2] if k=='hours' else vals['time'][3:] if k=='minutes' else vals[k]
        fonts[font].draw(out,x,y,text,col)
    return out
def circular(im):
    m=Image.new('L',im.size)
    ImageDraw.Draw(m).ellipse((0,0,465,465),fill=255)
    q=im.convert('RGBA');q.putalpha(m)
    return q
def build(face):
    from projects import create
    cfg=D[face]
    r=ROOT/face/'resources'
    setup(face,cfg)
    from illustration import compose
    bg=compose(face)
    indexed(bg,252).save(r/'Plate.png')
    poster=render(face,SAMPLE)
    icon=poster
    icon.resize((65,65),Image.Resampling.LANCZOS).save(r/'Launcher.png')
    for name,values in [('Awake',SAMPLE),('Wide',STRESS),('Unavailable',EMPTY),('Zero',ZERO)]+[(t.replace(':',''),dict(SAMPLE,time=t)) for t in ['11:11','08:08','23:59']]:
        circular(render(face,values)).save(OUT/(face+'-'+name+'.png'))
    for n in range(4):circular(render(face,SAMPLE,phase=n)).save(OUT/(face+f'-AOD{n}.png'))
    create(face)
if __name__=='__main__':
    import sys
    for f in sys.argv[1:] or D:build(f)

