import L from "leaflet";

/** How far a pinch must go, in zoom levels (about an 11% spread), to count as
 *  a zoom rather than two fingers drifting as they pan. */
const PINCH_MIN_LEVELS = 0.15;

/**
 * The whole zoom level a pinch from `start` to `end` settles on: the nearest
 * one, but always at least a level on from `start` in the pinch's direction.
 * Rounding alone, as Leaflet does, sends any pinch of less than half a level
 * (a 1.4x spread) back to the zoom it began at.
 */
export function pinchEndZoom(start: number, end: number): number {
  const levels = end - start;
  if (Math.abs(levels) < PINCH_MIN_LEVELS) return start;
  return levels > 0
    ? Math.max(Math.round(end), start + 1)
    : Math.min(Math.round(end), start - 1);
}

/** The parts of Leaflet's own pinch handler (L.Map.TouchZoom, which its types
 *  leave out) that PinchZoom builds on. */
interface TouchZoomHandler extends L.Handler {
  _map: L.Map;
  _zooming: boolean;
  _moved: boolean;
  _startZoom: number;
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
    // Leaflet ignores a pinch whose fingers land while the last one is still
    // settling (a quarter of a second), however long it then goes on. Offered
    // each move as well, it starts as soon as the map is free; it does nothing
    // while a pinch is already under way.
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

  _onTouchEnd(this: TouchZoomHandler) {
    if (this._zooming && this._moved) {
      const map = this._map;
      const zoom = Math.min(
        Math.max(pinchEndZoom(this._startZoom, this._zoom), map.getMinZoom()),
        map.getMaxZoom(),
      );
      // Settle about the point between the fingers, not the map's centre, so
      // what was pinched stays where it was let go.
      const fromCenter = map
        .project(this._pinchStartLatLng, this._zoom)
        .subtract(map.project(this._center, this._zoom));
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
