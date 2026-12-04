// main.ts — news-image-20261204 v2 entry (Node 22, standard library only).
//
// Copies the pre-drawn entry.png (1024x1024, drawn by draw.py from the
// 28 verified 4 December 2026 stories in RESEARCH-V2.md) into the
// grader's output directory.
//
// Contract (RULES.txt): the program runs twice and both runs must write
// the same bytes. The output directory is a root-owned mount in the
// grader, so this program NEVER deletes the output directory itself —
// it only writes (overwrites) entry.png inside it.
//
// Output directory: $MAKEFUN_OUTPUT_DIR, else /output. The source image
// is resolved from this file's own directory, never from the working
// directory, so the program behaves identically from any cwd —
// including / with no relative path at all.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const SRC = join(dirname(fileURLToPath(import.meta.url)), "entry.png");
const OUT_DIR = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const DEST = join(OUT_DIR, "entry.png");

// Refuse to ship anything that is not a PNG at all: a bad source must
// fail loudly here, never silently copy a corrupt file into /output.
const head = readFileSync(SRC).subarray(0, 8);
if (!head.equals(PNG_MAGIC)) {
  console.error("entry.png does not start with the PNG magic bytes");
  process.exit(1);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);

const srcSize = statSync(SRC).size;
const dstSize = statSync(DEST).size;
if (dstSize !== srcSize) {
  console.error(`size mismatch: copied ${dstSize} bytes, source is ${srcSize}`);
  process.exit(1);
}
if (dstSize > 1_048_576) {
  console.error(`entry.png is ${dstSize} bytes, over the 1 MiB cap`);
  process.exit(1);
}
console.log(`wrote ${DEST} (${dstSize} bytes)`);
