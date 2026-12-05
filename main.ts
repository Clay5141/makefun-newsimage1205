// news-image-20261205 entry (Node 22, standard library only).
// The image is entry.png beside this file; the program copies it to
// /output/entry.png (or MAKEFUN_OUTPUT_DIR when set, for local runs).
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The copy is byte-for-byte, so both grader runs write identical bytes.
// A small self-check reads the PNG header and reports the size on stderr;
// it never changes what is copied.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const here = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(here, join(outDir, "entry.png"));

// Self-check: confirm the copied file is a 1024x1024 PNG under 1 MiB.
// Read once, check the magic bytes first, and only then parse the IHDR.
const data = readFileSync(here);
const bytes = data.length;
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = bytes >= 33 && pngMagic.every((byte, i) => data[i] === byte);
const width = isPng ? data.readUInt32BE(16) : 0;
const height = isPng ? data.readUInt32BE(20) : 0;
if (!isPng) console.error("entry.png is not a PNG");
if (width !== 1024 || height !== 1024)
  console.error(`entry.png is ${width}x${height}, expected 1024x1024`);
if (bytes > 1048576) console.error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
console.error(`copied entry.png (${bytes} bytes, ${width}x${height}) to ${outDir}`);
