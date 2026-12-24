class RideField extends RideBase {
    function initialize() {
        RideBase.initialize();
        _bg=0x080c18; _rule=0x384961;
    }
    function speedFirst() { return true; }
    function sizes() {
        return [[49, 67, 20, 0], [34, 44, 14, 134], [27, 36, 11, 222], [20, 27, 9, 294], [16, 22, 7, 348], [12, 16, 5, 392]];
    }
    function full(dc) {
        // Row 24 carries the shared MPH label for current and average speed.
        blit(dc, _labels, 178, 131, 0, 24, 57, 14);
        blit(dc, _labels, 46, 266, 0, _mi ? 72 : 48, 30, 11);
        numerals(dc, _speed, 6, 84, 168, 0, false);
        numerals(dc, _watts, 7, 198, 110, 1, false);
        numerals(dc, _pulse, 129, 198, 110, 1, false);
        numerals(dc, _distance, 4, 285, 75, 3, false);
        numerals(dc, _avgSpeed, 86, 285, 74, 3, false);
        numerals(dc, _avgPulse, 169, 285, 71, 3, false);
    }
}
