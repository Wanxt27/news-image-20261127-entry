// news-image-20261127: ship the front-page image built by build_frontpage.py.
//
// The program does one thing: copy entry.png (which sits next to this file
// in the repository) byte for byte into the grader's output directory as
// entry.png. It never touches the network, never reads anything outside the
// repository, and writes exactly the same bytes on every run.
//
// Run it with:  MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const ONE_MIB = 1024 * 1024;

const repoDir = dirname(fileURLToPath(import.meta.url));
const source = join(repoDir, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// Read the shipped image and check it is a whole PNG inside the size cap.
const bytes = readFileSync(source);
if (bytes.length < PNG_MAGIC.length || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
if (bytes.length > ONE_MIB) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}

// The output directory is a mount the grader owns: create it if missing,
// but never delete it or anything already inside it.
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Prove the copy landed byte for byte before exiting.
const again = readFileSync(target);
if (!again.equals(bytes)) {
  throw new Error("copied entry.png does not match the source");
}
console.log(`wrote ${target} (${statSync(target).size} bytes)`);
