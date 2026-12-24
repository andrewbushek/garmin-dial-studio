"""A little moonlit company. Self-contained 466 px woodcut artwork.
Run with Python, NumPy, CairoSVG and Pillow. All geometry is native to this plate.
"""
from pathlib import Path
from io import BytesIO
from math import sin,cos,radians
import random
import numpy as np
import cairosvg
from PIL import Image

HERE=Path(__file__).resolve().parent
N=466
S=5
rng=random.Random(9281)
def paint(c):return c if c.startswith("url") or c=="none" else "#"+c
def style(c,s,w,a):
    return f'fill="{paint(c)}" stroke="{paint(s)}" stroke-width="{w}" opacity="{a}" stroke-linejoin="round" stroke-linecap="round"'
def path(d,c,s='none',w=0,a=1):return f'<path d="{d}" {style(c,s,w,a)}/>'
def ink(d,c,w=1,a=1):return path(d,'none',c,w,a)
def oval(x,y,r,v,c,s='none',w=0,a=1):return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{v}" {style(c,s,w,a)}/>'
def circle(x,y,r,c,s='none',w=0,a=1):return oval(x,y,r,r,c,s,w,a)
def group(d,x=0,y=0,r=0,k=1,h=None,a=1):
    if h is None:h=k
    return f'<g transform="translate({x} {y}) rotate({r}) scale({k} {h})" opacity="{a}">{d}</g>'
def ramp(id,stops,axis='x1="0" y1="0" x2="0" y2="1"'):
    return f'<linearGradient id="{id}" {axis}>'+''.join(f'<stop offset="{pct}%" stop-color="#{col}"/>' for pct,col in stops)+'</linearGradient>'
def atmosphere():
    a='<defs>'
    a+=ramp('sky',[(0,'07152B'),(15,'0E2344'),(45,'295385'),(68,'5281A0'),(87,'B0B6B1'),(100,'E8BC87')])
    a+=ramp('moon',[(0,'FFFBE5'),(50,'FFEDB9'),(100,'F8C676')])
    a+=ramp('volcano',[(0,'183558'),(45,'294670'),(100,'7293A0')])
    a+=ramp('lake',[(0,'8FAAB0'),(13,'5A8198'),(53,'345C7B'),(100,'122849')])
    a+='<clipPath id="luna"><circle cx="175" cy="265" r="52"/></clipPath></defs>'
    a+=path('M0 205H466V341H0Z','url(#sky)')
    for i in range(65):
        x,y=rng.uniform(10,450),rng.uniform(208,280)
        if (x-175)**2+(y-265)**2<60**2:continue
        a+=circle(x,y,rng.uniform(.35,1.15),rng.choice(['CCD9DE','FBEAC1','EBD5A9']),a=rng.uniform(.52,1))
    for x,y,r in [(88,236,3),(256,218,2),(372,237,2.6),(233,242,1.5),(322,226,1.55)]:
        a+=group(path('M0 -4Q.6 -.5 3 0Q.6 .4 0 4Q-.6 .5 -3 0Q-.7 -.5 0 -4','FFE7AA'),x,y,0,r/3)
    for r in (59,56,54):
        a+=circle(175,265,r,'FFE6B3',a=.042)
    a+=circle(175,265,52,'url(#moon)','FFF9D5',1)
    a+='<g clip-path="url(#luna)">'
    for x,y,s in [(140,240,8),(199,243,6),(156,228,4),(186,260,4),(216,272,8),(163,271,5)]:
        for _ in range(7):
            a+=oval(x+rng.uniform(-s,s),y+rng.uniform(-s,s),rng.uniform(2,9),rng.uniform(1,5),'DC9E61',a=.06)
    a+=ink('M130 262A45 45 0 0 1 181 218','FFFBDB',1.5,.62)
    a+='</g>'
    # Long curling cloud ribbons like washes of pigment pulled across rice paper.
    a+=path('M7 254H73Q82 247 92 249Q98 242 106 246Q112 240 123 243Q129 244 133 247H150L125 250H111Q107 251 113 253L173 255Q160 258 123 257H91L62 259H32Z','CDD0BF',a=.91)
    a+=path('M30 251L90 250Q100 248 109 249L114 250L106 251L86 253H36Z','7798AA')
    a+=ink('M94 247Q99 242 106 245Q117 237 132 246M110 254H145','FFEABC',.88)
    a+=path('M296 252H333Q345 245 355 249Q364 241 378 247H435L443 251L404 254L420 256H346L367 254H308Z','8CAABA',a=.72)
    a+=ink('M352 250H407M374 258H397','CED9CF',.74,.77)
    return a

def fuji():
    a=path('M83 331Q176 314 216 290Q259 269 283 246L290 246L294 244L299 246L310 246 Q333 274 366 293T451 331Z','url(#volcano)','152A48',1.2)
    a+=path('M83 331Q176 314 216 290Q259 269 283 246L290 246L294 244L299 246L310 246L286 262L269 281L260 296L230 312L211 326Z','8097AC')
    a+=path('M145 328L233 293L214 296L264 272L234 296L258 283L232 310L194 326Z','405E83')
    a+=path('M197 311L234 292L222 302L246 296L213 316Z','A5B5BB')
    a+=path('M225 329L265 294L255 300L283 268L276 286L285 275L283 291L265 314Z','617D9A')
    a+=path('M295 261L288 278L290 289L280 304L300 286L302 278L329 313L312 274L316 275L334 296L370 313L335 285L305 257Z','162E55')
    a+=path('M133 318Q181 306 216 290Q259 269 283 246L290 246L294 244L299 246L310 246Q330 271 361 290L342 283L326 273L330 282L318 270L313 262L314 271L307 262L304 270L299 259L294 270L293 265L286 282L288 263L272 285L278 266L257 291L267 271L244 288L233 291L208 305L223 293L197 305Z','D7E0DB')
    a+=path('M201 302L235 282L265 261L283 246L290 246L294 244L299 246L310 246L295 249L292 253L280 254L264 267L246 279L248 274Z','FFF1C7')
    a+=path('M310 246L321 259L319 261L335 274L328 271L333 278L315 261L311 258L313 266L308 258L303 260L302 253L294 257L300 249Z','6F8EAB')
    a+=path('M263 272L285 251L275 263L267 267Z M279 269L292 254L285 267L282 264Z M310 271L319 288L314 283Z M337 283L366 299L358 298Z','314D75')
    a+=ink('M236 313L253 299L265 284M238 308L249 298M273 316L291 295L296 283M318 286L325 296L336 303M304 278L305 287M252 321L264 311M198 320L228 306M275 300L279 291','A5C0C8',.85)
    a+=path('M24 288L108 284Q122 277 139 280Q158 269 176 278L223 279L201 282H153Q145 284 155 285L250 287L195 290H93Z','FED59E',a=.89)
    a+=path('M45 289L111 282L164 282L131 285L196 287L172 292L82 294Z','8EA2AD',a=.8)
    a+=ink('M116 294H189 M227 290H257M216 288H248M79 286H129M169 283H191','FFE5B5',.9)
    a+=path('M286 298L324 296L318 294L359 293L372 291L418 291L395 295H362L337 297L392 299L361 300H291Z','D9CEC0',a=.9)
    a+=ink('M256 303H320M281 306H308M323 303H373','DFCEB5',1,.83)
    return a

def hills():
    a=''
    for idx,(base,high,col) in enumerate([(329,42,'537591'),(335,37,'2F526F'),(339,31,'152F4B')]):
        pts=[]
        for x in range(-10,480,6):
            f=(abs(x-(233+idx*12))/230)**1.5
            y=base-high*(f+.08)-sin(x*.047+idx*7.2)*6+rng.uniform(-2,2)+(12 if 130<x<245 else 0)
            pts.append((x,y))
        a+=path('M'+'L'.join(f'{x},{y:.2f}' for x,y in pts)+'V354H0Z',col)
        if idx==2:
            for (x,y),(x2,y2) in zip(pts,pts[1:]):
                if not 95<x<348:
                    for t in (0,.5,.9):
                        xx=x+(x2-x)*t
                        yy=y+(y2-y)*t
                        hh=rng.uniform(3,13)
                        a+=path(f'M{xx-3} {yy+1}l3 -{hh}l3 {hh}Z',col)
    a+=path('M0 331H466V466H0Z','url(#lake)')
    a+=path('M0 323L135 329L207 332L105 333L0 344ZM466 324L394 328L313 330L263 333L339 335L466 333Z','18334A')
    for i in range(130):
        x=rng.randrange(25,418);y=rng.uniform(332,412)
        length=rng.uniform(4,42)
        a+=path(f'M{x} {y}l{length} -.38l{-length*.64} 1.2Z',rng.choice(['C1CFCE','203964','BDD9DE']),a=rng.uniform(.15,.65))
    for i in range(46):
        y=332+rng.random()**1.6*69
        x=rng.gauss(168,7+(y-332)/6)
        a+=ink(f'M{x} {y}h{rng.uniform(2,16)}',rng.choice(['F2CE83','FFE6B9','CCA569']),rng.uniform(.5,1.9),rng.uniform(.51,.94))
    a+=ink('M125 332H191 M142 334H180 M162 339H187','FFF2CC',1.25)
    return a

def pine(x,y,s,mirror=1):
    a=path('M-4 3C-8 -19 18 -26 13 -47C12 -57 30 -61 34 -68L36 -66C33 -57 16 -56 19 -45C27 -28 2 -13 8 0Z','07172C')
    a+=ink('M0 -4Q0 -16 14 -30Q20 -38 16 -45Q14 -56 27 -61','865949',1.65)
    for bx,by,ex,ey,size in [(8,-24,57,-39,25),(13,-31,-16,-54,30),(16,-45,49,-55,21),(20,-54,4,-63,22),(27,-61,34,-78,34),(2,-9,30,-21,16)]:
        a+=ink(f'M{bx} {by} Q{ex} {by} {ex} {ey}M{ex-10} {ey-1}L{ex} {ey+6}L{ex+9} {ey-1}','07172C',3)
        a+=ink(f'M{bx} {by-1} Q{ex-3} {by-2} {ex} {ey}','BB8254',.9)
        for j in range(-2,3):
            u=ex+j*size*.35;v=ey+abs(j)*2+rng.uniform(-3,1)
            r=size*.33
            a+=oval(u,v,r,r*.58,'081B30')
            for h in range(12):
                l=rng.uniform(r*.53,r*1.2);q=radians(h*15)
                dx=cos(q)*l;dy=sin(q)*l*.85
                a+=path(f'M{u-2} {v}L{u+dx} {v-dy}L{u+2} {v}Z','081B30')
            a+=path(f'M{u-r} {v}q{r} {-r} {r*1.7} {-r*.58}l{-r*.7} .4l1 -1Z','2D5558')
            a+=ink(f'M{u-r*.65} {v-r*.33}l{r*.5} {-r*.24}','AE9F72',.79)
    return group(a,x,y,0,s*mirror,s)

def rocks():
    a=path('M0 360L81 359L122 384L165 392L192 390L259 387L299 396L333 388L393 379L435 371L466 372V466H0Z','081729')
    a+=path('M61 404L98 386L134 397L162 388L193 389L211 397L250 392L290 392L322 407L291 413L290 424L252 427L242 432L205 430L189 446L153 419Z','243451','070F25',1.6)
    a+=path('M103 400L162 388L193 389L211 397L251 392H290L322 407L291 409L266 404L243 409L195 405L178 399L153 401Z','A57959','111F35',1.2)
    a+=path('M155 391L195 390L207 397L190 399L213 403L179 400L167 396L143 397Z M251 392H290L312 403L285 396L273 397L300 404L258 399Z','F3C78A')
    a+=path('M124 404L166 401L147 408L153 417L175 408L167 422L177 433L146 429Z M200 405L240 410L227 420L208 419L200 434L201 416Z M253 412L293 411L273 417L260 419L258 426L240 431Z','4C5264')
    a+=ink('M142 405L169 401L185 405L170 409L167 423M233 424L254 409L275 409L268 415 M183 412L194 407L200 416M144 411L156 409','080F21',1.55)
    a+=ink('M170 403L158 405M162 408L151 419M183 406L171 416M211 410L218 410L207 418 M264 412L253 418 M207 412L202 420','D4A677',1.18)
    for x,y,k in [(88,399,.85),(118,397,1.15),(139,414,.86),(159,431,.84),(339,412,1),(312,432,.98),(360,391,1.05),(387,366,.71),(105,373,.62),(324,384,.55)]:
        s=''
        for j in range(17):
            u,v=rng.uniform(-24,24),rng.uniform(-33,-6)
            s+=path(f'M0 2 Q{u*.26} {v*1.14} {u} {v}Q{u*.41} {v*.93} 2 3Z',rng.choice(['6F403B','B16A43','E1A057','233249','345150']))
        a+=group(s,x,y,0,k)
    return a

def doll():
    # Soft, russet, stuffed orangutan with visible seams and long articulated arms.
    dark='431E20'
    a=oval(270,397,40,6,'09101E',a=.68)
    a+=path('M270 380C284 376 298 387 299 401Q300 414 291 414Q282 416 281 402L270 396Z','BD5120',dark,2)
    a+=oval(290,409,8.3,9.5,'F0AA60',dark,1.8)
    a+=path('M283 409Q290 414 296 405Q300 414 292 418Q285 420 283 409Z','B8683B')
    a+=ink('M287 405Q292 408 295 404M285 410L289 413',dark,1)
    a+=path('M245 359Q226 364 225 378L224 397Q228 406 234 397L239 380L256 367Z','CD5221',dark,2)
    a+=path('M267 361Q284 358 294 371Q310 381 316 384Q325 390 319 398Q314 404 304 398L280 389L263 373Z','E45B1A',dark,2.1)
    a+=path('M287 368Q308 383 317 385Q323 389 319 393Q315 387 303 384L290 378Z','FFAF53')
    a+=path('M284 377Q294 390 310 393L309 400L281 390Z','9C3921')
    a+=path('M317 386Q329 386 329 395Q331 401 324 403Q316 404 312 396Z','F8B369',dark,1.8)
    a+=ink('M323 399L327 396M320 397L324 394M307 381L302 391',dark,1)
    a+=path('M245 361Q257 354 271 362C284 369 288 389 280 395C268 404 234 401 234 391Q231 368 245 361Z','D9561D',dark,2.3)
    a+=path('M245 362Q257 376 254 385Q275 389 283 380Q285 394 276 398Q255 404 235 396L234 374Z','A83B23')
    a+=path('M263 365Q275 367 281 386Q272 377 265 381L254 377Z','F27A27')
    a+=ink('M267 368Q275 384 271 397','643024',1.2)
    a+=ink('M268 374l4 -2M270 380l4 -1M270 386h4M269 392l4 1','F29543',.93)
    for x,y,r in [(237,345,9),(282,341,9.5)]:
        a+=circle(x,y,r,'E66B27',dark,2)
        a+=circle(x-.2,y+.1,r*.62,'FFBB72','8D3C20',1.35)
        a+=ink(f'M{x-2} {y+3}q7 0 4 -6q-4 -3 -4 .5','AA4D2D',1.3)
    a+=path('M238 353C229 335 242 321 252 321L250 318L256 320L260 316L263 320C275 320 286 332 282 347Q280 362 266 367Q242 368 238 353Z','E57021',dark,2.2)
    a+=path('M237 343Q234 328 252 321L251 318L257 322L260 317L262 321Q274 320 279 333Q272 326 265 327L268 330L258 326Q246 327 237 343Z','FFBE5F')
    a+=path('M240 350Q256 365 271 351L270 355L277 350L275 355L282 342Q282 362 266 367Q253 371 243 360Z','B64620')
    a+=ink('M258 321Q250 348 266 365','863521',1.13)
    a+=ink('M258 322Q252 348 267 364','F6A34A',.73)
    a+=ink('M252 327l7 1M252 335l6 -1M253 342l6 -1M255 349l6 -2M258 356l6 -3M261 361l6 -3','783D27',.95)
    a+=ink('M245 334l4 -5 M243 341l3 -5M260 327l4 1 M270 333l4 4M244 347l3 2M277 341l-1 4','FFD086',1)
    return a

def monkey():
    # Silver-brown Japanese macaque. The right arm rests across the toy's shoulders.
    d='201926'
    a=oval(211,398,46,7,'171426',a=.8)
    a+=path('M190 352Q173 355 168 377L164 387Q155 388 158 394Q167 400 178 392L193 374Z','967058',d,2)
    a+=path('M190 353Q173 355 168 376L165 386L171 381L172 385L178 368Z','E6BF8B')
    a+=ink('M159 393Q163 391 167 393M163 395L169 393M165 389L172 390',d,1.3)
    a+=path('M193 342Q177 356 179 368L171 381Q168 397 188 399L225 402Q246 403 245 389Q244 379 238 373L235 355L218 340Z','9D795F',d,2.3)
    a+=path('M175 388Q176 376 188 370L189 374L193 368L198 374L201 362L210 373L209 356L225 369L223 362L233 366Q221 344 198 343Q173 350 179 370L173 383Z','D2AA7C')
    a+=path('M175 394Q184 392 188 387L194 390L197 383Q216 396 228 384L222 377L236 383L237 370Q258 396 232 401L194 401Z','685047')
    a+=path('M192 389Q176 396 167 400L156 396Q154 403 162 406Q173 414 191 401L199 397Z','96735E',d,2)
    a+=ink('M160 398Q165 407 178 401L191 394','C7A277',2.1)
    a+=path('M221 357Q230 352 243 360Q257 368 272 361Q282 361 285 368Q289 375 280 379Q275 378 271 375Q245 384 226 370Z','A17B60',d,2)
    a+=path('M228 354Q239 357 248 362Q258 365 272 360L277 362L268 367L271 364L260 370L259 367L247 370L245 365L242 368L231 364Z','E1B888')
    a+=path('M274 362Q288 360 289 371L286 377L279 380L271 376L273 373L269 372Z','725044',d,1.25)
    a+=ink('M275 370L279 374L280 378 M279 368L283 372L284 377 M283 367L287 371L287 375',d,1.3)
    a+=ink('M275 364L280 365L285 369 M231 367L235 370 M246 369L252 372 M262 371L268 370','E4BA87',1)
    # Large ear folds and soft radiating tufts around the nape.
    for x,y,r in [(182,329,10.2),(234,332,8.6)]:
        a+=circle(x,y,r,'D99874',d,1.9)
        a+=circle(x+.4,y+.7,r*.65,'864F47')
        a+=ink(f'M{x-1} {y+4}C{x-8} {y-2} {x+1} {y-9} {x+3} {y-3}Q{x+4} {y} {x+.5} {y}','FFBD8B',1.7)
    a+=path('M180 330Q177 316 189 308L186 307L199 304L196 302Q205 300 210 303L218 302L215 305Q237 306 237 326L235 333L237 338L233 336Q234 347 224 351L226 354L216 355L218 359L206 357L198 359L200 356L186 351L189 350Q179 345 180 336L176 337Z','B89772',d,2.25)
    a+=path('M180 333Q175 317 190 308L187 307L197 305L196 302L209 304L218 302L215 305L225 309L230 315L217 310L220 313L208 309L212 313L199 310L200 313L191 316L192 319L184 324L185 328Z','F6D4A0')
    a+=path('M181 333L189 339L188 334L202 341L199 336L214 341L212 335L223 338L220 335L229 332L234 323L236 337L232 335Q234 342 224 350L226 353L215 354L217 357L205 355L199 358L201 354L186 350L190 349Q184 346 181 333Z','8C6B56')
    a+=path('M188 341L198 347L197 344L205 349L203 345L219 349L217 346L229 340L225 348L216 353L220 354L207 354L201 356L202 353L191 350L194 349Z','604943')
    for j in range(110):
        t=rng.uniform(-3.14,3.14);r=rng.uniform(.18,.91)
        x=207+25*r*cos(t);y=329+22*r*sin(t)
        dx=cos(t)*rng.uniform(2,5);dy=sin(t)*rng.uniform(2,4)
        col=rng.choice(['866650','A77B58','FBDAAA','D99F6F']) if y<337 else rng.choice(['775041','CE9568','AB7C5B'])
        a+=path(f'M{x} {y}q{dx*.65-1:.2f} {dy*.7:.2f} {dx:.2f} {dy:.2f}L{x+1.4:.2f} {y-.25:.2f}Z',col,a=.85)
    for j in range(23):
        x,y=rng.uniform(185,223),rng.uniform(359,385)
        a+=ink(f'M{x:.2f} {y:.2f}l{rng.uniform(-2,3):.1f} {rng.uniform(2,6):.1f}',rng.choice(['5E4842','FFDBA6','785142']),.9,.74)
    return a

def build():
    rng.seed(9281)
    v=atmosphere()+fuji()+hills()
    v+=pine(51,363,1.21)+pine(416,377,.91,-1)+pine(84,375,.61)+pine(366,385,.5,-1)
    v+=rocks()+doll()+monkey()
    raw=cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 466 466" width="466" height="466">'+v+'</svg>').encode(),output_width=N*S,output_height=N*S)
    out=Image.new('RGB',(466,466),'#07152B')
    layer=Image.open(BytesIO(raw)).convert('RGBA').resize(out.size,Image.Resampling.LANCZOS)
    out.paste(layer,(0,0),layer)
    im=np.array(out,dtype='float32')
    # Warm paper tooth, printed grain and fine irregular striations.
    g=np.random.default_rng(2301)
    paper=g.normal(0,1,(466,466))
    paper+=.29*np.roll(paper,1,1)+.18*np.roll(paper,2,1)+.17*g.normal(0,1,(466,1))
    im+=paper[:,:,None]*np.clip(im[:,:,1:2]/25,.7,3.8)
    im[:205,:]=[7,21,43]
    return Image.fromarray(np.uint8(np.clip(np.rint(im),0,255)))

if __name__=='__main__':
    build().save(HERE/'plate.png')

