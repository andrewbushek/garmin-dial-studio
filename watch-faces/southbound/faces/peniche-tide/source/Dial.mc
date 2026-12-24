import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.WatchUi;
import Toybox.Complications;

class Dial extends BaseDial {
    var _fontCal, _fontDisplay, _fontValue, _fontRest;
    function initialize() { BaseDial.initialize(); }
    function loadType() {
        _fontCal = WatchUi.loadResource(Rez.Fonts.Cal);
        _fontDisplay = WatchUi.loadResource(Rez.Fonts.Display);
        _fontValue = WatchUi.loadResource(Rez.Fonts.Value);
        _fontRest = WatchUi.loadResource(Rez.Fonts.Rest);
    }

    // Solar complications use seconds after local midnight, never a Unix timestamp.
    var _sunset, _setSeconds;
    function solar(id) {
        try {
            var s = Complications.getComplication(new Complications.Id(id)).value;
            if (s instanceof Lang.Number && s >= 0 && s < 86400) { return s; }
        } catch (e) {}
        return null;
    }
    function readSun() {
        _setSeconds = solar(Complications.COMPLICATION_TYPE_SUNSET);
        _sunset = "--";
        if (_setSeconds != null) {
            _sunset = localHour((_setSeconds / 3600).toNumber()).format("%02d") + ":" +
                      ((_setSeconds % 3600) / 60).toNumber().format("%02d");
        }
    }

    var _steps;
    function readMetrics() {
        readSun();
        _steps = "--";
        try {
            var n = Complications.getComplication(new Complications.Id(Complications.COMPLICATION_TYPE_STEPS)).value;
            if (n instanceof Lang.Number && n >= 0) {
                if (n < 1000) { _steps = n.format("%d"); }
                else if (n < 100000) {
                    _steps = (n / 1000).toNumber().format("%d") + "," + (n % 1000).format("%03d");
                } else if (n < 1000000) {
                    _steps = (n / 1000).toNumber().format("%d") + "K";
                }
            }
        } catch (e) {}
    }
    function active(dc) {
        letter(dc, 233, 73, _fontCal, 0xBEEFE1, _date);
        letter(dc, 233, 160, _fontDisplay, 0xECFAF7, _clock);
        letter(dc, 155, 337, _fontValue, 0xE4F4F2, _steps);
        letter(dc, 311, 337, _fontValue, 0x9DE3CF, _sunset);
    }
    function rest(dc, dx, dy) {
        letter(dc, 233+dx, 213+dy, _fontRest, 0xA7CEC9, _clock);
        letter(dc, 233+dx, 293+dy, _fontCal, 0x79B9AF, _date);
    }
}
