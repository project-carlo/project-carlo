/**
 * Size-matched fallbacks for the site's web fonts. The fontsource faces use
 * `font-display: swap`, so text first draws in a system serif and redraws
 * when Cardo or EB Garamond arrives. A plain Georgia is wider and taller than
 * either, so lines rewrapped and the page jumped. Each face here is a system
 * serif scaled (`size-adjust`) to the web font's average letter width, with
 * its ascent, descent and line gap set to the web font's, so the swap changes
 * the letterforms but barely moves the text.
 *
 * The numbers come from Capsize's metrics for the Google Fonts builds, the
 * same files fontsource ships. `pnpm --filter web fonts:fallbacks` writes them
 * to src/fontFallbacks.css; fontFallbacks.test.ts fails if that file is stale.
 *
 * Used only by that script and its test, never by the app, so the metrics
 * never reach the browser.
 */
import { createFontStack, type FontMetrics } from "@capsizecss/core";
import cardo400 from "@capsizecss/metrics/cardo/regular";
import cardo400Italic from "@capsizecss/metrics/cardo/italic";
import cardo700 from "@capsizecss/metrics/cardo/700";
import garamond400 from "@capsizecss/metrics/eBGaramond/regular";
import garamond400Italic from "@capsizecss/metrics/eBGaramond/italic";
import garamond500 from "@capsizecss/metrics/eBGaramond/500";
import garamond600 from "@capsizecss/metrics/eBGaramond/600";
import garamond700 from "@capsizecss/metrics/eBGaramond/700";
import garamond700Italic from "@capsizecss/metrics/eBGaramond/700italic";
import georgia400 from "@capsizecss/metrics/georgia/regular";
import georgia400Italic from "@capsizecss/metrics/georgia/italic";
import georgia700 from "@capsizecss/metrics/georgia/700";
import georgia700Italic from "@capsizecss/metrics/georgia/700italic";
import noto400 from "@capsizecss/metrics/notoSerif/regular";
import noto400Italic from "@capsizecss/metrics/notoSerif/italic";
import noto500 from "@capsizecss/metrics/notoSerif/500";
import noto600 from "@capsizecss/metrics/notoSerif/600";
import noto700 from "@capsizecss/metrics/notoSerif/700";
import noto700Italic from "@capsizecss/metrics/notoSerif/700italic";

/** One weight and style of a web font, and the system faces standing in for
 *  it. Georgia has only regular and bold, so its regular stands in up to 500
 *  and its bold from 600, each scaled to that weight's width. */
interface Variant {
  weight: number;
  style: "normal" | "italic";
  font: FontMetrics;
  georgia: FontMetrics;
  noto: FontMetrics;
}

/** A web font's family, as app.css names it, and the weights and styles its
 *  fontsource imports load. */
interface WebFont {
  family: string;
  variants: Variant[];
}

/** The system serifs the fallbacks are built on, in the order the font
 *  stacks try them: Georgia on Windows, macOS and iOS, then Noto Serif, the
 *  serif on Android, ChromeOS and many Linux desktops. A face whose `local()`
 *  font is missing is skipped, and the browser moves on to the next family in
 *  the stack. */
export const FALLBACK_SYSTEMS = ["Georgia", "Noto Serif"] as const;

export const WEB_FONTS: WebFont[] = [
  {
    // Cardo's latin-400, 400-italic and 700 files (app.css).
    family: "Cardo",
    variants: [
      { weight: 400, style: "normal", font: cardo400, georgia: georgia400, noto: noto400 },
      { weight: 400, style: "italic", font: cardo400Italic, georgia: georgia400Italic, noto: noto400Italic },
      { weight: 700, style: "normal", font: cardo700, georgia: georgia700, noto: noto700 },
    ],
  },
  {
    // A variable font, so any weight; these are the ones the app sets
    // (font-normal, font-medium, font-semibold, bold).
    family: "EB Garamond",
    variants: [
      { weight: 400, style: "normal", font: garamond400, georgia: georgia400, noto: noto400 },
      { weight: 400, style: "italic", font: garamond400Italic, georgia: georgia400Italic, noto: noto400Italic },
      { weight: 500, style: "normal", font: garamond500, georgia: georgia400, noto: noto500 },
      { weight: 600, style: "normal", font: garamond600, georgia: georgia700, noto: noto600 },
      { weight: 700, style: "normal", font: garamond700, georgia: georgia700, noto: noto700 },
      { weight: 700, style: "italic", font: garamond700Italic, georgia: georgia700Italic, noto: noto700Italic },
    ],
  },
];

/** The family name of a web font's fallback built on one system serif, as
 *  Capsize names it and app.css's font stacks list it. */
export function fallbackFamily(
  family: string,
  system: (typeof FALLBACK_SYSTEMS)[number],
): string {
  return `${family} Fallback: ${system}`;
}

/** The @font-face rules for every fallback, as src/fontFallbacks.css holds
 *  them. */
export function fontFallbackCss(): string {
  const rules: string[] = [];
  for (const { family, variants } of WEB_FONTS) {
    for (const variant of variants) {
      const { fontFaces } = createFontStack(
        [{ ...variant.font, familyName: family }, variant.georgia, variant.noto],
        {
          fontFaceProperties: {
            fontWeight: String(variant.weight),
            fontStyle: variant.style,
          },
        },
      );
      rules.push(fontFaces);
    }
  }
  return (
    "/* Generated by scripts/generate-font-fallbacks.ts from src/lib/fontFallbacks.ts;\n" +
    " * do not edit by hand. */\n" +
    rules.join("\n") +
    "\n"
  );
}
