import Toybox.Activity;
import Toybox.System;
import Toybox.Graphics;
// Local-only data fixtures. This file is never part of either released project.
class Probe extends RideField {
    var _start = null;
    var _callbacks = 0;
    var _last = -1;
    var _target = null;
    var _tw = 0;
    var _th = 0;
    function initialize() { RideField.initialize(); }
    function compute(info as Activity.Info) as Void {
        RideBase.compute(info);
        _callbacks += 1;
        if (_callbacks<4) { System.println("Native data-field callback "+_callbacks+"  "+_speed+" "+_pulse+" "+_watts); }
    }
    function expect(v,expected) {
        if (!v.equals(expected)) { System.println("CHECK FAILED "+v+" expected "+expected); }
    }
    function onUpdate(dc as Graphics.Dc) as Void {
        if (_fonts==null) { onLayout(dc); }
        if (_start==null) { _start=System.getTimer(); }
        var t=(((System.getTimer()-_start)/2000).toNumber())%15;
        var w=246;
        var h=322;
        units(false);
        if (t==0) {
            values(null,null,null,null,null,null);
            expect(_speed,"—"); expect(_pulse,"—"); expect(_avgPulse,"—"); expect(_watts,"—");
            expect(_distance,"—"); expect(_avgSpeed,"—");
        } else if (t==1) {
            values(218,147,138,42735.0,8.67,7.43);
            expect(_speed,"19.4"); expect(_avgSpeed,"16.6"); expect(_distance,"42.7");
            expect(_watts,"218"); expect(_pulse,"147"); expect(_avgPulse,"138");
        } else if (t==2) {
            values(251,153,139,42751.0,9.1,7.44);
            expect(_speed,"20.4"); expect(_avgSpeed,"16.6"); expect(_distance,"42.8");
            expect(_pulse,"153"); expect(_avgPulse,"139");
        } else if (t==3) {
            units(true);
            values(218,147,138,42735.0,8.67,7.43);
            expect(_speed,"19.4"); expect(_avgSpeed,"16.6"); expect(_distance,"26.6");
            expect(_watts,"218"); expect(_pulse,"147"); expect(_avgPulse,"138");
        } else if (t==4) {
            values(0,144,138,42810.0,8.2,7.45);
            expect(_watts,"0"); expect(_pulse,"144");
        } else if (t==5) {
            values(null,null,138,42810.0,0.0,7.45);
            expect(_watts,"—"); expect(_pulse,"—"); expect(_avgPulse,"138"); expect(_speed,"0.0");
        } else if (t==6) {
            values(1260,179,151,186636.0,16.9,9.63);
            expect(_watts,"1260"); expect(_distance,"186.6"); expect(_pulse,"179");
        } else if (t==7) {
            values(218,147,138,42735.0,8.67,7.43);
            w=122; h=62;
        } else if (t==8) {
            values(218,147,138,42735.0,8.67,7.43);
            w=246; h=160;
        } else if (t==9) {
            units(false);
            values(0,0,0,125090.0,12.0,9.0);
            expect(_watts,"0"); expect(_pulse,"—"); expect(_avgPulse,"—");
            expect(_distance,"125.1"); expect(_speed,"26.8"); expect(_avgSpeed,"20.1");
            expect(_speedUnit,"MPH"); expect(_distUnit,"KM");
        } else if (t==10) {
            values(183,121,119,920.0,6.0,5.5);
            onTimerReset();
            expect(_watts,"—"); expect(_pulse,"—"); expect(_avgPulse,"—");
            expect(_distance,"—"); expect(_speed,"—"); expect(_avgSpeed,"—");
        } else if (t==11 || t==12) {
            units(t==12);
            values(205,129,121,16093.44,10.0,5.0);
            expect(_speed,"22.4"); expect(_avgSpeed,"11.2");
            expect(_distance,t==12 ? "10.0" : "16.1");
            expect(_distUnit,t==12 ? "MI" : "KM");
        } else if (t==13) {
            units(true);
            values(0,127,126,0.0,-1.0,0.0);
            expect(_speed,"—"); expect(_avgSpeed,"0.0"); expect(_distance,"0.0");
        } else {
            values(111,122,119,1500.0,4.4704,null);
            expect(_speed,"10.0"); expect(_avgSpeed,"—");
        }
        expect(_speedUnit,"MPH");
        dc.setColor(0x444444,0x444444); dc.clear();
        if (t!=_last) {
            System.println("CASE "+t+" "+dc.getWidth()+"x"+dc.getHeight()+" power "+_watts+" pulse "+_pulse+" avg "+_avgPulse+" dist "+_distance+_distUnit+" speed "+_speed+" avg "+_avgSpeed+_speedUnit+" callbacks "+_callbacks);
            _last=t;
        }
        // Test-only frame index in the host margin, 35 px from the top.
        // The centered 246 x 322 crop starts at y=72. This never enters it.
        dc.setColor(0xFFFFFF,0x444444);
        dc.fillRectangle(181+t*10,35,5,5);
        // Test the unchanged production onUpdate() against a real Dc of this size.
        if (_target==null || _tw != w || _th != h) {
            _target = Graphics.createBufferedBitmap({:width=>w, :height=>h, :colorDepth=>16});
            _tw = w; _th = h;
        }
        var backing = _target.get();
        RideBase.onUpdate(backing.getDc());
        dc.drawBitmap(((dc.getWidth()-w)/2).toNumber(), ((dc.getHeight()-h)/2).toNumber(), backing);
    }
}
