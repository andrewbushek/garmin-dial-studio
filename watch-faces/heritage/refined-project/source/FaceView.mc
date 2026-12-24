import Toybox.Graphics;
import Toybox.Lang;
import Toybox.Math;
import Toybox.System;
import Toybox.Time;
import Toybox.WatchUi;

class FaceView extends WatchUi.WatchFace {
    var _background;
    var _aodBackground;
    var _fonts = {};
    var _sleeping = false;
    var _model;
    var _weatherIcon;
    var _weatherKind = -1;
    function initialize() {
        WatchFace.initialize();
        _model = new DataModel();
    }
    function onLayout(dc) {
        _background = WatchUi.loadResource(Rez.Drawables.Background);
        if (!Theme.MIP) { _aodBackground = WatchUi.loadResource(Rez.Drawables.AodBackground); }
        if (Theme.ANALOG) {
            _fonts["DialSmall"] = WatchUi.loadResource(Rez.Fonts.DialSmall);
            _fonts["DialCompact"] = WatchUi.loadResource(Rez.Fonts.DialCompact);
            _fonts["DialValue"] = WatchUi.loadResource(Rez.Fonts.DialValue);
            if (!Theme.MIP) { _fonts["AodDial"] = WatchUi.loadResource(Rez.Fonts.AodDial); }
        } else {
            _fonts["Small"] = WatchUi.loadResource(Rez.Fonts.Small);
            _fonts["Compact"] = WatchUi.loadResource(Rez.Fonts.Compact);
            _fonts["Value"] = WatchUi.loadResource(Rez.Fonts.Value);
            _fonts["Metric"] = WatchUi.loadResource(Rez.Fonts.Metric);
            _fonts["RunValue"] = WatchUi.loadResource(Rez.Fonts.RunValue);
            _fonts["EditorialValue"] = WatchUi.loadResource(Rez.Fonts.EditorialValue);
            _fonts["Display"] = WatchUi.loadResource(Rez.Fonts.Display);
            if (!Theme.MIP) { _fonts["AodDisplay"] = WatchUi.loadResource(Rez.Fonts.AodDisplay); }
            if (!Theme.MIP) {
                _fonts["AodValue"] = WatchUi.loadResource(Rez.Fonts.AodValue);
                _fonts["AodCompact"] = WatchUi.loadResource(Rez.Fonts.AodCompact);
                _fonts["AodSmall"] = WatchUi.loadResource(Rez.Fonts.AodSmall);
            }
            _fonts["Aod"] = WatchUi.loadResource(Rez.Fonts.Aod);
        }
    }
    function onShow() { _model.start(); _model.invalidate(); }
    function onHide() { _model.stop(); }
    function invalidateData() { _model.invalidate(); }
    function openMetricAt(x, y) {
        for (var i=0; i<Theme.TARGETS.size(); i+=1) {
            var area = Theme.TARGETS[i];
            if (x >= area[1] && x < area[3] && y >= area[2] && y < area[4]) {
                return _model.openMetric(area[0]);
            }
        }
        return false;
    }
    function onEnterSleep() { _sleeping = true; WatchUi.requestUpdate(); }
    function onExitSleep() { _sleeping = false; _model.invalidate(); WatchUi.requestUpdate(); }
    function hand(dc, angle, length, width, color, background, cx, cy, outline) {
        length *= Theme.SCALE; width *= Theme.SCALE; if (width < 1) { width = 1; }
        cx = (cx*Theme.SCALE).toNumber(); cy = (cy*Theme.SCALE).toNumber();
        var sx = Math.sin(angle); var sy = -Math.cos(angle);
        var px = Math.cos(angle); var py = Math.sin(angle);
        dc.setColor(color, Graphics.COLOR_TRANSPARENT);
        dc.fillPolygon([
            [(cx-px*width).toNumber(),(cy-py*width).toNumber()],
            [(cx+sx*length*0.55-px*width).toNumber(),(cy+sy*length*0.55-py*width).toNumber()],
            [(cx+sx*length).toNumber(),(cy+sy*length).toNumber()],
            [(cx+sx*length*0.55+px*width).toNumber(),(cy+sy*length*0.55+py*width).toNumber()],
            [(cx+px*width).toNumber(),(cy+py*width).toNumber()],
            [(cx-sx*13*Theme.SCALE).toNumber(),(cy-sy*13*Theme.SCALE).toNumber()]
        ]);
        if (outline) {
            dc.setColor(background, Graphics.COLOR_TRANSPARENT); dc.setPenWidth(Theme.MIP ? 1 : 2);
            dc.drawLine(cx,cy,(cx+sx*(length*0.65)).toNumber(),(cy+sy*(length*0.65)).toNumber());
        }
        dc.setPenWidth(1);
    }
    function handShape(dc, angle, points, color, dx, dy) {
        var sx=Math.sin(angle);var sy=-Math.cos(angle);
        var px=Math.cos(angle);var py=Math.sin(angle);var out=[];
        for (var i=0;i<points.size();i+=1) {
            var p=points[i];
            out.add([((233+dx+px*p[0]+sx*p[1])*Theme.SCALE).toNumber(),((233+dy+py*p[0]+sy*p[1])*Theme.SCALE).toNumber()]);
        }
        dc.setColor(color,Graphics.COLOR_TRANSPARENT);dc.fillPolygon(out);
    }
    function facetHand(dc,angle,length,width) {
        var shape=[[-2,0],[-width,length*0.55],[0,length],[width,length*0.55],[2,0],[0,-9]];
        handShape(dc,angle,shape,0x050607,1,2);
        handShape(dc,angle,shape,Theme.EDGE,0,0);
        handShape(dc,angle,[[0,0],[-width*.78,length*.55],[0,length*.97]],Theme.HAND_LIGHT,0,0);
        handShape(dc,angle,[[0,0],[0,length*.97],[width*.78,length*.55]],Theme.HAND_DARK,0,0);
        handShape(dc,angle,[[0,length*.18],[-width*.24,length*.52],[0,length*.78],[width*.24,length*.52]],Theme.BG,0,0);
    }
    function hands(dc, lowPower, dx, dy) {
        var clock = System.getClockTime();
        var h = ((clock.hour%12)+clock.min/60.0)*Math.PI/6;
        var m = clock.min*Math.PI/30;
        if (!lowPower) {
            facetHand(dc,h,Theme.MIP ? 135 : 139,9);
            facetHand(dc,m,Theme.MIP ? 186 : 192,6.8);
            var hub=[[11,0x030405],[9,0x555859],[7,0x1c1e20],[4,Theme.EDGE],[2,Theme.HAND_DARK]];
            for (var i=0;i<hub.size();i+=1) {
                dc.setColor(hub[i][1],Graphics.COLOR_TRANSPARENT);
                dc.fillCircle((233*Theme.SCALE).toNumber(),(233*Theme.SCALE).toNumber(),(hub[i][0]*Theme.SCALE).toNumber());
            }
            return;
        }
        hand(dc,h,139,3.2,0x999999,0x000000,233+dx,233+dy,false);
        hand(dc,m,192,2.2,0x999999,0x000000,233+dx,233+dy,false);
        dc.setColor(0x999999,Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(((233+dx)*Theme.SCALE).toNumber(),((233+dy)*Theme.SCALE).toNumber(),(2*Theme.SCALE).toNumber());
    }

    function drawField(dc, spec, lowPower, dx, dy) {
        var text = _model.text(spec[0]);
        var font = _fonts[spec[3]];
        // Long distances and unusually large values fit without colliding with neighbors.
        if (dc.getTextWidthInPixels(text,font) > spec[5]) { font = _fonts[Theme.ANALOG ? "DialCompact" : (lowPower ? "AodCompact" : "Compact")]; }
        if (dc.getTextWidthInPixels(text,font) > spec[5]) { font = _fonts[Theme.ANALOG ? "DialSmall" : (lowPower ? "AodSmall" : "Small")]; }
        if (dc.getTextWidthInPixels(text,font) > spec[5]) { text = "--"; }
        var width = dc.getTextWidthInPixels(text,font);
        var height = dc.getFontHeight(font);
        dc.setColor(spec[4],Graphics.COLOR_TRANSPARENT);
        if (!lowPower && Theme.TIME_ACCENT && spec[0].equals("time")) {
            var hour = text.substring(0,2);
            var rest = text.substring(2,text.length());
            var left = spec[1]-width/2;
            dc.drawText(left,spec[2],font,hour,Graphics.TEXT_JUSTIFY_LEFT | Graphics.TEXT_JUSTIFY_VCENTER);
            dc.setColor(Theme.ACCENT,Graphics.COLOR_TRANSPARENT);
            dc.drawText(left+dc.getTextWidthInPixels(hour,font),spec[2],font,rest,Graphics.TEXT_JUSTIFY_LEFT | Graphics.TEXT_JUSTIFY_VCENTER);
            return;
        }
        var align = spec[6] == 1 ? Graphics.TEXT_JUSTIFY_LEFT : Graphics.TEXT_JUSTIFY_CENTER;
        dc.drawText(spec[1]+dx,spec[2]+dy,font,text,align | Graphics.TEXT_JUSTIFY_VCENTER);
    }
    function batteries(dc, lowPower, dx, dy) {
        var fraction = _model.fraction("battery");
        var pad = Theme.MIP ? 1 : 2;
        dc.setPenWidth(1);
        for (var i=0; i<Theme.BATTERIES.size(); i+=1) {
            var b=Theme.BATTERIES[i];var x=b[0]+dx-b[2]/2;var y=b[1]+dy-b[3]/2;
            dc.setColor(lowPower ? 0x555555 : b[4],Graphics.COLOR_TRANSPARENT);
            dc.drawRectangle(x,y,b[2],b[3]);
            if (b[2]>=b[3]) {
                dc.fillRectangle(x+b[2]+1,b[1]+dy-pad,pad,pad*2);
                var w=Math.round((b[2]-2*pad)*fraction).toNumber();
                if (w>0) { dc.fillRectangle(x+pad,y+pad,w,b[3]-2*pad); }
            } else {
                dc.fillRectangle(b[0]+dx-pad,y-pad-1,pad*2,pad);
                var h=Math.round((b[3]-2*pad)*fraction).toNumber();
                if (h>0) { dc.fillRectangle(x+pad,y+b[3]-pad-h,b[2]-2*pad,h); }
            }
        }
    }
    function gauge(dc,key,radius,start,finish,lowPower,dx,dy) {
        var end = start+(finish-start)*_model.fraction(key);
        var r = radius*Theme.SCALE; var cx = 233*Theme.SCALE+dx;var cy=233*Theme.SCALE+dy;
        dc.setColor(lowPower ? 0x606060 : Theme.ACCENT,Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth(lowPower ? 1 : ((Theme.MIP ? 4 : 3)*Theme.SCALE).toNumber());
        for (var a=start; a<end; a+=1) {
            var aa=a*Math.PI/180; var next = (a+1 < end) ? a+1 : end; var bb=next*Math.PI/180;
            dc.drawLine((cx+r*Math.cos(aa)).toNumber(),(cy+r*Math.sin(aa)).toNumber(),(cx+r*Math.cos(bb)).toNumber(),(cy+r*Math.sin(bb)).toNumber());
        }
        dc.setPenWidth(1);
    }
    function onUpdate(dc) {
        dc.setColor(Graphics.COLOR_BLACK,Graphics.COLOR_BLACK);dc.clear();
        if (dc.getWidth() != Theme.SIZE || dc.getHeight() != Theme.SIZE) {
            dc.setColor(Graphics.COLOR_WHITE,Graphics.COLOR_BLACK);
            dc.drawText(dc.getWidth()/2,dc.getHeight()/2,Graphics.FONT_SMALL,"Wrong device build",Graphics.TEXT_JUSTIFY_CENTER);
            return;
        }
        if (dc has :setAntiAlias) { dc.setAntiAlias(true); }
        _model.update();
        if (_weatherKind != _model.weatherKind || _weatherIcon == null) {
            var icons = [Rez.Drawables.WeatherUnknown,Rez.Drawables.WeatherClear,Rez.Drawables.WeatherPartly,Rez.Drawables.WeatherCloud,Rez.Drawables.WeatherRain,Rez.Drawables.WeatherStorm,Rez.Drawables.WeatherSnow];
            _weatherKind = _model.weatherKind;
            _weatherIcon = WatchUi.loadResource(icons[_weatherKind]);
        }
        if (_sleeping && !Theme.MIP) {
            // Always-on retains the composition, with filled gray numerals and a
            // black background. Shift the entire design, not only its clock.
            var minute = (Time.now().value()/60).toNumber();
            var offsets=[[-3,-1],[-1,3],[3,1],[1,-3]];
            var dx=offsets[minute%4][0];var dy=offsets[minute%4][1];
            dc.drawBitmap(dx,dy,_aodBackground);
            for (var j=0;j<Theme.AOD_FIELDS.size();j+=1) { drawField(dc,Theme.AOD_FIELDS[j],true,dx,dy); }
            if (Theme.ANALOG) { hands(dc,true,dx,dy); }
            else {
                batteries(dc,true,dx,dy);
                if (Theme.GAUGE==1) { gauge(dc,"battery",221,-86,263,true,dx,dy); }
                if (Theme.GAUGE==2) {
                    gauge(dc,"steps",221,181,239,true,dx,dy);
                    gauge(dc,"body",221,301,359,true,dx,dy);
                }
            }
            return;
        }
        dc.drawBitmap(0,0,_background);
        dc.drawBitmap(Theme.WEATHER_X,Theme.WEATHER_Y,_weatherIcon);
        batteries(dc,false,0,0);
        if (Theme.GAUGE == 1) { gauge(dc,"battery",Theme.MIP ? 222 : 229,-86,263,false,0,0); }
        if (Theme.GAUGE == 2) {
            gauge(dc,"steps",Theme.MIP ? 201 : 226,181,239,false,0,0);
            gauge(dc,Theme.MIP ? "battery" : "body",Theme.MIP ? 201 : 226,301,359,false,0,0);
        }
        for (var i=0; i<Theme.FIELDS.size(); i+=1) { drawField(dc,Theme.FIELDS[i],false,0,0); }
        if (Theme.ANALOG) { hands(dc,false,0,0); }
    }
}
