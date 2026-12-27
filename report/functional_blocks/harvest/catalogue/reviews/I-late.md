# Wave I electrical review, I07 to I12

All 88 frozen assignments passed independent CAD partition and design comparison checks. Each of the 88 staged analysis hashes matches the corresponding receipt and a fresh partition. Every board has routed segments on assigned nets. No assembly, cut state, voltage compatibility or hardware operation was tested.

| Batch | Boards | Blocks | Terminals | Leaves | Header purposes | Source overlays |
|---|---:|---:|---:|---:|---:|---:|
| [I07](I07-electrical.json) | 15 | 184 | 1,625 | 333 | 15 | 7 |
| [I08](I08-electrical.json) | 15 | 226 | 2,231 | 410 | 24 | 7 |
| [I09](I09-electrical.json) | 15 | 213 | 1,679 | 360 | 15 | 5 |
| [I10](I10-electrical.json) | 15 | 189 | 1,414 | 365 | 28 | 1 |
| [I11](I11-electrical.json) | 15 | 359 | 1,704 | 486 | 75 | 2 |
| [I12](I12-electrical.json) | 13 | 212 | 1,236 | 329 | 30 | 0 |

## How to reproduce the checks

Run from the repository root in the project virtual environment with PYTHONPATH set to the root. Use the assigned rows returned by `inventory()` in `boards.functional_blocks.catalogue.ledger.working`. Check the complete project ID against queue.csv. For each row compare `hash_object(partition(row, inspect(row), read(HERE/'decisions.yaml').get(row['short'], {})))` with the electrical receipt and the SHA-256 of `analysis/<short>.json`. Inspect the source evidence, terminal groups, route aliases, per-pin header assignments and recorded package dimensions before reusing a role.

The first independent scan began at 2026-12-26T23:42:55.818+00:00. The electrical binding checks finished at 2026-12-27T00:01:34.271+00:00. The final staging and PDF text check ran at 2026-12-27T00:10:19.951+00:00. Independent initial inspection and partitioning took 56.64 seconds in total. The final inspection and partition calls took 55.02 seconds, followed by 9.37 seconds of binding checks. The separate source, geometry, fingerprint and jumper checks took 120.79 seconds. These are summed stage times from the saved attempts. They exclude interpretation, superseded runs and waiting for generation.

Local scratch under `data_not_in_git/blocks_review/i_late` contains the replay scripts. Run `scan.py`, `evidence.py`, `eagle.py` and `outline.py` for the initial scan. The first implicit pin query failed on a quoted device name and was repeated with exact XML attribute comparison. The Eagle pass stopped eight comparisons on missing aliases or implicit supplies, which also blocked the initial native fallback. The follow-up used `imp.py`, `fix.py`, `redo.py`, `repair.py` and `more.py`. The profile proposals were prepared with `propose.py`, `matches.py` and `patch.py`. After integration, `final.py` ran by batch, then again for the 24 amended profiles. The initial header comparison rejected ten edge contacts on befe20. Following the header detector correction, `hchk.py` and `verify.py` passed. Final scripts included `extra.py`, `jump.py`, `pairs.py`, `verify.py save`, `other.py`, `missing.py`, `contact.py`, `update.py write`, `pdfs.py` and `report.py`.

## Electrical evidence

- Verified 1,885 file fingerprints, 85 original Eagle pairs and three native KiCad designs. The 10,596 numbered pad instances include 406 non-electrical lands. The outline check covered 10,602 centres including unnumbered features. FD5 and FD6 on 82a1da are matching fiducials on opposite sides in the PCB only. The USB-C VBUS and GND lands on 382cdb and both easyC pin 5 pairs on 4b1a72 have multiple physical instances.
- Compared 2,427 nonempty contact groups, 9,301 assigned contacts and 588 remaining isolated or unassigned schematic pins. Verified 9,889 terminals against 2,283 leaves, 2,413 diagram links, 187 complete header descriptions and their far ends. Preserved 28 reference aliases, 38 route name changes and the separation between the 2,041 BOM rows and 852 electrical references without confirmed part matches.
- Reconciled 22 export disagreements using the original gate and pad mapping, original board groups and cached copper. The scoped overlays carry 387 pin changes including renamed nets. The 29 implicit power contacts include five ground lands on c5c867 TFT1 and four supply pads on each of six dual-buffer designs. On 42048c the original +3V net carries all twelve VCC supply symbols. The two VCC power pins on IC2 and IC3 use that rail. The numbered breakout aliases on 260c02 and the 3/5V alias on 6aaae5 were required for comparison.
- On f1478a the export merged reset and VCC. The raw reset set is IC3.29, R1.1 and U2.5. JP3 pins 1 and 2 and JP4 pins 5 and 6 carry VCC. On 37ddc8 and 5771f0 the host exports each omitted seven singleton groups. On 6aaae5 the three tiny pad pairs at IC1 contacts 7, 20 and 25 were omitted. Card detect contacts on the newer EYESPI sockets were joined by the export despite absent original groups.
- Checked 135 jumper footprints against pad layers and trace endpoints. The source polygon on 32cc1e I2C0 spans the three pads with a 0.254 mm central strip and 0.0127 mm stroke. On f2a7ab SJ1 and SJ2 have unassigned WIRE lands measuring 0.635 by 0.2032 mm. The drawing says SPI4 by default and calls for SJ2 for I²C. Check the actual bridge condition. On b95aa8 SJ1 pads 1 and 2 share RESE and a 0.254 mm B.Cu trace. Pad 3 has its own R4 connection. On 53c1be N$4 and N$5 have no terminal assignments. Their B.Cu traces total 1.2192 mm and 0.889 mm respectively. No endpoints intersected pads on that layer. Net totals cannot establish path lengths.
- On befe20 ten edge contacts lie on the y=22.86 mm boundary and two anchor lands on the opposite edge. On 4f1814 fourteen outer castellated centres lie 0.054 mm beyond the edges, each paired to an inner land. Neither case shows a detached component. Both outlines are retained.

## Roles, comparisons and limitations

The reviewed 1,383 blocks include 357 registry matches, 103 further within-scope matches and 923 distinct keys at the receipt snapshot. Comparisons included ordered roles, component values, pin names, units, complete terminal membership and external peers for 546 anonymous ports. Allocation remains the lead's responsibility. A repeated role does not establish identical placement, presentation or routing.

- The 78ac17 project title says BMP390, but the schematic source is byte-identical to ebe5b9 and both show BMP388. The boards differ in original PCB bytes. All 16 electrical component records match on symbol, value, footprint and named pin membership. All nine ordered blocks match on circuit, placement and routing signatures. Seven schematic presentation signatures match. The fitted part on 78ac17 remains unconfirmed.
- On f37081 and 6d2da6 the 1.28-inch symbol maps to a 2.83-inch footprint with 50 numbered contacts and two extra lands. Pin functions support the panel role. The two circuits have different terminal assignments. Neither size is established as fitted. On 11b53a and aea37d the same OLED identifier appears on differently marked display resolutions. Verify the physical panel before reuse. The E-paper circuits use different SRAM markings, buffers, inductors and RESE networks. On e2a1e0 the SD clock is LCD_WR. The other parallel and serial TFT examples use LCD_RS.
- The HT16K33 boards use COM0/AD for address selection with ROW2 to ROW0. On 45de4d the ring uses sixteen individual segment lines with grounded commons. The RGB encoder has separate drive and switch paths. IC2 on a14eab is an LM2931 regulator between +24V and VCC. Its ADT suffix triggered a false sensor label. The correction also removed size and voltage strings concatenated to other family names.
- The 24-pixel variants differ in LED type, input network and power contacts. All nine addressable designs have successive DO to DI connections. The WWA stick 789acf uses SKC6812 values on WS2812B lands. The RGB candidates remain unconfirmed. The 3.5 mm rows on 9ffbca, a14eab and 741595 conflict with 2.54 mm matches. The motor terminal strips on 6a1dc0 and 8fbb61 also remain candidates. Across the six receipts, 30 references were downgraded.
- On 3f2b60 the pairs are OUT1A with OUT2A, and OUT1B with OUT2B. SJ2 links separate power and logic returns. SJ3 selects the SDO path. On 8fbb61 VDD feeds VCCIO and the reference network uses 5VOUT. On 6a1dc0 STEP and DIR have secondary mode functions. The screw and PCC thermocouple boards 12c458 and 8b1f35 agree on V+ and V− polarity, but J5, JP3 and R1 differ. On 382cdb C4 couples DACR and C5 couples DACL. The BAT60A source values conflict with BAT54W matches.

Checked all 268 generated PDF pages for the board note, page text bounds and applicable overlay warning. Both thermocouple notes use an ASCII minus in the PDF. This text check accompanies the separate visual review.

## Fingerprints

Queue SHA-256 `dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037`

- [I07](I07-electrical.json) SHA-256 `1c3ff7c09aa9cb035a48edca6b742e31cebf4271b7f89cfee997d2fc5042b4d9`
- [I08](I08-electrical.json) SHA-256 `7e4478be0d2ee427667b9e036b1c8f8343806d4dad56c8bb4422ea65f57834b9`
- [I09](I09-electrical.json) SHA-256 `d7870c57493374ffa88a7980629ee2fcc12aa5068ecbd01af6f9443fb7ad04e1`
- [I10](I10-electrical.json) SHA-256 `a483e9722016306825ea6cdc60dece6c97efc45dbcb3a9a698a28ab81772849a`
- [I11](I11-electrical.json) SHA-256 `10a9dedae78f7d1bb01ac89aecc33a6df7867edbdbddb4455dd8bf34d6b57eab`
- [I12](I12-electrical.json) SHA-256 `ddd9b55b3774025e9e7130b45b7e506a5745b349d0a9b1e07f609a46ea1478ed`
