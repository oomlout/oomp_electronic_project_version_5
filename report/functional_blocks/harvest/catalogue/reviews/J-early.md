# Electrical review of J01 through J13

150 of 156 partitions pass the CAD and design comparison. Six remain partial and isolated from reuse. This review covers recorded design intent and placement. Assembly, cut links, operating limits, continuity and performance remain unverified.

| Batch | Boards | Partial | Terminals | Occupied leaves | Blocks | Headers | Cached pads | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [J01](J01-electrical.json) | 12 | 1 | 766 | 209 | 107 | 32 | 822 | 24.23 |
| [J02](J02-electrical.json) | 12 | 0 | 794 | 178 | 105 | 26 | 870 | 26.47 |
| [J03](J03-electrical.json) | 12 | 2 | 570 | 172 | 77 | 14 | 660 | 23.25 |
| [J04](J04-electrical.json) | 12 | 0 | 730 | 195 | 80 | 18 | 795 | 16.49 |
| [J05](J05-electrical.json) | 12 | 1 | 728 | 266 | 157 | 21 | 782 | 24.73 |
| [J06](J06-electrical.json) | 12 | 0 | 1095 | 191 | 125 | 51 | 1137 | 87.10 |
| [J07](J07-electrical.json) | 12 | 0 | 1010 | 167 | 131 | 56 | 1073 | 29.03 |
| [J08](J08-electrical.json) | 12 | 0 | 1323 | 201 | 136 | 69 | 1435 | 41.69 |
| [J09](J09-electrical.json) | 12 | 1 | 905 | 256 | 140 | 25 | 1015 | 29.95 |
| [J10](J10-electrical.json) | 12 | 1 | 902 | 268 | 123 | 18 | 981 | 31.75 |
| [J11](J11-electrical.json) | 12 | 0 | 1131 | 270 | 163 | 35 | 1198 | 37.22 |
| [J12](J12-electrical.json) | 12 | 0 | 944 | 273 | 160 | 28 | 1055 | 36.96 |
| [J13](J13-electrical.json) | 12 | 0 | 880 | 265 | 132 | 39 | 963 | 38.59 |
| Total | 156 | 6 | 11778 | 2911 | 1636 | 432 | 12786 | 447.46 |

## Partial partitions

- **252661** and **7658cb** have binary Eagle originals. The converted boards agreed with 39 and 27 exported groups respectively. JP2.1 and JP3.1 on 252661 are isolated additional lands. The second board shares MISO with BUTTON_BLUE and SCK with LED_BLUE. Obtain readable originals to verify gate assignments, original copper and jumper states.
- **7380fd** identifies Trust M in the project and OPTIGA_TRUST_X on IC1. **5b44ab** identifies OV5640 on the board and in the project, with CAMERA_OV2640 and OV2640FSL on X1. Check intended devices and pinouts against assembly records.
- **127d1a** has the same 12 component records by reference, symbol, value, footprint and complete pin assignments as 79e111. Both specify MSA301 but the former project identifies MSA311. **5e1955** has the same 15 records as 04b716, including ADS1015IDGST, despite the ADS1115 project name. Confirm both variants from source BOMs. None of the four disputed parts has a confirmed ID.

## Source and membership checks

Compared the [wave source checks](../source_checks/J.json) with independent XML gate-to-pad, pin reference, contact reference, exported schematic and normalized PCB checks. For the 153 Eagle XML pairs, complete named terminal groups agree after the scoped mappings. Native KiCad 79e3a5 has an identical schematic copy and matching PCB groups. Every normalized board has tracks, as do all 153 original XML boards. The two binary originals remain outside that last check.

Initial comparisons exposed numeric reference conversions, implicit supplies, missing exported pins and isolated product marks. Cross-checked exact aliases on 4955df, 5aad05, 8fa5ef, a304ef, af47ff, c601ee, c6327b and eefb8e. Eleven implicit power pins on f5aa88, c601ee and c6327b have explicit library direction, device, gate, pad and original board evidence. The D+ and D- labels on c601ee alone do not establish a USB link. Rechecked all 233 changed pin records on 13 source overlays against complete original groups, including the omitted FACTORY contact on 261146. Original files and converted exports were preserved.

Every terminal was counted once by reference, unit and pin. Checked each parent and nested assignment, block net, shared port, diagram link, connector peer and pad spacing. Reviewed 848 anonymous block boundaries with remote role, symbol, value, pin and name. Reconstructed circuit and boundary signatures, compared role values and recorded routing, schematic and placement hashes. The retained checks found 313 registry comparisons, 41 repeats within the checked runs, 1211 distinct at comparison time and 71 isolated on partial boards. Registry snapshots and comparison scope are recorded per receipt.

Initial drafts needed explicit anchor roles and a connected VGA summing group for 8a2c27. After corrections, preflight had no unresolved alerts. All 156 preflight, independently replayed and staged partition hashes agree. All typed header purposes and descriptions were found in the board README files. Checked 341 generated PDF pages for text within page bounds and ellipses in the block titles and descriptions. All six partial reasons appeared in full. Inspected rendered examples including the 7ad396 four-digit display title and the 5b44ab camera warning. Long port lists can be abbreviated in the diagram.

## Geometry, identity and assembly

- Compared the package pad instances and pairwise spacings, then tested placed and cached centres against outline segments. On 2bf1b3, 14 castellated contacts on JP1 and JP3 extend 0.054 mm past the edges by centre. On 0e03b6, GND, GNDBREAK and PWR of X1 align with slots. The 8d5501 breakaway panel contains repeated open fragments. Inspected the plotted panel and tested its 59 component pad centres and 63 cached centres against the panel envelope. This does not establish individual routed board boundaries.
- Selected single outer contours around overlapping Feather and 6ca02a outlines. Retained open internal strokes on 603e7e separately. Open ends on 31485b, 669ace and 1e7d3b have partners within 0.15 mm. See receipts for coordinates and dimensions.
- The two 414fb5 HS1 holes have no assigned net. HS1 remains a mechanical purchase. Within each pair 8fa5ef and 5aad05, or 02bdc7 and 892714, the only component difference by reference, symbol, value, footprint and pin assignment is the U$1 sensor variant. The paste and non-paste identification artwork swaps between versions. The isolated unpasted copper mark is retained by coordinate outside electrical membership.
- Unconfirmed matches include the unsupported 9e6547 manufacturer, generic ferrites on 037c7e, 04b716 and 5e1955, spring terminal J7 on 53c111 and 1 mm lands on 6ffae7 and 500ef7. Check 4955df U2 fit before use. The library says MMC5983MA_QFN16 on LGA-16-3X3MM-4X4PINS. Also check the NC pin sharing SW on 893dfb U3.
- Checked jumper layers and trace endpoints for 257 references on 89 boards. The receipts include pad geometry, nearby source wires and package copper where available. Ten strokes without assigned terminals have endpoints on different lands. They span SJ1 pads 1–2 on 5b44ab, 669ace, 6f5c5e, 9e0caa, c20efe and f94001, SJ2 pads 2–3 on 9e0caa and df79ad, and both sides of SJ3 on 8f0e80. Three assigned strokes also overlap other lands. On af47ff, GND0 and VCC1 cross toward GND and VCC_1 from J3.5 and J3.4. On d68dc2, DTR spans SJ1 pads 2–3. These observations preserve separate logical nets and leave physical bridging and cut state open.

## Reproduction and timing

The first retained inspection began at 2026-12-27T00:16:42.879+00:00 and the last binding check ended at 2026-12-27T00:48:11.147+00:00, 1888.3 seconds elapsed. Table seconds sum retained initial and final inspections, partitions, source comparisons, geometry and binding checks. Failed attempts, interpretation, waiting and the final presentation checks are outside that sum.

Used the repository virtual environment and the frozen inventory. Reproduce the partition hash with `hash_object(partition(row, inspect(row), read(HERE/'decisions.yaml').get(row['short'], {})))` after integrating profiles. The local review scripts in `data_not_in_git/blocks_review/j_early` cover inspection, XML and native checks, jumper geometry, proposal tests, partition replay and receipts. Verified 3963 source and normalized file hash entries. The receipts contain the project, input, initial and staged hashes. Queue SHA-256 is `dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037`.

| Receipt | SHA-256 |
|---|---|
| J01 | `cd0da33890c7b1ae16bae1766cdbc9239e988319660146286ea46822cb41b62a` |
| J02 | `dcb7a88136864ce9c84e66f93146bad956007a39e17e4aa5122c731a55299470` |
| J03 | `bb2ae5d4f347aa5020d36013b9b3248fde9ece75ae960dba4771ec847ee7b7d7` |
| J04 | `d42d3da9cb06f7962b6bf7ffc7e7173e6e130ef780c59ca7a25322bf73f9172d` |
| J05 | `dab3facdf88182626355f4144311145eefa4fbf77a97cbfbff553bf136b9b92f` |
| J06 | `8cde82ba0186a1bec22b589ca26131f5edf2e3ac3b405a37f2fb1e7d1e38002d` |
| J07 | `1ed9f4546f5fda7b0ea3115cad373db953884ea758931c3a08f62ac0b785a45b` |
| J08 | `35ddb5a305ddb2d442fbff5e91e6b819483cb4ff688b0b87fcef71b5379047bf` |
| J09 | `a6e92a101d5c86d509afbe075f5c4d9307ebbe53093260d27c7bd6b62fd85992` |
| J10 | `2d0aa996b8afee589e55491532efe9c55cc01eeb150b18fb1b3fbaa191210d97` |
| J11 | `ecde70ddb8b1a5d2339ab364154ed6ba55e433e187ee9be113510ae0e291f330` |
| J12 | `95cf447bf3b926cc44d3570eff911c0b0122f502836c6e94c9d824ba943d52d9` |
| J13 | `03461c6b298b44cda9efeb1cff3fd4077cd914943366843885de75cbdaf381e1` |
