# Independent electrical review of D05 through D08

The review covers 105 frozen project IDs. The 97 passes include 92 electrical partitions and five non-electrical fixtures or artwork. Eight records remain partial. Counts describe the electrical review only. Publication, rendering and hardware tests are outside this review.

| Batch | IDs | Electrical | Non-electrical | Partial | Pins | Blocks | Connectors | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [D05](D05-electrical.json) | 30 | 28 | 0 | 2 | 955 | 177 | 55 | 28.19 |
| [D06](D06-electrical.json) | 30 | 24 | 4 | 2 | 1033 | 248 | 52 | 36.33 |
| [D07](D07-electrical.json) | 30 | 27 | 1 | 2 | 3010 | 552 | 377 | 31.95 |
| [D08](D08-electrical.json) | 15 | 13 | 0 | 2 | 1353 | 128 | 135 | 18.52 |
| Total | 105 | 92 | 5 | 8 | 6351 | 1105 | 619 | 114.98 |

## Evidence and checks

Initial scan started 2026-12-26T21:34:55.770+00:00. Handoff prepared 2026-12-26T21:45:35.814+00:00. Wall time from initial scan was 640.0 seconds. Check seconds sum instrumented source comparison, initial and final in-memory inspection and partition, and binding checks. They exclude interpretation time and intermediate retries. The JSON files retain timings by project.

The review used the repository virtual environment. Scratch commands were `python -B scan.py`, `python -B evidence.py`, `python -B rescan.py`, `python -B overlay.py`, `python -B overlaycheck.py` and `python -B review.py save` under `data_not_in_git/blocks_review/d_late` from the repository root with `PYTHONPATH=.`. Scratch checks disabled the inventory writer. No allocation or publication command ran.

To reproduce a partition, resolve the frozen CSV row by full project ID with `ledger.inventory()`, read the short ID decision in `catalogue/decisions.yaml`, evaluate `partition(row, inspect(row), decision)` and compare `ledger.hash_object(result)` with the receipt. In-memory hashes bind the corrected proposal before publication. The first saved analyses predated the adapter corrections. Rebuild any differing analysis before applying a receipt.

For the 99 Eagle pairs, expand every gate and logical pin into all named pads, apply the recorded reference aliases and compare complete groups against contactrefs, normalized routing features and exported netlists. Include singleton assignments and count every physical pad instance separately. For six native KiCad boards, the source schematic and normalized copy have identical hashes. Original native pad assignments and normalized groups agree. The two DE9 sheet warnings retain matching UUIDs. No pin count was inferred from a purchasing row.

Every leaf was checked by reference, unit and pin against the exported inventory. The review recomputed shared ports, checked both ends of diagram links, rebuilt connector peer lists and measured reported distances from pad centres. Switch, encoder and option bindings preserve device pin names and units. Copper-only groups outside symbol membership are counted separately. No assembly state or routed continuity is inferred.

## Design reuse

The review reconstructed each circuit from ordered roles, values and pin groups, then compared the exposed signal names, port status, component symbols, unit assignments and pin names. The receipts distinguish in-scope comparisons, matching registry entries and distinct bindings. A distinct binding has no matching peer in the checked scope. No design number was assigned. Matching a single block does not establish board equivalence.

The MiP adapters 5081dd and b5416b have the same four-pin order despite different via fields. The two Cowbell variants share breakout headers but differ in their host pad multiplicity. The DE9 sockets and headers keep distinct physical bindings. Pi Wedge variants differ in host pin counts or bypass values. The 26-contact Perma Proto variants differ in ground and GPIO assignments. The e77461 encoder options have opposite common polarities on their LED sections, so their integrated roles stay distinct.

### Anonymous connector signals

The follow-up at 2026-12-26T21:47:42.276+00:00 checked exposed anonymous signals across Wave D with `verifyPeers.py` and `recheck.py`. Equivalent names on f65a9d B9 through B12 and 8d06c1 B19 through B22 originally hid four different far-end bindings. The first design reaches pin 1 of a single land. The second reaches pin 2 or 1 of a two-contact header. The revised comparison distinguishes all four and preserves the five-land and 29-land internal strips. All three ae7454 and bec89a host connector pairs and both repeated f28da1 pairs retain matching far-end pins. The D07 receipt records the rule hash and the earlier boundary hashes.

## Exceptions and follow-up

The source overlay was rechecked independently on 1846ab, dc39eb, 73382d and 8697da. Each corrected mapping equals the original board by net name and full pad set. The original schematic device connections and normalized copper agree with those groups. Export differences and the original netlist hashes remain visible in the receipts. All correction entries match before and after pin records.

- **1d883e** JP2 and JP3 carry serial input and output respectively. JP1 exposes QA through QH. The upstream README says 74HC595 and the schematic gives 74LS595D.
- **65a686** SW1 symbol and footprint indicate CHOC but the value says MX SOCKET. Retain the two-terminal series diode path and withhold socket equivalence.
- **b37b1b** Fruit Jam front plate has four unassigned plated mounting holes and label artwork. Three empty Eagle signals have no wires, contactrefs or vias. No schematic nets.
- **986f04** MEMENTO front and back plate outlines and four unassigned plated mounting holes. No Eagle signals, pinrefs or converted routes with contacts.
- **c5ecba** RTK Facet retention plate has mechanical holes, dimensions and markings. No original pads, signals, pinrefs or normalized electrical terminals.
- **c05c24** Sticker alignment fixture has no symbol terminals or placed pads. One GND group comprises two polygons and a via without contactrefs. This is fixture copper without a circuit.
- **5f36bb** Upstream README identifies AP3602A and the schematic marks AP3602. Queue title AP6302 conflicts. IC1 C+ and C- span C3. Exact installed suffix remains unverified.
- **2df3b9** The 100 ALPHABET footprints contain four unassigned pads each. Three layer 1 wires inside each library package span the pad centres despite zero board contactrefs. Recover package copper before assigning connectivity.
- **e05a59** D1 and M1 share endpoints. Series R1 has value 33 and a 33K symbol. Verify the populated resistor before reuse.
- **29bd80** Ruler reference artwork has 567 isolated single-wire groups and two polygon groups. Zero contactrefs, vias, placed pads and schematic pinrefs. No electrical terminal circuit.
- **df9be8** Ground plate has 234 GND vias and two planes near the SMA mounting patterns. Zero contactrefs do not settle the RF ground function. Inspect the mechanical interface.
- **f5fe5b** The 144 Eagle groups contain 350 wires and 484 vias without schematic pins or contactrefs. Recover strip endpoints before assigning electrical roles.
- **fa7c6e** Eagle has 1124 separate via groups without pins or contactrefs. The source describes a through-hole prototyping grid. Recover lands from geometry before electrical assignment.

Resolve disputed values and identity against assembly records or verified upstream revisions. For the via grids, package copper and antenna ground plane, inspect copper geometry and intended contact locations before granting reuse.

## Receipt inventory

Each JSON key resolves to a full project ID, proposal hash, source hashes, check timings and board-specific observations.

- [D05 electrical review](D05-electrical.json) · 30 projects · SHA-256 `04872aca46bfe3d9e205ef318fe16ba31ad4236e6c4cd9ec081c31b6acfcb38c`
- [D06 electrical review](D06-electrical.json) · 30 projects · SHA-256 `f3ad018b28885b08e3dce9a0f81ce62ea934d6877f7f633c9890ce91610830db`
- [D07 electrical review](D07-electrical.json) · 30 projects · SHA-256 `b74e2891da2c100ac8b00ca7834a81e44a1f9cce2c064e7e420eb24f8fca89d1`
- [D08 electrical review](D08-electrical.json) · 15 projects · SHA-256 `ae8ff029a038c567014a5b553c4795b9d2656847ba98265f45ae6abbea36ee40`
