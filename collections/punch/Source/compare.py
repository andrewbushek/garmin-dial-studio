from design import *
from pathlib import Path
import json
def main():
    page=Image.new('RGB',(1650,1510),'#132022');d=ImageDraw.Draw(page)
    cream='#FDEBCF';apricot='#F3B67E';sage='#B9CDC7'
    def txt(x,y,text,px=26,w=500,color=cream,anc='lm'):
        d.text((x,y),text,font=typeface('DMSans',px,w),anchor=anc,fill=color)
    def rule(y):d.line((62,y,1588,y),fill='#425452',width=2)
    txt(62,83,'Un homenaje a Punch',71,670)
    txt(1588,66,'fēnix 9 Pro 51 mm',33,570,apricot,'rm')
    txt(1588,112,'466 × 466 px    /    Static previews',25,480,sage,'rm')
    rule(163)
    titles=[('PAlba','Amanecer','A cheek against soft orange fur'),('PAbrigo','Abrigo','Peeking out from under an arm'),('PLuna','Luna','Two friends by a moonlit lake'),('PTinta','Tinta','Black ink and a splash of persimmon'),('PPaseo','Paseo','A walk among the wildflowers'),('PLuna','Always on','The shared clock and date')]
    for i,(name,title,caption) in enumerate(titles):
        x=299+(i%3)*526;y=212+616*(i//3)
        im=Image.open(OUT/(name+('-AOD0' if i==5 else '-Awake')+'.png')).convert('RGBA')
        assert im.size==(466,466)
        d.ellipse((x-238,y-5,x+237,y+470),outline='#627B77',width=2)
        page.paste(im,(x-233,y),im)
        txt(x,y+515,title,40,645,cream,'mm')
        txt(x,y+559,caption,24,400,sage,'mm')
    rule(1438)
    txt(62,1473,'Five imagined scenes',25,555,apricot)
    txt(1588,1473,'Sample readings',24,450,sage,'rm')
    page.save(ROOT.parent/'Comparison.png')
    for j,case in enumerate(['Wide','Unavailable']):
        sheet=Image.new('RGB',(466*3,932),'#1d3234')
        for i,name in enumerate(D):
            im=Image.open(OUT/(name+'-'+case+'.png'))
            sheet.paste(im,(i%3*466,i//3*466),im)
        sheet.save(ROOT.parent/'Checks'/(case+'.png'))
if __name__=='__main__':main()
