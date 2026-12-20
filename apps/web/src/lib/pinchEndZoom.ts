/** How far a pinch must go, in zoom levels (about an 11% spread), to count as
 *  a zoom rather than two fingers drifting. */
const PINCH_MIN_LEVELS = 0.15;

/**
 * The whole zoom level a pinch from `start` to `end` settles on: the nearest
 * one, but always at least the next one in the pinch's direction. Rounding
 * alone, as Leaflet does, sends any pinch of less than half a level (a 1.4x
 * spread) back to the zoom it began at. `start` is between levels when the
 * pinch interrupts a fly-to.
 *
 * `panning` is for two fingers that moved across the map more than they moved
 * apart or together: their drift is only rounded.
 */
export function pinchEndZoom(
  start: number,
  end: number,
  panning: boolean,
): number {
  const levels = end - start;
  if (panning) return Math.round(end);
  if (Math.abs(levels) < PINCH_MIN_LEVELS) return Math.round(start);
  return levels > 0
    ? Math.max(Math.round(end), Math.floor(start) + 1)
    : Math.min(Math.round(end), Math.ceil(start) - 1);
}
