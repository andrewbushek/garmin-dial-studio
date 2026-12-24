import Toybox.Graphics;
import Toybox.WatchUi;
import Toybox.System;
import Toybox.Timer;
import Toybox.Lang;
class Dial {
    function initialize() {}
    var REST=0x9C9780;
    var _Detail;
    var _Primary;
    var _TimeFace;
    function begin() {}
    function halt() {}
    function stop() { halt(); _Detail=null; _Primary=null; _TimeFace=null; }
    function target(x,y) {
        if (x>=159 && x<=307 && y>=17 && y<=49) { return 5; }
        if (x>=63 && x<=175 && y>=318 && y<=356) { return 0; }
        if (x>=190 && x<=284 && y>=318 && y<=356) { return 1; }
        if (x>=309 && x<=391 && y>=318 && y<=356) { return 2; }
        if (x>=132 && x<=222 && y>=376 && y<=414) { return 3; }
        if (x>=276 && x<=338 && y>=376 && y<=414) { return 4; }
        return -1;
    }
    function paint(v,dc,clock,cal,date,_Calendar,data) {
        if (_Detail==null) { _Detail=WatchUi.loadResource(Rez.Fonts.Detail); }
        if (_Primary==null) { _Primary=WatchUi.loadResource(Rez.Fonts.Primary); }
        if (_TimeFace==null) { _TimeFace=WatchUi.loadResource(Rez.Fonts.TimeFace); }
        v.center(dc,233,33,_Calendar,date,0x465645);
        v.splitTime(dc,233,89,_TimeFace,clock,0x183B34, 0xBA4022, 0x183B34);
        v.center(dc,119,337,_Primary,data.steps,0x17372E);
        v.center(dc,237,337,_Primary,data.miles,0x9E3217);
        v.center(dc,350,337,_Primary,data.battery,0x17372E);
        v.center(dc,177,395,_Detail,data.sunset,0x213F36);
        v.center(dc,307,395,_Detail,data.vo2,0x213F36);
    }
}
