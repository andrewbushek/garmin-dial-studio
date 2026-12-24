import Toybox.Application;
import Toybox.WatchUi;

class CollectionApp extends Application.AppBase {
    var _view;
    function initialize() { AppBase.initialize(); }
    function getInitialView() {
        _view = new FaceView();
        return [_view, new FaceDelegate(_view)];
    }
    function onSettingsChanged() {
        if (_view != null) { _view.invalidateData(); }
        WatchUi.requestUpdate();
    }
    function onStop(state) {
        if (_view != null) { _view.shutdown(); }
    }
}
