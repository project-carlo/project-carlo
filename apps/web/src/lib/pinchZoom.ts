import L from "leaflet";
import { pinchEndZoom } from "./pinchEndZoom";

/** The parts of Leaflet's own pinch handler (L.Map.TouchZoom, which its types
 *  leave out) that PinchZoom builds on. */
interface TouchZoomHandler extends L.Handler {
  _map: L.Map & { _animatingZoom?: boolean; _onZoomTransitionEnd(): void };
  _zooming: boolean;
  _moved: boolean;
  _startZoom: number;
  _startDist: number;
  /** The map's centre as the pinch began. */
  _startLatLng: L.LatLng;
  _zoom: number;
  _center: L.LatLng;
  _pinchStartLatLng: L.LatLng;
  _onTouchStart(event: TouchEvent): void;
  _onTouchEnd(): void;
}

type HandlerClass = typeof L.Handler & {
  prototype: TouchZoomHandler;
  extend(props: object): HandlerClass;
};

const TouchZoom = (L.Map as unknown as { TouchZoom: HandlerClass }).TouchZoom;

const PinchZoom = TouchZoom.extend({
  addHooks(this: TouchZoomHandler) {
    TouchZoom.prototype.addHooks!.call(this);
    // A pinch whose second finger lands on an open popup never reaches the
    // map as a touchstart, so each move is offered as a start too. It does
    // nothing while a pinch is already under way.
    L.DomEvent.on(
      this._map.getContainer(),
      "touchmove",
      this._onTouchStart as unknown as L.DomEvent.EventHandlerFn,
      this,
    );
  },

  removeHooks(this: TouchZoomHandler) {
    L.DomEvent.off(
      this._map.getContainer(),
      "touchmove",
      this._onTouchStart as unknown as L.DomEvent.EventHandlerFn,
      this,
    );
    TouchZoom.prototype.removeHooks!.call(this);
  },

  _onTouchStart(this: TouchZoomHandler, event: TouchEvent) {
    if (event.type === "touchstart" && event.touches.length === 2) {
      // Two fingers have only now come to be down, so a pinch still marked as
      // under way is one whose end never arrived.
      this._zooming = false;
      // Leaflet ignores a pinch begun while the last one is still settling (a
      // quarter of a second), so finish that at once.
      if (this._map._animatingZoom) this._map._onZoomTransitionEnd();
    }
    TouchZoom.prototype._onTouchStart.call(this, event);
  },

  _onTouchEnd(this: TouchZoomHandler) {
    if (this._zooming && this._moved) {
      const map = this._map;
      // Where the point between the fingers is, from the map's centre, now
      // and as the pinch began.
      const fromCenter = map
        .project(this._pinchStartLatLng, this._zoom)
        .subtract(map.project(this._center, this._zoom));
      const startFromCenter = map
        .project(this._pinchStartLatLng, this._startZoom)
        .subtract(map.project(this._startLatLng, this._startZoom));
      const moved = fromCenter.distanceTo(startFromCenter);
      const spread =
        this._startDist *
        Math.abs(map.getZoomScale(this._zoom, this._startZoom) - 1);
      const zoom = Math.min(
        Math.max(
          pinchEndZoom(this._startZoom, this._zoom, moved > spread),
          map.getMinZoom(),
        ),
        map.getMaxZoom(),
      );
      // Settle about the point between the fingers, not the map's centre, so
      // what was pinched stays where it was let go.
      this._center = map.unproject(
        map.project(this._pinchStartLatLng, zoom).subtract(fromCenter),
        zoom,
      );
      this._zoom = zoom;
    }
    TouchZoom.prototype._onTouchEnd.call(this);
  },
});

/** Replaces the map's pinch handler with PinchZoom. */
export function installPinchZoom(map: L.Map): void {
  map.touchZoom.disable();
  map.addHandler("touchZoom", PinchZoom);
}
