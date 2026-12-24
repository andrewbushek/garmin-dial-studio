import Toybox.Lang;
import Toybox.WatchUi;

// Garmin watch faces receive a touch-and-hold event in normal face mode.
// onTap is only for the watch-face configuration screen, not navigation.
class FaceDelegate extends WatchUi.WatchFaceDelegate {
    var _view;
    function initialize(view) {
        WatchFaceDelegate.initialize();
        _view = view;
    }
    function onPress(event as WatchUi.ClickEvent) as Boolean {
        var point = event.getCoordinates();
        return _view.openMetricAt(point[0], point[1]);
    }
}
