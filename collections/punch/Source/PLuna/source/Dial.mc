import Toybox.Graphics;
import Toybox.WatchUi;
import Toybox.System;
import Toybox.Timer;
import Toybox.Lang;
class Dial {
    function initialize() {}
    var REST=0x859EB9;
    var _Inset;
    var _Primary;
    var _TimeFace;
    function begin() {}
    function halt() {}
    function stop() { halt(); _Inset=null; _Primary=null; _TimeFace=null; }
    function target(x,y) {
        if (x>=159 && x<=307 && y>=16 && y<=48) { return 5; }
        if (x>=59 && x<=171 && y>=125 && y<=163) { return 0; }
        if (x>=189 && x<=283 && y>=125 && y<=163) { return 1; }
        if (x>=309 && x<=391 && y>=125 && y<=163) { return 2; }
        if (x>=139 && x<=219 && y>=175 && y<=209) { return 3; }
        if (x>=274 && x<=336 && y>=175 && y<=209) { return 4; }
        return -1;
    }
    function paint(v,dc,clock,cal,date,_Calendar,data) {
        if (_Inset==null) { _Inset=WatchUi.loadResource(Rez.Fonts.Inset); }
        if (_Primary==null) { _Primary=WatchUi.loadResource(Rez.Fonts.Primary); }
        if (_TimeFace==null) { _TimeFace=WatchUi.loadResource(Rez.Fonts.TimeFace); }
        v.center(dc,233,32,_Calendar,date,0xBDCDE7);
        v.splitTime(dc,233,88,_TimeFace,clock,0xFFE2AB, 0xEBAB67, 0xE4F6FF);
        v.center(dc,115,144,_Primary,data.steps,0xF5F9FF);
        v.center(dc,236,144,_Primary,data.miles,0xFFD6A5);
        v.center(dc,350,144,_Primary,data.battery,0xF5F9FF);
        v.center(dc,179,192,_Inset,data.sunset,0xF8E9CB);
        v.center(dc,305,192,_Inset,data.vo2,0xD4E9FF);
    }
}
