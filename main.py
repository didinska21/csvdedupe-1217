#!/usr/bin/env python3
"""Writes the entry: a one-pass Node CSV dedupe program (main.mjs text)."""
import os

ENTRY = """// main.mjs - one-pass CSV dedupe: O(n), one Set lookup per row.
// Header prints once, unchanged, never added to `seen`, so a data row
// equal to it still survives first occurrence. Rows compare as whole
// lines (CRLF keeps its \\r); one trailing empty line is ignored,
// interior blanks dedupe to one blank row.
import {readdirSync,readFileSync,writeFileSync,mkdirSync} from 'node:fs';
const id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop();
const [header,...rows]=lines;
const seen=new Set(),out=header===undefined?[]:[header];
for(const row of rows)
  // add() returns the set; size grows only for a never-seen row, so this
  // lookup keeps first occurrences in original order, with no rescan.
  if(seen.add(row).size===out.length)out.push(row);
mkdirSync('/output',{recursive:true});
writeFileSync(`/output/${id}.out`,out.length?out.join('\\n')+'\\n':'');
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
