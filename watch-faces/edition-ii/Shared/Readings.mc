import Toybox.ActivityMonitor;
import Toybox.Complications;
import Toybox.Lang;
import Toybox.Math;
import Toybox.System;
import Toybox.Time;
import Toybox.Time.Gregorian;

// Same data sources as Together, restricted to the five fields on this dial.
// The watch owns all readings. Never persist a last-known or sample value.
class Readings {
    var types as Array = [
        Complications.COMPLICATION_TYPE_STEPS,
        Complications.COMPLICATION_TYPE_WEEKLY_RUN_DISTANCE,
        Complications.COMPLICATION_TYPE_BATTERY,
        Complications.COMPLICATION_TYPE_SUNSET,
        Complications.COMPLICATION_TYPE_VO2MAX_RUN
    ];
    var steps = "--";
    var miles = "--";
    var battery = "--";
    var sunset = "--";
    var vo2 = "--";
    var _minute = -1;

    function initialize() {}
    function expire() { _minute = -1; }
    function numeric(v) {
        return (v instanceof Lang.Number) || (v instanceof Lang.Float) ||
            (v instanceof Lang.Long) || (v instanceof Lang.Double);
    }
    function getValue(i) {
        try {
            var c = Complications.getComplication(new Complications.Id(types[i]));
            if (c != null && numeric(c.value) && c.value >= 0) { return c.value; }
        } catch (e) {}
        return null;
    }
    function formatClock(h,m,is24) {
        if (!is24) { h = h % 12; if (h == 0) { h = 12; } }
        return h.format("%02d") + ":" + m.format("%02d");
    }
    function clock(h,m) { return formatClock(h,m,System.getDeviceSettings().is24Hour); }
    function dateString(cal) {
        var days = ["SUN","MON","TUE","WED","THU","FRI","SAT"];
        var months = ["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"];
        return days[cal.day_of_week-1] + " " + months[cal.month-1] + " " + cal.day.format("%02d");
    }
    function stepCount(v) {
        if (!numeric(v) || v < 0 || v > 999999) { return "--"; }
        var n = v.toNumber();
        if (n < 1000) { return n.format("%d"); }
        if (n >= 100000) { return (n/1000).toNumber().format("%d") + "k"; }
        return (n/1000).toNumber().format("%d") + "," + (n%1000).format("%03d");
    }
    function runMiles(v,startDay) {
        // The complication follows the watch's week. Never label a week
        // beginning on a different day as Monday's total.
        if (startDay != Gregorian.DAY_MONDAY || !numeric(v) || v < 0) { return "--"; }
        var dist = v / 1609.344;
        if (dist > 9999) { return "--"; }
        return dist >= 999.95 ? Math.round(dist).toNumber().format("%d") : dist.format("%.1f");
    }
    function batteryText(v) {
        if (!numeric(v) || v < 0 || v > 100) { return "--"; }
        return Math.round(v).toNumber().format("%d") + "%";
    }
    function sunsetText(v) {
        if (!numeric(v) || v < 0 || v >= 86400) { return "--"; }
        var seconds = v.toNumber();
        return clock((seconds/3600).toNumber(),((seconds%3600)/60).toNumber());
    }
    function oxygen(v) {
        if (!numeric(v) || v <= 0 || v > 999) { return "--"; }
        return Math.round(v).toNumber().format("%d");
    }
    function update(now) {
        var minute = (now.value()/60).toNumber();
        if (minute == _minute) { return; }
        _minute = minute;
        var daily = null;
        try { daily = ActivityMonitor.getInfo().steps; } catch (e) {}
        if (!numeric(daily) || daily < 0) { daily = getValue(0); }
        steps = stepCount(daily);
        var first = null;
        try { first = System.getDeviceSettings().firstDayOfWeek; } catch (e) {}
        miles = runMiles(getValue(1),first);
        var charge = getValue(2);
        if (charge == null || charge > 100) {
            try { charge = System.getSystemStats().battery; } catch (e) {}
        }
        battery = batteryText(charge);
        sunset = sunsetText(getValue(3));
        vo2 = oxygen(getValue(4));
    }
}

