import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.WatchUi;
import Toybox.Complications;
import Toybox.Math;

class Dial extends BaseDial {
    var _fontCal, _fontSun;
    function initialize() { BaseDial.initialize(); }
    function loadType() {
        _fontCal = WatchUi.loadResource(Rez.Fonts.Cal);
        _fontSun = WatchUi.loadResource(Rez.Fonts.Sun);
    }

    // Solar complications use seconds after local midnight, never a Unix timestamp.
    var _sunset, _setSeconds, _riseSeconds;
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

    function readMetrics() {
        readSun();
        _riseSeconds = solar(Complications.COMPLICATION_TYPE_SUNRISE);
    }
    function daylight(dc) {
        if (_riseSeconds == null || _setSeconds == null || _setSeconds <= _riseSeconds) { return; }
        // A full circle would be ambiguous. Suppress a sub-degree arc as well.
        var a = (450 - _riseSeconds / 240.0).toNumber() % 360;
        var b = (450 - _setSeconds / 240.0).toNumber() % 360;
        if (a == b) { return; }
        dc.setColor(0xF19A60, Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth(3);
        dc.drawArc(233, 233, 226, Graphics.ARC_CLOCKWISE, a, b);
        dc.setPenWidth(1);
        var end = point(233, 233, _setSeconds * Math.PI / 43200.0, 226, 0);
        dc.fillCircle(end[0], end[1], 5);
        var sec = _d.hour * 3600 + _d.min * 60;
        if (sec >= _riseSeconds && sec < _setSeconds) {
            var sun = point(233, 233, sec * Math.PI / 43200.0, 226, 0);
            dc.setColor(0xFFF4D9, Graphics.COLOR_TRANSPARENT);
            dc.fillCircle(sun[0], sun[1], 4);
        }
    }

    function point(x, y, a, length, side) as Lang.Array {
        return [Math.round(x + Math.sin(a)*length + Math.cos(a)*side).toNumber(),
                Math.round(y - Math.cos(a)*length + Math.sin(a)*side).toNumber()];
    }
    function shape(dc, x, y, angle, outline as Lang.Array, ink) {
        var pts = [];
        for (var k = 0; k < outline.size(); k += 1) {
            var pair = outline[k] as Lang.Array;
            pts.add(point(x, y, angle, pair[0], pair[1]));
        }
        dc.setColor(ink, Graphics.COLOR_TRANSPARENT);
        dc.fillPolygon(pts);
    }
    function angles() as Lang.Array {
        return [(_d.hour % 12 + _d.min / 60.0) * Math.PI / 6.0, _d.min * Math.PI / 30.0];
    }
    function dimHands(dc, x, y, ink, accent) {
        for (var i = 0; i < 12; i += 1) {
            var r = i % 3 == 0 ? 181 : 192;
            shape(dc, x, y, i * Math.PI / 6, [[r,-2],[201,-2],[201,2],[r,2]], i % 3 == 0 ? accent : ink);
        }
        var a = angles();
        shape(dc, x, y, a[0], [[-9,-5],[99,-5],[116,0],[99,5],[-9,5]], ink);
        shape(dc, x, y, a[1], [[-12,-3],[160,-3],[181,0],[160,3],[-12,3]], ink);
        dc.setColor(accent, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(x, y, 7);
    }
    function hands(dc) {
        var a = angles();
        shape(dc, 233, 233, a[0], [[-24, -6], [-3, -6], [17, -13], [100, -13], [120, 0], [100, 13], [17, 13], [-3, 6], [-24, 6]], 0x051812);
        shape(dc, 233, 233, a[0], [[-24, -5], [-3, -5], [17, -11], [97, -11], [117, 0], [97, 11], [17, 11], [-3, 5], [-24, 5]], 0xCC9366);
        shape(dc, 233, 233, a[0], [[-24, -4], [-3, -4], [17, -9], [95, -9], [115, 0], [95, 9], [17, 9], [-3, 4], [-24, 4]], 0x0C231C);
        shape(dc, 233, 233, a[0], [[20, -8], [94, -8], [109, 0], [94, 8], [20, 8]], 0xFFF5DB);
        shape(dc, 233, 233, a[1], [[-31, -4], [-3, -4], [17, -9], [173, -9], [193, 0], [173, 9], [17, 9], [-3, 4], [-31, 4]], 0x051812);
        shape(dc, 233, 233, a[1], [[-31, -3], [-3, -3], [17, -7], [170, -7], [190, 0], [170, 7], [17, 7], [-3, 3], [-31, 3]], 0xCC9366);
        shape(dc, 233, 233, a[1], [[-31, -2], [-3, -2], [17, -5], [168, -5], [188, 0], [168, 5], [17, 5], [-3, 2], [-31, 2]], 0x0C231C);
        shape(dc, 233, 233, a[1], [[20, -4], [167, -4], [182, 0], [167, 4], [20, 4]], 0xFFF5DB);
        dc.setColor(0x081912, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(233, 233, 13);
        dc.setColor(0xE59960, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(233, 233, 10);
        dc.setColor(0x182F25, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(233, 233, 5);
        dc.setColor(0xFFDEAB, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(233, 233, 2);
    }
    function active(dc) {
        daylight(dc);
        letter(dc, 204, 286, _fontCal, 0xFFF4D9, _dayName);
        letter(dc, 262, 286, _fontCal, 0x102E23, _day);
        letter(dc, 247, 331, _fontSun, 0xFFB47E, _sunset);
        hands(dc);
    }
    function rest(dc, dx, dy) {
        letter(dc, 233+dx, 74+dy, _fontCal, 0xDACBB4, "12");
        letter(dc, 392+dx, 233+dy, _fontCal, 0xDACBB4, "3");
        letter(dc, 233+dx, 392+dy, _fontCal, 0xDACBB4, "6");
        letter(dc, 74+dx, 233+dy, _fontCal, 0xDACBB4, "9");
        dimHands(dc, 233+dx, 233+dy, 0xDACBB4, 0xCF885A);
    }
}
