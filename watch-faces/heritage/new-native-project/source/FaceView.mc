import Toybox.Application;
import Toybox.Graphics;
import Toybox.Lang;
import Toybox.Timer;
import Toybox.Math;
import Toybox.System;
import Toybox.Time;
import Toybox.WatchUi;

// Native vector dial. No animation timer, remote data, or sample metrics.
class FaceView extends WatchUi.WatchFace {
    var _model;
    var _fonts = {};
    var _duo = null;
    var _sleeping = false;
    var _visible = false;
    var _awakeAllowed = false;
    var _timer = null;
    var _started = 0;
    var _pose = 0;
    function initialize() { WatchFace.initialize(); _model = new DataModel(); }
    function onLayout(dc) {
        if (Theme.SPRITE[0]>=0) { _duo=WatchUi.loadResource(Rez.Drawables.Duo); }
        for (var i=0;i<Theme.FONTS.size();i+=1) {
            _fonts[Theme.FONTS[i][0]]=WatchUi.loadResource(Theme.FONTS[i][1]);
        }
    }
    function onShow() { _visible=true; _model.start(); _model.invalidate(); }
    function stopAnimation() { if (_timer!=null) { _timer.stop(); _timer=null; } _pose=0; }
    function shutdown() { stopAnimation(); _visible=false; _awakeAllowed=false; _model.stop(); }
    function onHide() { shutdown(); }
    function invalidateData() { stopAnimation(); _model.invalidate(); }
    function onEnterSleep() { stopAnimation(); _awakeAllowed=false; _sleeping=true; WatchUi.requestUpdate(); }
    function onExitSleep() {
        if (_awakeAllowed && !_sleeping) { return; }
        _sleeping=false; _awakeAllowed=true; _model.invalidate();
        if (Theme.ANIMATED && _visible && Application.Properties.getValue("AnimationMode")!=0) {
            stopAnimation(); _started=System.getTimer();
            _timer=new Timer.Timer(); _timer.start(method(:advanceAnimation),167,true);
        }
        WatchUi.requestUpdate();
    }
    function advanceAnimation() as Void {
        var elapsed=System.getTimer()-_started;
        if (!_visible || _sleeping || !_awakeAllowed || elapsed<0 || elapsed>=3000) {
            stopAnimation(); WatchUi.requestUpdate(); return;
        }
        _pose=((elapsed/167).toNumber())%Theme.ANIMATION_FRAMES.size(); WatchUi.requestUpdate();
    }
    function openMetricAt(x,y) {
        for (var i=0;i<Theme.TARGETS.size();i+=1) {
            var a=Theme.TARGETS[i];
            if (x>=a[1] && y>=a[2] && x<a[3] && y<a[4]) { return _model.openMetric(a[0]); }
        }
        return false;
    }
    function fieldText(key) {
        if (key.substring(0,1).equals("=")) { return key.substring(1,key.length()); }
        if (key.equals("hour")) { return _model.text("time").substring(0,2); }
        if (key.equals("minute")) { return _model.text("time").substring(3,5); }
        if (key.equals("labelRun")) { return _model.miles() ? "MI / WEEK" : "KM / WEEK"; }
        if (key.equals("runNumber")) {
            var value=_model.text("run");
            return value.equals("--") ? value : value.substring(0,value.length()-3);
        }
        return _model.text(key);
    }
    function drawFields(dc,fields,dx,dy) {
        for (var i=0;i<fields.size();i+=1) {
            var f=fields[i]; var text=fieldText(f[0]); var font=_fonts[f[3]];
            if (dc.getTextWidthInPixels(text,font)>f[5]) { font=_fonts["Small"]; }
            if (dc.getTextWidthInPixels(text,font)>f[5]) { font=_fonts["Label"]; }
            if (dc.getTextWidthInPixels(text,font)>f[5]) { text="--"; }
            dc.setColor(f[4],Graphics.COLOR_TRANSPARENT);
            dc.drawText(f[1]+dx,f[2]+dy,font,text,Graphics.TEXT_JUSTIFY_CENTER | Graphics.TEXT_JUSTIFY_VCENTER);
        }
    }
    function drawShapeList(dc, shapes as Lang.Array) {
        for (var i=0;i<shapes.size();i+=1) {
            var s=shapes[i] as Lang.Array; dc.setColor(s[1],Graphics.COLOR_TRANSPARENT); dc.setPenWidth(s[2]);
            if (s[0]==0) { dc.drawLine(s[3],s[4],s[5],s[6]); }
            else if (s[0]==1) { dc.fillRectangle(s[3],s[4],s[5],s[6]); }
            else if (s[0]==2) { dc.drawRectangle(s[3],s[4],s[5],s[6]); }
            else if (s[0]==3) { dc.fillCircle(s[3],s[4],s[5]); }
            else if (s[0]==4) { dc.drawCircle(s[3],s[4],s[5]); }
            else if (s[0]==5) { dc.fillPolygon(s[3]); }
            else if (s[0]==6) { dc.fillEllipse(s[3],s[4],s[5],s[6]); }
        }
        dc.setPenWidth(1);
    }
    function drawProgress(dc, progress as Lang.Array) {
        for (var i=0;i<progress.size();i+=1) {
            var p=progress[i] as Lang.Array; var f=_model.fraction(p[0]);
            dc.setColor(p[5],Graphics.COLOR_TRANSPARENT);dc.fillRectangle(p[1],p[2],p[3],p[4]);
            if (f>0) { dc.setColor(p[6],Graphics.COLOR_TRANSPARENT);dc.fillRectangle(p[1],p[2],(p[3]*f).toNumber(),p[4]); }
        }
    }
    function drawHands(dc) {
        if (Theme.HANDS[2]==0) { return; }
        var h=Theme.HANDS; var t=System.getClockTime();
        var angles=[((t.hour%12)+t.min/60.0)*Math.PI/6,t.min*Math.PI/30];
        var lengths=[h[2],h[3]];
        for (var i=0;i<2;i+=1) {
            var a=angles[i]; var sx=Math.sin(a);var sy=-Math.cos(a);var px=Math.cos(a);var py=Math.sin(a);var w=i==0 ? 3 : 2;
            dc.setColor(h[4],Graphics.COLOR_TRANSPARENT);
            dc.fillPolygon([[(h[0]-px*w).toNumber(),(h[1]-py*w).toNumber()],[(h[0]+sx*lengths[i]).toNumber(),(h[1]+sy*lengths[i]).toNumber()],[(h[0]+px*w).toNumber(),(h[1]+py*w).toNumber()],[(h[0]-sx*8).toNumber(),(h[1]-sy*8).toNumber()]]);
        }
        dc.setColor(Theme.ACCENT,Graphics.COLOR_TRANSPARENT);dc.fillCircle(h[0],h[1],4);
    }
    function onUpdate(dc) {
        dc.setColor(Graphics.COLOR_BLACK,Graphics.COLOR_BLACK);dc.clear();
        if (dc.getWidth()!=466 || dc.getHeight()!=466) {
            dc.setColor(Graphics.COLOR_WHITE,Graphics.COLOR_BLACK);
            dc.drawText(dc.getWidth()/2,dc.getHeight()/2,Graphics.FONT_SMALL,"Wrong device build",Graphics.TEXT_JUSTIFY_CENTER);
            return;
        }
        if (dc has :setAntiAlias) { dc.setAntiAlias(true); }
        if (_sleeping) {
            var m=(Time.now().value()/60).toNumber();
            var shifts=[[-4,-2],[-2,4],[4,2],[2,-4],[-3,3],[3,3],[3,-3],[-3,-3]];
            // Low-brightness time/date only. Metrics and artwork stop in AOD.
            drawFields(dc,Theme.AOD_FIELDS,shifts[m%8][0],shifts[m%8][1]);
            return;
        }
        _model.update();
        dc.setColor(Theme.BG,Theme.BG);dc.clear();
        drawShapeList(dc,Theme.SHAPES);drawProgress(dc,Theme.PROGRESS);
        if (_duo!=null) { dc.drawBitmap(Theme.SPRITE[0],Theme.SPRITE[1],_duo); }
        drawShapeList(dc,Theme.ANIMATION_FRAMES[_pose]);
        drawFields(dc,Theme.FIELDS,0,0);drawHands(dc);
    }
}
