# Independent electrical review of D01–D04

Of 120 frozen assignments, 111 pass electrical grouping and comparison. One is a mechanical mounting plate. Eight remain partial pending component or variant evidence. Each linked receipt records full project IDs, source hashes, partition hashes, observations, checks and timings.

| Batch | Boards | Pins | Blocks | Electrical pass | Mechanical | Partial |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [D01](D01-electrical.json) | 30 | 1315 | 144 | 29 | 0 | 1 |
| [D02](D02-electrical.json) | 30 | 1301 | 187 | 28 | 0 | 2 |
| [D03](D03-electrical.json) | 30 | 852 | 156 | 27 | 0 | 3 |
| [D04](D04-electrical.json) | 30 | 862 | 135 | 27 | 1 | 2 |

## Evidence checked

Ran `inventory()` against the frozen queue, then `partition(row, inspect(row), decisions.get(short, {}))` with the repository Python environment. Recomputed all 120 after role corrections, then rechecked the four source overlays. The reviewed digest is `ledger.hash_object(partition)` before publication. Used an in-memory copy of the registry with persistence disabled.

Expanded every original EAGLE sheet pin through the selected deviceset, gate and device to its physical pads. Compared all 1,389 nonempty groups and 4,201 assigned contacts, including singletons, with original board contactrefs and normalized PCB assignments. Every original pair agreed. Checked pairwise pad distances against the original packages within 0.002 mm and checked exported connector peer lists against assigned pins. Each spacing record gives the closest two pad names, their separation in mm and the distinct distances for consecutive numeric contacts. The closest pair can include a mount or cross a row. The distances alone cannot establish connector fit.

Rechecked all 4,330 leaf assignments, nested unit filters, shared ports and 1,638 displayed links. Compared ordered role values, pin groups, symbol, unit and local or external functions for each candidate reuse. For generated port names, also compared opposite roles, values, symbols and pins. Found 90 block occurrences with a matching comparison peer including same-board repetitions. Each receipt gives the peer as short ID and local block ID. A shared subcircuit does not confer acceptance on its parent.

## Corrections and exceptions

- 9bd5a1 and cfc858 reuse 2.54 mm pad rows in layouts with different opposing packages. The generated names for these ports can coincide across projects. The revised comparison separates them by the attached contacts. The same check separates 892843 switch contacts from 68a0ff touchscreen contacts. On 53b2a4 and cc5ea6, JP1 alone retains the same header design. Pins 10 and 9 reach VDD and GND through FB1 and FB2 respectively on both boards. C2 and the ferrites have different external values and remain separate from the header comparison. The two 1 mm FPCs on a9ec2f still have equivalent contact assignments.
- 53b2a4, 468122, 8776b1 and adfaa1 have board text and component values corroborating ADS1115, TJA1051T/3, MAX4544 and TPL5110 respectively. Retain the differing library names and candidate warnings. No part match is promoted. On 468122, SW2 selects two 60 ohm termination legs with C1 at their midpoint. IC3 uses C18 across the pump pins.
- Both original files and normalized copper agree on four boards whose converted schematics differ. On f1f7d9 and ebf53f the export joins unassigned contacts. On daddf8 it merges distinct RGB conductors. On ed1169 it drops six pairs. Rechecked every before-and-after label, including routine renames, and all 57 corrected groups with 178 assigned contacts. The source overlays pass. Preserve the exported netlists and their discrepancies.
- Keep 60bece, 805be8, 49c7e7, 204662, 287d72 and 2db3b8 partial until the inverter family, diode type, LED package, receiver variant, memory technology and sensor variant are resolved. Keep ef78d0 and d80f43 separate. Their boost circuits share nominal values and pin assignments but 3.3 V and 5 V output markings differ. Verify the fitted converter suffix before reuse.
- 52f4eb contains two pinless symbols, four 3.048 mm holes and one 7.14375 mm hole. The board has no electrical pads, signals or routed features. Its pass covers only the mechanical classification.

## Limits and timing

The checks establish electrical membership and scoped comparisons. They leave fitted parts, jumper closure, voltage compatibility, copper continuity, visual acceptance and hardware operation unverified. Sheet PDFs were opened to check page scope. Visual inspection is separate.

The first partition began at 2026-12-26T21:34:38+00:00. The receipts were recorded at 2026-12-26T21:48:25+00:00, after 827.0 seconds of elapsed review time. Per-board durations measure computation, excluding interpretation and coordination. Initial checks identified classification errors and four export mismatches. A subsequent comparison caught seven ambiguous connector merges. Repeated the comparison after the registry change. The original EAGLE checks were reused only after verifying unchanged input fingerprints and pad coordinates.
