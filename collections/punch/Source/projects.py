"""Emit each independent, single-product Garmin project from its field coordinates."""
from layouts import D
import uuid
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parent
def create(key):
    cfg=D[key];p=ROOT/key;r=p/'resources';s=p/'source';s.mkdir(exist_ok=True)
    aid=uuid.uuid5(uuid.NAMESPACE_URL,'private.garmin.homenaje.punch.2026/'+key).hex
    (p/'monkey.jungle').write_text("""project.manifest = manifest.xml
base.sourcePath = ../Shared;source
base.resourcePath = resources
project.typecheck = gradual
""")
    (p/'manifest.xml').write_text(f"""<?xml version="1.0"?>
<iq:manifest xmlns:iq="http://www.garmin.com/xml/connectiq" version="3">
    <iq:application id="{aid}" type="watchface" name="@Strings.AppName" entry="Studio" launcherIcon="@Drawables.Launcher" minApiLevel="6.0.0">
        <iq:products><iq:product id="fenix9pro51mm"/></iq:products>
        <iq:permissions><iq:uses-permission id="ComplicationSubscriber"/></iq:permissions>
        <iq:languages><iq:language>eng</iq:language></iq:languages>
        <iq:barrels/>
    </iq:application>
</iq:manifest>
""")
    frames=[]
    bitmaps=''.join(f'        <bitmap id="{f.stem}" filename="{f.name}" automaticPalette="true" compress="true" dithering="none"/>\n' for f in [r/'Plate.png']+frames)
    fonts=''.join(f'        <font id="{f.stem}" filename="{f.name}" antialias="true"/>\n' for f in sorted(r.glob('*.fnt')))
    (r/'resources.xml').write_text(f"""<resources>
    <strings><string id="AppName">{escape(cfg['name'])}</string></strings>
    <bitmaps>
        <bitmap id="Launcher" filename="Launcher.png"/>
{bitmaps}    </bitmaps>
    <fonts>
{fonts}    </fonts>
</resources>
""")
    names=sorted({row[3] for row in cfg['fields']}-{'Calendar'})
    clear=' '.join('_'+k+'=null;' for k in names)
    code="""import Toybox.Graphics;
import Toybox.WatchUi;
import Toybox.System;
import Toybox.Timer;
import Toybox.Lang;
class Dial {
    function initialize() {}
"""
    code+='    var REST=0x'+cfg['rest']+';\n'
    for k in names:code+='    var _'+k+';\n'
    code+='    function begin() {}\n    function halt() {}\n'
    code+='    function stop() { halt(); '+clear+' }\n'
    code+='    function target(x,y) {\n'
    order=['steps','miles','battery','sunset','vo2','date']
    for k,x,y,f,c in cfg['fields']:
        if k not in order:continue
        dx={'steps':56,'miles':47,'battery':41,'date':74,'sunset':45,'vo2':31}[k]
        if f=='Inset':dx=min(dx,40)
        dy=16 if k=='date' else (17 if f=='Inset' else 19)
        code+=f'        if (x>={x-dx} && x<={x+dx} && y>={y-dy} && y<={y+dy}) '+'{ return '+str(order.index(k))+'; }\n'
    code+='        return -1;\n    }\n'
    code+='    function paint(v,dc,clock,cal,date,_Calendar,data) {\n'
    for k in names:code+=f'        if (_{k}==null) '+'{ _'+k+'=WatchUi.loadResource(Rez.Fonts.'+k+'); }\n'
    for k,x,y,f,c in cfg['fields']:
        if k=='time':
            code+=f'        v.splitTime(dc,{x},{y},_{f},clock,'+', '.join('0x'+t for t in c)+');\n'
        else:
            val={'hours':'clock.substring(0,2)','minutes':'clock.substring(3,5)','date':'date'}.get(k,'data.'+k)
            code+=f'        v.center(dc,{x},{y},_{f},{val},0x{c});\n'
    code+='    }\n}\n'
    (s/'Dial.mc').write_text(code)
if __name__=='__main__':
    for k in D:create(k)

