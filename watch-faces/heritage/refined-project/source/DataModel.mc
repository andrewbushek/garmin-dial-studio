import Toybox.Application;
import Toybox.Complications;
import Toybox.Lang;
import Toybox.Math;
import Toybox.SensorHistory;
import Toybox.ActivityMonitor;
import Toybox.Weather;
import Toybox.System;
import Toybox.Time;
import Toybox.Time.Gregorian;

// All health values come from Garmin. Missing/unsupported values render "--".
// No sample data or network requests exist in the production watch face.
class DataModel {
    var _data = {};
    var _lastMinute = -1;
    var _dirty = true;
    var _registered = false;
    var weatherKind = 0;
    var _types = [
        ["battery", Complications.COMPLICATION_TYPE_BATTERY],
        ["steps", Complications.COMPLICATION_TYPE_STEPS],
        ["run", Complications.COMPLICATION_TYPE_WEEKLY_RUN_DISTANCE],
        ["vo2", Complications.COMPLICATION_TYPE_VO2MAX_RUN],
        ["body", Complications.COMPLICATION_TYPE_BODY_BATTERY],
        ["recovery", Complications.COMPLICATION_TYPE_RECOVERY_TIME],
        ["temp", Complications.COMPLICATION_TYPE_CURRENT_TEMPERATURE],
        ["sunset", Complications.COMPLICATION_TYPE_SUNSET]
    ];
    function initialize() { }
    function openMetric(key) {
        var type = null;
        if (key.equals("date") || key.equals("shortDate")) {
            type = Complications.COMPLICATION_TYPE_DATE;
        } else {
            for (var i=0; i<_types.size(); i+=1) {
                if (key.equals(_types[i][0])) { type = _types[i][1]; break; }
            }
        }
        if (type == null) { return false; }
        try {
            // Launch even when the value is unavailable; Garmin's app may
            // explain missing data. Garmin chooses the destination screen.
            Complications.exitTo(new Complications.Id(type));
            return true;
        } catch (e) { return false; }
    }
    function start() {
        if (_registered) { return; }
        try {
            Complications.registerComplicationChangeCallback(method(:changed));
            for (var i=0; i<_types.size(); i+=1) {
                try { Complications.subscribeToUpdates(new Complications.Id(_types[i][1])); }
                catch (e) { /* Unsupported fields remain blank; other fields still work. */ }
            }
            _registered = true;
        } catch (e) { /* Minute polling still works if subscription setup is unavailable. */ }
    }
    function stop() {
        try { Complications.unsubscribeFromAllUpdates(); } catch (e) { }
        _registered = false;
    }
    function changed(id as Complications.Id) as Void { _dirty = true; }
    function invalidate() { _dirty = true; }
    function update() {
        var minute = (Time.now().value()/60).toNumber();
        if (!_dirty && minute == _lastMinute) { return; }
        _lastMinute = minute; _dirty = false;
        for (var i=0; i<_types.size(); i+=1) {
            var name = _types[i][0];
            _data[name] = null; // Do not retain stale health/weather readings after loss.
            try { _data[name] = Complications.getComplication(new Complications.Id(_types[i][1])).value; }
            catch (e) { }
        }
        // A watch battery reading is always local, even if its complication is absent.
        if (_data["battery"] == null) { _data["battery"] = System.getSystemStats().battery; }
        // Use the actual daily step count, not a complication's presentation
        // value. The suffix is added here exactly once and never guessed.
        try {
            var info = ActivityMonitor.getInfo();
            if (info.steps != null && info.steps >= 0) { _data["steps"] = info.steps; }
        } catch (e) { }
        weatherKind = 0;
        try {
            var weather = Weather.getCurrentConditions();
            if (weather != null && weather.observationTime != null) {
                var weatherAge = Time.now().value()-weather.observationTime.value();
                if (weatherAge >= 0 && weatherAge <= 7200) {
                    var c = weather.condition;
                    if (c == 0 || c == 40) { weatherKind = 1; }
                    else if (c == 1 || c == 22 || c == 23) { weatherKind = 2; }
                    else if (c == 2 || c == 20) { weatherKind = 3; }
                    else if (c == 3 || c == 11 || c == 14 || c == 15 || c == 24 || c == 25 || c == 26) { weatherKind = 4; }
                    else if (c == 6 || c == 12) { weatherKind = 5; }
                    else if (c == 4 || c == 16 || c == 17 || c == 48) { weatherKind = 6; }
                    if (_data["temp"] == null) { _data["temp"] = weather.temperature; }
                }
            }
        } catch (e) { }
        // A missing complication can still have a recent, real sensor-history value.
        if (_data["body"] == null && SensorHistory has :getBodyBatteryHistory) {
            try {
                var iter = SensorHistory.getBodyBatteryHistory({:period => 5, :order => SensorHistory.ORDER_NEWEST_FIRST});
                var sample = iter.next();
                while (sample != null) {
                    var age = Time.now().value() - sample.when.value();
                    if (age >= 0 && age <= 1800 && sample.data != null && sample.data >= 0 && sample.data <= 100) {
                        _data["body"] = sample.data;
                        break;
                    }
                    sample = iter.next();
                }
            } catch (e) { }
        }
    }
    function fraction(key) {
        var value = _data[key];
        if (value == null) { return 0.0; }
        var goal = 100.0;
        if (key.equals("steps")) {
            try { goal = ActivityMonitor.getInfo().stepGoal; } catch (e) { return 0.0; }
        }
        if (goal == null || goal <= 0) { return 0.0; }
        var fraction = value/goal.toFloat();
        return fraction < 0.0 ? 0.0 : (fraction > 1.0 ? 1.0 : fraction);
    }
    function setting(name) {
        var value = Application.Properties.getValue(name);
        return (value == null) ? 0 : value;
    }
    function miles() {
        var unit = setting("DistanceUnits");
        return unit == 1 || (unit == 0 && System.getDeviceSettings().distanceUnits == System.UNIT_STATUTE);
    }
    function fahrenheit() {
        var unit = setting("TemperatureUnits");
        return unit == 2 || (unit == 0 && System.getDeviceSettings().temperatureUnits == System.UNIT_STATUTE);
    }
    function clock(hour, minute) {
        if (!System.getDeviceSettings().is24Hour) {
            hour = hour % 12; if (hour == 0) { hour = 12; }
        }
        return hour.format("%02d") + ":" + minute.format("%02d");
    }
    function text(key) {
        var now = System.getClockTime();
        if (key.equals("time")) { return clock(now.hour, now.min); }
        if (key.equals("date") || key.equals("shortDate")) {
            var date = Gregorian.info(Time.now(), Time.FORMAT_SHORT);
            var days = ["SUN","MON","TUE","WED","THU","FRI","SAT"];
            var months = ["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"];
            var result = days[date.day_of_week-1] + " " + date.day.format("%d");
            if (key.equals("date")) { result += " " + months[date.month-1]; }
            return result;
        }
        var value = _data[key];
        if (value == null) { return "--"; }
        if (!(value instanceof Lang.Number) && !(value instanceof Lang.Float) && !(value instanceof Lang.Double) && !(value instanceof Lang.Long)) { return "--"; }
        if (key.equals("temp")) {
            var temp = fahrenheit() ? value*1.8+32 : value;
            return Math.round(temp).toNumber().format("%d") + "°";
        }
        if (value < 0) { return "--"; }
        if (key.equals("battery")) { return Math.round(value).toNumber().format("%d") + "%"; }
        if (key.equals("steps")) {
            var n = value.toNumber();
            if (n < 1000) { return n.format("%d"); }
            if (n >= 100000) { return (n/1000).toNumber().format("%d") + "k"; }
            return (Math.floor(n/100.0)/10.0).format("%.1f") + "k";
        }
        if (key.equals("run")) {
            var isMiles = miles();
            var distance = value / (isMiles ? 1609.344 : 1000.0);
            var unit = (Theme.MIP && Theme.ANALOG ? "" : " ") + (isMiles ? "mi" : "km");
            if (distance >= 100) { return Math.round(distance).toNumber().format("%d") + unit; }
            return distance.format("%.1f") + unit;
        }
        if (key.equals("recovery")) {
            if (value == 0) { return "0h"; }
            if (value < 60) { return value.toNumber().format("%d") + "m"; }
            return Math.ceil(value/60.0).toNumber().format("%d") + "h";
        }
        if (key.equals("sunset")) {
            var seconds = value.toNumber();
            if (seconds >= 86400) { return "--"; }
            return clock((seconds/3600).toNumber(), ((seconds%3600)/60).toNumber());
        }
        return Math.round(value).toNumber().format("%d");
    }
}
