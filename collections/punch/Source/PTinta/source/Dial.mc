import Toybox.Graphics;
import Toybox.WatchUi;
import Toybox.System;
import Toybox.Timer;
import Toybox.Lang;
class Dial {
    function initialize() {}
    var REST=0xA59181;
    var _Inset;
    var _TimeFace;
    function begin() {}
    function halt() {}
    function stop() { halt(); _Inset=null; _TimeFace=null; }
    function target(x,y) {
        if (x>=232 && x<=380 && y>=46 && y<=78) { return 5; }
        if (x>=217 && x<=297 && y>=293 && y<=327) { return 0; }
        if (x>=321 && x<=401 && y>=293 && y<=327) { return 1; }
        if (x>=113 && x<=193 && y>=371 && y<=405) { return 3; }
        if (x>=193 && x<=273 && y>=401 && y<=435) { return 2; }
        if (x>=302 && x<=364 && y>=371 && y<=405) { return 4; }
        return -1;
    }
    function paint(v,dc,clock,cal,date,_Calendar,data) {
        if (_Inset==null) { _Inset=WatchUi.loadResource(Rez.Fonts.Inset); }
        if (_TimeFace==null) { _TimeFace=WatchUi.loadResource(Rez.Fonts.TimeFace); }
        v.center(dc,306,62,_Calendar,date,0x4F4035);
        v.center(dc,313,133,_TimeFace,clock.substring(0,2),0x24201C);
        v.center(dc,313,229,_TimeFace,clock.substring(3,5),0xA83B14);
        v.center(dc,257,310,_Inset,data.steps,0x1D201F);
        v.center(dc,361,310,_Inset,data.miles,0x923014);
        v.center(dc,153,388,_Inset,data.sunset,0x34291D);
        v.center(dc,233,418,_Inset,data.battery,0x1D201F);
        v.center(dc,333,388,_Inset,data.vo2,0x34291D);
    }
}
