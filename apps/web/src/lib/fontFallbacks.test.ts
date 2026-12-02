import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";
import {
  FALLBACK_SYSTEMS,
  WEB_FONTS,
  fallbackFamily,
  fontFallbackCss,
} from "./fontFallbacks";

const SRC_DIR = resolve(import.meta.dirname, "..");
const read = (name: string) => readFileSync(resolve(SRC_DIR, name), "utf-8");

function escapeRegExp(text: string): string {
  return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

describe("font fallbacks", () => {
  it("src/fontFallbacks.css is current (run `pnpm --filter web fonts:fallbacks`)", () => {
    expect(read("fontFallbacks.css")).toBe(fontFallbackCss());
  });

  it("app.css imports the fallbacks", () => {
    expect(read("app.css")).toContain('@import "./fontFallbacks.css";');
  });

  it("every font stack naming a web font lists its fallbacks right after it", () => {
    const stacks = [...read("app.css").matchAll(/--font-[a-z]+:\s*([^;]+);/g)].map(
      (m) => m[1].replace(/\s+/g, " ").trim(),
    );
    for (const { family } of WEB_FONTS) {
      const naming = stacks.filter((stack) => stack.startsWith(`"${family}`));
      expect(naming.length, family).toBeGreaterThan(0);
      const fallbacks = FALLBACK_SYSTEMS.map(
        (system) => `"${fallbackFamily(family, system)}"`,
      ).join(", ");
      for (const stack of naming) {
        expect(stack).toMatch(
          new RegExp(`^("${family}[^"]*", )+${escapeRegExp(fallbacks)}, `),
        );
      }
    }
  });
});
