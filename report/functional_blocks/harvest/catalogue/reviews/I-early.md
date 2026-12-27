# Independent electrical review of I01 through I06

Of 90 reviewed partitions, 87 pass the CAD and circuit comparison checks. Three remain partial. No physical operation, ratings, assembly state or continuous path was verified.

| Batch | Boards | Partial | Terminals | Occupied leaves | Blocks | Headers | Cached pad centres | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [I01](I01-electrical.json) | 15 | 0 | 483 | 158 | 58 | 17 | 537 | 16.70 |
| [I02](I02-electrical.json) | 15 | 0 | 892 | 211 | 84 | 22 | 961 | 16.04 |
| [I03](I03-electrical.json) | 15 | 1 | 926 | 206 | 107 | 23 | 992 | 17.48 |
| [I04](I04-electrical.json) | 15 | 0 | 708 | 185 | 99 | 35 | 750 | 20.25 |
| [I05](I05-electrical.json) | 15 | 2 | 1173 | 318 | 147 | 21 | 1268 | 25.46 |
| [I06](I06-electrical.json) | 15 | 0 | 1467 | 462 | 213 | 32 | 1568 | 35.26 |
| Total | 90 | 3 | 5649 | 1540 | 708 | 150 | 6076 | 131.19 |

## Partial records

- **936b9e** has a binary Eagle pair. The converted PCB has 25 signal groups matching the export and two additional isolated JP6 and JP7 lands. U1 and R2 are marked DNP. Original gate and contact mapping needs a native export or independently readable source.
- **fc42ea** is a test fixture. Its 40 multiple-contact groups have 67 layer 19 airwires and no traces, vias or polygons. J3 shares ground only. SCL, SDA and 3.3V have no peers on TARGET_SCL, TARGET_SDA or 3.3V_POWER. Recover routed fixture CAD before validating the 4066 switches and probe connections.
- **3b031c** has six cached zones but no tracks or vias. The original KiCad schematic and converted copy are byte-identical. U1 pads 11–13 are unassigned in the board and netlist. RESET joins only R2.1 and C7.1, D/C only JP3.2 and R3.2. The schematic lacks deliberate no-connect marks on those panel pins. Obtain the routed board and verify control wiring before treating this as a complete OLED design.

## Evidence and reproducibility

The review ran from 2026-12-26T23:42:39.248+00:00 to 2026-12-27T00:00:37.245+00:00 UTC, 1078.0 seconds elapsed. The table adds retained initial and final inspections, partition checks, source comparisons, geometry checks and binding checks. It excludes earlier failed runs, interpretation and waiting.

Replayed all 90 frozen IDs using the repository environment and checked 2046 source and normalized file hashes. All staged SHA-256 values matched independent partitions. The receipts contain both hashes, the frozen queue and registry fingerprints, input hashes, disjoint unit and leaf checks, retained candidate matches and routed net totals. Each hash is reproducible with `hash_object(partition(row, inspect(row), read(HERE/'decisions.yaml').get(row['short'], {})))` on the inventory row after profile integration.

- I01 receipt SHA-256 `936ae755ea595671b667632f8ef9e4593ea547c84b00bd06e7934aa1fe564757`
- I02 receipt SHA-256 `27e6626f9b35ef23ef6faab8d3d341732fa09759570d87c178df3379ccadf3ba`
- I03 receipt SHA-256 `7836ee17fa5acd4fbee4d2a51076ff7a6ecfc26221e6cd75f76481a3747c8f34`
- I04 receipt SHA-256 `33920cd770fd9a61f29ed98eae0b62722c2d86efe19fe220058ddf4c9c4b2a8b`
- I05 receipt SHA-256 `b243a320978af47591d5f4ecf98b7a5efcd526c3c8d91a9c7e9c6a1b1a2ec594`
- I06 receipt SHA-256 `a997eeeac8022ccba668372738dbda5bf78ea9fb83b9661efcb9902b15afc24e`

Checked all 90 schematic PDF text layers. Expanded the 88 XML Eagle gate and pin maps to pads and included singletons. Compared 1564 original physical groups across readable boards and 1589 cached groups across all boards. Preserved 39 extra contact references, including three entries for one 9795d8 LED1.VSS. Verified all 1267 diagram links, 523 anonymous boundaries and 265 connector mappings. At the retained checkpoint, 118 blocks matched an existing reservation and 20 further blocks matched within the review. Each had an equivalent peer with matching device symbols, values, footprints and pin names and units. The ordered roles, terminal graph and port signatures were checked separately. The other 537 keys were distinct and 33 blocks on the three partials were excluded from reuse.

The routing cache has 12554 straight segments, 1407 vias, 1621 zones and 122 arcs. Lengths are whole-net segment totals. Inspected 95 jumper footprints against pad layers and trace endpoints. Kept 24 unsupported part matches as candidates. Source labels and component names remain separate from package evidence.

## Source corrections

- **8b0441** MAX9814 NC1 and NC2 are grounded as U$1.P$4 and P$11 on the original schematic, original board and cached copper. **265590** U$4.1 has no source pin reference or board contact despite the exported 3.3V singleton. **fc42ea** RAW maps to 4 and 34 without source pin references or board contact. The exported link is unsupported.
- **089c8d** IC3 device 74*06 uses request gate P with no instance. Power-direction GND and VCC map to pads 7 and 14 with matching rail contacts. The LCD1 G$1 power pin VBREF maps to singleton 6 on b5eb6b, e519ca and 346bad. Rechecked all four overlays including anonymous net name restorations, with 20, 9, 38 and 23 pin changes on 8b0441, 265590, fc42ea and 089c8d respectively. Every corrected group matched the original board.
- **4b8b8d** 3V maps to UNK3V0 on both lands. Pad 1 meets R4.2 and pad 2 is on VDD. Left SD_MODE is tied high. Right SD_MODE uses R2 with optional R4. **d9dc20** has a 0.2032 mm contactless N$1 stroke on layer 16 between x 10.0965 and 10.6045 mm at y 8.3185 mm. The corresponding B.Cu endpoints overlap SJ1 pads 2 and 1, MIC and MICDET. Pad 3 is AGND. Preserve the logical groups and unknown cut state despite the OPEN footprint name.
- On **265590** the three address jumpers have 0.4064 mm B.Cu strokes between grounded pads 2 and 3. Pad 1 is +5V. On **56df63** JP2 contains a 0.254 mm copper stroke, while **b7aa94** SJ1 has a 0.1786 mm gap despite the NC symbol. Its contactless N$4 trace ends within U1.2, away from SJ1. On **c23608** LOUT+ and ROUT- polygons lack contact references. Follow the separate actual OUTL+ and OUTR- groups for the speaker terminals.

## Geometry and comparisons

All 6076 cached centres were checked. The 56 outside-edge centres on cc30f0, eb3fd2, 96af0a and 0ca2cf are paired castellations 0.054 mm beyond the edge. Eight more centres occupy the X1 mounting and X2 NC slots on ed33ff and a451b6. The f15f3f, fe589a and d42faa internal open slot strokes were kept separate from their closed outside contours. All c5903d centres lie inside its nominal 23.001 mm circle. Eight open strokes extend the drawing to 25.4254 by 25.4 mm. That extent is unsuitable as a finished diameter.

- The c4add0 and c5903d seven-pixel chains share supply contacts and bypass blocks. The SK6812 title on c5903d differs from its WS2812B symbols. On eb7747 and 2c77ef the OPA344 feedback is 300k and 27 pF, but only 2c77ef has a separate OUT- test point. Header reuse alone cannot establish microphone equivalence.
- Display pull-ups on b0362f and 7c3364 terminate at JP1.5 separately from JP1.4 VDD. On 4145b6 pin 4 supplies VDDIO and pin 5 V+, linked through D3. The 911616 variant uses a single VDD and D3 is DNP with both terminals isolated. On 416d50 the DEMPH label reaches VCOM with a 10 uF shunt, unlike the DEMP function on 16b84b.
- The ed33ff and a451b6 sound boards share the stereo filter and flash circuit. The headphone version exposes extra GPIO contacts. X3 symbol TIP and RING1 are grounded, RING3 goes to L_AC and RING2 to R_AC. The jack marking differs from the footprint. On 5959c7 DAT and SCK go to HX711 DOUT and PD_SCK. Its AVDD pin and regulator feedback sense the transistor side of L1, while JP4.5 carries the filtered rail.
- On a60d16 J1 and J2 measure 3.5 mm, conflicting with the 2.54 mm candidate. Only control lines reach MOTOR1/2. On f91a07 JP1 is a terminal block despite the standard pitch. Each A4988 current sense resistor reaches its own sense pin. DIR indicator paths have opposite polarity.

The first XML scan failed on binary 936b9e. The initial raw comparison needed the 4b8b8d alias and five explicit power-pin checks. Scratch validation also caught a malformed hierarchy query, a missing argument and an indentation error and a formatting error in the closing summary. The original receipt checker assumed at most two copies of each contact and failed on 9795d8. It now verifies all copies against the physical group. Reopened c23608 for its missing gain header, 0ca2cf for signal links and both unrouted boards for holds. Initial hashes for eight I06 boards awaited staging. The final rerun passed all 90 staged comparisons.

Scratch replay used `.venv/Scripts/python.exe` with the repository root on PYTHONPATH under `data_not_in_git/blocks_review/i_early`. Principal steps were `scan.py`, `show.py`, `mini.py`, `evidence.py`, `delta.py`, `eagle.py`, `more.py`, `outline.py`, `trace.py`, `propose.py`, lead integration, `final.py`, `receipt.py save I01 I02 I03 I04 I05 I06`, `compare.py` and `report.py`. Inventory writes were disabled. No part IDs were allocated.
