# Independent electrical review of H01 through H03

All 45 CAD partitions passed the terminal and design comparison checks. No hardware, assembly state, operating limit or end-to-end continuity was verified.

| Batch | Boards | Terminals | Occupied leaves | Blocks | Headers | Cached pad centres | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| [H01](H01-electrical.json) | 15 | 464 | 151 | 68 | 18 | 552 | 12.54 |
| [H02](H02-electrical.json) | 15 | 332 | 116 | 73 | 42 | 393 | 8.36 |
| [H03](H03-electrical.json) | 15 | 376 | 126 | 67 | 13 | 405 | 9.10 |
| Total | 45 | 1172 | 393 | 208 | 73 | 1350 | 30.01 |

## Evidence and repeatability

The first inspection began at 2026-12-26T23:28:16.654+00:00. Final binding checks ended at 2026-12-26T23:40:13.881+00:00, 717.2 seconds later. Check seconds sum the retained initial and final inspections, partitioning, source, geometry and binding checks. They exclude retries, interpretation and time awaiting integration.

All 45 staged hashes matched independent partitions. The receipts retain full project IDs, original and normalized fingerprints, terminal groups, per-block signatures, rejected matches and the registry snapshot hash. Recompute each hash in the repository environment with `hash_object(partition(row, inspect(row), read(HERE/'decisions.yaml').get(row['short'], {})))` after selecting the frozen inventory row. Compare it with the receipt and the staged analysis SHA-256.

- H01 receipt SHA-256 `eeb9a557ff2168d7a22ba36992aff6ed908ccd4f175806d36575da48e34c62c0`
- H02 receipt SHA-256 `c9838be226893c75397e4089341c3b7f5895935f2f9c753b6892fc5b41f88405`
- H03 receipt SHA-256 `5ddae67d153e4290e2ea8bf790fae296548004bdc7b78b851ac359a6b57198c9`

The independent checks covered 35 Eagle XML projects and ten native KiCad projects. Expanded each Eagle device, gate and pin into physical contacts. Verified native schematic byte equality with the converted copy. Read all 45 one-page schematic text layers and compared exported netlists with source board and cached groups. Rechecked 1091 input hashes, 1350 numbered land instances and 326 nonempty original signal groups including singletons. Ten unassigned FD1 fiducials remain outside electrical membership. All cached pad centres fall within their outlines, including the eight separate sections of 161694.

The cache contains 2240 straight segments, 317 vias, 86 zones and 13 arcs. Verified segment, via and zone counts per net. Ground arcs occur on b77209, bd334a and d22f82. Straight lengths describe whole nets. Checked 214 diagram links at both ends, 112 connector references and 78 anonymous block boundaries. Checked the pin, unit, peer and role ordering for 44 registry matches and five further local matches. The other 159 blocks have distinct comparison keys in this review. Shared header pin order alone cannot establish equivalent sensor behaviour.

## Source corrections and uncertainty

- The first 161694 comparison failed on the original 1_R1 reference. Mapping it to UNK1_R1 reconciles both pads at U2.A2 and the shared U2.HA, JP16.2 and JP16.3 group. The eight sections have separate contacts. FLEX, FORCE and KNOCK use external elements. The methane device name and MQ-3 footprint leave the gas sensor identity uncertain. The LilyPad LIGHT and TEMP aliases also preserve all three tabs each.
- The 9cd6a6 export lost U1.K alone on N$1. Original schematic, original PCB and cached contacts agree on all seven groups. The analysis overlay restores that singleton and the N$2 name on Q1.3 and U1.F/G. All four pin changes were checked independently. The exported files retain their hashes.
- The b77209 review was reopened after checking contact-free traces. Original Eagle layer 16 and cached B.Cu show 0.254 mm strokes ending inside pads 2 and 1 of all four mirrored jumpers. SJ1 uses A0 from x 17.780 to 19.304 mm. SJ2–4 use N$3–5 from x 18.034 to 19.050 mm with no contact references. See `jumper_geometry` for both coordinate frames. These overlaps support nominal grounding despite the open package name. Logical contacts and physical cut state remain separate. The 10c6e0 N$1 polygon on layer 16 also lacks contact references.
- The 4e669e DATA pull-up has a package-local 0.2032 mm stroke across SJ1. The sheet identifies SHT1x two-wire serial and excludes I²C. The LED and timing links on 7e0ec4, b08476, b0906a, d22f82 and bd334a include unassigned WIRE lands spanning the gap. The ACS723 bandwidth selectors on e9043f and 9228d8 have 0.1778 mm nominal pad gaps.
- Duplicate ground contact references on d6cbe3 U3.7 and 34ad5f U1.5 each map to one physical terminal. The d6cbe3 diodes retain uncertain vendor suffixes. The 995e57 JP1/JP2 drills are 2 mm compared with 1.016 mm on JP4/JP5. The 566391 analog Hall value conflicts with a SI7201 symbol and five-pin match on a three-land footprint. The 25e881 AD8495 inputs, reference and output support thermocouple amplification despite the TP4056M footprint name. U2 vendor attribution and L1 ratings remain uncertain.
- Initial diagnostics stopped on the unrecognized 161694 alias and a hierarchy query with mismatched parentheses. The corrected alias, query and geometry checks passed. An older b77209 hash failed the staged check after the note revision. A fresh inspection and partition matched the regenerated analysis.

## Circuit comparisons

The Adafruit ff6864 ADXL33X CAD matches all three 43ba0d blocks despite different project names. Its 12/10/8 axis pins and 100 nF shunts match the SparkFun cfe2b9 topology, with different regulation and header order. The 345eb1 and 3c068a ADXL377 layouts both use 5/4/16 and 10 nF. Only 345eb1 grounds reserved pads 1 and 3 and adds a regulator. The 1ee3a8 SPI and interrupt headers are independent.

All seven H03 MQ designs match the ordered components, units, terminals, ports and four circuit signatures on 8a0ace. AO reaches the comparator and header, while D0 has a pull-up and indicator. Project titles supply the gas variant. The symbol says MQ-X. The 4ca406 and 69bc0b original KiCad board, schematic and project files are byte-identical under separate manifests.

On 5eaea7 the QRE1113 collector has a pull-up. On 242986 the corresponding node has a timing capacitor to VCC and a series resistor to OUT. The 06c65d bridge combinator contains passive wiring and separate temperature contacts. The two low-current designs use OPA344 feedback with 22 kΩ on e9043f and 47 kΩ on 995e57. FILT and VIOUT have different functions.

Scratch replay used the repository Python interpreter with the root on PYTHONPATH under `data_not_in_git/blocks_review/h_early`. Principal checks were `scan.py`, `evidence.py`, `eagle.py`, `more.py`, `show.py`, `raw.py`, `outline.py`, `mq.py`, `propose.py`, lead integration, `final.py`, `feature.py`, `copper.py`, `jumps.py`, `bridgecheck.py`, `patch.py`, lead revision, `final.py b77209`, `receipt.py save` and `report.py`. Inventory writes were disabled. No IDs were allocated by the reviewer.
