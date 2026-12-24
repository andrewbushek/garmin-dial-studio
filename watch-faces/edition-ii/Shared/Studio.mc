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

// Five independent applications share this entry point and display logic.
// Each project's local Dial class contains only its own ink colours.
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
    var _big;
    var _date;
    var _primary;
    var _small;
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
    function releaseDay() { _big = null; _plate = null; _primary = null; _small = null; }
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
        invalidate();
    }
    function navigate(x,y) {
        if (_idle || !_showing) { return false; }
        var field = null;
        if (ink.analog) {
            if (x >= 155 && x <= 311 && y >= 114 && y <= 166) {
                field = Complications.COMPLICATION_TYPE_DATE;
            } else if (y >= 181 && y <= 285 && (x < 178 || x > 288)) {
                field = readings.types[x < 178 ? 0 : 1];
            } else if (x >= 183 && x <= 283 && y >= 273 && y <= 327) {
                field = readings.types[2];
            } else if (x >= 134 && x <= 332 && y >= 328 && y <= 381) {
                field = readings.types[x < 233 ? 3 : 4];
            }
        } else if (y >= 57 && y <= 97 && x >= 145 && x <= 321) {
            field = Complications.COMPLICATION_TYPE_DATE;
        } else if (y >= 282 && y <= 356 && x >= 45 && x <= 421) {
            field = readings.types[x < 172 ? 0 : (x < 294 ? 1 : 2)];
        } else if (y >= 364 && y <= 420 && x >= 94 && x <= 361) {
            field = readings.types[x < 227 ? 3 : 4];
        }
        if (field == null) { return false; }
        try { Complications.exitTo(new Complications.Id(field)); return true; }
        catch (e) { return false; }
    }
    function center(dc,x,y,face,label,ink) {
        dc.setColor(ink,Graphics.COLOR_TRANSPARENT);
        dc.drawText(x,y,face,label,Graphics.TEXT_JUSTIFY_CENTER | Graphics.TEXT_JUSTIFY_VCENTER);
    }
    // A conventional minute-resolution dial. Both hands follow the device's local time.
    function classic(dc,cal,date,now) {
        if (_small == null) { _small = WatchUi.loadResource(ink.inset); }
        readings.update(now);
        center(dc,233,141,_date,date,ink.META);
        center(dc,125,227,_small,readings.steps,ink.HOUR);
        center(dc,341,227,_small,readings.miles,ink.HOUR);
        center(dc,233,307,_small,readings.battery,0xF9F5E9);
        center(dc,180,343,_small,readings.sunset,ink.HOUR);
        center(dc,285,343,_small,readings.vo2,ink.HOUR);
        Hands.paint(dc,cal.hour,cal.min);
    }
    function onUpdate(dc) {
        dc.setColor(Graphics.COLOR_BLACK, Graphics.COLOR_BLACK);
        dc.clear();
        if (dc has :setAntiAlias) { dc.setAntiAlias(true); }
        var now = Time.now();
        var cal = Gregorian.info(now, Time.FORMAT_SHORT);
        var clock = readings.clock(cal.hour,cal.min);
        var date = readings.dateString(cal);
        if (_date == null) { _date = WatchUi.loadResource(Rez.Fonts.Calendar); }
        if (_idle) {
            // Keep the screen sparse. Four six-pixel shifts so successive lines
            // move in both axes, with no background artwork or metric polling.
            if (_rest == null) { _rest = WatchUi.loadResource(Rez.Fonts.Rest); }
            var phase = cal.min % 4;
            var dx = (phase % 2 == 0) ? -3 : 3;
            var dy = (phase < 2) ? -3 : 3;
            center(dc,233+dx,215+dy,_rest,clock,ink.REST);
            center(dc,233+dx,278+dy,_date,date,ink.REST);
            return;
        }
        if (_plate == null) { _plate = WatchUi.loadResource(Rez.Drawables.Plate); }
        if (ink.analog) {
            dc.drawBitmap(0,0,_plate);
            classic(dc,cal,date,now);
            return;
        }
        if (_big == null) { _big = WatchUi.loadResource(Rez.Fonts.TimeFace); }
        if (_primary == null) { _primary = WatchUi.loadResource(Rez.Fonts.Primary); }
        if (_small == null) { _small = WatchUi.loadResource(Rez.Fonts.Detail); }
        dc.drawBitmap(0,0,_plate);
        center(dc,233,79,_date,date,ink.META);
        // The two parts form a single centered run, even for 11:11.
        var x = 233 - (dc.getTextWidthInPixels(clock,_big) / 2).toNumber();
        var hh = clock.substring(0,2);
        var mm = clock.substring(2,5);
        var flags = Graphics.TEXT_JUSTIFY_LEFT | Graphics.TEXT_JUSTIFY_VCENTER;
        dc.setColor(ink.HOUR,Graphics.COLOR_TRANSPARENT);
        dc.drawText(x,148,_big,hh,flags);
        dc.setColor(ink.MINUTE,Graphics.COLOR_TRANSPARENT);
        dc.drawText(x+dc.getTextWidthInPixels(hh,_big),148,_big,mm,flags);
        readings.update(now);
        center(dc,111,305,_primary,readings.steps,ink.HOUR);
        center(dc,233,305,_primary,readings.miles,ink.HOUR);
        center(dc,355,305,_primary,readings.battery,ink.HOUR);
        center(dc,179,391,_small,readings.sunset,ink.HOUR);
        center(dc,313,391,_small,readings.vo2,ink.HOUR);
    }
}

