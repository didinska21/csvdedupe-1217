# One-pass Set dedupe: header once, first wins, trailing blank ignored (O(n), one lookup per row)

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/didinska21/csvdedupe-1217/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/didinska21/csvdedupe-1217/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun competition [u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96): `main.py` writes a 975-character Node program (`main.mjs` text) to `/output/entry.txt`.

The program finds `/input/<id>.in`, splits once, and keeps first occurrences with a single `Set` lookup per row (the size-growth trick), so it is O(n) with no rescans. The header prints once unchanged and is never added to the seen set; one trailing empty line is ignored, interior blanks dedupe to one, CRLF bytes stay exact, and every output line ends in a newline. Verified locally: 3,000-case fuzz identical to a naive reference, and 50,000 rows deduped in 21 ms vs 1,811 ms naive (86x).
