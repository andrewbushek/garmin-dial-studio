"""The little traveler. Original round-screen illustration, 466 px.
Python 3, CairoSVG and Pillow. Run plate.py to draw plate.png. Add
--proof for the circle and --svg for an editable vector export.
"""
from random import Random
from math import sin, cos, radians
from pathlib import Path
import sys, io
from PIL import Image
import cairosvg
R=Path(__file__).resolve().parent
cream='F9EDD3'
ink='402622'
bark='593833'
ember='BA4C21'
amber='E99639'
jade='315B4C'
jade2='688660'
moss='A0AB5A'
mist='C9D4BC'
def make():
    rng=Random(1953)
    o=[]
    w=o.append
    def fill(c):return 'none' if not c else '#'+c
    def style(c,s,d):return f'fill="{fill(c)}" stroke="{fill(s)}" stroke-width="{d}"'
    def p(a,c=None,s=None,d=1):w(f'<path d="{a}" {style(c,s,d)}/>')
    def l(a,c,d=1):p(a,None,c,d)
    def e(x,y,a,b,c,s=None,d=1):w(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" {style(c,s,d)}/>')
    def g(x,y,t=0,scale=1):w(f'<g transform="translate({x} {y}) rotate({t}) scale({scale})">')
    def end():w('</g>')
    def sprig(x,y,t,h,col):
        g(x,y,t,h)
        p('M0 0Q-5 -7 0 -13Q4 -8 0 0',col)
        end()
    # The high country. Interrupted print edges leave the upper field open.
    p('M-5 182Q12 158 62 152L44 150H119Q143 140 171 145L155 141H223L204 143Q258 145 278 152L338 149L326 153H411L395 156L470 168V272H-5Z','ABCBC6')
    p('M-2 186L31 178L107 183L98 188L155 183L235 172L349 180L468 160V250H0Z','CDD9C1')
    e(209,162,29.5,29.5,'DC4831')
    def cloud(x,y,scale):
        g(x,y,0,scale)
        p('M-76 5H-51Q-49 -2 -37 -2Q-36 -13 -24 -12Q-18 -26 -2 -24Q12 -23 15 -11Q30 -14 36 -4Q48 -4 53 4H74L67 6H-76Z','FFF6DF')
        p('M-57 5Q-41 5 -36 -1Q-23 0 -22 -9Q-11 -9 -7 -15Q-4 -8 7 -9Q9 -3 20 -3L24 0H35L39 3H62L65 6H-57Z','F6DFB6')
        l('M-50 10H18M27 10H40M-14 13H14','FFF6DF',1.4)
        end()
    for a in [(43,184,1.31),(129,157,.8),(242,174,.61),(386,169,1.13),(437,183,.88)]:cloud(*a)
    # Snow remnants and engraved ribs on the volcanic cone.
    g(-40,0)
    p('M3 230Q79 213 116 184L141 160L154 162Q177 195 246 214L268 236Z','608E89')
    p('M55 220L121 188L144 162L134 181L141 178L112 201L141 188L157 207L190 210L168 190L244 220Z','82A69B')
    p('M100 197L118 182L140 159L146 161L154 160Q162 174 183 189L159 180L167 190L151 174L153 181L147 171L138 183L140 174L124 190L128 181Z','FFF6DF')
    l('M107 199L124 188M164 184L180 197M148 175L151 184M157 188L176 199M145 173L141 183','FAEAC5',1)
    end()
    for i in range(3):
        y=198+i*19
        a=f'M-5 264L-5 {y} '
        for k in range(24):
            a+=f'l5 -3l5 2l4 -4l6 {rng.randint(-7,10)+4}'
        p(a+'L482 279H-5Z',['80AA98','608E7B','436E60'][i])
    p('M-4 217Q85 230 154 234Q259 222 330 225Q402 196 471 207V263H-4Z','86B0A1')
    for i in range(67):
        x=rng.uniform(17,449); y=rng.uniform(220,251)
        l(f'M{x} {y}h{rng.randint(3,33)}',rng.choice(['E0DEAE','BBD2B3','659587']),rng.uniform(.45,1.44))
    for side in [0,1]:
        w('<g transform="translate(466 0) scale(-1 1)">' if side else '<g>')
        p('M0 186Q29 193 53 211L66 214L91 229L126 245L13 254H0Z','406E5B')
        for i in range(14):
            x=i*7;h=rng.randint(13,30);y=191+x*.49
            col=rng.choice(['315949','386856','50775C'])
            g(x,y,0,h/22)
            p('M-8 7L-3 0L-7 1L-3 -6L-5 -6L0 -18L5 -5L3 -7L7 0L4 -1L9 9Z',col)
            end()
        end()
    p('M-5 224Q46 227 72 244Q115 241 162 255Q253 245 353 248Q419 213 470 223V298L391 291L403 299L336 296L304 301L182 296L198 305L80 291L96 299L24 285L0 292Z','7D9650')
    p('M14 279L25 263L109 260L180 256L286 268L412 250L449 266L411 283L429 284L362 290L400 295L292 298L352 302L259 307L283 309L188 305L221 302L88 302L121 298L39 286L61 286Z','C1BC65')
    p('M66 285Q184 257 385 271L401 278L367 287L380 289L294 294L311 299L163 297L185 294L84 291Z','E5BC71')
    for i in range(106):
        x=rng.uniform(35,427);y=rng.uniform(257,291)+6*sin(x/140)
        e(x,y,rng.uniform(.6,4),rng.uniform(.3,1.1),rng.choice(['C48A45','E9CB83','FFF1AD','839044']))
    p('M83 283Q98 279 137 280L126 275L192 276L205 278L240 283L197 286L210 289L136 288L154 286ZM212 283L268 278L307 281L334 280L352 285L311 287L272 284L231 287Z','93733A')
    # Framing pines.
    def pine(x,y,scale):
        g(x,y,0,scale)
        p('M-14 35L11 17L38 14L56 0L69 -1L58 5L39 20L14 22L-6 42Z',bark)
        l('M3 27L27 19L46 17L60 20M24 19L31 -4M43 11L58 10L80 2',bark,2.7)
        for a,b,k in [(7,10,1.1),(27,2,.86),(52,0,.74),(66,20,.76),(75,3,.66),(7,27,.64)]:
            g(a,b,0,k)
            p('M-28 0Q-26 -9 -18 -8Q-12 -16 -4 -12Q9 -19 19 -8Q27 -8 29 -1Q21 3 8 1Q-14 6 -28 0',jade)
            p('M-22 -5Q-12 -13 -7 -11Q6 -19 19 -9L11 -8L8 -4L3 -7L0 -5L-7 -8Z',jade2)
            l('M-14 -7L-11 -3M-10 -8L-9 -4M6 -10L7 -7M10 -11L10 -8M13 -11L12 -8','BDCA79',1)
            end()
        end()
    pine(-2,159,1.07)
    w('<g transform="translate(466 0) scale(-1 1)">');pine(-4,154,.93);end()
    # Soft toy. Long trailing limbs, saddle stitches and a loop of red yarn.
    rust='9D3C21';orange='E85B1F';sun='FF8A30';flax='F9C177'
    p('M172 235C191 229 192 219 205 221C216 224 218 234 241 226L245 239C216 250 212 236 201 239L184 257Z',orange,ink,2.3)
    p('M179 244Q190 222 207 224Q226 235 238 229L236 233L223 234L207 230L193 234Z',sun)
    p('M226 227Q233 219 243 222Q253 225 247 238Q241 246 228 242Q222 239 226 227Z',flax,ink,2)
    l('M227 237L230 241M227 232L230 233M214 228L213 231M219 230L218 233','FFD78F',1.45)
    p('M135 252Q107 254 96 246Q78 237 77 253C78 262 97 275 137 270Z',orange,ink,2.3)
    p('M76 245Q69 236 82 232Q94 229 100 244Q101 255 91 258C83 258 81 253 76 245',flax,ink,2.1)
    l('M80 244L75 239M85 241L82 234M91 240L88 234','AF622E',1.36)
    p('M158 225Q134 217 115 238Q102 245 110 262Q120 276 151 271Q176 271 185 249Z',orange,ink,2.3)
    p('M127 237Q146 224 155 251L164 266Q146 273 125 268Q112 254 127 237',flax,rust,1.3)
    p('M139 255Q128 275 101 268Q92 266 87 275C88 290 126 291 143 281Q157 272 152 260',orange,ink,2.5)
    p('M150 262Q152 290 104 286L110 280Q136 281 150 262',rust)
    p('M90 266Q82 254 74 261Q65 267 73 278Q88 291 99 282Q109 268 90 266',flax,ink,2.1)
    l('M71 270L79 270M74 265L81 266M80 261L84 264','AC5D32',1.5)
    g(163,239)
    w('<g transform="scale(.65 1) translate(-163 -239)">')
    p('M172 237C181 244 179 260 200 261Q216 263 220 268L212 281Q161 281 155 247',orange,ink,2.4)
    p('M163 250Q175 271 198 273L208 276L207 279Q163 276 160 248',rust)
    p('M211 264Q218 260 224 263L234 270Q239 275 234 278Q230 286 215 283Q207 283 207 275Z',flax,ink,2)
    l('M225 275L234 278M223 279L229 282','AD6638',1.5)
    l('M185 262L183 265M190 265L189 268M195 266L194 269M200 268L199 271M205 269L204 272M115 273L115 277M121 273L121 277M126 272L127 276','FFB054',1.5)
    end();end()
    # Tangerine mane.
    g(156,211,-21)
    for x in [-36,37]:
        e(x,3,10,13,orange,ink,2)
        e(x,3,6.4,9,flax,rust,1.4)
    p('M-36 -8Q-39 -30 -15 -35L-18 -38L-8 -36Q-6 -43 3 -43L0 -39Q10 -42 12 -38L9 -36Q34 -32 36 -10Q43 -1 39 15L42 14Q38 31 28 32L29 36L20 35Q4 47 -16 37L-23 38L-22 34Q-34 34 -40 20L-36 20Q-45 8 -36 -8',orange,ink,2.55)
    p('M-33 -10Q-31 -31 -10 -32L-6 -29Q2 -37 18 -30L23 -24L17 -26L20 -20Q6 -28 -3 -23Q-10 -27 -25 -16L-26 -23Z',sun)
    p('M-36 12Q-29 23 -18 25L-22 22Q0 29 17 21L15 25Q30 20 36 11Q33 27 20 30L24 32L14 32Q-7 45 -23 30L-26 32L-25 28Z',rust)
    p('M-23 6C-35 -15 -14 -26 2 -15C18 -28 34 -11 25 5Q35 12 28 24Q18 34 0 33Q-25 33 -28 20Q-31 11 -23 6',flax,'772E20',1.85)
    for x in [-12,15]:
        e(x,-3,4.35,5,ink)
        e(x-1,-5,1.45,1.4,'FFFFE5')
    e(2,16,20.5,14,'FFDB9D','CB7D44',1.3)
    p('M-5 8Q1 3 9 8Q8 13 4 11L2 10L0 12Q-4 13 -5 8Z',ink)
    l('M-8 17Q3 27 13 16',ink,2.1)
    l('M-33 1L-32 -4M-30 5L-29 1M33 1L32 6M26 24L30 21M-16 -26L-12 -29M-6 -28L0 -31M6 -30L11 -28','FCA557',1.6)
    end()
    # Punch's gait. The planted forepaw, tucked knee and the hand holding his plush.
    fur='A85F2D';shadow='713820';honey='DE9143';gold='F4B754';peach='F6B07D'
    p('M253 222Q237 217 242 207C247 200 258 207 262 214',fur,ink,2.3)
    p('M274 227Q251 231 260 251Q264 263 274 265L262 271Q258 281 265 285H299Q306 283 299 278L286 274L293 256L307 243Z',shadow,ink,2.6)
    p('M272 282Q285 271 299 278L302 283Z',peach,ink,1.65)
    l('M294 279L297 283M290 279L292 284',shadow,1.3)
    p('M299 207Q325 216 328 237L330 236L330 246L352 269Q366 271 364 280L340 281L308 256L296 233Z',fur,ink,2.6)
    p('M315 224L323 244L320 242L326 253L346 269L343 274L311 252Z',shadow)
    p('M348 265Q354 267 357 266L356 270Q365 270 368 277L366 282H343Q339 276 348 265',peach,ink,2.2)
    l('M360 275Q365 276 364 281M356 277L359 281M352 278L354 282',ink,1.25)
    p('M295 185Q273 183 256 201L256 197L249 209L248 205Q240 220 248 235Q262 253 278 248L277 251L286 249L284 253Q309 250 314 228L314 201Z',honey,ink,2.55)
    p('M269 201Q254 216 259 235L265 229L286 236L303 226L292 220L286 196Z',shadow)
    p('M288 207Q315 208 311 230L306 226Q303 246 283 248L287 243L277 245L273 238L290 216Z','F7C67B')
    p('M267 219C255 210 240 222 239 237L236 235Q235 241 239 249L219 267C217 279 239 286 246 279Q251 274 235 271L258 258Q277 253 276 237',honey,ink,2.7)
    p('M264 226L270 238L268 235L262 250L267 246Q259 257 234 269L223 267L250 245L249 250Q260 242 264 226',fur)
    p('M240 234Q243 218 257 221L254 224L260 224L250 227L246 238L246 233Z',gold)
    p('M219 265L227 262Q232 268 235 269Q239 273 245 273Q253 278 246 282L229 282L217 274Z',peach,ink,2.25)
    l('M240 277Q244 277 244 282M236 278L239 282M233 278L234 282',ink,1.2)
    p('M291 197Q273 183 260 202L249 215L248 210L243 222Q240 236 251 236Q261 237 268 223L268 227L276 219L275 224L294 214',honey,ink,2.55)
    p('M287 208L281 212L281 208L268 215L268 211L248 228L258 233L266 219L268 222L276 216L275 220L294 214',fur)
    p('M246 218Q238 217 238 224L233 227L233 235Q235 241 241 236Q246 238 248 233Q255 231 251 224Z',peach,ink,1.95)
    l('M240 236L239 230M246 234L244 228M236 227L241 225',shadow,1.5)
    # Plush cheek, hair cap and a short projecting muzzle.
    p('M273 166Q272 145 291 141L287 139L299 139L296 135L305 138L311 133L312 137Q330 133 341 152L346 151L345 158Q353 170 345 185L347 192Q343 213 323 219L323 223L313 221L314 224Q296 222 287 210L285 214L280 205L278 208L274 199L272 200L272 184Z',honey,ink,2.7)
    p('M277 165Q280 144 305 142L301 146L311 142L307 146Q324 143 337 155L321 152L324 155L313 153L310 158L295 160L297 155L284 166Z',gold)
    p('M284 177Q285 153 315 151L312 154Q332 150 343 161L344 190L329 201L320 215L317 210L312 215Q294 210 289 199L288 202L281 191L280 194Z',shadow)
    p('M294 178Q285 193 298 204L295 204Q301 214 315 217L314 213L320 217Q336 214 340 205L323 194Z','F4C878')
    p('M286 173Q279 159 269 164C256 167 261 190 273 193Q283 195 286 185',honey,ink,2.3)
    p('M280 175C278 163 265 165 266 175Q268 190 277 188Q282 186 279 180Q274 176 277 174Z','EF9A6B',shadow,1.65)
    l('M274 182Q269 177 273 173',shadow,2.15)
    p('M304 192C296 188 292 176 299 166Q312 151 325 165Q341 152 346 168L347 177L354 185L353 191Q360 197 349 206Q337 217 317 206Q309 204 304 192Z',peach,ink,2.05)
    p('M304 180Q307 195 323 193L321 198L324 206Q309 203 304 192L300 192L294 182Z','E9825C')
    p('M320 189Q337 179 351 185Q348 189 353 194Q351 209 332 207C316 206 314 194 320 189','FFD397')
    p('M300 170Q306 160 320 169L317 171Q310 167 300 172M332 168Q340 162 344 169L344 171Q338 167 332 170','82442D')
    for x,y,k in [(315,177,1),(340,176,.75)]:
        e(x,y+.7,6.4*k,7.5*k,'D07245')
        e(x,y,5.9*k,6.35*k,'311A1A')
        e(x+1.2,y-2.5,2*k,1.86*k,'FFF7DA')
        e(x-1.6,y+2.9,k,.6*k,'CD8546')
    p('M332 187Q336 182 342 184Q349 181 354 185Q352 192 344 192Q336 192 332 187','BE6650')
    e(339,187.8,2.7,1.7,ink);e(349,187,2,1.6,ink)
    l('M327 196Q339 201 351 196',ink,1.9)
    l('M285 153L294 147M289 155L298 149M300 149L302 147M322 144L329 148M285 193L291 199M284 197L288 202M298 209L305 213M282 203L285 208M253 216L261 205M257 215L262 210M276 192L280 198M248 244L250 238M253 239L254 234M324 243L322 237M329 252L338 262','F8CD72',1.6)
    # Carved wisps on the nape and eye sockets.
    l('M306 184Q312 190 318 186M337 182Q339 185 341 185','BD704B',1.35)
    p('M309 188Q302 188 302 182L298 183L303 190L301 190L309 196L307 193L314 194Z','ED8D66')
    l('M291 181L297 188M289 185L292 189M298 195L305 202M296 192L301 197M305 201L311 207M308 200L310 203M319 209L326 211','FFE09B',1.55)
    l('M294 150L299 146M317 141L322 142M288 159L298 152M293 158L296 156M308 149L311 148M320 147L326 150M334 155L339 159M289 172L292 166M289 177L292 172M306 155L313 153M285 204L288 207M263 213L268 206M260 208L264 203M277 230L279 234M281 238L286 228M287 237L291 231','BA6D31',1.2)
    l('M291 236L300 224M290 231L294 225M283 243L288 240M283 232L285 229M266 243L270 236M320 236L318 231M336 259L342 265M261 221L268 216M271 208L275 204','FAD485',1.3)
    # Wildflower banks.
    def flower(x,y,t,k,c):
        g(x,y,t,k)
        l('M0 24Q-4 14 0 0',jade,1.5)
        sprig(-1,19,44,1,jade);sprig(-1,15,-49,.85,jade2)
        for angle in range(0,360,72):
            g(0,0,angle);e(0,-3.6,2.7,3.5,c);end()
        e(0,0,2.2,2.2,'F2B33B')
        end()
    for i in range(90):
        x=rng.choice([rng.uniform(3,62),rng.uniform(381,461)])
        y=296-.52*abs(x-230)**1.03/3.4+rng.uniform(-14,17)
        sprig(x,y,rng.randint(-66,66),rng.uniform(.3,1.8),rng.choice(['315A44','4F763C','B8C55F','DADE78']))
    for x,y in [(44,250),(61,266),(398,256),(383,269),(426,238),(57,237),(26,261),(410,268),(107,290),(319,293)]:
        flower(x,y,rng.randint(-27,27),.58 if y>280 else rng.uniform(.68,1.08),rng.choice(['FFF2CE','FEF7CF','ED5131']))
    for i in range(57):
        x=rng.uniform(56,410)
        sprig(x,rng.uniform(294,305)-.00037*(x-233)**2,rng.randint(-65,65),rng.uniform(.17,.52),rng.choice([jade2,moss,'B0B352','D6C354']))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="466" height="466" viewBox="0 0 466 466" stroke-linejoin="round" stroke-linecap="round"><path fill="#F9EDD3" d="M0 0H466V466H0Z"/><clipPath id="scene"><path d="M0 130H466V313H0Z"/></clipPath><g clip-path="url(#scene)">'+''.join(o)+'</g></svg>'
if __name__=='__main__':
    doc=make()
    if '--svg' in sys.argv:(R/'plate.svg').write_text(doc)
    im=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc.encode(),scale=5))).convert('RGB').resize((466,466),Image.Resampling.LANCZOS)
    im.paste('#'+cream,(0,0,466,130));im.paste('#'+cream,(0,313,466,466))
    im.save(R/'plate.png')
    if '--proof' in sys.argv:
        from PIL import ImageDraw
        mask=Image.new('L',im.size);ImageDraw.Draw(mask).ellipse((0,0,465,465),fill=255)
        Image.composite(im,Image.new('RGB',im.size),mask).save(R/'round.png')

