#!/usr/bin/env node
/**
 * Kandela Kulture — Pre-launch marker inventory and release gate.
 *
 * Scans public/ and data/ for:
 *   - TODO(prelaunch): ...           -> placeholder
 *   - "sample": true (data JSON)     -> placeholder
 *   - TODO(prelaunch:promise): ...   -> promise
 *   - TODO(prelaunch:role): ...      -> role
 *
 * Usage:
 *   node scripts/launch-check.mjs            # print report and exit 0
 *   node scripts/launch-check.mjs --launch   # exit 1 if any marker remains
 */

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const LAUNCH_MODE = process.argv.includes('--launch');
const PROMISE_ADVICE =
  'Make it true, or mark it as pilot/planned in the existing copy style, then remove the marker.';

function walkFiles(dir, exts) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || entry.name === 'node_modules') continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walkFiles(full, exts));
    else if (exts.some(ext => entry.name.endsWith(ext))) out.push(full);
  }
  return out.sort();
}

function lineNumberAt(text, index) {
  let line = 1;
  for (let i = 0; i < index; i++) {
    if (text.charCodeAt(i) === 10) line++;
  }
  return line;
}

function cleanCommentDetail(raw) {
  return raw
    .replace(/\s*-->\s*$/, '')
    .replace(/\s*\*\/\s*$/, '')
    .trim();
}

function scan() {
  const groups = { placeholder: [], promise: [], role: [] };
  const textFiles = [
    ...walkFiles(path.join(ROOT, 'public'), ['.html', '.js', '.css']),
    ...walkFiles(path.join(ROOT, 'worker'), ['.js', '.mjs']),
  ];
  const todoRe = /TODO\(prelaunch(?::(promise|role))?\):\s*((?:(?!-->|\*\/|\r|\n).)+)/g;

  for (const file of textFiles) {
    const rel = path.relative(ROOT, file).replace(/\\/g, '/');
    const content = fs.readFileSync(file, 'utf8');
    let match;
    while ((match = todoRe.exec(content)) !== null) {
      const kind = match[1] === 'promise' ? 'promise' : match[1] === 'role' ? 'role' : 'placeholder';
      groups[kind].push({
        file: rel,
        line: lineNumberAt(content, match.index),
        detail: cleanCommentDetail(match[2]),
      });
    }
  }

  for (const file of walkFiles(path.join(ROOT, 'data'), ['.json'])) {
    const rel = path.relative(ROOT, file).replace(/\\/g, '/');
    const content = fs.readFileSync(file, 'utf8');
    const sampleRe = /"sample"\s*:\s*true/g;
    let match;
    while ((match = sampleRe.exec(content)) !== null) {
      const line = lineNumberAt(content, match.index);
      const before = content.slice(Math.max(0, match.index - 800), match.index);
      const idMatch = [...before.matchAll(/"id"\s*:\s*"([^"]+)"/g)].at(-1);
      const titleMatch = [...before.matchAll(/"title"\s*:\s*"([^"]+)"/g)].at(-1);
      const label = [idMatch?.[1], titleMatch?.[1]].filter(Boolean).join(' — ');
      groups.placeholder.push({
        file: rel,
        line,
        detail: label ? `"sample": true (${label})` : '"sample": true',
      });
    }
  }

  return groups;
}

const groups = scan();
const total = groups.placeholder.length + groups.promise.length + groups.role.length;

console.log('Kandela Kulture Pre-Launch Check');
console.log('================================');

console.log(`\nPLACEHOLDER (${groups.placeholder.length})`);
if (!groups.placeholder.length) console.log('  (none)');
for (const item of groups.placeholder) {
  console.log(`  - ${item.file}:${item.line} — ${item.detail}`);
}

console.log(`\nPROMISE (${groups.promise.length})`);
if (!groups.promise.length) console.log('  (none)');
for (const item of groups.promise) {
  console.log(`  - ${item.file}:${item.line} — ${item.detail}`);
  console.log(`    ${PROMISE_ADVICE}`);
}

console.log(`\nROLE (${groups.role.length})`);
if (!groups.role.length) console.log('  (none)');
for (const item of groups.role) {
  console.log(`  - ${item.file}:${item.line} — ${item.detail}`);
}

console.log(`\nTotal remaining markers: ${total} (${groups.placeholder.length} placeholder, ${groups.promise.length} promise, ${groups.role.length} role)`);

if (LAUNCH_MODE && total > 0) {
  console.error('\n--launch failed: resolve every pre-launch marker above before shipping.');
  process.exitCode = 1;
}
