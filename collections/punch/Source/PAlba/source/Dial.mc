import Toybox.Graphics;
import Toybox.WatchUi;
import Toybox.System;
import Toybox.Timer;
import Toybox.Lang;
class Dial {
    function initialize() {}
    var REST=0xA78E7B;
    var _Inset;
    var _Primary;
    var _TimeFace;
    function begin() {}
    function halt() {}
    function stop() { halt(); _Inset=null; _Primary=null; _TimeFace=null; }
    function target(x,y) {
        if (x>=159 && x<=307 && y>=319 && y<=351) { return 5; }
        if (x>=69 && x<=181 && y>=348 && y<=386) { return 0; }
        if (x>=191 && x<=285 && y>=348 && y<=386) { return 1; }
        if (x>=306 && x<=388 && y>=348 && y<=386) { return 2; }
        if (x>=143 && x<=223 && y>=403 && y<=437) { return 3; }
        if (x>=268 && x<=330 && y>=403 && y<=437) { return 4; }
        return -1;
    }
    function paint(v,dc,clock,cal,date,_Calendar,data) {
        if (_Inset==null) { _Inset=WatchUi.loadResource(Rez.Fonts.Inset); }
        if (_Primary==null) { _Primary=WatchUi.loadResource(Rez.Fonts.Primary); }
        if (_TimeFace==null) { _TimeFace=WatchUi.loadResource(Rez.Fonts.TimeFace); }
        v.splitTime(dc,233,280,_TimeFace,clock,0xFFF1DB, 0xFCA868, 0xFFD198);
        v.center(dc,233,335,_Calendar,date,0xF7CAA0);
        v.center(dc,125,367,_Primary,data.steps,0xFFF2D8);
        v.center(dc,238,367,_Primary,data.miles,0xFFB77E);
        v.center(dc,347,367,_Primary,data.battery,0xFFF2D8);
        v.center(dc,183,420,_Inset,data.sunset,0xFFE1B4);
        v.center(dc,299,420,_Inset,data.vo2,0xFFD2A2);
    }
}
