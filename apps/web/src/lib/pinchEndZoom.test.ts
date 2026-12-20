import { describe, expect, it } from "vitest";
import { pinchEndZoom } from "./pinchEndZoom";

describe("pinchEndZoom", () => {
  it.each([
    ["a short pinch goes a level on", 11, 11.3, 12],
    ["a short pinch in goes a level back", 11, 10.7, 10],
    ["a long pinch goes to the nearest level", 11, 13.4, 13],
    ["a long pinch in goes to the nearest level", 11, 8.6, 9],
    ["a drift stays put", 11, 11.1, 11],
    ["from between levels, out goes to the next one", 11.6, 11.9, 12],
    ["from between levels, in goes to the one below", 11.6, 11.3, 11],
    ["from between levels, a drift settles on the nearest", 11.6, 11.65, 12],
  ])("%s", (_name, start, end, zoom) => {
    expect(pinchEndZoom(start, end, false)).toBe(zoom);
  });

  it("only rounds a pan's drift", () => {
    expect(pinchEndZoom(11, 11.4, true)).toBe(11);
    expect(pinchEndZoom(11, 11.6, true)).toBe(12);
  });
});
