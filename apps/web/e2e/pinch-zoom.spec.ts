import { devices, expect, test, type CDPSession, type Page } from "@playwright/test";

const { viewport, deviceScaleFactor, hasTouch, isMobile, userAgent } =
  devices["Pixel 7"];
test.use({ viewport, deviceScaleFactor, hasTouch, isMobile, userAgent });

const START_ZOOM = 11;
const FINGERS = { x: 200, y: 550 };

async function openMap(page: Page): Promise<CDPSession> {
  await page.goto(`/?lat=43.15&lng=-77.6&z=${START_ZOOM}`);
  await expect(page.locator(".leaflet-marker-icon").first()).toBeVisible({
    timeout: 15_000,
  });
  return page.context().newCDPSession(page);
}

/** Two fingers moving from `from` to `to` pixels apart, and `up` the screen,
 *  then lifted. */
async function pinch(
  cdp: CDPSession,
  from: number,
  to: number,
  { steps = 25, up = 0 } = {},
) {
  const fingers = (done: number) => {
    const apart = from + (to - from) * done;
    const y = FINGERS.y - up * done;
    return [
      { x: FINGERS.x, y: y - apart / 2, id: 0 },
      { x: FINGERS.x, y: y + apart / 2, id: 1 },
    ];
  };
  await cdp.send("Input.dispatchTouchEvent", {
    type: "touchStart",
    touchPoints: fingers(0),
  });
  for (let step = 1; step <= steps; step++) {
    await cdp.send("Input.dispatchTouchEvent", {
      type: "touchMove",
      touchPoints: fingers(step / steps),
    });
    await new Promise((resolve) => setTimeout(resolve, 16));
  }
  await cdp.send("Input.dispatchTouchEvent", {
    type: "touchEnd",
    touchPoints: [],
  });
}

const atZoom = (zoom: number) => new RegExp(`[?&]z=${zoom}(&|$)`);

for (const { name, from, to, zoom } of [
  { name: "a short pinch out zooms in a level", from: 150, to: 190, zoom: 12 },
  { name: "a short pinch in zooms out a level", from: 190, to: 150, zoom: 10 },
  { name: "a long pinch out goes as far as it went", from: 60, to: 240, zoom: 13 },
]) {
  test(name, async ({ page }) => {
    const cdp = await openMap(page);
    await pinch(cdp, from, to);
    // The settled view replaces the one in the link, whose longitude it can't
    // share: the fingers aren't at the map's centre.
    await expect(page).not.toHaveURL(/[?&]lng=-77\.6(&|$)/);
    await expect(page).toHaveURL(atZoom(zoom));
  });
}

test("quick pinches one after another each zoom", async ({ page }) => {
  const cdp = await openMap(page);
  // Each is over before the one before it would have settled.
  await pinch(cdp, 150, 190, { steps: 4 });
  await pinch(cdp, 150, 190, { steps: 4 });
  await pinch(cdp, 150, 190, { steps: 4 });
  await expect(page).toHaveURL(atZoom(14));
});

test("two fingers panning keep the zoom, though they drift apart", async ({
  page,
}) => {
  const cdp = await openMap(page);
  await pinch(cdp, 140, 165, { up: 200 });
  await expect(page).not.toHaveURL(/[?&]lat=43\.15(&|$)/);
  await expect(page).toHaveURL(atZoom(START_ZOOM));
});
