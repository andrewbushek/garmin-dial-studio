import Toybox.Activity;
import Toybox.Graphics;
import Toybox.System;
class Probe extends RideField {
    var _target = null;
    var _tw = 0;
    function initialize() { RideField.initialize(); }
    function compute(info as Activity.Info) as Void {
        RideBase.compute(info);
        System.println("Live data-field callback power "+_watts+" pulse "+_pulse+" avg "+_avgPulse+" dist "+_distance+_distUnit+" speed "+_speed+" avg "+_avgSpeed+_speedUnit);
    }
    function onUpdate(dc as Graphics.Dc) as Void {
        if (_fonts==null) { onLayout(dc); }
        dc.setColor(0x444444,0x444444);dc.clear();
        var w=246; var h=322;
        // Test the unchanged production onUpdate() against a real Dc of this size.
        if (_target==null || _tw != w) {
            _target = Graphics.createBufferedBitmap({:width=>w, :height=>h, :colorDepth=>16});
            _tw = w;
        }
        var backing = _target.get();
        RideBase.onUpdate(backing.getDc());
        dc.drawBitmap(((dc.getWidth()-w)/2).toNumber(), ((dc.getHeight()-h)/2).toNumber(), backing);
    }
}
