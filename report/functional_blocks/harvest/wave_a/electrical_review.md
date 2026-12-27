# Independent electrical review · Wave A

**All five partitions agree with the source assignments.** The SparkFun BME680 has a conversion discrepancy at two jumper footprints. Use the original drawings for intent and verify the copper before relying on default links. No board was built or powered for this review.

## Coverage

Each packet links to its full project ID and source paths. Pin columns count KiCad symbol pins in B1 through B6 order. The net count includes only populated Eagle contact groups. “Linked” counts pin assignments with a source PCB net. Every labelled link was checked against both blocks, including each net in a multi-net label.

| Packet | BOM / unmatched | Electrical refs | Pins by block | Linked / pins | Nets | PCB pads | Links / net checks |
|---|---:|---:|---|---:|---:|---:|---:|
| [d42e21](d42e21/notes.yaml) | 15 / 1 | 16 | 19, 14, 10, 9, 4, 8 | 59 / 64 | 11 | 68 | 6 / 9 |
| [a1aca7](a1aca7/notes.yaml) | 13 / 3 | 16 | 12, 12, 6, 7, 6, 6 | 49 / 49 | 10 | 57 | 6 / 10 |
| [0c4fe4](0c4fe4/notes.yaml) | 11 / 1 | 14 | 8, 12, 7, 7, 6, 7 | 47 / 47 | 13 | 55 | 7 / 9 |
| [fc6419](fc6419/notes.yaml) | 11 / 1 | 18 | 4, 12, 7, 7, 6, 6 | 42 / 42 | 12 | 48 | 6 / 8 |
| [655b72](655b72/notes.yaml) | 13 / 3 | 17 | 12, 12, 9, 7, 6, 2 | 48 / 48 | 12 | 56 | 6 / 10 |
| Total | 63 / 9 | 81 | 30 blocks | 245 / 250 | 58 | 284 | 31 / 46 |

Each of the 81 electrical references occurs once. All 63 purchase rows are represented. The other 18 are 14 jumpers and four Micro test points. The 46 pinless schematic symbols are excluded. Every sensor lacks a confirmed match. J5/J7 on a1aca7 and J1/J2 on 655b72 are also unmatched. No candidate ID appears on those nine BOM rows.

## BME680 comparison

Both Eagle BME680 devices expand GND to pads 1 and 7. Pad 6 is VDDIO and 8 is VDD. Pad 2 selects the chip, 3 carries data, 4 carries clock and 5 carries SDO/address. On every reviewed four-contact bus port the order is ground, supply, data, clock. The supply and signal paths differ between vendors.

- **[d42e21 Adafruit](d42e21/proposal.yaml)**. CONN3/4.2 and JP1.1 carry VCC to U2.1 and EN U2.3. U2.2 returns to ground. U2.5 supplies 3.3V at JP1.2 and IC1.6/8. C2 and C3 each place 10 µF to ground on input and output respectively. U2.4 is generated unconnected. CONN3/4 MT1/MT2 are null. The remaining PCB-only pads are FID3/4 and U$1/U$17. C1 sits 2.67 mm from IC1 by Eagle origins, with 0.1 µF between 3.3V and ground. Its local role is inferred since the schematic groups it with the supply.
- Clock and data at JP1.4/6 meet Q2 drains 6/3. Sources 1/4 reach IC1.4/3 on SCK_3V and SDI_3V. Gates 2/5 use 3.3V. R3 pairs 1–8 and 3–6 pull the external bus to VCC, while 2–7 and 4–5 pull the sensor side to 3.3V, each 10 kΩ. D2 cathode reaches JP1.7 and its anode reaches IC1.2 with R5 to 3.3V. JP1.5 reaches IC1.5, R4 to 3.3V and SJ1.1 with SJ1.2 grounded. JP1.3 is ground. R1 feeds the green D1 anode from 3.3V and the cathode is grounded.
- **[a1aca7 SparkFun](a1aca7/proposal.yaml)**. J5, J7 and J1 share 3.3V and the direct bus. C1 and C2 each span 3.3V and ground, 3.81 mm either side of U1 by origin. J2.1–6 carry active-low CS, data, SDO, clock, 3.3V and ground. R5 and R1 pull CS and SDO to 3.3V at 4.7 kΩ. ADDR0.2 on SDO can join .1 to ground. Sheet 1 calls open 0x77, closed 0x76 and requires open for SPI. Eagle ADDR, I2CPU and PWRLED acquire a trailing zero in KiCad.
- R3.1/R4.1 take data/clock and their .2 ends reach I2CPU0.3/.1 respectively. The centre is 3.3V. PWRLED0.2 is 3.3V and .1 reaches R2.2. R2.1 feeds D1.A, with D1.C grounded. These links sit on F.Cu. **Converted bridge warning**. In local footprint coordinates I2CPU0 copper ends at ±0.70485 mm against outer pad edges at ±0.71120 mm. PWRLED0 ends at +0.18415 mm against pad 2 at +0.19050 mm. Eagle specifies 0.0127 mm polygon stroke. The imported KiCad polygons have zero stroke, leaving 0.00635 mm between those shapes. Adjacent tracks approach from outside the gaps. The source notes describe cut links. Do not infer continuity from the netlist or preview.

**Decision.** Separate the BME680 circuits, including their single versus dual bypass capacitors. Reuse d42e21 B2 and B4 with [pilot 6afc22](../../../../config/functional_blocks/pilots.yaml). Q2/R3 and U2/C2/C3 match by role, value and numbered local connections. Their placements differ. The pilot grounds its QT tabs, uses a six-pin JP1 and splits R1 between indicator and mode functions. Preserve its ADXL345 title and ADXL343 symbol discrepancy.

## BMP384 comparison

Both Eagle U1 devices expand GND to 3, 8 and 9. VDDIO 1 and VDD 10 share VDD. Pins 2, 4, 5, 6 and 7 are clock, data, SDO, CSB and interrupt. C1 places 0.1 µF across VDD and ground.

- **[0c4fe4 standard](0c4fe4/proposal.yaml)**. J1 and J2 share the four bus contacts. J3 repeats those first four contacts then adds SDO, active-low CSB and INT. Eagle `!CSB!` and KiCad `~{CSB}` each contain exactly U1.6 and J3.6. U1 is R90 and C1 is about 4.44 mm away by origin.
- **[fc6419 Micro](fc6419/proposal.yaml)**. U1.6 joins VDD. U1.5 reaches only JP1.2. The generic address table's SPI row cannot establish SPI access. J1 is the only Qwiic connector. TP1–4 on the back repeat its pin order. J2.1 is INT and J3.1 is ground. The source pads have 0.7 mm drills. The single-pin 2.54 mm header BOM matches do not establish fit. U1 is R180 and C1 is about 1.96 mm away. Eagle declares four layers, with tracks and GND polygons only on the two outer faces.
- **Shared B3–B5**. JP1.2 selects SDO. JP1.3 reaches R3.1 with R3.2 at VDD. JP1.1 reaches R4.2 with R4.1 grounded. Both branches use 10 kΩ. JP2.2 is VDD, .3 reaches R1.2 with R1.1 on data, and .1 reaches R2.1 with R2.2 on clock. Both use 2.2 kΩ. JP3.2 is VDD and .1 feeds D1.A. D1.C reaches R5.2. The other end of this 1 kΩ resistor, R5.1, is on GND. Back copper polygons span JP1.2–3, both JP2 branches and JP3.1–2. Sheet 1 calls VDD the 0x77 default and ground 0x76. Assembly remains unknown.

**Decision.** Reuse B3–B5 at nominal circuit level, with distinct placements and component records. Standard 0603 becomes Micro 0402. R3/R4 change from 1% to 0.1% and the R1/R2 and R5 symbols change from 1/10 W to 1/16 W. Keep B1, B2 and B6 separate because of port count, CSB and exposed pins respectively.

## [655b72 SparkFun BME280](655b72/proposal.yaml)

J1/J2 and J3 share 3.3V and the bus. U1 has the same eight-pad assignments as a1aca7, with a different sensor and package. C1 and C2 each span 3.3V and ground. J4.1 carries active-low CS to U1.2 and R1.1. R1.2 reaches JP2.1 and JP2.2 is 3.3V. J4.2 carries SDO to U1.5 and JP3.2. JP3.1 is ground. JP3.3 reaches R2.1 and R2.2 is 3.3V. Use the JP designators and local notes over the inconsistent SJ overview. The B.Cu JP2 line and JP3.2–3 rectangle support the intended pull-ups and 0x77 default. The empty Eagle signal N$1 has no contacts.

**Decision.** Reuse B1, B4 and B5 with a1aca7. The ordered port types and pin sets match despite the four-pin header labels I2C and PTH. J1 is on the right where a1aca7 has J7. R3/R4 reach JP4.3/.1 from data/clock, with .2 at 3.3V. JP1.2 takes 3.3V and .1 feeds R5.2, then R5.1 feeds D1.A with D1.C grounded. Both links use back copper rectangles here. Keep the source geometry and a1aca7 caveat distinct. The BMP384 LED uses the resistor on the cathode side, so keep that circuit separate. B2, B3 and B6 differ by sensor, CS/SDO network and auxiliary pin set.

## Audit trail

The independent electrical reviewer worked from the local catalogue and each board's authored YAML, original manifest, Eagle XML, pre-match KiCad files, presentation BOM and saved MCP assets. SHA-256 prefixes below identify the reviewed snapshots. SCH denotes the MCP project fingerprint and PCB denotes the raw converted board. Timings are seconds per board for source checks, geometry checks and the first proposal pass, excluding reading, visual inspection and writing.

| Board | SCH | PCB | Proposal | Tracks / vias | Trace mm | Seconds |
|---|---|---|---|---:|---:|---|
| d42e21 | 49cff61be08f | e3b9dcf14a7b | 4201feed40b6 | 158 / 15 | 229.449 | 0.229 / 0.212 / 0.253 |
| a1aca7 | 269b31f36c75 | c8baaf32e166 | d019647bed1f | 117 / 19 | 218.917 | 0.562 / 0.360 / 0.348 |
| 0c4fe4 | 5bb9da825ca4 | 98cf62a31626 | eb6e1e8ba6dd | 99 / 42 | 182.434 | 0.814 / 0.399 / 0.408 |
| fc6419 | 7eada97e9bbd | 262b85fb5aae | 85ed2d104468 | 105 / 27 | 80.320 | 0.756 / 0.325 / 0.339 |
| 655b72 | 7b7bdbdb9d34 | 3e459634dff7 | 03dd4778405a | 120 / 24 | 214.927 | 0.558 / 0.307 / 0.328 |

1. Used `.\.venv\Scripts\python.exe -B -X utf8 -` with in-memory inspection scripts. Verified original file hashes and both MCP manifests including the sheet PDFs, netlists, routing summaries and features. Resolved each Eagle part by library, deviceset, device, gate and pin. Split pad lists on whitespace. Compared full numbered terminal groups with PCB contactrefs and KiCad sheet 1. Compared raw KiCad footprint pad/net pairs with the saved features as multisets including unnamed nets. Renamed nets were equivalent by contact sets. All SparkFun boards have four unassigned fiducial pads and two PCB-only NC lands per Qwiic socket.
2. Rotated Eagle package pad offsets, mirrored back placements, inverted Y and solved one translation per board. All 284 centres matched within 0.0001 mm and SMD sides agreed. Compared each net's via count and track multisets by layer, width and straight-line length rounded to five decimals. Viewed every sheet with `pdftoppm -singlefile -scale-to 870 -png` and both cached copper previews. The lengths sum all track branches. All boards warn of unsaved zone fill. No pad-to-pad continuity, fitted options, ratings or hardware performance were verified.
3. Compared each proposal with pin-bearing symbols and both endpoints of each named edge. Rechecked the [integrated membership](../../../../config/functional_blocks/wave_a.yaml) at `d538c127d3a3` including nested reference subsets. Grouped local pins by ordered role and number, treating isolated pins separately. Source labels alone yielded 27 distinct circuits in the proposals. The integrated nominal values give 24 within Wave A, six repeated occurrences and two matches to the prior pilot. This supports 22 additions without assigning IDs.
4. Started 2026-12-26 19:57:00 UTC. Initial inspection needed a missing loop key. An initial hash assertion compared a single KiCad file to a project digest. Retried with the exporter's `fingerprint(*inputs(base))`, including the project and sheet, and all checks passed. The first packet pass finished at 20:00:14. The 655b72 wording changed from `37e1a0c9e9a9` to the tabled revision. The repeated packet pass took 1.446 s with unchanged memberships. A missing newline between two in-memory snippets prevented the first integration check from starting. The corrected check passed in 1.617 s at 20:02:02. Recheck dependent memberships and copper if these hashes change.
5. At 20:03:22 UTC the updated integration at `48c506836c6e` passed the same comparisons in 1.488 s. The five proposal hashes remained unchanged and all local links in this review resolved. Wall time to this check was 382 s including inspection, comparisons and documentation.
