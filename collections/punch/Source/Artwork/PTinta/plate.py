"""For Punch. Original illustration in native dial coordinates.
Run with Python 3, CairoSVG and Pillow. No photo or external art is required.
"""
from pathlib import Path
from math import sin,cos,radians
import random,io
import cairosvg
from PIL import Image
R=random.Random(1412)
HERE=Path(__file__).resolve().parent
S=['''<svg xmlns="http://www.w3.org/2000/svg" width="466" height="466" viewBox="0 0 466 466">
<rect width="466" height="466" fill="#FAF1DC"/>
<g stroke-linecap="round" stroke-linejoin="round">''']
emit=S.append
def paint(c):
 return c if c.startswith('url') or c=='none' else '#'+c
def path(d,c,b='none',w=1,o=1,attr=''):
 emit(f'<path d="{d}" fill="{paint(c)}" stroke="{paint(b)}" stroke-width="{w}" opacity="{o}" {attr}/>')
def line(d,c,w=1,o=1,attr=''):path(d,'none',c,w,o,attr)
def el(x,y,a,b,c,s='none',w=1,o=1):
 emit(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{paint(c)}" stroke="{paint(s)}" stroke-width="{w}" opacity="{o}"/>')
def group(t=''):emit(f'<g transform="{t}">')
def end():emit('</g>')
def grad(n,cs,t='linearGradient',attr='x1="0" y1="0" x2=".15" y2="1"'):
 emit(f'<defs><{t} id="{n}" {attr}>')
 for i,c in enumerate(cs.split()):emit(f'<stop offset="{i/(len(cs.split())-1):.2f}" stop-color="#{c}"/>')
 emit(f'</{t}></defs>')
def radial(n,c,x=.34,y=.20,r=.83):grad(n,c,'radialGradient',f'cx="{x}" cy="{y}" r="{r}"')
def tex(n,d,bbox,c,count=200,ang=0,width=1.2,ran=38):
 # Randomly staggered tapered threads that stay inside their own silhouette.
 emit(f'<defs><clipPath id="{n}"><path d="{d}"/></clipPath></defs>')
 emit(f'<g clip-path="url(#{n})">')
 x,y,w,h=bbox
 for k in range(count):
  x0=R.uniform(x,x+w);y0=R.uniform(y,y+h)
  theta=radians(R.uniform(ang-ran,ang+ran));r=R.uniform(.8,5.3);q=width*R.uniform(.5,1.25)
  u=cos(theta);v=sin(theta)
  path(f'M{x0:.2f} {y0:.2f}l{r*u:.2f} {r*v:.2f}q{-.4*r*u-v*q:.2f} {-.4*r*v+u*q:.2f} {-r*u:.2f} {-r*v:.2f}',R.choice(c.split()),o=round(R.uniform(.10,.46),2))
 end()
def fur(x,y,rx,ry,a1,a2,colors,n,dist=4,lean=0):
 for k in range(n):
  theta=radians(R.uniform(a1,a2));u=cos(theta);v=sin(theta);m=R.uniform(0,dist);q=R.uniform(.5,2)
  a=x+u*rx;b=y+v*ry
  path(f'M{a-2*u-q*v:.2f} {b-2*v+q*u:.2f} Q{a+u*q:.2f} {b+v*q:.2f} {a+m*u+lean*v:.2f} {b+m*v-lean*u:.2f} L{a-3*u+q*v:.2f} {b-3*v-q*u:.2f} Z',R.choice(colors.split()),o=.88)
I='171713';P='FAF1DC';K='585549';A='D95B1D';B='8A2E0F'
def brush(x,y,u,v,s,t,w=3,c=I,o=1):
 # squashed split tip draws a handful of thinner strokes at the feathered edge
 d=((t-y)**2+(s-x)**2)**.5
 a=(y-t)/d; b=(s-x)/d
 for k in range(5):
  l=w*(1 if k==0 else R.uniform(-1.2,1.2))
  r=w*(-1 if k==0 else l/w+.1)
  q=0 if k==0 else R.uniform(-.13,.15)
  path(f'M{x-q*(u-x):.1f} {y-q*(v-y):.1f}Q{u+a*l:.1f} {v+b*l:.1f} {s+q*(s-u):.1f} {t+q*(t-v):.1f}Q{u+a*r:.1f} {v+b*r:.1f} {x-q*(u-x):.1f} {y-q*(v-y):.1f}',c,o=o if k==0 else o*.55)
def splash(x,y,w,h,n,c=I):
 for j in range(n):
  a=R.uniform(x-w,x+w);b=R.uniform(y-h,y+h);r=R.uniform(.22,1.9)
  el(round(a,1),round(b,1),round(r,1),round(r*.86,1),c,o=round(R.uniform(.2,.8),2))
# Bamboo frame
for x,y in [(22,208),(37,161),(52,112)]:
 line(f'M{x} {y}l14 -45',K,5,.54)
 line(f'M{x-2} {y-2}l13 -43',I,1.4,.68)
 brush(x-4,y-1,x+3,y-4,x+6,y,3)
brush(40,138,70,99,120,99,2)
for x,y,u,v,s,t,w in [(53,122,55,99,69,77,7),(58,118,74,95,100,89,8),(70,111,77,92,91,82,5),(68,112,96,104,119,115,9),(88,105,115,87,140,93,6),(53,123,66,123,89,141,7),(30,189,49,150,55,138,5),(30,175,29,146,39,116,7),(19,195,12,170,10,132,6)]:
 brush(x,y,u,v,s,t,w,I,R.uniform(.52,1))
splash(152,104,34,17,15)
splash(193,238,16,21,12)
splash(117,350,59,14,25)
# shoulder
radial('fur','978E76 5C584B 322F29 1A1814',.22,.64,.76)
path('M-5 306Q3 238 62 189Q137 212 159 271L188 329Q100 359 19 338Z','url(#fur)')
for i in range(37):
 x=R.uniform(6,74)
 brush(x+30,223,x-5,249,x-19,R.uniform(292,352),R.uniform(2,8),R.choice([I,P,K]),R.uniform(.18,.59))
# crown and ears
path('M52 204C30 155 80 98 132 111C162 111 194 133 192 179Q204 214 160 248Q93 262 52 204Z','url(#fur)')
for i in range(47):
 a=R.uniform(-170,-7); x=121+69*cos(radians(a)); y=175+63*sin(radians(a))
 brush(121+(x-121)*.64,143+(y-143)*.5,x,y,x+R.uniform(-22,15),y-R.uniform(1,18),R.uniform(1,6),R.choice([K,I,I,'8D8572']),R.uniform(.44,1))
radial('wash','FAF1DC EFE5CB CBC1A8 958E7B',.57,.35,.82)
path('M66 181C41 145 11 176 36 207Q51 226 70 211Z','url(#wash)',I,2)
brush(63,180,21,152,32,198,6)
brush(31,194,48,229,66,204,5)
path('M40 195Q32 175 49 178Q62 182 62 202Q56 215 49 199Q60 189 46 186Q40 188 40 195',K)
brush(42,188,49,178,57,196,5)
# cheek wisps
path('M62 175Q54 235 102 248L145 254L127 213Q97 210 88 159Z','url(#wash)')
for i in range(50):
 x=R.uniform(66,111); y=R.uniform(167,211)
 brush(x,y,x-13,y+30,x+R.uniform(-14,29),y+R.uniform(35,67),R.uniform(1,6),R.choice([P,P,K,I]),R.uniform(.4,.93))
brush(65,193,59,228,94,244,6)
brush(99,165,65,171,76,220,7,P)
# compact facial mask with a short projecting muzzle
path('M80 183C80 149 114 133 149 150Q177 130 187 166Q192 189 180 200C195 223 171 249 144 245Q115 244 108 222Q76 215 80 183','url(#wash)')
brush(72,203,72,117,154,146,9)
brush(139,155,178,126,191,166,8)
brush(183,149,200,175,181,200,5)
brush(81,182,78,211,106,228,5)
brush(85,166,111,136,151,157,6,P)
brush(151,158,166,139,182,158,5,P)
# almond eyes
def eye(x,y,s):
 group(f'translate({x} {y}) scale({s} 1)')
 path('M-26 -3Q-12 -23 8 -15Q22 -12 20 1Q11 14 -16 9Z',K,o=.28)
 brush(-23,-4,-8,-26,19,-6,4)
 path('M-18 1Q-3 -19 15 1Q4 17 -15 4Z','100F0C')
 el(1,0,11,9,'100F0C')
 brush(-14,0,0,-14,16,2,4)
 brush(-18,7,-6,16,14,6,3,P)
 el(5,-4,2.7,2.4,'FFFAE9')
 el(9,1,1,1,P)
 brush(-6,3,-3,8,5,5,2,'958674')
 end()
eye(120,177,1)
eye(170,174,.73)
path('M122 226Q114 207 136 199L146 179L155 184L164 196Q189 206 176 229Q151 251 122 226','url(#wash)')
brush(145,178,141,196,132,201,4,K)
brush(155,184,157,198,168,201,5,K,.54)
brush(179,203,194,236,158,240,5)
brush(144,197,153,194,165,197,4,P)
path('M137 204Q142 197 154 200Q166 195 175 202Q177 208 157 214Q143 213 137 204Z',K,o=.63)
path('M141 204Q147 201 154 211Q146 212 141 204M158 211Q164 200 170 203Q168 210 158 211',I)
brush(137,225,154,224,166,224,2.2)
brush(149,230,159,231,169,227,2,P)
splash(132,215,7,4,5,K)
for i in range(26):brush(87,186+i,83,203+i,100+i,221+i*.5,2.6,R.choice([I,K,P]),.68)
for i in range(5):brush(130,214+i*2,114,209+i*3,87,223+i*2,.9,K,.72)
# The toy's worn persimmon pile
radial('orange','FFB45F F88537 DA501C A4340D',.59,.29,.77)
group('rotate(-12 99 285)')
el(43,286,17,18,A,B,2)
el(153,279,17,18,A,B,2)
el(104,338,47,17,'url(#orange)')
el(98,285,62,55,'url(#orange)')
fur(98,285,62,55,0,360,'A84415 DA5414 F6902A E56827',160,8,-6)
brush(39,267,63,220,114,232,5,B)
brush(103,232,144,230,158,263,5,B)
brush(45,261,66,225,130,240,5,'FFCB77')
brush(122,241,153,247,154,272,4,'FFBF5C')
for i in range(72):
 x=R.uniform(65,137);y=R.uniform(239,263)
 brush(x,y+4,x-3,y-3,x+1,y-6,R.uniform(1,3),R.choice([B,A,'FFDE8D']),R.uniform(.16,.87))
for x in [72,111]:
 el(x,282,20,23,'FCD499')
 el(x,282,15,17,B)
 el(x,281,12,14,'321F16')
 el(x+3,277,3.4,3.6,P)
 brush(x-7,288,x,296,x+8,287,2,A)
el(90,310,42,24,'FFDC9F')
brush(49,307,86,269,128,302,3,B)
brush(48,308,51,339,103,332,4,B)
path('M80 301Q89 294 100 301L90 305Z','512D1B')
brush(63,311,88,332,113,311,3.2,'512D1B')
end()
# Small fingers curl over the plush
path('M4 308Q24 294 42 295L57 317Q45 348 20 345Z',I)
for i in range(18):brush(12,342,30+i,335,46+i*.5,301+i,3,R.choice([I,K,P]),.54)
path('M33 294Q29 278 41 274Q45 258 55 264Q61 255 68 263Q71 269 63 283Q59 291 67 299Q70 309 61 309Q54 308 50 305Q34 305 33 294Z','url(#wash)',I,2.2)
brush(55,264,44,277,53,290,3.8)
brush(42,271,34,287,45,296,3)
brush(66,268,54,282,66,297,3)
brush(46,270,47,265,51,266,3,P)
brush(57,270,61,262,65,265,3,P)
# embracing forearm
path('M184 268Q204 288 186 326Q149 365 87 348Q128 337 139 303L154 292Z','url(#fur)')
for i in range(31):
 x=R.uniform(155,193); y=R.uniform(271,302)
 brush(x,y,x+6,337,R.uniform(88,149),R.uniform(339,357),R.uniform(1,6),R.choice([K,I,I,P]),R.uniform(.28,.92))
for i in range(14):brush(164+i,310,172+i,277,155+i,247,3,I,.58)
brush(186,280,227,358,92,351,7)
group('translate(24 30) scale(.88 .91)')
path('M130 321Q142 319 154 310L179 275Q180 259 172 256Q162 250 155 261Q146 253 139 266Q121 261 119 287Q106 300 115 311Z','url(#wash)',I,2.5)
brush(155,260,139,273,137,292,4)
brush(139,265,122,284,124,302,4)
brush(175,267,167,294,142,318,4)
brush(135,271,127,273,125,280,4,P)
brush(155,265,148,268,147,274,4,P)
brush(166,264,156,268,154,275,4,P)
brush(119,290,107,303,124,311,4)
brush(167,258,149,277,149,293,3)
brush(146,264,142,275,140,286,3,K)
brush(129,271,120,288,119,298,2.5,K)
end()
for i in range(11): brush(143+i*2,311-i*2,167,301-i*2,182,277-i*2,3,I,.47)
end()
emit('</svg>')
svg='\n'.join(S)
(HERE/'tinta.svg').write_text(svg,encoding='utf8')
im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=2330,output_height=2330))).convert('RGB').resize((466,466),Image.Resampling.LANCZOS)
assert im.crop((218,0,466,466)).getextrema()==im.crop((0,374,466,466)).getextrema()==((250,250),(241,241),(220,220))
im.save(HERE/'plate.png')
from PIL import ImageDraw
mask=Image.new('L',im.size,0)
ImageDraw.Draw(mask).ellipse((0,0,465,465),fill=255)
Image.composite(im,Image.new('RGB',im.size,0),mask).save(HERE/'circle.png')

