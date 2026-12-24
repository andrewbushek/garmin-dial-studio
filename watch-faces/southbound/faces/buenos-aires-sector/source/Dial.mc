import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.WatchUi;
import Toybox.Math;

class Dial extends BaseDial {
    var _fontCal;
    function initialize() { BaseDial.initialize(); }
    function loadType() {
        _fontCal = WatchUi.loadResource(Rez.Fonts.Cal);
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
        shape(dc, 233, 233, a[0], [[-6, 0], [0, -4], [83, -7], [134, 0], [83, 7], [0, 4]], 0x0B2A47);
        shape(dc, 233, 233, a[0], [[0, 0], [134, 0], [83, 7], [0, 4]], 0x376288);
        shape(dc, 233, 233, a[1], [[-6, 0], [0, -2], [130, -4], [209, 0], [130, 4], [0, 2]], 0x0B2A47);
        shape(dc, 233, 233, a[1], [[0, 0], [209, 0], [130, 4], [0, 2]], 0x376288);
        dc.setColor(0x0B2A47, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(233, 233, 10);
        dc.setColor(0xDEA949, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(233, 233, 5);
    }
    function active(dc) {
        letter(dc, 404, 233, _fontCal, 0x102C49, _day);
        hands(dc);
    }
    function rest(dc, dx, dy) {
        dimHands(dc, 233+dx, 233+dy, 0x97C6E3, 0xD7AD69);
    }
}
