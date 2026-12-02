/**
 * Writes src/fontFallbacks.css, the size-matched system-serif fallbacks for
 * Cardo and EB Garamond (see src/lib/fontFallbacks.ts). Re-run with
 * `pnpm --filter web fonts:fallbacks` after changing which weights app.css
 * loads or upgrading @capsizecss/metrics; fontFallbacks.test.ts fails until
 * the file is current.
 */
import { writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fontFallbackCss } from "../src/lib/fontFallbacks";

const OUT = resolve(import.meta.dirname, "..", "src", "fontFallbacks.css");
writeFileSync(OUT, fontFallbackCss(), "utf-8");
console.log(`Wrote ${OUT}`);
