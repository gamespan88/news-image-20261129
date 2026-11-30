// THE WORLD IN ONE DAY — an entry for make.fun's news-image-20261129 bounty,
// "Sum up 29 November's world news in one image" ($100, top 50 paid).
//
// The picture beside this file was drawn from scratch by draw29.py (Pillow, at
// 2048x2048 and downscaled to 1024x1024): a hero panel for Spain's election
// with the real seat semicircle and seat bars against the 176 majority line,
// twelve drawn story tiles (Hormuz, Kyiv, Shenzhou-23, Bern, Jerusalem, Kohlu,
// West Kordofan, Crete, Shariatpur, Bologna, Quito, Cape Canaveral), a KPI
// strip, a pinned world map, 33 numbered one-line briefs with their sources,
// and a date-check box. Every figure was verified against the day's reporting
// before drawing; one-sided claims are labelled CLAIM on the page itself.
//
// This program's only job at grading time is to deliver those exact bytes to
// the output directory. The drawing never happens here.
//
// A working news-image-daily entry (Node 22, standard library only): its image is the entry.png beside this file, and
// the program copies it to /output/entry.png. A starting point, not a winner: replace the image. The gate takes a
// whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';
import { join } from 'node:path';

copyFileSync(new URL('./entry.png', import.meta.url), join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png'));
console.log('THE WORLD IN ONE DAY — Sunday 29 November 2026: delivered entry.png (54 stories, 13 drawn scenes).');

// The gate's limits (reference/gate.json). The gate refuses a picture past them, not this program, which copies it
// either way; it names on stderr each limit entry.png is past, so a local run shows it before you submit.
for (const line of pictureRefusals(new URL('./entry.png', import.meta.url), { max_bytes: 1048576, max_width: 1024, max_height: 1024 })) console.error(line);

// ---- picture refusals: this block is the same in every make.fun image kit's main.ts ----

/**
 * Each gate limit the picture at `file` is past, one line each, under a line naming it: its bytes (`picture cap:`), its
 * pixel size from the PNG's IHDR or the JPEG's frame header, or no PNG or JPEG at all (`picture:`); none when it is
 * within them. The gate checks the whole file besides (every PNG chunk, the JPEG's segments), so passing here is no
 * promise; it reads at most the file's first 4 MiB.
 */
function pictureRefusals(file: URL, limits: { max_bytes: number; max_width: number; max_height: number }): string[] {
  const n = (v: number): string => v.toLocaleString('en-US');
  const fd = openSync(file, 'r');
  let bytes: number;
  let head: Buffer;
  try {
    bytes = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(bytes, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const name = file.pathname.slice(file.pathname.lastIndexOf('/') + 1);
  const size = pictureSize(head);
  const found: string[] = [];
  if (bytes > limits.max_bytes) found.push(`picture cap: ${name} is ${n(bytes)} bytes (max ${n(limits.max_bytes)})`);
  if (size === null) found.push(`picture: ${name} is neither a PNG nor a JPEG whose size can be read (by its first bytes, whatever its name says)`);
  else if (size.width > limits.max_width || size.height > limits.max_height) found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (max ${limits.max_width}x${limits.max_height})`);
  else if (size.width < 1 || size.height < 1) found.push(`picture cap: ${name} is ${size.width}x${size.height} pixels (min 1x1)`);
  if (found.length === 0) return [];
  const facts = size === null ? `${n(bytes)} bytes` : `${n(bytes)} bytes, ${size.width}x${size.height} pixels`;
  return [`main.ts: copied ${name} (${facts}), but the gate refuses it (${found.length === 1 ? '1 reason' : `${found.length} reasons`}):`, ...found.map((line) => `  ${line}`)];
}

/** A PNG's or a JPEG's width and height in pixels from its first bytes, or null when they are neither. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const png = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && png.every((v, i) => b[i] === v) && String.fromCharCode(...b.subarray(12, 16)) === 'IHDR') return { width: u32(16), height: u32(20) };
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  // A JPEG: its segments walked to the first frame header (SOF0 to SOF15 but DHT, JPG and DAC).
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { width: u16(at + 7), height: u16(at + 5) };
    else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
