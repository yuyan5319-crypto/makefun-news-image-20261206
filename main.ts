// A make.fun news-image entry (Node 22, standard library only): the image is
// the entry.png beside this file, drawn by draw.py, and this program copies
// it to /output/entry.png. It runs with no network.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const bytes = statSync(src).size;
if (bytes > 1048576) {
  console.error(`main.ts: entry.png is ${bytes} bytes, past the 1 MiB gate cap`);
  process.exit(1);
}
copyFileSync(src, join(outDir, 'entry.png'));
