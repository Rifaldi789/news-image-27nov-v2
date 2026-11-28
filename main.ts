// THE WORLD IN ONE DAY — the front page of Friday 27 November 2026.
//
// Copies the finished image in this repository to the output directory.
// It never deletes the output directory (or anything inside it): it only
// creates the directory when it is missing and writes entry.png into it,
// so it is safe when /output is a mount point in the grader. The copy is
// byte for byte the file in the repository, so two runs always agree.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

if (!existsSync(source)) {
  throw new Error(`entry.png not found next to main.ts: ${source}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
