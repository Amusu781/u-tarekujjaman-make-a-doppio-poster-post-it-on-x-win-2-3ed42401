// Entry program for the Doppio poster bounty on make.fun (Node 22, stdlib only).
//
// The entry itself is the X post named in POST.json. This program's only job
// is to hand that file to the grader: it reads POST.json out of the repository
// and writes the same bytes into the output directory, after emptying whatever
// the output directory already held. The output directory itself is never
// removed, only its contents, so a second run lands on the same bytes.
//
// Run it the way the grader does:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const REPO_ROOT = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const DEST_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const POST_NAME = 'POST.json';

const sourcePath = join(REPO_ROOT, POST_NAME);
const targetPath = join(DEST_DIR, POST_NAME);

if (!existsSync(sourcePath)) {
  console.error(`No ${POST_NAME} found in ${REPO_ROOT}`);
  process.exit(1);
}

mkdirSync(DEST_DIR, { recursive: true });

for (const entry of readdirSync(DEST_DIR)) {
  rmSync(join(DEST_DIR, entry), { recursive: true, force: true });
}

const postBytes = readFileSync(sourcePath);
const parsed = JSON.parse(postBytes.toString('utf8')) as { url?: unknown };
if (typeof parsed.url !== 'string') {
  console.error(`${POST_NAME} does not name a post`);
  process.exit(1);
}
const postMatch = /^https:\/\/(?:www\.|mobile\.)?(?:x\.com|twitter\.com)\/[^/]+\/status\/(\d+)\/?$/.exec(parsed.url);
if (!postMatch) {
  console.error(`${POST_NAME} does not name an x.com post`);
  process.exit(1);
}

writeFileSync(targetPath, postBytes);

const writtenBack = readFileSync(targetPath);
if (!writtenBack.equals(postBytes)) {
  console.error(`${POST_NAME} was not copied byte for byte`);
  process.exit(1);
}

console.log(`Handed in post ${postMatch[1]} to ${DEST_DIR}`);
