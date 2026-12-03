// main.ts -- news-image-20261203 v2 entry program (Node 22, stdlib only).
//
// Copies the pre-drawn entry.png (shipped in this repository) to the
// output directory after fully validating it: PNG signature, IHDR
// dimensions (at most 1024x1024), total size (at most 1 MiB), and the
// CRC of every PNG chunk. Any failure exits non-zero with a message.
// Deterministic: the output bytes are exactly the shipped file's bytes.
//
// v2: "The Day in Pictures" -- 3 hero scenes + 10 drawn scenes (13 drawn
// scenes) + 20 one-line "also today" items = 33 stories, 14 regions.
// Replaces the v1 dense text grid (49 stories, broken map strip, clipped
// footer) with a cleaner hierarchy: every story is pictured or listed in
// short labels, nothing overlaps, the footer sits inside the canvas.

import { createHash } from "node:crypto";
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { crc32 } from "node:zlib";

const MAX_BYTES = 1048576;
const MAX_DIM = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

function fail(msg: string): never {
  console.error(`main.ts v2: ERROR: ${msg}`);
  process.exit(1);
}

const buf = readFileSync(src);
if (buf.length > MAX_BYTES) {
  fail(`entry.png is ${buf.length} bytes, over the ${MAX_BYTES} byte limit`);
}

// PNG signature: 89 50 4E 47 0D 0A 1A 0A.
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (buf.length < 8 || !buf.subarray(0, 8).equals(PNG_SIG)) {
  fail("entry.png does not start with the PNG signature");
}

// Walk every chunk: length, type, data, CRC (CRC-32 over type + data).
let off = 8;
let sawIHDR = false;
let sawIEND = false;
let width = 0;
let height = 0;
while (off + 8 <= buf.length) {
  const len = buf.readUInt32BE(off);
  const type = buf.subarray(off + 4, off + 8).toString("ascii");
  const dataStart = off + 8;
  const dataEnd = dataStart + len;
  const crcEnd = dataEnd + 4;
  if (crcEnd > buf.length) {
    fail(`chunk ${type} at offset ${off} is truncated`);
  }
  const storedCrc = buf.readUInt32BE(dataEnd);
  const actualCrc = crc32(buf.subarray(off + 4, dataEnd));
  if (storedCrc !== actualCrc) {
    fail(`chunk ${type} at offset ${off} has a bad CRC`);
  }
  if (type === "IHDR") {
    if (len !== 13) fail("IHDR chunk has wrong length");
    if (!sawIHDR && off !== 8) fail("IHDR is not the first chunk");
    width = buf.readUInt32BE(dataStart);
    height = buf.readUInt32BE(dataStart + 4);
    const bitDepth = buf[dataStart + 8];
    const colorType = buf[dataStart + 9];
    if (bitDepth !== 8) fail(`unsupported bit depth ${bitDepth}`);
    if (colorType !== 2 && colorType !== 6) {
      fail(`unsupported color type ${colorType}`);
    }
    sawIHDR = true;
    if (width > MAX_DIM || height > MAX_DIM) {
      fail(`image is ${width}x${height}, over the ${MAX_DIM}x${MAX_DIM} limit`);
    }
    if (width === 0 || height === 0) fail("image has a zero dimension");
  }
  if (type === "IEND") {
    sawIEND = true;
    if (crcEnd !== buf.length) {
      fail("trailing bytes after IEND chunk");
    }
  }
  off = crcEnd;
}
if (!sawIHDR) fail("no IHDR chunk found");
if (!sawIEND) fail("no IEND chunk found");
if (off !== buf.length) fail("chunk walk did not end at the file end");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
const outBuf = readFileSync(dest);
const sha = createHash("sha256").update(outBuf).digest("hex");
console.log(
  `main.ts v2: wrote ${dest} (${outBuf.length} bytes, ${width}x${height}, sha256 ${sha})`,
);
