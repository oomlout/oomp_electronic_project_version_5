# Independent electrical review of F04 through F06

27 of 35 boards passed the electrical partition and scoped reuse comparison. Eight remain partial. The review covers saved CAD and assigned contacts. Net labels do not establish measured voltage, safety, operating limits, continuity or fit. Switch positions and fitted options remain unknown.

| Batch | IDs | Pass | Partial | Pins | Blocks | Connector references | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| [F04](F04-electrical.json) | 15 | 13 | 2 | 1881 | 245 | 101 | 29.48 |
| [F05](F05-electrical.json) | 15 | 9 | 6 | 1250 | 204 | 75 | 20.76 |
| [F06](F06-electrical.json) | 5 | 5 | 0 | 436 | 71 | 28 | 7.65 |
| Total | 35 | 27 | 8 | 3567 | 520 | 204 | 57.89 |

## Reproduction and scope

Work began at 2026-12-26T22:18:14.126+00:00 and the final receipt checks ended at 2026-12-26T22:49:21.832+00:00. Elapsed time was 1867.7 seconds including an interruption and integration waits. Check seconds cover the recorded initial and retained final inspections and partitions, source and geometry comparisons and final binding checks. They exclude interpretation, retries and superseded checks.

Use the repository virtual environment with the repository root on PYTHONPATH. For the frozen rows returned by `catalogue.ledger.working.inventory()`, evaluate `partition(row, inspect(row), read(HERE/'decisions.yaml').get(row['short'], {}))`. All 35 results matched the staged analysis byte hashes via `hash_object`. The reviewer disabled inventory writes. The independent local scripts under `data_not_in_git/blocks_review/f_late` were run with Python -B. The principal sequence was `scan.py`, `evidence.py`, `eagle.py`, `check.py`, `ids.py`, `propose.py`, lead integration, `final.py`, `cases.py`, `final.py 7f8f78 9b8a20`, `alias.py`, `overlay.py`, `count.py`, `run.py save` and `summary.py`.

Expanded each Eagle device by gate, pin and every mapped pad. Reviewed all 35 one-sheet PDF text layers and compared original pad separations with normalized geometry within 0.002 mm. The sources contained 3,870 pad instances and 3,294 distinct assigned contacts across 692 nonempty groups including singletons. The receipts preserve input fingerprints, original named groups, unmatched contacts, per-net layer totals and candidate IDs. Routed lengths cover whole nets. They cannot verify individual paths.

All 3,567 schematic pins belonged to exactly one of 959 occupied leaves. Rebuilt the shared ports, checked 625 diagram links at both ends and verified connector peers and measured spacings. The comparison included role order, values, terminal sets, units, device and pin names and the remote roles and pins on 176 anonymous block ports. At the recorded registry snapshot, 96 block occurrences had a registered peer, five had an additional local peer and 288 were distinct. The 131 blocks on partial projects remain isolated.

## Corrections and failed checks

- The first BQ24074 scan missed the current-link aliases. The corrected 0edc6b decision maps 0.5A, 1A and 1.5A to UNK0.5A0, UNK1A0 and UNK1.5A0. All 127 physical pads reconcile. Two one-wire groups lack contacts. On 4dc58d two separate vias lack contacts.
- Seven exports grouped unassigned USB pads. The original schematic, PCB and cached copper agreed including singletons. Rechecking 183 changed pin records including renamed nets restored exactly those groups. The changes remove J1 SHLD1 through SHLD4 on 336e10 and 1ca519, X3 A6/B6 and A7/B7 on 3246a5 and 917c75, J3 S1 through S4 on bd018a and 52a5d4, and twelve J3 shield lands on d98f4f from the spurious groups.
- The initial occurrence-count check failed because 20 original contactrefs repeat an identical net, reference and pad. There are ten on 2ed476, eight on ab4e62 and one each on c4fbf5 and 35dcd4. The retry preserved the duplicates while comparing unique memberships. A route lookup by literal name then failed on RESET. Rechecking by exact terminal sets resolved 18 renamed groups one to one.
- Rechecked JP2 on 7f8f78 and 9b8a20 after the terminal footprint correction. The measured 2.54 mm spacing alone cannot verify a generic header. Both matches are candidate-only. All disputed device and inductor references on the held projects lack accepted IDs.
- Diagnostic retries redirected a truncated BOM pipe to a file, restricted the summary glob to six hexadecimal characters and handled optional nested lists on singleton blocks.

## Circuit comparison

The 336e10 and 1ca519 MicroMod carriers share all 21 role and boundary signatures. Their USB diodes feed the fuse branch, with BYP0 parallel to the fuse. The battery diodes feed VIN directly. On 0edc6b BATT0 pad 1 reaches VLIPO, while the carrier battery contacts use pad 2. On b00aaf the USB return reaches the jack's physical GNDBREAK land, separate from board ground. Never transfer polarity or switch state between these examples.

The two BQ25185 breakouts 3246a5 and 917c75 have identical schematic bytes, distinct PCB bytes and 16 matching block signatures. The 0bcb93 and bb025e MCP73833 boards share both source hashes and all 13 block signatures. On the AP63357 pair 778ebc and 5d081c the buck, feedforward and enable networks agree. Only the larger board has a switched indicator and additional terminals. On 72d352 the gauge senses across R11 between BATTERY_IN and V_BATT, while the charger state and power-good selection remain separate.

## Partial evidence and recovery

- **2ed476** has a verified VBUS singleton at SIM808 U3 gate G$1, P$25. The original VBUS power pin has no explicit pinref. The board and export both assign this isolated contact. Verify IC1 74VHCT125PW versus ABT technology and Q1 DTC143ZUAT106 versus MUN2211T1 against assembly evidence.
- **95be97** has 23 PR strips, each with two wires and three vias, plus three separate vias. Reconstruct these copper-only functions before complete reuse.
- **9ee84d, c4fbf5 and ab4e62** require verification of MMUN2133LT1G versus MUN2114T1 and the feedback value against source notes. LBI senses the input and FB senses the output. On c4fbf5 the battery connector is on VLIPO and the boost input is on VBAT.
- **e3d0a2** has separate positive and negative loops with FBP and FBN. Verify both YSMC0420V-4R7M inductors against NR401 lands.
- **35dcd4** uses Q1 to switch an LED from PG. Check the NRS5030T1R0NMGJ value against the VLC5045 footprint.
- **9b8a20** requires confirmation of TLV62569 versus AP3429/A and the 252012CDMCDDS-2R2MC inductor versus NRH2412T lands.

## Receipt hashes

- [F04-electrical.json](F04-electrical.json) SHA-256 `29da866babf9d08bbbfca48cb3bcae1bf77717ebfebe97c9b3f3eac0165a63b3`
- [F05-electrical.json](F05-electrical.json) SHA-256 `cd6ac39f9c3a2812a91336abbd1fcb6b069dac54eaec2b2cc6e5c72476b77794`
- [F06-electrical.json](F06-electrical.json) SHA-256 `493d416f3870d47dd335e4967ad0a92426507a77b8216c0549fbb87ba8464cea`
