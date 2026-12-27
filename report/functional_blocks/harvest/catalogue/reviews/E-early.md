# Independent electrical review of E01–E04

74 of 80 boards pass the electrical and reuse checks. Six require additional evidence. The receipts record the frozen IDs, source and partition fingerprints, initial and revised timings, ordered block memberships, comparison peers, isolated contacts and unverified part matches.

| Batch | Boards | Pins | Blocks | Pass | Partial |
| --- | ---: | ---: | ---: | ---: | ---: |
| [E01](E01-electrical.json) | 20 | 867 | 144 | 20 | 0 |
| [E02](E02-electrical.json) | 20 | 895 | 143 | 19 | 1 |
| [E03](E03-electrical.json) | 20 | 782 | 123 | 17 | 3 |
| [E04](E04-electrical.json) | 20 | 906 | 126 | 18 | 2 |

## Scope and evidence

Used the repository Python environment and `inventory()` to select E01 through E04. Ran `partition(row, inspect(row), decision)` before and after integration. Rechecked the SHA-256 of each partition against the staged analysis and the original CAD hashes against disk. All 80 schematic PDFs have one page. Visual review is separate.

Expanded each EAGLE device connection by library, device, gate and pin, retaining every mapped pad. Compared 1,059 nonempty terminal groups and 3,179 assigned contacts, including singletons, with the original PCB and normalized copper. Compared the spacing between pads on each package within 0.002 mm. The spacing entries give the closest pair, distance in mm and distinct distances between consecutive numeric contacts. Row turns and mounting tabs can affect these measurements. Fit and continuity remain unverified.

Checked all 3,450 pin assignments once at leaf level, including unit filters. Reconstructed the block terminal sets, boundary ports and both endpoints of 940 diagram links. Checked 536 staged blocks against the reviewed roles and terminals. Compared role values, symbol, pin name, number, unit, net grouping and local or external function. For anonymous boundary nets the comparison also checks the opposite device and pin. Checked the resulting design and layout identifiers against the generated board records. No reservations were written by the reviewer.

## Interpretation and reuse

- Reclassified PCF8574 and PCF8575 as I/O expanders and PCF8591 as an analog converter. The RTCs use separate backup domains. On c93838 the two PCF8523 packages share clock, supply and bus nets. Population remains unknown.
- On 51200b the pump capacitors C18 and C1 span paired pins. C2 and C3 connect the positive and negative pump rails to ground. On b685e6 the connector marked SDA and SCL carries IRIN from O1 and IROUT to Q1. Q1 sinks the two IR branches. On 8acd85 the two TX channels use MOSFETs while both RX channels use dividers.
- The 75c7ec and d13797 original files are byte-identical, as are 0582d0 and ef25de. The FTDI Rev B changes the grounded controls and series values. The FTDI Basic schematics 701cca and 950e76 specify different SJ2 defaults, so their selector roles remain separate. TXD and RXD assignments agree. Jumper closure is unverified.
- On 42ba34 the six JST contacts reach the opposite header in reverse number order. On d20234 the original library identifies U1 as the microSD contact pattern and U2 as the socket. On cf81ae the buffered signals are CLK, DI and CS. The DO path bypasses IC1.
- The 74 passing boards use 380 distinct design IDs. The review found 105 block occurrences with a matching earlier peer, including repetitions within one board. Two earlier projects remain partial. Only the red LED, 1k resistor and return jumper of f4b591.B3 match 292f56.B5. Only the 0.1uF VCC bypass of 1b639e.B25 is used to compare dc4543.B9. The parent devices remain outside those comparisons.

## Recovery and limitations

An initial source pass stopped at the imported Flora reference UNK3V3IN0. Rechecked the 3V3IN alias on d4e9a3, d7258c and f06207. The DCC and DEC2 power pins on d4e9a3 are singletons on pads 15 and 41. For 6f4016, 00ebb6 and 4e1154 the unplaced SHELL gate has four explicit power pin definitions GND@1 through GND@4 mapped to P$1 through P$4. Checked their direction, absent pinrefs and matching board assignments before accepting implicit supply names.

Six converted netlists differed from both original files and the normalized copper. The three HDMI boards lost shell ground, fc2ba5 lost IC2 ground contacts 5 through 12, 5c502f joined four unassigned mount contacts and 2f6968 joined two unassigned RAW pads. Verified all 45 overlay label changes, including ordinary renames, and all 134 affected-board groups with 341 assigned contacts. The exported files remain unchanged.

A first validation pass expected f4dbc1 C1 at the top level. Confirmed its nested supply role and retained the symbol conflict. A follow-up check included the two earlier partial peers at block scope. Rebuilt ce29e4 after the multiplexer category correction and checked its new hash. All 80 final hashes match the staged analyses.

- 542366 — Resolve R4 termination value 220 against the 22OHM symbol.
- 46bc39 — Verify PIC18F2553 project identity against the PIC18F2455 value and symbol at U2.
- acfa90 — Verify U2 marked FTS31XS-U against the FT231XS symbol.
- d4e9a3 — Verify SW1 value EG1319 against the EG1390 footprint and U1 MBT40 against the MDBT40 package.
- 2f6968 — Confirm target identity and fixture connections. Schematic mentions NEO-M8P but PCB text says Spectral Triad SEN-15050.
- f4dbc1 — Check C1. Its 10uF value and 3.3V bypass placement conflict with the resistor symbol.

The first partition began at 2026-12-26T21:57:40+00:00. The final receipt check finished at 2026-12-26T22:08:48+00:00 after 667.6 seconds elapsed, including interpretation and coordination. Per-board timings measure the recorded computations. The findings cover CAD evidence only. Ratings, fitted parts, assembled states and hardware operation remain unverified.
