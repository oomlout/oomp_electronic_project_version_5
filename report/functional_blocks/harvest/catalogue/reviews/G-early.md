# Independent electrical review of G01–G07

92 of 105 frozen controller candidates pass electrical partition and scoped design reuse review. Thirteen remain partial. This review does not establish fitted devices, jumper positions, continuity, logic compatibility or hardware operation.

| Batch | Boards | Pins | Blocks | Pass | Partial |
| --- | ---: | ---: | ---: | ---: | ---: |
| [G01](G01-electrical.json) | 15 | 952 | 119 | 14 | 1 |
| [G02](G02-electrical.json) | 15 | 871 | 140 | 12 | 3 |
| [G03](G03-electrical.json) | 15 | 842 | 111 | 15 | 0 |
| [G04](G04-electrical.json) | 15 | 1462 | 211 | 14 | 1 |
| [G05](G05-electrical.json) | 15 | 2186 | 283 | 14 | 1 |
| [G06](G06-electrical.json) | 15 | 2172 | 272 | 10 | 5 |
| [G07](G07-electrical.json) | 15 | 1835 | 239 | 13 | 2 |

## Evidence and corrections

Used the repository environment with inventory(), inspect(row) and partition(row, source, decision). Matched the full project IDs and recomputed 2,353 input hashes and 304 source manifest entries. Compared 2,061 original BOM lines including two pinless lenses and 33 ruler examples, 2,258 partition references, 10,578 numbered pads on those references and one saved schematic PDF page per board. Read original XML EAGLE gate mappings on 90 boards and original KiCad symbol UUIDs, pins, pads and nets on 14. Verified file integrity and matching dimensions for 210 front and back copper images. Visual inspection is separate. The binary EAGLE project 7fafdc failed the XML reader at byte zero and was rechecked on the export alone.

- The initial EAGLE comparisons missed fourteen sew contacts starting with a number in c6a3c4 and the 3V3 reference on 41dd64 and e47843. Rechecked the explicit UNK reference aliases by complete contact membership and pad spacing. The original labels remain in the source.
- Checked 24 power pads without explicit pinrefs by device, gate, direction, mapped pad and exact original board net. Four overlays reconciled 78 changed assignments including renames across 143 groups and 573 contacts. On ae0438 DB0 through DB3 are isolated JP1 contacts. On 9df1fd four SHELL contacts return to GND. On 6cb89c GND includes IC2.16 and IC2.THERMAL. On 2b4cf7 the original GND and VSYS mappings apply and CB1 unused pairs remain unassigned. Observed 9df1fd SCL and SDA at both CN1 and X1, while the two _5V branches stop at Q2 and R1.
- The first PIR check assumed no lands on K5. Rechecking the matching schematic and board UUID showed a pinless lens with four unnumbered, netless mounting holes. The BOM comparison first stopped on 1.25 mm easyC matches. Direct measurements support 1.00 mm pitch on all 26 flagged connectors. The 40 match warnings also include twelve paired castellated contacts, one terminal block and R6 on 80430a with an 0805 footprint against a 0603 match.

Compared 2,679 nonempty net groups and 9,442 assigned contacts including the export-only project. Checked 27,217 straight segments, 3,325 vias and 35,232 zone records by net against the copper cache. Lengths exclude 23 arcs. Of 149 net groups without contactrefs, 135 are individual vias in five-row arrays on 44504f, 69c69d, e2d77b and 137e36. The three ATtiny breakouts each have an isolated 0.635 mm N$2 segment. The other groups occur on 7fafdc, c6a3c4 and 4ccab6. None creates a schematic terminal.

## Partition and reuse checks

Verified 10,320 unique pins across 1,375 blocks, 1,461 nested entries and both ends of 2,413 displayed links. Checked circuit signatures, ordered role values, grouped terminals, units, symbol names and port functions. For external anonymous joins the comparison included opposing roles, values and pin identities. Found 460 block occurrences with exact comparison peers. The 92 passing records represent 754 distinct independent binding signatures. Sixteen references to earlier designs on 1f2a53 and f501be also have identical local signatures. Those references concern battery connectors, reset bias, USB boot circuitry and its test point, bypassing or pixel indication. None uses IC1, the component under review on both boards.

- G01 separates the receive-only LCD contacts on 5abc24 from JP4 serial reset and J1 programming. On 71320b a Raspberry Pi connector maps GPIO to headers marked A0 through A5. No ADC is present. On 7db4f9 the two ring signal names exchange positions at X1. Verify the jack assignment from the named pins.
- G02 separates the Teensy View panel and its flying capacitors from selectable contacts. J1 offers data options and J2 offers clock options. Both can select control lines. The two pedal boards preserve the J1 to C2 input and C5 to J2 output. Only a16cb4 connects the five wipers to a host placeholder.
- G03 has six easyC and Qwiic pairs with byte-identical KiCad schematics and boards within each pair. The fire and light examples have external A0 connectors. The C145954 connector code does not establish a magnetic sensor. K4 provides UPDI on these four examples.
- G04 separates encoder contacts, address returns and pixel chains. On 0f0c32 the odd X connectors expose switch returns and even connectors carry the LED sinks. On 27913e the oscillator-capable pins are address inputs. The f98347 and 0d9e63 projects have identical schematic bytes and different PCB files. The shared symbol cannot resolve the fitted ATtiny variant.
- G05 and G06 distinguish AVR resonators from the M0 crystal network. The M0 libraries named ATSAMD21J and ATSAMD21G both use 48-pad packages with identical pin names except pin 24. Both assign PA15, but disagree on its alternate SERCOM description. That alternate function remains unresolved. The Teensy adapters differ at the module battery contact, RTCBAT on 44a005 and VBAT on 5c9f01.
- G07 separates the QT Py header bus from CONN1 SDA1 and SCL1 on the ESP32 and RP2040 variants. The RP2040 boot switches reach QSPI_CS through diodes and resistors. On 4ccab6 the 33 E$ footprints belong to the Reference Ruler library. No original symbol, pinref or contactref uses them. Verified all 155 rear pad positions against mirrored and rotated originals within 0.002 mm. The package samples remain in the raw BOM and copper evidence. Removing the 33 synthetic PCB terminals preserved all 109 electrical pins, all 18 circuit signatures and the complete routing cache. The initial check conflated raw BOM rows with purchasing candidates and absolute coordinates with board-relative positions. The corrected check compares each representation separately.

## Outstanding evidence

- 7fafdc — Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.
- b41db7 — Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. Verify intended placement before reuse.
- a16cb4 — Original layer 20 spans x 0 to 160 mm. RV1 to RV5 lie outside at negative x. The Teensy placeholder is also outside. Verify intended placement before reuse.
- b8852d — Check reversed X1 symbol functions against USB-A-H physical pad orientation before reuse.
- ae0438 — Verify IC2 AT90USB162 against the ATMEGA32U2 device mapping.
- b2ad74 — Verify IC4 APX803-SAG value against the AXP083-SAG reset supervisor symbol.
- 35afdc — Check IC4 CH9102F against CP2102N-24, Q5 dual NPN against dual MOSFET and IC1 AHCT against AHC before reuse.
- f501be — Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.
- 4f26bd — Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.
- 1f2a53 — Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility. The DBV value also differs from the DCK SC70-5 footprint.
- e5aa26 — Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.
- 400ede — Verify IC2 74HCT2G34 against the 74LVC2G34 symbol before relying on logic compatibility.
- 4edbf9 — Q5 value specifies dual NPN but the device and gate pins specify dual N-channel MOSFET. Verify the boot circuit.

The converted 7fafdc edge fragment lies outside the electrical pads. The pedal originals place RV1 through RV5 at x −27.94 to −119.38 mm. On a16cb4 the host placeholder starts at x −124.46 mm. Verify the intended outlines and placement against a revised original.

## Timing and receipts

The initial partition pass began at 2026-12-26T22:53:16.581763+00:00. The latest comparison ended at 2026-12-26T23:25:23.747618+00:00 after 1927.2 seconds including review, retries and coordination. Recorded per-board computation totalled 235.79 seconds. The latest comparison matched 105 staged partitions and their assembled roles against the independent receipts. The assembled 7fafdc and pedal records also carry the expected outline warnings. All passing records with a repeated design ID had consistent role, circuit, boundary and independent binding signatures.

- [G01](G01-electrical.json) SHA-256 `fc43f80411e7e7150db57491073a3cd0a124e4197fa9d5512b6f56590fbc2da3`
- [G02](G02-electrical.json) SHA-256 `0542334168f40b127a27be3f77033477488ecf7dd404fec194929d9e8d36bafa`
- [G03](G03-electrical.json) SHA-256 `ab128f367c5dd45bea0491e03c472a9c12856d8446fab5f1328ec555774c03ea`
- [G04](G04-electrical.json) SHA-256 `5670ac884c5a51a9646910e385ef05cc2f448870c0268cd2655165c6e0e000f0`
- [G05](G05-electrical.json) SHA-256 `b7377da32c4afcb9fa5bc827613a05309c20bb053253ca777ff504b67f4f8bd9`
- [G06](G06-electrical.json) SHA-256 `a2853449b9856e757d23ef9c329a2214011537b8ba1f2edbadd6e87db14c7db7`
- [G07](G07-electrical.json) SHA-256 `933cc7c727d303049e85a38aa3a3bdc4762367cf5ebe9ff934299c3ce4537560`
