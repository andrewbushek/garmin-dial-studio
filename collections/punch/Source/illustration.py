"""Compile the full-size illustrated plates into indexed display backgrounds."""
from design import ART, Image, svg, label, vo, sunset
from layouts import D
def compose(face):
    a=ART/face
    if face in ['PAlba','PAbrigo']:
        # Source illustrations have an empty field for the dial and are fitted once.
        tile=Image.open(a/'painting.png').convert('RGB').resize((466,466),Image.Resampling.LANCZOS)
        im=Image.new('RGB',(466,466),tile.getpixel((220,454)))
        im.paste(tile,(0,-44 if face=='PAlba' else 0))
    else:
        im=Image.open(a/'plate.png').convert('RGB')
    assert im.size==(466,466)
    def line(d,c,w=1.4):
        return f'<path d="{d}" stroke="#{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
    def diamond(x,y,c):
        return f'<path d="M{x-4} {y}l4 -3 4 3 -4 3z" fill="#{c}"/>'
    def sides(y,c):
        return line(f'M134 {y}h25M307 {y}h25',c)+diamond(165,y,c)+diamond(301,y,c)
    if face=='PTinta':
        label(im,257,334,'STEPS',14,'523F35',660,1)
        label(im,361,334,'MI / WK',14,'523F35',660,1)
        vo(im,287,388,'934522')
        svg(im,sunset(102,388,'934522',.92)+line('M236 285H385M309 299V337M152 361H365','AE8866')+
            f'<path d="M304 285l5 -4 5 4 -5 4z" fill="#AE4124"/>'+
            '<path d="M188 407h9l-7 11h7l-15 13 5 -11h-6Z" fill="#9E3C12"/>')
        return im
    cfg={
        'PAlba':('EBC098',392,130,419,257,'F5AC6F',sides(335,'BC7F4A')),
        'PLuna':('9DBBDD',168,131,192,260,'F4CB88',sides(32,'A3AFC0')),
        'PPaseo':('515C43',364,118,395,256,'A84A2A',sides(33,'A45628')+line('M142 421H322','A6814A')),
        'PAbrigo':('ABCDB7',187,132,211,260,'FFBC73',sides(34,'D7AA70'))}[face]
    c,y,sx,sy,vx,hue,marks=cfg
    for key,x,ty,f,col in D[face]['fields']:
        if key in ['steps','miles','battery']:
            label(im,x,y,dict(steps='STEPS',miles='MI / WK',battery='BATTERY')[key],14,c,650,.95)
    vo(im,vx,sy,c)
    svg(im,sunset(sx,sy,hue,.9 if face not in ['PPaseo'] else 1.0)+marks)
    return im
