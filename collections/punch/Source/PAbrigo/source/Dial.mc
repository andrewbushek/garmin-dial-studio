import Toybox.Graphics;
import Toybox.WatchUi;
import Toybox.System;
import Toybox.Timer;
import Toybox.Lang;
class Dial {
    function initialize() {}
    var REST=0x84A493;
    var _Inset;
    var _Primary;
    var _TimeFace;
    function begin() {}
    function halt() {}
    function stop() { halt(); _Inset=null; _Primary=null; _TimeFace=null; }
    function target(x,y) {
        if (x>=159 && x<=307 && y>=18 && y<=50) { return 5; }
        if (x>=57 && x<=169 && y>=144 && y<=182) { return 0; }
        if (x>=188 && x<=282 && y>=144 && y<=182) { return 1; }
        if (x>=308 && x<=390 && y>=144 && y<=182) { return 2; }
        if (x>=141 && x<=221 && y>=194 && y<=228) { return 3; }
        if (x>=274 && x<=336 && y>=194 && y<=228) { return 4; }
        return -1;
    }
    function paint(v,dc,clock,cal,date,_Calendar,data) {
        if (_Inset==null) { _Inset=WatchUi.loadResource(Rez.Fonts.Inset); }
        if (_Primary==null) { _Primary=WatchUi.loadResource(Rez.Fonts.Primary); }
        if (_TimeFace==null) { _TimeFace=WatchUi.loadResource(Rez.Fonts.TimeFace); }
        v.center(dc,233,34,_Calendar,date,0xD0E3C6);
        v.splitTime(dc,233,98,_TimeFace,clock,0xFFF3D9, 0xFFB264, 0xFFD585);
        v.center(dc,113,163,_Primary,data.steps,0xECF8DC);
        v.center(dc,235,163,_Primary,data.miles,0xFFD08B);
        v.center(dc,349,163,_Primary,data.battery,0xECF8DC);
        v.center(dc,181,211,_Inset,data.sunset,0xFBE4B1);
        v.center(dc,305,211,_Inset,data.vo2,0xD9EEC8);
    }
}
