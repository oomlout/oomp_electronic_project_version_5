# Independent electrical review of G08 through G15

93 of 107 partitions passed. The remaining 14 stay partial. This decision covers CAD connectivity, assigned roles and comparisons. Supply labels, assembly options, firmware, operating limits, physical continuity and hardware performance remain unverified.

| Batch | IDs | Pass | Partial | Pin records | Blocks | Header functions | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| [G08](G08-electrical.json) | 15 | 9 | 6 | 1899 | 277 | 40 | 49.40 |
| [G09](G09-electrical.json) | 15 | 14 | 1 | 1981 | 318 | 32 | 46.89 |
| [G10](G10-electrical.json) | 15 | 15 | 0 | 1912 | 301 | 35 | 58.69 |
| [G11](G11-electrical.json) | 15 | 12 | 3 | 2328 | 395 | 50 | 54.67 |
| [G12](G12-electrical.json) | 15 | 12 | 3 | 2098 | 309 | 41 | 54.92 |
| [G13](G13-electrical.json) | 15 | 14 | 1 | 1343 | 145 | 21 | 50.11 |
| [G14](G14-electrical.json) | 15 | 15 | 0 | 1200 | 120 | 15 | 47.09 |
| [G15](G15-electrical.json) | 2 | 2 | 0 | 112 | 14 | 4 | 5.38 |
| Total | 107 | 93 | 14 | 12873 | 1879 | 238 | 367.15 |

## Evidence and repeatability

Initial work began at 2026-12-26T22:53:20.757+00:00. Receipt checks ended at 2026-12-26T23:16:25.063+00:00, 1384.3 seconds later. Check seconds count recorded initial and retained final inspection, partitioning, geometry, source and binding checks. They exclude interpretation, retries and integration waits. All 107 staged analysis files matched the independent hashes.

Use the repository virtual environment with the root on PYTHONPATH. Select the frozen inventory rows by batch. Verify source and project IDs and reproduce `hash_object(partition(row, inspect(row), read(HERE/'decisions.yaml').get(row['short'], {})))`. Compare to each receipt and the SHA-256 of its staged analysis. Registry checks reflect the snapshot named in each receipt. The independent scripts under `data_not_in_git/blocks_review/g_late` ran with Python -B. The principal sequence was `scan.py`, `retry.py`, `evidence.py`, `eagle.py`, `more.py`, `mini.py`, `matches.py`, `propose.py`, lead integration, `final.py`, `heads.py`, `header_proposals.py`, `check_cases.py`, `receipt.py save` then `final.py 84738c 0eba21`, a scratch `receipt.py` rerun, `mq.py` and `report.py`. Inventory writes were disabled.

Compared 73 Eagle XML gate, pin and pad expansions and 31 native KiCad boards with exported netlists and normalized copper. Original PCB evidence covered 13,334 numbered lands and 3,246 nonempty groups including singletons. The three binary originals have separate converted-only comparisons. Recorded 13,614 normalized pad instances across all boards. Checked source pad spacings against converted coordinates within 0.002 mm where available. Inspected all 107 one-page schematic text layers. Names changed on 69 routed groups with matching terminal sets. Segment totals describe whole nets.

Verified 12,873 pin records across 2,981 occupied leaves, 2,935 diagram links at both ends, 559 connector references and 238 header descriptions with their remote contacts. Two PCB-only units on the held binary projects remain distinct from schematic pins. Compared role sequence, values, terminals, pin names, units and peer functions on 679 anonymous ports. The registry supplied 263 peer comparisons, 202 more matched in this scope, 1114 were distinct and 300 remained isolated on partial boards.

## Corrections and failed checks

- The original parser stopped at binary sources bf542b, 99532e and ca26dd. The retry used the partial intake path. The first membership check counted two HYPHEN0 PCB-only records as schematic pins. A separate check retained both and confirmed the remaining pin counts. Geometry checks separately retained 29 isolated FD1 fiducials and two isolated U$2 and U$3 fiducials on ca26dd.
- Original references starting with digits needed explicit aliases on ab3b8c, 530b6d, c3475d and f05299. Full physical group and pad checks passed after mapping 3V3, 3.3V, 3V3TAP2 and 3.3VTAP. On b6d224 the explicit pinref comparison missed five X1 lands. Original MINIBLARGE gate G$1 pin GND is a power pin without explicit pinref and maps to GND and GND1 through GND4. All five are on the original ground group.
- Independently reproduced 252 pin changes across ten source overlays. The b6d224 and a8a860 exports split ground and reset. The c5c9af, bda88a and f05299 exports dropped singleton lands. On 510018 C7.2 is isolated on N$13. The 5fa4ef export merged three independent inputs. The fa74d4 and 9e3c8c exports grouped unassigned USB shield contacts and ef4e7d grouped JP10.8A and 8B. Each correction restores the original named physical groups.
- Downgraded generic 2.54 mm matches at 161b11 J4 and J5, c822b8 J4 and 43bf0b JP11. The source parts are 6.35 mm screw terminals, a 1.27 mm debug header and a 1.5 mm JST respectively. DSHP03TS-S has three independent ADD-to-ground sections. Its DPDT match remains a candidate. The initial grouping check rejected unrelated USB series elements and a mistaken fourth relay resistor. Each series element now stands alone and Q4 reaches K4 through R12.
- Diagnostic retries used UTF-8 for component values and corrected the initially truncated binary case scan. Unassigned copper remains visible, including one segment on each Metro Mini and a segment and two vias on fa74d4.

## Design comparisons

On 161b11 the two relays reach screw terminals. The four-relay f5e937 shows only control lands. Q1 drives K2 and Q2 drives K1. On 43bf0b the TS3USB221A switches UART, with two four-contact supply groups per expansion header. The 169557 host connector exposes SPI and debugging, while QSPI remains dedicated to the flash. The 49ad4d module uses its host I2C pair for the EEPROM, separate from the USB serial bridge. The 510018 oscillator and multiplier are independent of the controller clock.

The Qduino examples 8cdc26 and fa74d4 share 16 complete role and boundary signatures. The two Flora boards share 4 with a loaded crystal on c3475d and a three-terminal resonator on f05299. The HX711 boards share 11 signatures. Channel A passes through R1, R2 and C4 while B reaches K2 directly. The ultrasonic pair shares 7. The 5V sensor header directly exposes MCU TRIG and ECHO. No voltage compatibility is inferred.

All 23 MQ examples have matching named pin assignments, including the 5V UPDI header and separate 3V3 and 5V bus pull-up links. U1 is generic MQ-X. The project title alone cannot establish the fitted model. The MQ2 pair 84738c and 0eba21 writes C4 as 0.1uF instead of 100n. These are nominally equivalent values. The first comparison separated the U4 block. After the constrained spelling correction, both MQ2 source BOMs still say 0.1uF and both C4 components match the 0603 100 nF ID. The check against 4bd1af covered every device footprint, named pin, unit, terminal group, port and ordered role. A changed value and a missing component match each failed the equivalence test. Only 84738c and 0eba21 were replaced in the G13 receipt. Each record retains the earlier hash and the registry snapshot for this retry. The retained comparison finds 8 of eight full signatures shared with 97558d.

## Partial evidence and recovery

- **bf542b, 99532e and ca26dd** need a readable original Eagle export for gate and copper checks. The first two also need the -0 and HYPHEN0 return alias resolved.
- **7ed2bc and e11881** need verification of Q5 IRLML0100 against IRLML2060. On 7ed2bc verify IC5 AXP803 against AXP083 as well. **e43d58** has HCT versus AHC logic technology on IC2.
- **a8a860** needs a review of 107 copper-only groups before reuse. **bda88a** has an NCP1402 value and an NCP1400 symbol.
- **67fd51** needs an antenna fit check for the 3.2 by 1.6 mm value and 8 by 1 mm footprint. **6b229a** needs SPX3819 versus MIC5219 verification and **cdf6ac** needs FTS31XS-U versus FT231XS verification.
- **6a95c0** has a dual NPN value on a dual MOSFET device. **f05299** has Mini-B text on a Micro USB 20329 footprint. **caf987** has J1 pin 5 grounded in the schematic without a corresponding numbered land.

## Receipt hashes

- [G08-electrical.json](G08-electrical.json) SHA-256 `ced84eeba5fc8efe5d3118f3a1ce15356a496490938cdba0ae48d1ea3ee31551`
- [G09-electrical.json](G09-electrical.json) SHA-256 `e4a7f5e4b1f90807139f85bfe74733dcbda35c06093fc8ca55585f7a47680a29`
- [G10-electrical.json](G10-electrical.json) SHA-256 `13e3be41939b6345a788bb71b59db3f331d5f009ff00930153901e0122f302e1`
- [G11-electrical.json](G11-electrical.json) SHA-256 `b64c0f3eeb70cdeb5710025c0508fe43ee550bad9cfd9f844ef598f6bf07da29`
- [G12-electrical.json](G12-electrical.json) SHA-256 `2cfafba839f4ac5edacdfcc93b07990f3ef5c68465cac537afb6456397c7e2b4`
- [G13-electrical.json](G13-electrical.json) SHA-256 `51d30bf2a52c8703b64183d3b4b70057ddcce2a9574adbd62f94996b1be35ae6`
- [G14-electrical.json](G14-electrical.json) SHA-256 `d12e6d0a69210230504b92221fbff87cac8b15edc4340fee7f844f625426ff96`
- [G15-electrical.json](G15-electrical.json) SHA-256 `931b608ab7ed5791e4fd3e8393647ef23f4626fa67349920a58a1ce368141fae`
