# Independent electrical review of F01–F03

40 of 45 frozen projects pass the CAD membership and scoped design comparisons. Five retain specific holds. These checks leave rated limits, fitted parts, jumper state, continuity and operation unverified.

| Batch | Boards | Pins | Blocks | Pass | Partial |
| --- | ---: | ---: | ---: | ---: | ---: |
| [F01](F01-electrical.json) | 15 | 626 | 103 | 12 | 3 |
| [F02](F02-electrical.json) | 15 | 595 | 98 | 14 | 1 |
| [F03](F03-electrical.json) | 15 | 431 | 100 | 14 | 1 |

## Checks and corrections

Used the repository virtual environment with `inventory()`, `inspect(row)` and `partition(row, source, decision)`. Reviewed original EAGLE gate-to-pad mappings including multi-pad pins, 45 single-page schematic PDFs, 526 BOM rows, 582 electrical references and 1,739 numbered pads on those references. Verified 963 input hashes, including original CAD and working definitions, and 118 manifest entries. Compared all package pad spacings within 0.002 mm. Each spacing entry records the nearest pair and the distances between consecutive numeric pads. Package fit remains unverified.

Compared 376 nonempty groups with 1,558 assigned contacts across the originals, schematic analysis and saved copper. The explicit pinref pass omitted 2ba6f5 IC1.2. Its MPM3610 G$1 VCC pin has direction pwr, maps to pad 2 and has no pinref. Its original PCB, exported schematic and cached pad agree on the isolated VCC assignment with no segments, vias or zones. The first route check compared literal labels at 89b582. Rechecked !ON and the normalized inverted ON label by their full JP3.2, R2.2 and X1.4 endpoint group. A terminal listing stopped on a Greek mu and was rerun with UTF-8.

Verified 2,665 segments, 443 vias and 156 zones against the routing cache. Four arcs are outside the segment totals. N$4 on 06100a and N$5 on 959f58 each have a segment without contactrefs. No terminal or jumper state was inferred from those segments. The receipts retain unmapped pads and unassigned pins separately.

Five converted netlists joined unused contacts. On 76efbe these were three JP4 shields. On c06ff6 they were eleven castellated pairs. Both AP3429 boards a74c23 and 9cde42 had joined J2 break contacts. On 268023 the export paired J2 A6/B6 and A7/B7. Rechecked all 89 overlay changes including routine renames and all 46 groups with 204 contacts on those five boards. No source file was changed.

Eight connector matches were downgraded. Terminal footprints on 5586cc and 60a77e and castellated contacts on c06ff6 need more than matching pitch. On 381cf8 the title, sheet note and 0.8 mm USB-MINIB lands support Mini despite the Micro value. On 713775 JP9 has five contacts against a nine-pin match.

## Reuse and boundaries

Recomputed all 45 partitions after profile integration. Their hashes match staged analyses. Verified 1,652 unique pin assignments, 419 nested entries, 301 blocks and both endpoints of 217 displayed links. Checked ordered roles and values, symbol, pin name, unit and number, grouped nets and boundary functions. Anonymous external nets also include the opposing roles, devices and pins. Compared the resulting identifiers with staged project records. The 40 passing boards use 227 distinct design IDs. Forty-five block occurrences have comparison peers, including repeated roles within a board.

- F01 has separate STAT paths in the Micro Lipo family. On b99ff2 JP3 also taps STAT. The PROG branches on 618f3d and b99ff2 agree. On bd5c0a SW1 selects separate returns. On 745911 the pushbutton and feedback drive the logic latch, while KILL reaches the grounded-emitter transistor via R4.
- F02 includes LT1302 examples f6e36e and 3f79f5 with equal USB data dividers. Both boards carry a v3 marking but only 3f79f5 returns VC through C2. The AP3429 pair changes the FB and LED resistors. Both AP63203 boards share the directly sensed output and enable divider. On f4f58b the v18 schematic explicitly revises NCP1400 to NCP1402 and 22uH to 47uH despite the older PCB legend. On 8a645f the even binding posts follow separate fuses and LED1 senses 5V before F1.
- F03 includes byte-identical original pairs on 4d845a and 2f085c. Both switch battery positive while both negative tabs share ground. On 268023 the JST battery and J3 header reverse contact order. On 8a377d and 60a77e the AL8860 load capacitors bridge SET and the inductor return. The three-channel board keeps separate sense networks and control lines.

## Open evidence

- 06100a — Verify the MAX17048 device mapping. X3 SDA and SCL labels oppose the connector functions in both original files.
- 92f702 — Verify L1 marked SDER041H-2R2MS against the NRH2412T package before reuse.
- a88429 — Verify Q1 MMUN2133LT1G against MUN2114T1 and R3 marked 1.87M against the 1.85M note.
- a03977 — Verify R4 and R7 marked 750K and 1.125M against 750OHM symbols and the 1.125k schematic note.
- 92a7c4 — Check 12.5mm board legend against 24.5mm title and BATTCON_245MM_PTH package.

## Timing and receipts

The initial pass began at 2026-12-26T22:18:19+00:00. Receipt validation ended at 2026-12-26T22:46:07+00:00. Elapsed time was 1669.0 seconds including interpretation, coordination and a usage interruption. Recorded board computations totalled 37.81 seconds. The checks reused original evidence only after verifying hashes and pad coordinates. Visual review is separate.

- [F01](F01-electrical.json) SHA-256 `30965b8d094b931f31b27e774b6a3e3b0d83283b1c39e1c7b7c98991e5ff9bf0`
- [F02](F02-electrical.json) SHA-256 `97f9e273e76baeb3dc1f953817794659be2fd67a717c8c03698544a9a8cf8585`
- [F03](F03-electrical.json) SHA-256 `88abc7c8023e26a28bede1361d46a2e82d27be580fedb0db8f60fc6cd6636b0a`
