# L14–L26 electrical review

I checked 52 multisheet projects. The electrical partition and interface checks passed on 35. Seventeen remain partial pending part, assembly or board-edge evidence. The checks cover CAD and catalogue agreement. Fitted parts, physical continuity, correct operation and manufacturing suitability remain unverified.

| Batch | Passed | Held | Sheets | Blocks | Terminals | Headers | Staged hashes matching | Electrical receipt SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| [L14](L14-electrical.json) | 2 | 2 | 8 | 310 | 1412 | 4 | 4/4 | 2c29277bcfb878e5ad55ef6d80f0efdebd9b36b97af3825ae30eef721a69880e |
| [L15](L15-electrical.json) | 3 | 1 | 8 | 203 | 1052 | 16 | 4/4 | a42de3053ecaf08e6f3d06b9efd985114f58642fcbfdd7db2b3374eec08e1fc2 |
| [L16](L16-electrical.json) | 4 | 0 | 8 | 118 | 771 | 10 | 4/4 | cee95731ce5bac96fc4765189f86c51f69cab36d09eed181e9fd5773ed194636 |
| [L17](L17-electrical.json) | 3 | 1 | 8 | 410 | 1585 | 30 | 4/4 | 76a62f4f28f71cfd7300ce462c99cf84d818538591bb5e184260f0c295e52f03 |
| [L18](L18-electrical.json) | 3 | 1 | 8 | 514 | 2085 | 23 | 4/4 | 3d76f2dfb7c2e327f9715c02d4e8d47b2dadb8bef3881ae87825516ad44ca564 |
| [L19](L19-electrical.json) | 2 | 2 | 8 | 548 | 2475 | 16 | 4/4 | 08277803297282f9d608912e1f0f5d90031c330f547607d918304f70346aac54 |
| [L20](L20-electrical.json) | 3 | 1 | 8 | 458 | 2285 | 35 | 4/4 | 4d747eb5d9aa47ad9f884a8e42e4d084fb585161172bc473b057dc89efd873c3 |
| [L21](L21-electrical.json) | 4 | 0 | 12 | 272 | 1432 | 13 | 4/4 | 4d50e5c6925e54eb25c35bf04b16b6f21586e33e7dc2c6d2f65321ddce19e135 |
| [L22](L22-electrical.json) | 2 | 2 | 12 | 268 | 1468 | 13 | 4/4 | db9454c2119376c65642618d7e6a72fa5880ed1bada45d9d1e604eb19af750a7 |
| [L23](L23-electrical.json) | 0 | 4 | 12 | 338 | 1463 | 51 | 4/4 | 0f169d2b3fac50a9ac690c6a338027216735b24c20440edf7d22f083543a9f41 |
| [L24](L24-electrical.json) | 3 | 1 | 12 | 369 | 1808 | 32 | 4/4 | 8a7643c8890336e00e39185dd89ffa6f9754b510a50cf5ec7c7b6902b20ed651 |
| [L25](L25-electrical.json) | 4 | 0 | 13 | 385 | 1901 | 18 | 4/4 | 92cf0ec3891db5784b869ebf3270939905c354013c798a14657ec353591dcac7 |
| [L26](L26-electrical.json) | 2 | 2 | 21 | 601 | 2846 | 21 | 4/4 | 6d0f7e29839a622612901511dc5741b69f313d238ce4231e80dd0ea534c25714 |

The [frozen queue](../queue.csv) SHA-256 is dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037. The receipts include 7 reservation snapshots taken during staged verification. Each records project and source identity, the analysis hash, preflight hash, applied corrections, per-block signatures and interface comparisons.

## Originals and sheet boundaries

The 38 Eagle projects and 14 native KiCad projects have 138 pages and 6,022 placed electrical units. I checked the board definitions and 189 files against the source manifests and verified 1,273 input hashes. The coverage includes 153 references with multiple placements, of which 7 span sheets. I compared original Eagle gates by physical pad set and page for all 4,389 placements. For KiCad I followed sheet UUID paths. This identified 20 instance reference changes on bdaea9 and 19 each on a452a8 and ac0d97.

The initial schematic exports omitted 14 placements. The recovered positions agree with the source gates and converted drawings. On c6430b the five units belong to RN1, RN3 and RN5. On 1ea811 the analog audio and GPIO gates of U1 appear on pages 2 and 3. On c32ede R19 has three recovered units on page 2. On c8cbe4 U1 has its fifth unit on page 2. On f478e0 IC3 has gates P, A and C on page 4. Gate declaration order would give wrong assignments on 1ea811 and f478e0.

Eight pages have no electrical placements. Page 2 on d5a61f contains revision notes. Page 2 on c82784, b2b6b3, 231741 and d245e1 contains references and design notes. The root pages of f97338, a452a8 and ac0d97 show hierarchy. All other pages have placements.

The review found 1,388 signals with assigned terminals on more than one sheet and 1,165 global label names appearing on multiple pages, counted per project. On 933e6f I checked all 45 repeated local names against the hierarchy, page membership and original board terminal sets. For example, `/Core/IO14_HSTX2` joins J11.14 and U1.13. The separate `/IO30` net joins H1.D4, J9.4 and U1.38. The child sheets expose 26 hierarchical labels, including grouped buses.

## Electrical evidence

All 22,583 terminals have one owner across 5,771 leaves. The receipts preserve 1,399 unassigned terminals. I checked 4,814 original contact groups, 21,184 assigned contacts, 6,694 diagram links and 111 changes of route name. All 52 boards contain track segments. The geometry checks covered 23,706 cached pads, 23,656 mapped pads, 61,037 segments, 12,681 vias and 1,185 zones.

On 13 boards the corrected source overlays changed 952 pin records. I checked each changed assignment against the original schematic and PCB. For example, on 398290 JP3.6 is SCLK and D2.A is VBUS. The eight implicit power contacts are the four X7 shield grounds on 1eab69, IC4.43 on 726526, IC3.43 on c32ede, and J6.S5 and U1.57 on c3fda1. Separately, native USB shield pin S1 has a direct wire to ground on c82784 J1, b2b6b3 J1 and J2, and d245e1 J1. I verified the transformed endpoint and all four grounded lands at each port. The raw exports omit these shield nets.

I recomputed topology, selection, resistor symmetry, circuit, schematic, placement and routing signatures for 4,794 blocks. The comparison includes remote roles on 2,479 anonymous boundary occurrences. The receipts distinguish 747 registry matches, 65 local repeats, 2,039 distinct cases and 1,943 isolated blocks on partial projects.

The Bus Pirate projects a452a8 and ac0d97 share PCB SHA-256 468b22398253083c00acd322aae056c7951cbb94c2fbb7bc9a79a5d4851c17c6 and identical component, routing and block records. All 179 blocks match on all seven signatures. Both remain held. U402 has CD4067, CD74HC4067M and 74HCT4067PW118 indications. U403 uses adjustable feedback with R403 to R405 and C408. A fixed 3.3 V part match is unsupported. The 18-pixel path runs from R502 through LED719 to LED720 in signal order.

## Interfaces, assembly and geometry

I checked 778 connector maps and all 282 typed headers, including 2,357 logical assignments and 2,378 numbered lands. On 933e6f, the 32-hole H1 repeats the four expansion rows. J8 has ten separate lands and carries I²C, SPI, GPIO and power alongside the smaller J13 socket. On 1ea811 JP17 uses an AVR programming footprint for differential microphone and speaker signals. On d9aa4c J18 is a test pattern and J23 is the SWD row. On 231741 J5 and the JST at J6 expose the same debug pair and ground.

Ten power jacks have verified barrel footprints. The initial general contact role for fcf525 JP6 missed the power function. PWR connects to VIN, GND goes to Q2.D and GNDBREAK is open. On c8cbe4 JP18, both return contacts connect to ground. The four Crickit variants use X2, the ESP32-P4 boards and RP2350 RedBoard use J3, and f97338 uses J1. I checked all ten again after assigning the barrel role. After matching reordered block numbers by member and unit, only the jack labels, categories and design paths changed. Terminal ownership, connectivity, routes and all block signatures agree with the earlier analyses.

The 218 geometric contact reviews include 212 jumper sites, three USB sockets and three USB hubs. Of the jumpers, 138 have package copper, 182 have trace endpoint evidence, and 17 have a segment ending on two distinct pad bounds. Examples include front-copper N$16 on 85c8a3 SJ1 and back-copper N$4 on e32465 SJ1. Actual cuts, links, paste and population need physical confirmation. The additional endpoint matches on the three USB hubs connect pin 11 and the exposed pad on ground.

On 01de2e the antenna path through U14 depends on the L-band option and both bypass links. J13 has 3.5 mm screw terminal spacing. On 8f7450 and e8310f FB1 feeds antenna bias. On fd6c1b U8 and U9 condition wheel tick and direction for the ZED-F9R. On e20525 the zero-ohm C19 is a link. Check JP7 and JP8 before selecting the E1 or J8 antenna path.

The pad-centre comparison used the outside perimeter on d5a61f and the Bus Pirate panels. Check internal cuts separately. Both Bus Pirate outer boundaries measure 80 by 80 mm. On 510205 six lands for R18, R19 and R20 lie beyond the 60.96 mm outline. On e32465 the source repeats the perimeter. Connector supports and shield lands intersect slot geometry on 726526, d9aa4c and the four Crickit boards. Review the 4.064 mm edge opening on 8bab97, the 0.127 mm gaps on 8f7450, e8310f and fd6c1b, and the 0.0475 mm gap on c32ede before fabrication.

## Part evidence and holds

On 30d43c the ATMEGA32U4 device uses an 8 MHz resonator. On fcf525 the ATMEGA328 uses a 16 MHz resonator. On c82784 the native ATmega328P-A symbol and 32-pin TQFP agree with the 16 MHz board design. Check the full AU ordering suffix before procurement. On d5a61f the ATMEGA328 value overrides an ATMEGA168 device and the 8 MHz clock cannot resolve the part identity.

Across 5,026 BOM rows, 299 references retain candidate IDs without a confirmed part match. Of these, 115 have specific warnings. The 470 Ω at 100 MHz, 1 A ferrites on 85914d and 01de2e conflict with 600 Ω, 500 mA candidates. The same 470 Ω and 1 A specification on fbd999 L1, 933e6f L2 and f97338 L3 needs a rated ferrite match. On both Bus Pirates the 1.5 A marking on L201 cannot establish the proposed 15 Ω impedance.

| Batch | Board | Unresolved evidence |
|---|---|---|
| L14 | d5a61f | Confirm ATMEGA328 value versus ATMEGA168 device at U1 and the breakaway outline. |
| L14 | 6d7cd2 | Confirm light sensor U4. ALS-PT21 value conflicts with PT26-21C package. |
| L15 | 510205 | Confirm U4 LPC213X versus LPC 2148 legend. R18 to R20 are beyond the 60.96 mm outline. |
| L17 | 85914d | Confirm U3 population. The source lists ATSAMS70N19A-AN and ATSAMS70N20A-AN for different voice counts. |
| L18 | 726526 | Confirm IC1 drive family. The 74HCT1G125DBV value conflicts with the AHC device. |
| L19 | 01de2e | Confirm L-band assembly. The non-L-band note omits U14 and requires BYPASS1 and BYPASS2 closed. |
| L19 | d0f9d9 | Confirm U8 population. The NEO option requires USB2513 or higher per the drawing. |
| L20 | 1eab69 | Confirm U2 AP2112K versus LP2985, D3 1N4148 versus Schottky, and U9 ESP32-C6-MINI fit on ESP32-PICO-MINI lands. |
| L22 | b20408 | Confirm U4 ALS-PT21 versus PT26-21C footprint. |
| L22 | 9c8c5a | Confirm U4 ALS-PT21 versus PT26-21C footprint. |
| L23 | 48d350 | Confirm U4 ALS-PT21 versus PT26-21C footprint. Confirm U3 FAN5333BSX versus FAN5331 symbol. |
| L23 | 1ea811 | Confirm D4 to D6. BA340A values conflict with the B340A device designation. |
| L23 | f9d0af | Confirm GPS population. D2523T U6 and EM406 U9 share GPS_RX and GPS_TX but use different supplies and pad assignments. |
| L23 | c32ede | Confirm U2 ALS-PT21 versus PT26-21C footprint. |
| L24 | 8bab97 | Confirm IC4 reset supervisor. APX803-SAG value differs from AXP083-SAG device. |
| L26 | a452a8 | Confirm U402 logic family, U403 adjustable regulator, LMV321 versus LMV331, shift logic and SI2301 parts before assembly. |
| L26 | ac0d97 | Confirm U402 logic family, U403 adjustable regulator, LMV321 versus LMV331, shift logic and SI2301 parts before assembly. |

## Timing and corrections

Initial inspection began at 2026-12-27T02:24:19.287+00:00. The last binding check ended at 2026-12-27T03:03:52.440+00:00. Summed worker times were 71.22 s for preliminary inspection and partitioning, 268.57 s for source, placement and geometry checks, 95.52 s for integrated inspection and partitioning, and 35.62 s for final comparisons. Some checks ran concurrently.

I reran the native jumper comparison after its trace inputs became available. Initial preflights exposed role and grouping errors including the Bus Pirate U401 regulator. A separate comparison of all override keys detected the missing ten-contact J8 case on 933e6f. The final preflight, independent partition and staged analysis hashes agree on all 52 projects.
