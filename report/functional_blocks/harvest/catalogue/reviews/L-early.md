# Independent electrical review of L01 through L13

**50 pass and two remain partial.** Both holds concern conflicting part identities. I checked electrical partitions and design comparisons against CAD evidence. These results do not establish assembly, signal quality, electrical safety, physical continuity or operation.

| Batch | Boards | Partial | Sheets | Terminals | Occupied leaves | Blocks | Header rows | Numbered pads | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [L01](L01-electrical.json) | 4 | 0 | 8 | 632 | 95 | 32 | 12 | 671 | 16.10 |
| [L02](L02-electrical.json) | 4 | 0 | 8 | 796 | 131 | 65 | 15 | 855 | 20.29 |
| [L03](L03-electrical.json) | 4 | 0 | 8 | 931 | 163 | 76 | 19 | 961 | 16.45 |
| [L04](L04-electrical.json) | 4 | 0 | 8 | 764 | 71 | 33 | 7 | 828 | 19.96 |
| [L05](L05-electrical.json) | 4 | 0 | 8 | 1,197 | 228 | 157 | 105 | 1,241 | 21.52 |
| [L06](L06-electrical.json) | 4 | 0 | 8 | 727 | 119 | 59 | 11 | 799 | 17.79 |
| [L07](L07-electrical.json) | 4 | 0 | 8 | 854 | 223 | 141 | 8 | 886 | 16.17 |
| [L08](L08-electrical.json) | 4 | 0 | 8 | 1,125 | 275 | 191 | 20 | 1,181 | 23.50 |
| [L09](L09-electrical.json) | 4 | 0 | 8 | 1,152 | 269 | 147 | 20 | 1,211 | 43.98 |
| [L10](L10-electrical.json) | 4 | 1 | 8 | 990 | 256 | 175 | 21 | 1,034 | 23.94 |
| [L11](L11-electrical.json) | 4 | 0 | 8 | 1,329 | 314 | 228 | 50 | 1,413 | 47.12 |
| [L12](L12-electrical.json) | 4 | 0 | 8 | 1,003 | 237 | 179 | 30 | 1,038 | 26.12 |
| [L13](L13-electrical.json) | 4 | 1 | 8 | 1,143 | 245 | 144 | 8 | 1,244 | 30.83 |
| Total | 52 | 2 | 104 | 12,643 | 2,626 | 1,627 | 326 | 13,362 | 323.75 |

The first saved scan began 2026-12-27T02:23:50.661+00:00 and the final receipt check ended 2026-12-27T02:52:09.970+00:00, a span of 1,699.3 seconds. The table sums measured initial intake and partition times, independent contact, geometry and sheet checks, then final intake, partition and binding checks. Diagnostic reruns, drafting, integration waits and visual review are excluded from those sums.

## Evidence and exceptions

- On **16958c** the 74HCT1G125DBV value and AHC technology disagree at IC1. Confirm the fitted logic family. On **ff5855** the FT231X-S device and FTS31XS-U value and technology disagree at U2. Confirm the intended bridge. Both remain isolated from reuse.
- All 1,262 recorded input file checks passed. Original gate and pad groups were expanded separately for 49 Eagle projects. On three native KiCad designs the original schematics, saved export and original PCB pad sets were checked. The 10a0b7 and 63cfd7 reference sheets carry no components. On 3053ef the connector sheet and root share named globals for serial, timing, control and RF. C7 couples ANT_IN, while VCC_RF feeds L1 through R3. The L2 supply bead has a 30 ohm marking at 100 MHz but no confirmed current rating.
- All 2,650 electrical unit locations agree with source page counts after three recoveries. On 16958c R14 unit 4 carries pins 4 and 5 to OLED_RST and ground. On 6efdcc U5 and U6 each use pins 3 and 5 on page 2 for ground and VCCIO. Rechecked raw gate pad sets, converted library unit pins, placement UUIDs, page numbers and coordinates. The 9 pages without electrical locations are the 049b61 template root and page 2 of 10a0b7, 63cfd7, 358d68, 5217e7, 52d1e8, 6839c7, f8ee81 and fa5936.
- Eight overlays restored 630 pin records. The fa5936 export had merged RESET with the clamp return through FB2. On eaa3a9 and a80b4f the exported shield groups were absent in both originals. Three original U8 singleton nets were missing on 7c9cc0. The 9ea8de, 4be990, f8ee81 and f86e88 exports joined unassigned paired contacts. Verified the entire corrected terminal sets including singletons. Corrected 5VIN and 3V3_EN reference aliases were checked against both original files.
- JP2 on the three Artemis shield layouts and f86e88 shares I2C with a Qwiic socket. All four paired rows now have their own SPI, I2C and other interface evidence. On f86e88 both 3A and 3B remain open. On 4be990 the last two JP13 pairs are open while f8ee81 grounds them. On 171381 RPI1 carries 80 physical contacts for 40 positions. The four rear JP14 USB solder lands on each Artemis shield layout are separate USB contacts. J1 on a80b4f is a 2x3 test footprint for SWD. See also [the separate Flora check](L-prior-electrical.md).
- The two HATs 2cb754 and 382da2 have superimposed left outline strokes and a 0.1 mm open notch. All pad centres clear the notch and inner slot. On 5217e7 the perimeter check paired seven endpoint gaps below 0.102 mm. Internal breakaway contours remain unverified. These checks do not certify fabrication outlines.
- All 52 boards have routed tracks. Cached geometry includes 33,972 segments. On 6efdcc the front SENA and SENB strokes each span the two 2.54 mm pitch sense contacts with 0.6096 mm width. Source drawings also show the cut option. Separate N$4 strokes cross JP15 on 9ea8de and 4be990, and a 3.3V stroke crosses JP12 on f8ee81. The 171381 IO_LEVEL pads 1 and 2 have a contactless N$1 stroke. On fbb75d SJ6 has a CANL stroke from pad 3 to pad 2. A jumper footprint alone cannot establish present continuity. Layer totals are whole nets.
- On 7b2a26 OUTL feeds SPKR and OUTR feeds SPKL. C26 and C28 also cross channels. On 2e133d the AT25SF041 value says 4MB and the note says 4mbit. Capacity remains unconfirmed. Altogether 1,120 physical or schematic references lack accepted matches, including 121 with a candidate. The receipts retain 35 match cautions including ambiguous switch and USB connector codes, generic LED colours, JST order codes, clock loads, processor suffixes and ferrites.

## Reuse and retries

The receipts compare ordered role values, terminal graphs, units, signal names, external ports and peer functions on 623 anonymous boundaries. Counts reflect the registry available at each checkpoint. 545 blocks matched prior registry bindings, 85 had a local equivalent, 928 were distinct at review and 69 were held. Each receipt retains the separate layout, schematic and routing signatures. For example 52d1e8 and 358d68 share the Feather I/O arrangement but the former routes an SD bus and the latter has a separate USB host pair and boost stage. On 82a277 the FT231XS-U stage can be identified. The similar 5V and UART2 connections on ff5855 do not resolve its conflicting value.

Initial checks exposed numeric aliases, converted net discrepancies and missing cross-page unit placements. The first binding pass also ran before the sheet cache was complete and rejected open outline strokes. After the perimeter review the placement probe was corrected to check the displayed library unit because the placed symbol lists every package pin. Repeated the pending checks after integration. Header coverage checks caught missing JP2 records and a second pass over solder land geometry corrected JP14. The final preflight hashes, independent partitions and staged analyses agree for every board.

## Reproduction

Run from the repository root using the repository virtual environment. Private review scripts are kept locally under `data_not_in_git/blocks_review/l_early`. The intake used `scan.py`, original group and sheet checks used `evidence.py`, `eagle.py`, `instances.py`, `ki.py` and `mini.py`. Jumper geometry used `trace.py`, `native.py` and `extrace.py`. The proposals came from `propose.py`. Rerun an integrated batch in memory, for example with the following commands.

```powershell
$env:PYTHONPATH = '.'
$work = 'data_not_in_git/blocks_review/l_early'
.venv/Scripts/python.exe -m boards.functional_blocks.catalogue.preflight.working L11 --scratch $work
.venv/Scripts/python.exe "$work/final.py" L11
.venv/Scripts/python.exe "$work/check.py" L11
```

The full-ID queue SHA-256 is `dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037`. Each JSON file records the source hashes, input fingerprints, terminal and header evidence, elapsed stages and frozen registry hash. The ordered batch receipt digest is `36ee922ad49778eec6f7486397827b5756ea8002d85569697d704c7ff05b2706`. Electrical review excludes the independently assigned rendered-page and browser review.
