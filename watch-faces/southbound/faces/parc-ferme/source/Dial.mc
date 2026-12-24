import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.WatchUi;
import Toybox.Complications;
import Toybox.Math;

class Dial extends BaseDial {
    var _fontCal, _fontDisplay, _fontValue, _fontScale, _fontRest;
    function initialize() { BaseDial.initialize(); }
    function loadType() {
        _fontCal = WatchUi.loadResource(Rez.Fonts.Cal);
        _fontDisplay = WatchUi.loadResource(Rez.Fonts.Display);
        _fontValue = WatchUi.loadResource(Rez.Fonts.Value);
        _fontScale = WatchUi.loadResource(Rez.Fonts.Scale);
        _fontRest = WatchUi.loadResource(Rez.Fonts.Rest);
    }

    var _distance, _battery, _scale, _miles;
    function readMetrics() {
        _distance = "--";
        _battery = "--";
        _miles = null;
        _scale = "5 MI / SECTOR";
        try {
            var p = System.getSystemStats().battery;
            if (p != null && p >= 0 && p <= 100) { _battery = Math.round(p).toNumber().format("%d") + "%"; }
        } catch (e) {}
        try {
            var start = System.getDeviceSettings().firstDayOfWeek;
            if (start >= 1 && start <= 7) { _scale = _week[start - 1] + "-" + _week[(start + 5) % 7] + "   5 MI/BAR"; }
            var m = Complications.getComplication(new Complications.Id(Complications.COMPLICATION_TYPE_WEEKLY_RUN_DISTANCE)).value;
            if ((m instanceof Lang.Float || m instanceof Lang.Number) && m >= 0 && m < 1609344) {
                _miles = m / 1609.344;
                _distance = (_miles < 99.95 ? _miles.format("%.1f") : Math.round(_miles).toNumber().format("%d")) + " MI";
            }
        } catch (e) {}
    }
    function sectors(dc) {
        if (_miles == null) { return; }
        dc.setColor(0x9AE6AE, Graphics.COLOR_TRANSPARENT);
        for (var k = 0; k < 10; k += 1) {
            var part = (_miles - 5 * k) / 5.0;
            if (part <= 0) { break; }
            var w = part >= 1 ? 24 : (24 * part).toNumber();
            var x = 88 + k * 29;
            if (w > 0) { dc.fillPolygon([[x+3,361],[x+3+w,361],[x+w,372],[x,372]]); }
        }
    }
    function active(dc) {
        sectors(dc);
        letter(dc, 233, 74, _fontCal, 0xDCEAE2, _date);
        letter(dc, 130, 173, _fontDisplay, 0xFAF9F1, _hh);
        letter(dc, 336, 173, _fontDisplay, 0xFAF9F1, _mm);
        letter(dc, 131, 320, _fontValue, 0x9AE6AE, _distance);
        letter(dc, 335, 320, _fontValue, 0xFAF9F1, _battery);
        letter(dc, 233, 399, _fontScale, 0xAEC3B9, _scale);
    }
    function rest(dc, dx, dy) {
        letter(dc, 233+dx, 213+dy, _fontRest, 0xD9DFD6, _clock);
        letter(dc, 233+dx, 293+dy, _fontCal, 0x89C5A1, _date);
    }
}
