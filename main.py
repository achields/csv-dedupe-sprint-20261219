"""Entry for Fastest CSV Dedupe Sprint in Node.

The judged artifact is the Node program below (main.mjs), written to
/output/entry.txt. It deduplicates a CSV file in one pass: the header is
printed once unchanged, exact duplicate data rows (compared as whole
lines) are removed keeping the first occurrence in original order, a
single trailing empty line is ignored, and every output line ends in a
newline.
"""

import os

NODE_PROGRAM = """\
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';

// main.mjs: dedupe a CSV in one pass. Header once, unchanged; a data
// row is kept only at its first occurrence, in original order. Rows
// compare as whole lines, so quoted commas need no field parsing.
const name = readdirSync('/input').find((n) => n.endsWith('.in'));
const lines = readFileSync('/input/' + name, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line

const seen = new Set(); // data rows only: a row equal to the header stays
const kept = lines.length ? [lines[0]] : [];
for (let i = 1; i < lines.length; i++) {
  // add() returns the set, which grows only for an unseen row: one
  // hash lookup per row decides, with no separate has() probe.
  if (seen.size !== seen.add(lines[i]).size) kept.push(lines[i]);
}
writeFileSync('/output/' + name.slice(0, -3) + '.out',
              kept.length ? kept.join('\\n') + '\\n' : '');
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NODE_PROGRAM)


if __name__ == "__main__":
    main()
