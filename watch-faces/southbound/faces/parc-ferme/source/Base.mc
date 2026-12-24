import Toybox.Application;
import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.Time;
import Toybox.Time.Gregorian;
import Toybox.WatchUi;

// Each face is an independent app. The generator copies this base beside its own dial.
class SouthboundApp extends Application.AppBase {
    var _view;
    function initialize() { AppBase.initialize(); }
    function getInitialView() {
        _view = new Dial();
        return [_view];
    }
    function onStop(state) {
        if (_view != null) { _view.shutdown(); }
    }
}

class BaseDial extends WatchUi.WatchFace {
    var _plate, _d, _hh, _mm, _day, _dayName, _date, _clock;
    var _visible = false;
    var _sleeping = false;
    var _lastRead = -1;
    var _week as Lang.Array = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"];
    var _months as Lang.Array = ["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"];

    function initialize() { WatchFace.initialize(); }
    function onLayout(dc) {
        _plate = WatchUi.loadResource(Rez.Drawables.Plate);
        loadType();
    }
    function loadType() {}
    function readMetrics() {}
    function active(dc) {}
    function rest(dc, dx, dy) {}
    function wake() {}
    function cancel() {}
    function onShow() {
        _visible = true;
        _lastRead = -1;
    }
    function shutdown() {
        _visible = false;
        cancel();
    }
    function onHide() { shutdown(); }
    function onEnterSleep() {
        _sleeping = true;
        cancel();
        WatchUi.requestUpdate();
    }
    function onExitSleep() {
        var transitioned = _sleeping;
        _sleeping = false;
        _lastRead = -1;
        if (_visible && transitioned) { wake(); }
        WatchUi.requestUpdate();
    }
    function localHour(h) {
        if (System.getDeviceSettings().is24Hour) { return h; }
        return h % 12 == 0 ? 12 : h % 12;
    }
    function readClock(now) {
        _d = Gregorian.info(now, Time.FORMAT_SHORT);
        _hh = localHour(_d.hour).format("%02d");
        _mm = _d.min.format("%02d");
        _clock = _hh + ":" + _mm;
        _day = _d.day.format("%02d");
        _dayName = _week[_d.day_of_week - 1];
        _date = _dayName + " " + _day + " " + _months[_d.month - 1];
    }
    function letter(dc, x, y, face, ink, value) {
        dc.setColor(ink, Graphics.COLOR_TRANSPARENT);
        dc.drawText(x, y - (dc.getFontHeight(face) / 2).toNumber(), face, value, Graphics.TEXT_JUSTIFY_CENTER);
    }
    function onUpdate(dc) {
        var mode = System.getDisplayMode();
        dc.setColor(0x000000, 0x000000);
        dc.clear();
        if (mode == System.DISPLAY_MODE_OFF || dc.getWidth() != 466 || dc.getHeight() != 466) {
            cancel();
            return;
        }
        var now = Time.now();
        var minute = (now.value() / 60).toNumber();
        dc.setAntiAlias(true);
        if (_sleeping || mode == System.DISPLAY_MODE_LOW_POWER) {
            cancel();
            readClock(now);
            _lastRead = -1;
            // Shift the entire dim composition and rest one physical row in three.
            // Over three consecutive minutes every lit pixel has a black interval.
            var offset = [[-3,-2],[2,3],[3,-2],[-2,3]][minute % 4];
            rest(dc, offset[0], offset[1]);
            dc.setAntiAlias(false);
            dc.setColor(0x000000, 0x000000);
            for (var y = minute % 3; y < 466; y += 3) {
                dc.fillRectangle(0, y, 466, 1);
            }
            return;
        }
        if (minute != _lastRead) {
            readClock(now);
            readMetrics();
            _lastRead = minute;
        }
        dc.drawBitmap(0, 0, _plate);
        active(dc);
    }
}

