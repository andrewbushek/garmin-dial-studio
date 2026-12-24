import Toybox.Application;
import Toybox.Activity;
import Toybox.Graphics;
import Toybox.Lang;
import Toybox.Math;
import Toybox.System;
import Toybox.WatchUi;

class RideApp extends Application.AppBase {
    function initialize() { AppBase.initialize(); }
    function getInitialView() { return [new RideField()]; }
}

// One native activity data field. There is no recording, communication or sensor session.
class RideBase extends WatchUi.DataField {
    var _speed = "—";
    var _avgSpeed = "—";
    var _pulse = "—";
    var _avgPulse = "—";
    var _distance = "—";
    var _watts = "—";
    const _speedUnit = "MPH";
    var _distUnit = "KM";
    var _mi = false;
    var _fonts as Lang.Array?;
    var _x = 0;
    var _y = 0;
    var _w = 246;
    var _h = 322;
    var _bg, _rule;
    function initialize() {
        DataField.initialize();
        readSettings();
    }
    function readSettings() {
        var s = System.getDeviceSettings();
        units(s.distanceUnits == System.UNIT_STATUTE);
    }
    function units(mi) {
        _mi = mi;
        _distUnit = mi ? "MI" : "KM";
    }
    function one(v) {
        var n = Math.round(v * 10.0).toNumber();
        return (n/10).toNumber().format("%d") + "." + (n%10).format("%d");
    }
    function velocity(v) {
        // Garmin supplies both speeds in m/s. One mph is exactly 0.44704 m/s.
        return v != null && v >= 0 ? one(v / 0.44704) : "—";
    }
    function bpm(v) {
        return v != null && v > 0 ? v.toNumber().format("%d") : "—";
    }
    function values(power, pulse, avgPulse, distance, speed, avgSpeed) {
        // No averaging, estimation, stale samples or synthetic sensor values.
        _watts = power != null && power >= 0 ? power.toNumber().format("%d") : "—";
        _pulse = bpm(pulse);
        _avgPulse = bpm(avgPulse);
        _distance = distance != null && distance >= 0 ? one(distance/(_mi ? 1609.344 : 1000.0)) : "—";
        _speed = velocity(speed);
        _avgSpeed = velocity(avgSpeed);
    }
    function compute(info as Activity.Info) as Void {
        readSettings();
        values(info.currentPower, info.currentHeartRate, info.averageHeartRate,
               info.elapsedDistance, info.currentSpeed, info.averageSpeed);
    }
    function onTimerReset() as Void {
        values(null,null,null,null,null,null);
    }
    function box(dc,x,y,w,h,ink) {
        dc.setColor(ink, Graphics.COLOR_TRANSPARENT);
        dc.fillRectangle(_x+x, _y+y, w, h);
    }
    // Each sprite is already rasterized at its displayed size. The numeric sheets
    // include 0-9, decimal point and em dash, in two rows of six per size.
    var _plane;
    var _digits;
    var _labels;
    function onLayout(dc) {
        if (_fonts == null) {
            _plane = WatchUi.loadResource(Rez.Drawables.Plate);
            _digits = WatchUi.loadResource(Rez.Drawables.Digits);
            _labels = WatchUi.loadResource(Rez.Drawables.Labels);
            // Each row stores the digit width, height, point width and sheet offset.
            _fonts = sizes();
        }
    }
    function sizes() { return []; }
    function blit(dc, image, x, y, sx, sy, w, h) {
        dc.setClip(_x+x, _y+y, w, h);
        dc.drawBitmap(_x+x-sx, _y+y-sy, image);
        dc.clearClip();
    }
    function numerals(dc, value, x, y, width, level, baseline) {
        var specs = _fonts as Lang.Array<Lang.Array<Lang.Number> >;
        var height = specs[level][1];
        var chars = value.toCharArray() as Lang.Array<Lang.Char>;
        var hasDot = (value.find(".") != null);
        var n = chars.size();
        var row = specs[level];
        var length = n * row[0] + (hasDot ? row[2] - row[0] : 0);
        while (length > width && level < 5) {
            level += 1;
            row = specs[level];
            length = n * row[0] + (hasDot ? row[2] - row[0] : 0);
        }
        if (length > width) {
            chars = "—".toCharArray();
            n = 1;
            length = row[0];
        }
        if (baseline && chars[0] != '—') {
            x += width - length;
            y += height - row[1];
        } else {
            x += ((width - length) / 2).toNumber();
            y += ((height - row[1]) / 2).toNumber();
        }
        for (var i=0; i<n; i+=1) {
            var ch = chars[i];
            var index = ch=='.' ? 10 : (ch=='—' ? 11 : ch.toNumber() - 48);
            var advance = index == 10 ? row[2] : row[0];
            blit(dc, _digits, x, y, (index % 6)*row[0],
                row[3]+(index>=6 ? row[1] : 0), advance, row[1]);
            x += advance;
        }
    }
    function compactTitle(dc,x,y,row) {
        blit(dc, _labels, x-46, y, 0, 96+row*14, 92, 14);
    }
    function tile(dc, x, y, w, h, code, value) {
        compactTitle(dc, x+(w/2).toNumber(), y+5, code);
        var face = h>=74 ? 2 : (h>=55 ? 3 : 4);
        var specs = _fonts as Lang.Array<Lang.Array<Lang.Number> >;
        var top = y+20+((h-20-specs[face][1])/2).toNumber();
        numerals(dc, value, x+2, top, w-4, face, false);
    }
    function narrow(dc) {
        var spd = 1; // SPEED MPH in the compact label sheet
        var dist = _mi ? 3 : 2;
        var first = speedFirst();
        var head = first ? spd : dist;
        var reading = first ? _speed : _distance;
        if (_w<185 || _h<48) {
            if (_h>=48) {
                tile(dc,0,0,_w,_h,head,reading);
            } else if (_h>=20) {
                var specs = _fonts as Lang.Array<Lang.Array<Lang.Number> >;
                var start = _w>=185 ? 94 : 0;
                if (start>0) { compactTitle(dc, 47, ((_h-14)/2).toNumber(), head); }
                numerals(dc, reading, start, ((_h-specs[5][1])/2).toNumber(), _w-start, 5, false);
            }
            return;
        }
        var row=_h>=120 ? (_h/2).toNumber() : _h;
        var half=(_w/2).toNumber();
        tile(dc,0,0,half,row,head,reading);
        tile(dc,half,0,_w-half,row,4,_pulse);
        box(dc,half,7,1,_h-14,_rule);
        if (_h>=120) {
            box(dc,7,row,_w-14,1,_rule);
            tile(dc,0,row,half,_h-row,first ? dist : spd,first ? _distance : _speed);
            tile(dc,half,row,_w-half,_h-row,5,_watts);
        }
    }
    function speedFirst() { return true; }
    function full(dc) {}
    function paint(dc,x,y,w,h) {
        _x=x; _y=y; _w=w; _h=h;
        if (w==246 && h==322) {
            dc.drawBitmap(x,y,_plane);
            full(dc);
        } else {
            // This empty area of the numeric sheet has exactly the glyphs' background.
            // Reusing it avoids a color seam between RGB565 resources and solid fills.
            for (var top=0; top<h; top+=112) {
                for (var left=0; left<w; left+=128) {
                    var sw=w-left<128 ? w-left : 128;
                    var sh=h-top<112 ? h-top : 112;
                    blit(dc, _digits, left, top, 136, 310, sw, sh);
                }
            }
            narrow(dc);
        }
    }
    function onUpdate(dc as Graphics.Dc) as Void {
        if (_fonts==null) { onLayout(dc); }
        paint(dc,0,0,dc.getWidth(),dc.getHeight());
    }
}

