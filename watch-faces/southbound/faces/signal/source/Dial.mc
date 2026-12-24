import Toybox.Graphics;
import Toybox.Lang;
import Toybox.System;
import Toybox.WatchUi;
import Toybox.Timer;

class Dial extends BaseDial {
    var _fontCal, _fontDisplay, _fontRest;
    function initialize() { BaseDial.initialize(); }
    function loadType() {
        _fontCal = WatchUi.loadResource(Rez.Fonts.Cal);
        _fontDisplay = WatchUi.loadResource(Rez.Fonts.Display);
        _fontRest = WatchUi.loadResource(Rez.Fonts.Rest);
    }

    // Only changed pixels are packaged for the transient frames. Pose 0 lives on Plate.
    var _frames as Lang.Array = [Rez.Drawables.Twinkle01,
                   Rez.Drawables.Twinkle02,
                   Rez.Drawables.Twinkle03,
                   Rez.Drawables.Twinkle04,
                   Rez.Drawables.Twinkle05,
                   Rez.Drawables.Twinkle06,
                   Rez.Drawables.Twinkle07,
                   Rez.Drawables.Twinkle08,
                   Rez.Drawables.Twinkle09,
                   Rez.Drawables.Twinkle10,
                   Rez.Drawables.Twinkle11,
                   Rez.Drawables.Twinkle12,
                   Rez.Drawables.Twinkle13,
                   Rez.Drawables.Twinkle14,
                   Rez.Drawables.Twinkle15,
                   Rez.Drawables.Twinkle16,
                   Rez.Drawables.Twinkle17,
                   Rez.Drawables.Twinkle18,
                   Rez.Drawables.Twinkle19];
    var _timer = null;
    var _started = 0;
    var _pose = 0;
    var _tile = null;
    function cancel() {
        if (_timer != null) { _timer.stop(); _timer = null; }
        _tile = null;
        _pose = 0;
    }
    function wake() {
        cancel();
        _started = System.getTimer();
        try {
            _timer = new Timer.Timer();
            _timer.start(method(:step), 100, true);
        } catch (e) { cancel(); }
    }
    function step() as Void {
        var elapsed = System.getTimer() - _started;
        if (!_visible || _sleeping || _timer == null || elapsed < 0 || elapsed >= 2000) {
            cancel();
        } else {
            var n = (elapsed / 100).toNumber();
            if (n == _pose) { return; }
            _pose = n;
            _tile = null;
            try { _tile = WatchUi.loadResource(_frames[n-1]); }
            catch (e) { cancel(); }
        }
        WatchUi.requestUpdate();
    }
    function active(dc) {
        if (_tile != null) { dc.drawBitmap(158, 256, _tile); }
        letter(dc, 233, 83, _fontCal, 0xBCC9F4, _date);
        letter(dc, 133, 173, _fontDisplay, 0xF7F5FF, _hh);
        letter(dc, 333, 173, _fontDisplay, 0xC0DDFE, _mm);
    }
    function rest(dc, dx, dy) {
        letter(dc, 233+dx, 213+dy, _fontRest, 0xBFCBE3, _clock);
        letter(dc, 233+dx, 293+dy, _fontCal, 0xB9A8D8, _date);
    }
}
