class RideField extends RideBase {
    function initialize() {
        RideBase.initialize();
        _bg=0xfff9ed; _rule=0xbcc1b2;
    }
    function speedFirst() { return false; }
    function sizes() {
        return [[53, 65, 22, 0], [42, 49, 17, 130], [32, 40, 13, 228], [21, 28, 9, 308], [17, 23, 7, 364], [13, 17, 5, 410]];
    }
    function full(dc) {
        // Row 24 carries the shared MPH label for current and average speed.
        blit(dc, _labels, 11, 243, 0, 24, 42, 10);
        blit(dc, _labels, 193, 83, 0, _mi ? 72 : 48, 43, 21);
        numerals(dc, _distance, 6, 39, 185, 0, true);
        numerals(dc, _watts, 95, 127, 141, 1, false);
        numerals(dc, _speed, 70, 224, 75, 3, false);
        numerals(dc, _avgSpeed, 158, 224, 75, 3, false);
        numerals(dc, _pulse, 70, 274, 75, 3, false);
        numerals(dc, _avgPulse, 158, 274, 75, 3, false);
    }
}
