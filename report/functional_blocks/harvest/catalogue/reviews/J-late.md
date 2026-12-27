# J14–J27 electrical review

Of 163 projects, 157 passed the partition and design comparison. Six remain partial. Four have binary Eagle sources with no independent original terminal extraction. Two have conflicting device identities. No hardware, fitted link state, operating voltage, safety margin or continuity was tested.

| Batch | Passed | Held | Blocks | Terminals | Headers | Staged hashes matching | Electrical receipt SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---|
| [J14](J14-electrical.json) | 12 | 0 | 212 | 1693 | 27 | 12/12 | 9aa4b86cd3c5681e0fdc84454f96704de64f52a88b0ac4815e0a738a4ff68c16 |
| [J15](J15-electrical.json) | 11 | 1 | 293 | 2113 | 27 | 12/12 | 5bca75375ff2a7747458551675e8cbb454897f0489215dff9f84a91f22cab40e |
| [J16](J16-electrical.json) | 10 | 2 | 329 | 2126 | 63 | 12/12 | 34c24a4d6f97695f1960cebde439bfa55c5a2cceb6739f88c8e10314237becd5 |
| [J17](J17-electrical.json) | 12 | 0 | 225 | 1263 | 50 | 12/12 | e9a1b81ec9594a776ee7c1e78639299fd061189a976c7e53bd8a9c88dcd380d8 |
| [J18](J18-electrical.json) | 12 | 0 | 141 | 1006 | 42 | 12/12 | b861496f8de97f9bf421224b411a4841f14cf676eb79ce84b61b2d579a54f0c7 |
| [J19](J19-electrical.json) | 12 | 0 | 273 | 1471 | 20 | 12/12 | f29aa02abb54afa63a66b54d60ed40f35c6160fba7da19436d9f3e31fc0540ed |
| [J20](J20-electrical.json) | 12 | 0 | 274 | 1325 | 30 | 12/12 | cae81a4f3030b24113bed2e04d2427048bc700501f478353e8da7ba63fa4a3df |
| [J21](J21-electrical.json) | 12 | 0 | 234 | 1595 | 74 | 12/12 | 714b63cf730e11e051ce7eb7e35b028189544a4ad79c09fe51661fae77c17a76 |
| [J22](J22-electrical.json) | 11 | 1 | 294 | 1942 | 88 | 12/12 | 2d8d7f71a1694ae793038d52a6f775ec8dab1aee398fd35c79f65f2d73c5eeed |
| [J23](J23-electrical.json) | 12 | 0 | 279 | 1912 | 95 | 12/12 | cdc38a0b26000bf6218044945f5fd8c8039eb182dcb039c16a6a36ea9a049dd3 |
| [J24](J24-electrical.json) | 12 | 0 | 193 | 1798 | 76 | 12/12 | 6c38913f869463204e3e3d78b5a35585b4679dea4292421ac56c7b1fb20ec197 |
| [J25](J25-electrical.json) | 12 | 0 | 381 | 1692 | 110 | 12/12 | 438a047c7bb8b0a740421053c8a95d01c45076010b166707d1400fcf51550f2b |
| [J26](J26-electrical.json) | 10 | 2 | 265 | 1696 | 66 | 12/12 | 74c5e3337370b2133bec4cd93745e276783a4bbc18193d8805e57b3d3b3757a0 |
| [J27](J27-electrical.json) | 7 | 0 | 133 | 715 | 22 | 7/7 | d938923fc8b099977ec1c7db016f14aa69e91558f18af7de2160b9a48a414c8a |

The receipts bind the queue, original files, normalized inputs, partition, header assignments, per-block comparisons and review timings. The frozen [queue](../queue.csv) SHA-256 is `dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037`. The comparison used reservation snapshot `36fb8932eb739d9bcbc4144c04e86c882b3afac4ec24d11389f093f16cb70b19`.

At 2026-12-27T01:03:47.959+00:00, 163 staged analyses matched the hashes computed independently from inspected inputs. Preflight checked 163 projects with 0 unexpected alerts or differences.

## Terminal and reuse checks

The review covered 153 Eagle XML projects, six native KiCad projects and four converted binary Eagle projects. It rechecked 3,953 recorded file hashes, 23,465 pad centres, 23,447 numbered pad instances, 22,347 unit and pin records, 4,711 leaves, 6,777 diagram links and 5,655 assigned original groups from readable sources. All projects have routing evidence. The assigned copper groups contain 52,076 segment and via records. Contactless strokes, zones and cut states remain separate evidence.

I reconstructed pin and contact groups from gates, connects, original pinrefs and contactrefs or native symbols, compared them with converted and cached copper, and checked membership, peer lists and distances. Each unit and pin has one leaf. The 1,761 unassigned pins stay explicit. Among the 34 source overlays, 1,191 changed pin records were compared with the originals. The checks also covered 33 implicit power entries and 45 route-name changes. On aef311 and a60268, the original GPB0 connections reach JP6.1 and JP7.1 respectively. An exported GPA0 merge obscures both.

I checked seven independent signatures for each of 3,526 blocks, covering selection, topology, symmetric resistors, placement, circuit, schematic and routing. The reuse comparison includes terminal names, units, values and the remote roles at 2,971 anonymous boundaries. The frozen comparison found 486 prior registry matches, 458 repeats within this scope and 2,436 distinct entries. The 146 blocks on partial boards were isolated. Eleven comparisons had different footprints with the same symbol and value. The physical layout remains separate.

## Connectors, current paths and assembly

The 790 physical headers include 132 host, module and programming rows added after a second scan. I checked 8,618 pin assignments and 8,725 numbered physical lands, retaining repeated surface and through-hole access. Card-edge and M.2 sockets, screw terminals and wire contacts stay separate. On 7a87b0, J1 has no assigned nets. On d7dd06 and ef2504, only power and reset have peers at ICSP0. The labeled SCL and SDA pins on c27bdb J7 and 46b6bf JP1 lack other endpoints. On 8277b4 the TFT uses MOSI and clock while MISO has no peer.

For 494 jumper records I compared pad rotation and layers with named and contactless endpoints and reviewed package copper. SJ1 on c12fa0 and 9e2667 has a stroke across contacts 1–2. JP9 on f95a45 has ground copper across 2–3. These observations leave the schematic groups separate. On 8efbda, dd6d01 and 5c3298 both sides of F1 carry +5V, so series isolation is unproven. On 8a7ed4 the input reaches LED2 before LED1. On a2b68b LED6 feeds LED25, LED26 and then LED7. The f31d9d and b0c79b clock and data chains agree across their respective LED sequences.

Duplicate edge strokes were checked by merging crossings within 0.005 mm. The two right contours on 39d4fe leave a possible 5.08 mm recess free of pad centres. The alternative 772258 corners differ by 0.127 mm and clear the pads. X1 support contacts on a69ce1 and cdefc3 lie in internal slots. On fd2db5, twenty 3-STRIP patterns have three unassigned pads apiece with no device connects or contactrefs. The copper is retained as prototype evidence, without invented pins.

## Holds and match corrections

The four binary cases are 2f7a11, 07361c, 9b7230 and 92bf95. On 92bf95 the export combines two copper groups, JP2.8 with U$1.D8 on N$111 and JP4.8 with U$1.D7 on N$101. Both groups were checked directly against the converted board pads after the JP4 text change. On 7bcdbe the title and board legend identify ISM330DHCX, while U$35 identifies LSM6DSOX with no overriding value. On f142cf the display device reads 1.28IN, the footprint 2.83IN and the legend 2.8 inches. Both identities require confirmation.

Across 3,849 physical BOM rows, ten 2.54 mm header matches conflicted with measured 3.5 mm pitch on d6f34a, 46993b, 07361c and 2336c5. On 993167, FB3 and FB4 lack impedance and current evidence. On ef529a D2 and D3 are BAT60A. On 17a72f D2 is PMEG4005EJ. All fifteen unsupported matches remain candidates. Other checks include the VS1053 override on 1b296c, FAN5333BSX and STMPE811 library differences on a67888, and the 74AHCT245 overrides on 69c5d7, cdefc3 and dbeb55. Verify fitted alternatives before assembly.

## Earlier boards with unsupported matches

All eight [repair candidates](J-prior-electrical.json) passed the independent design comparison. Their [prior and candidate records](../repair/matches/) differ only in the affected components’ matched IDs, candidate IDs and warnings. I verified the original evidence and previous ledger receipts, regenerated each partition with its decisions in memory, and checked 1,071 terminals, 235 original copper groups and 176 block bindings against the saved public IDs and layouts. All eight repaired staged hashes also match the candidates. The corrected groups on bb6eef separate FB2.1 with Z3.1 and Z4.1 from R6.1 with U1.12, which the export merged.

The seven ferrites on 5e5245, db9d54, bb6eef and e20dae specify a 0603 package. The library examples of 120 Ω and 600 mA cannot establish the proposed 600 Ω and 500 mA. The six SOD-323 diodes on c9636b, 237f4c, caa9fc and e95960 identify BAT60A (DIO-14072) or PMEG4005EJ (DIO-10955). Each BAT54W match was downgraded. The repair receipt SHA-256 is `2cabdc4160fb67100be95c651c6f40ae30cbe71d08b130c40a19a17f93490a57`.

## Timing and exceptions

The first recorded scan started 2026-12-27T00:16:50.762+00:00. The main comparison finished 2026-12-27T00:46:12.896+00:00. Summed worker timings were 129.53 s for preliminary inspection and partitioning, 335.53 s for source, geometry and physical checks, 180.79 s for the integrated inspection and partitioning and 21.72 s for binding checks. The final header comparison took 9.05 s and earlier-board checks took 19.85 s. These timings overlap other work.

Initial comparisons flagged alias spelling, implicit supply pins, the 3-STRIP dummy pins and ambiguous corner paths. I rechecked these against source groups and actual geometry before accepting them. A later header scan added omitted platform rows and separated label-only buses. The PDF check covered 163 boards and 658 pages, with no detected out-of-page words or missing review notes or hold messages. This check covers the available PDF versions only.
