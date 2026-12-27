# Independent electrical review of E05 through E09

Of 90 frozen project IDs, 84 passed electrical review and six remain partial. This review covers schematic assignments and evidence for circuit reuse. It does not establish jumper state, routed continuity, RF performance, isolation rating or hardware operation.

| Batch | IDs | Pass | Partial | Pins | Blocks | Connectors | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| [E05](E05-electrical.json) | 20 | 19 | 1 | 2035 | 344 | 77 | 46.46 |
| [E06](E06-electrical.json) | 20 | 18 | 2 | 2039 | 322 | 80 | 57.97 |
| [E07](E07-electrical.json) | 20 | 19 | 1 | 1903 | 317 | 72 | 36.98 |
| [E08](E08-electrical.json) | 20 | 19 | 1 | 1846 | 321 | 78 | 34.48 |
| [E09](E09-electrical.json) | 10 | 9 | 1 | 1050 | 178 | 39 | 16.87 |
| Total | 90 | 84 | 6 | 8873 | 1482 | 346 | 192.75 |

## Scope and reproduction

The first scan started 2026-12-26T21:57:50.886+00:00. The receipts were checked at 2026-12-26T22:10:17.232+00:00, 746.3 seconds later. Check seconds include measured initial, trial and final partition work, source comparisons and final binding checks. They exclude interpretation, exploratory diagnostics and superseded partition retries. Per-project timings and fingerprints are in the linked JSON files.

From the repository root in the virtual environment, use the frozen row from `catalogue.ledger.working.inventory()` and the short ID decision in `decisions.yaml`. Evaluate `partition(row, inspect(row), decision)` with the integrated E profile. Compare `ledger.working.hash_object(result)` to the receipt before applying it. Local review used `PYTHONPATH=.` and `python -B` on scratch scripts in `data_not_in_git/blocks_review/e_late`. The sequence was `scan.py`, `evidence.py`, `brief.py E05 E06 E07 E08 E09`, `build.py`, `test.py`, `rescan.py`, `reconcile.py`, `overlaycheck.py`, `rescan2.py`, `orphans.py`, `run.py`, `anonymous.py` and `run.py save`. The inventory writer was disabled. The review did not allocate parts or publish boards.

On 83 Eagle pairs, expand the original device connections by gate and logical pin to every listed pad, retain aliases and compare contact sets against the original PCB, exported terminals and normalized features. Include singletons and count physical pad instances. On the 7 native boards compare original pad assignments and confirm that normalized schematic bytes match the original. Compare the reference, unit and pin inventory with every assigned leaf, then recompute shared ports, both ends of diagram links, connector peers and adjacent pad distances. The connector map hash refers to the independent reconstruction.

## Discrepancies and retries

The initial implicit-pin inspection script assumed U1 on the RV-1805 board. The retry used U2 and confirmed that pad 11 has zero width and height, no signal and no normalized physical pad. On 208fec the two unassigned DEV and PRO lands have aliases DEV0 and PRO0. No assigned terminal changed. The only remaining source differences were export mismatches on seven boards. All seven corrected partitions match the original named contact groups, and the saved before and after records account for every changed pin.

- **1c4eea** split the exported GPA0 merge into JP2.1 with IC2.1 and JP6.1 with IC2.10. IC2 is an I/O expander.
- **b078c7 and e1d9e5** restore X2 MNT1 through MNT4 from implicit GND power pins on the request-only SHELL gate. Clock P and N reach GPIO12 and GPIO13 on one host and GPIO14 and GPIO15 on the other.
- **8be6d6** retains the ON/OFF switch S2 singleton N$14.
- **bb6eef** separates RESET at U1.12 and R6.1 from the two varistor returns at FB2.
- **449334** removes the exported group on eight unassigned shield lands.
- **a5d2cd** separates the antenna node at RFIN from the 3.3V side of the 33 nH feed.

Implicit power pin names also explain U1.15 DCC on 27a5af, 764437 and 3b9910, U1.41 DEC2 on 27a5af and U1.25 NC1 on c0bf4b. Each is an isolated assignment with no original signal wire. The final targeted rerun corrected the camera DATA1 link on db9d54 and the CAN standby and interrupt links on d66458 after the first trial treated them as address selection.

Nine boards have a single wire without contacts. The six-antenna evaluation board bb189d has twelve one-via groups without contacts, separate from the six antenna feeds. The twelve copper-only groups on dc5b34 contain connected strips and require follow-up.

## Reuse and electrical boundaries

All blocks were compared by role, values, numbered pin groups, symbol and unit names and exposed nets. For anonymous external signals the comparison includes remote device roles and numbered pins. The registry snapshot yielded 183 matching occurrences and within-scope comparison added 79. Another 1112 bindings were distinct at the time of review. The 108 blocks on partial projects remain isolated. A matching block does not imply equivalent boards.

The CH334F hubs share upstream contacts, but expose two and four downstream pairs respectively. The 7b2ba0 RS485 bridge uses TXDEN for both DE and active-low RE, with 220 ohms directly across A and B. The CAN examples use selectable 120 ohm paths. The 40d394 switch steers UART signals even though its device name includes USB. The two SAM-M8Q projects 237f4c and caa9fc have identical original schematic and board hashes. The RTK adapters 8bb00f and 173bc5 have different USB protection wiring.

## Component match follow-up

The package and numbered pad checks in `selection.py` and `cases.py` found two BSS138 matches that required downgrading. The bb6eef Q2 land pattern is SC70 and dcd7eb Q1 is a dual device with six SOT-363 pads. Both matches had used a single SOT-23 device. After the profile change, `rescan3.py`, `run.py` and `target.py` verified both candidate-only records, including their original and revised partition hashes. The circuit and boundary keys remained unchanged. The check timings include these targeted retries. The first receipt hash check against the previous summary failed after the two updates. This revision records the replacement hashes.

## Partial projects

- **3b9910** CP2102N title versus CP2104 symbol and CP210x value on U3. Verify fitted device.
- **dc5b34** Twelve routed groups without schematic terminals. Reconstruct prototype strips before reuse.
- **411239** IC1 value TJA1051T/3 conflicts with TCAN1051V symbol. Check assembly record.
- **3bc986** IC1 value CH9102F conflicts with CP2102N-24 symbol and CP2014VREG label.
- **e73d07** U3 LM117 value conflicts with LM1117 symbol. Verify regulator variant and unassigned OUT pad 4.
- **868e97** U1 value CAT24C51 conflicts with RM24C512C symbol. Verify memory device.

Recover the strip geometry for dc5b34. Resolve the other five identities against assembly records or a verified source revision before authorizing reuse.

## Receipt hashes

- [E05](E05-electrical.json) SHA-256 `ca282e73533b88cde0160693bc99115633ab8619f049c885b85fa3b9feff4e65`
- [E06](E06-electrical.json) SHA-256 `49e86afe17068396cc40a50447e10054800aa4be5db822457b9c878ec99ca441`
- [E07](E07-electrical.json) SHA-256 `0a59ddffac72ed09893b04c13746224debe84ba39ad7b526dba9035827f8afbd`
- [E08](E08-electrical.json) SHA-256 `81fc6759d1d8d4bebdf6ae12518d558e99a138a5085e9c130c274d2882b78667`
- [E09](E09-electrical.json) SHA-256 `460fa64c32b870216668fd7863e632129317491577990c5e665c60612c7e046d`
