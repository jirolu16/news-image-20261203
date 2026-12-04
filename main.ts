// news-image-20261203 entry point (Node 22, standard library only).
//
// draw.py renders the day's front page to entry.png beside this file.
// This program's only job is to place that exact file at
// $MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when the variable
// is unset) and to refuse to run silently if the file is missing, too
// big, or not a PNG at all. It reads no network and writes nothing
// else, so two runs always produce the same bytes.

import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { openSync, readSync, closeSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The competition caps the image at one mebibyte.
const BYTE_LIMIT = 1048576;

// The eight bytes every PNG file starts with.
const PNG_SIGNATURE = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);

function abort(reason: string): never {
  console.error("main.ts: " + reason);
  process.exit(1);
}

function startsAsPng(path: string): boolean {
  const fd = openSync(path, "r");
  try {
    const buf = Buffer.alloc(PNG_SIGNATURE.length);
    const got = readSync(fd, buf, 0, buf.length, 0);
    return got === PNG_SIGNATURE.length && buf.equals(PNG_SIGNATURE);
  } finally {
    closeSync(fd);
  }
}

const folder = dirname(fileURLToPath(import.meta.url));
const from = join(folder, "entry.png");
const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const to = join(destDir, "entry.png");

if (!existsSync(from)) {
  abort("entry.png is missing next to main.ts; run python3 draw.py first");
}

const sourceStat = statSync(from);
if (!sourceStat.isFile()) {
  abort("entry.png is not a regular file: " + from);
}
if (sourceStat.size > BYTE_LIMIT) {
  abort(
    "entry.png is " + sourceStat.size + " bytes, over the " +
    BYTE_LIMIT + " byte limit",
  );
}
if (!startsAsPng(from)) {
  abort("entry.png does not start with the PNG signature: " + from);
}

mkdirSync(destDir, { recursive: true });
copyFileSync(from, to);

const destStat = statSync(to);
if (destStat.size !== sourceStat.size) {
  abort(
    "copy is incomplete: wrote " + destStat.size + " of " +
    sourceStat.size + " bytes",
  );
}
console.log("copied " + from + " -> " + to + " (" + destStat.size + " bytes)");
