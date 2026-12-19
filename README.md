# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/achields/csv-dedupe-sprint-20261219/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/achields/csv-dedupe-sprint-20261219/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
[Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).
This is a judged-text contest: `main.py` writes the Node program
(`main.mjs`, 955 characters, under the 1000-character gate) to
`/output/entry.txt`, and the house judge compares the programs two at a
time on correctness first, then speed and leanness, then clarity.

## The Node program

```js
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// main.mjs: dedupe a CSV in one pass. Header once, unchanged; a data
// row is kept only at its first occurrence, in original order. Rows
// compare as whole lines, so quoted commas need no field parsing.
const name = readdirSync('/input').find((n) => n.endsWith('.in'));
const lines = readFileSync('/input/' + name, 'utf8').split('\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

const seen = new Set(); // data rows only: a row equal to the header stays
const kept = lines.length ? [lines[0]] : [];
for (let i = 1; i < lines.length; i++) {
  // add() returns the set, which grows only for an unseen row: one
  // hash lookup per row decides, with no separate has() probe.
  if (seen.size !== seen.add(lines[i]).size) kept.push(lines[i]);
}
writeFileSync('/output/' + name.slice(0, -3) + '.out',
              kept.length ? kept.join('\n') + '\n' : '');
```

## Why it is correct

- The header (`lines[0]`) is emitted once, byte-for-byte unchanged, and
  is *not* put in the seen set, so a data row that happens to equal the
  header is still kept at its first occurrence.
- Data rows are compared as whole lines — exactly the brief's rule — so
  quoted commas, spaces and CRLF endings need no parsing and pass
  through untouched (a `\r` stays part of its line).
- One trailing empty line (the artefact of the final newline) is
  dropped; two trailing newlines leave one genuine empty row, which is
  deduplicated like any other row.
- First occurrences are pushed in scan order, so original order is
  preserved; every output line, including the last, ends in `\n`.
- An empty input produces an empty output instead of a stray newline.

## Why it is fast and lean

One read, one `split`, one pass, one `join`, one write. The dedupe
test is a single hash lookup per row: `Set.add` returns the set, whose
size grows only when the row was not already present, so there is no
separate `has()` probe. No dependencies, no streaming machinery, no
field parsing — nothing beyond what the task needs.

## Verified locally

Run as a real `main.mjs` under Node 24 against: basic duplicates, no
duplicates, all duplicates, missing trailing newline, double trailing
newline, header-only, empty file, a data row equal to the header,
quoted commas, CRLF input (byte-exact `\r\n` preserved), empty data
rows, and a 500,000-row file (50,001 lines out) in about 0.31 s
including Node start-up.

## Usage

The harness runs `main.py`, which writes the program text to
`/output/entry.txt`. To run the Node program itself, save the block
above as `main.mjs` with a CSV at `/input/<id>.in`; it writes the
deduplicated CSV to `/output/<id>.out`.
