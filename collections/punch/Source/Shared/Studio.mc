import Toybox.Application;
import Toybox.WatchUi;
import Toybox.Graphics;
import Toybox.Lang;
import Toybox.Math;
import Toybox.Time;
import Toybox.Time.Gregorian;
import Toybox.System;
import Toybox.Complications;
import Toybox.ActivityMonitor;

// Independent projects share this entry point, complication model and low-power path.
// Each project owns its own Dial implementation and resources.
class Studio extends Application.AppBase {
    var view;
    function initialize() { AppBase.initialize(); }
    function getInitialView() {
        view = new StudioView();
        return [view, new FieldDelegate(view)];
    }
    function onStop(state) { if (view != null) { view.shutdown(); } }
    function onSettingsChanged() {
        if (view != null) { view.invalidate(); }
    }
}

class FieldDelegate extends WatchUi.WatchFaceDelegate {
    var _view;
    function initialize(v) { WatchFaceDelegate.initialize(); _view = v; }
    function onPress(event as WatchUi.ClickEvent) as Boolean {
        var pos = event.getCoordinates();
        return _view.navigate(pos[0], pos[1]);
    }
}

class StudioView extends WatchUi.WatchFace {
    var readings as Readings;
    var ink as Dial;
    var _idle = false;
    var _showing = false;
    var _registered = false;
    var _plate;
    var _gesture = false;
    var _date;

    var _rest;

    function initialize() { WatchFace.initialize(); ink = new Dial(); readings = new Readings(); }
    function onShow() {
        _showing = true;
        readings.expire();
        if (!_registered) {
            try {
                Complications.registerComplicationChangeCallback(method(:changed));
                _registered = true;
                for (var i = 0; i < readings.types.size(); i += 1) {
                    try { Complications.subscribeToUpdates(new Complications.Id(readings.types[i])); }
                    catch (e) { /* A different field can still be supported. */ }
                }
            } catch (e) { /* Minute refresh remains available. */ }
        }
    }
    function changed(id as Complications.Id) as Void { readings.expire(); }
    function invalidate() {
        readings.expire();
        if (_showing && !_idle) { WatchUi.requestUpdate(); }
    }
    function releaseDay() { _gesture = false; ink.stop(); _plate = null; }
    function shutdown() {
        _showing = false;
        if (_registered) {
            try { Complications.unsubscribeFromAllUpdates(); } catch (e) {}
            _registered = false;
        }
        releaseDay();
        _date = null;
        _rest = null;
    }
    function onHide() { shutdown(); }
    function onEnterSleep() {
        _idle = true;
        releaseDay();
        WatchUi.requestUpdate();
    }
    function onExitSleep() {
        _idle = false;
        _rest = null;
        if (_showing && !_gesture) {
            _gesture = true;
            ink.begin();
        }
        invalidate();
    }
    function navigate(x,y) {
        if (_idle || !_showing) { return false; }
        var field = ink.target(x,y);
        if (field<0) { return false; }
        var type = (field==5) ? Complications.COMPLICATION_TYPE_DATE : readings.types[field];
        try { Complications.exitTo(new Complications.Id(type)); return true; }
        catch (e) { return false; }
    }
    function center(dc,x,y,font,label,inkColor) {
        dc.setColor(inkColor,Graphics.COLOR_TRANSPARENT);
        dc.drawText(x,y,font,label,Graphics.TEXT_JUSTIFY_CENTER | Graphics.TEXT_JUSTIFY_VCENTER);
    }
    function splitTime(dc,x,y,font,clock,h,c,m) {
        var xx=x-(dc.getTextWidthInPixels(clock,font)/2).toNumber();
        var flags=Graphics.TEXT_JUSTIFY_LEFT | Graphics.TEXT_JUSTIFY_VCENTER;
        var hh=clock.substring(0,2);
        dc.setColor(h,Graphics.COLOR_TRANSPARENT);
        dc.drawText(xx,y,font,hh,flags);
        xx+=dc.getTextWidthInPixels(hh,font);
        dc.setColor(c,Graphics.COLOR_TRANSPARENT);
        dc.drawText(xx,y,font,":",flags);
        dc.setColor(m,Graphics.COLOR_TRANSPARENT);
        dc.drawText(xx+dc.getTextWidthInPixels(":",font),y,font,clock.substring(3,5),flags);
    }
    function onUpdate(dc) {
        dc.setColor(Graphics.COLOR_BLACK,Graphics.COLOR_BLACK);
        dc.clear();
        if (dc has :setAntiAlias) { dc.setAntiAlias(true); }
        var now=Time.now();
        var cal=Gregorian.info(now,Time.FORMAT_SHORT);
        var clock=readings.clock(cal.hour,cal.min);
        var date=readings.dateString(cal);
        if (_date==null) { _date=WatchUi.loadResource(Rez.Fonts.Calendar); }
        if (_idle) {
            if (_rest==null) { _rest=WatchUi.loadResource(Rez.Fonts.Rest); }
            // Two disjoint bands, two positions per band. No 3 successive lit minutes.
            var phase=cal.min%4;
            var x=(phase%2==0)?229:237;
            var y=(phase<2)?156:257;
            center(dc,x,y,_rest,clock,ink.REST);
            center(dc,x,y+53,_date,date,ink.REST);
            return;
        }
        if (_plate==null) { _plate=WatchUi.loadResource(Rez.Drawables.Plate); }
        dc.drawBitmap(0,0,_plate);
        readings.update(now);
        ink.paint(self,dc,clock,cal,date,_date,readings);
    }
}
