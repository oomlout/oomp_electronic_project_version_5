# Wave A independent PDF review

I inspected the five [overview drawings](../../wave_a.pdf), all 30 B1–B6 detail panels and eight [comparison panels](../../pairs.pdf). Pairs 05–08 received the additional geometry checks below. I used the project Python environment and PyMuPDF to render each row at 1.13 pixels per point, then inspected schematic excerpts, pad callouts, copper colours, shared nets, category keys, IDs and notes. I also rendered sheet 1 directly from each saved schematic using the configured millimetre windows.

| Board and details | Drawn connections | Net occurrences on those connections | Symbol placements | Highlighted pads | Front segments | Back segments |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Adafruit BME680](../../d42e21.pdf) | 6 | 9 | 20 | 64 | 463 | 63 |
| [SparkFun BME680](../../a1aca7.pdf) | 6 | 10 | 16 | 53 | 425 | 95 |
| [SparkFun BMP384](../../0c4fe4.pdf) | 7 | 9 | 14 | 51 | 253 | 97 |
| [SparkFun Micro BMP384](../../fc6419.pdf) | 6 | 8 | 18 | 44 | 206 | 107 |
| [SparkFun Qwiic BME280](../../655b72.pdf) | 6 | 10 | 17 | 52 | 227 | 163 |
| **Total** | **31** | **46** | **85** | **264** | **1,574** | **525** |

Counts include repeated appearances of shared tracks in different detail panels. I matched each overview connection's nets to both endpoints using the references and saved schematic netlist. Every assigned symbol position fell in its source window. Each detail PDF's PCB legend had the expected references. I compared highlighted pad centres with board-relative pad positions and the coloured line endpoints with routed segment coordinates in the saved routing cache. The tolerance was 0.005 PDF points per coordinate. Both sides of all four new comparisons matched the same scale of 2.57 to 1. The check covers selected net segments, excluding ground and shield, and leaves vias, fills and actual continuity unverified.

All 628 link rectangles were nonempty and inside their pages. Contact sheet URLs matched the corresponding standalone PDFs in order. All 570 GitHub links had local navigation README targets. All 58 component links matched the referenced component records, including four explicitly labelled connector candidates on SparkFun BME680 J5/J7 and BME280 J1/J2. The candidates have separate evidence and remain unconfirmed. I checked local paths and URL values only. Browser behaviour, remote availability, engineering approval and hardware tests are outside this review.

## Corrections and limits

- The first render cut off the Micro BMP384 CSB supply, address and pull-up guidance, BME280 signal labels and part of its warning. The revised windows show CSB tied to VDD, both BMP384 address tables, the pull-up instructions and the complete BME280 warning.
- Early PCB reference boxes covered several Micro test pads. External labels now leave the six B6 contacts visible. Three old links to the BME280 B1 connector design were superseded by the shared spar_16466 path.
- The saved source itself has overlapping text. On BME280 B4 the JP4 value crosses the clock label, and on B6 the J4 label overlaps the footprint name. Use the component row and shared-net list alongside the crop. On B5 part of the long JP1 value extends outside the crop and the full value appears in the component row. Some adjacent circuitry is intentionally cropped.
- Zoom the vector PDF for widely separated symbols, especially Adafruit B1 and B3, Micro B6 and comparison 05. At contact-sheet scale, fine pin lettering is small. Generated review lines, IDs and legends fit their panels.

## Review record

On 26 December 2026 UTC, the initial seven-PDF render took 9.4 seconds including setup. I reported crop and label issues to the lead. My first geometry check at 20:03:51 stopped because unfilled PDF paths omit the fill key. The 20:04:00 retry took 43.39 seconds and flagged four additional connector links absent from the matched BOM. I checked the candidate evidence separately. After the label and crop rebuild, the 20:05:35 geometry and URL check took 23.63 seconds and passed. For a changed drawing, repeat the affected row inspection and compare the links and geometry again. Keep the full saved sheet available when interpreting any cropped source note.

At 20:07 UTC I re-inspected the adjusted Adafruit B1, SparkFun BME680 B2/B3, both BMP384 B3 views and pair 05. The SparkFun BME680 U1 name and net labels now fit. I confirmed the small Adafruit B1/B3 and Micro B6 source references at four pixels per point. A check started at 20:07:50 used the previous pair sheet during the rebuild. I repeated all geometry and link checks at 20:08:16 after the pair sheet changed. This took 25.49 seconds and passed.

The reviewed inputs have these SHA-256 fingerprints. Compare with [the build ledger](../../outputs.json) before reusing the findings.

| PDF | SHA-256 |
| --- | --- |
| wave_a.pdf | `2880960d028ec551cf2a19bebfe75a2757882e76719264a728b877c35cd1008f` |
| pairs.pdf | `108fad8bb48cf9cb09e62c3221dfad6fec4e818470144dc5538ac63a9ba078ce` |
| d42e21.pdf | `fe355f2667ceabc16b4625ea14169ea6599dd6d5421abbba1a14753044dd09d3` |
| a1aca7.pdf | `f8bdd796a966a00912a9327f9e3c0e4d69710289600edfc92ff3c7134c133cc4` |
| 0c4fe4.pdf | `0ea82af5b26c45a5f64e2abfd544fdfe88d673dcc6f1018ff265c1221b34b1fd` |
| fc6419.pdf | `7afd8661bef8aaf983eda7ba0c7949efd53a012158bf93459a3fc6c318c0a086` |
| 655b72.pdf | `43116d03b5dfe7b50dd49bb8b67383a4e2e395431ecd0566bd5ba4665dfd1b73` |
