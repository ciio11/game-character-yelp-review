// A knight's one-star Yelp review of the player holding the controller.
// Running this writes the review line to /output/entry.txt for judging.

import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const REVIEW =
  "\u2605\u2606\u2606\u2606\u2606 He steers me into walls for ten minutes, " +
  "calls it exploring, then Googles the puzzle. I am a sworn knight, " +
  "not a Roomba with trauma. Would not be controlled again.";

// The brief caps the review at 199 characters on a single line, and it
// has to open with its star rating, so refuse to write anything else.
function guard(line: string): void {
  if (line.length === 0 || line.length > 199) {
    throw new Error(`review must be 1-199 characters, got ${line.length}`);
  }
  if (line.includes("\n")) {
    throw new Error("review must stay on one line");
  }
  if (!line.startsWith("\u2605")) {
    throw new Error("review must open with its star rating");
  }
}

guard(REVIEW);
const folder = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(folder, { recursive: true });
const target = join(folder, "entry.txt");
writeFileSync(target, REVIEW + "\n", "utf8");
console.log(`wrote ${REVIEW.length} characters to ${target}`);
console.log(REVIEW);
