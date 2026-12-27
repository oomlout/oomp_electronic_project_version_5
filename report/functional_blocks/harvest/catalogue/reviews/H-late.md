# Independent electrical review of H04 and H05

All 22 partitions pass the electrical and design comparison checks. The decisions cover recorded CAD connections. Fitted sensor variants, link states, ratings, continuity, calibration and hardware performance remain unverified.

| Batch | IDs | Pass | Pin records | Occupied leaves | Blocks | Header functions | Pad centres | Check seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [H04](H04-electrical.json) | 15 | 15 | 694 | 217 | 85 | 20 | 743 | 12.466 |
| [H05](H05-electrical.json) | 7 | 7 | 573 | 184 | 65 | 12 | 605 | 6.974 |
| Total | 22 | 22 | 1267 | 401 | 150 | 32 | 1348 | 19.44 |

## Evidence and reproduction

Initial review started at 2026-12-26T23:28:29.189+00:00. The final staging check ended at 2026-12-26T23:36:45.565+00:00, 496.38 seconds later. Check seconds sum the recorded initial and retained final inspection, partition, raw source, geometry and binding checks. They exclude interpretation, superseded runs and staging waits. All 22 staged analysis hashes agree with the fresh independent partitions.

Use the project virtual environment and the frozen H04 and H05 rows returned by `inventory()`. Resolve each six-character ID and its full project ID. Compare `hash_object(partition(row, inspect(row), read(HERE/"decisions.yaml").get(row["short"], {})))` with the receipt and the SHA-256 of the staged analysis. The local scripts under `data_not_in_git/blocks_review/h_late` ran with the repository root on PYTHONPATH. The inventory file stayed unchanged. The main sequence was `scan.py`, `evidence.py`, `eagle.py`, `more.py`, `info.py`, `outline.py`, `header_proposals.py` and `propose.py`. After integration I ran `final.py`, `heads.py`, `compare.py`, `extra.py`, `final.py 2e25e9`, `receipt.py save`, `check_mq.py` and `staged.py`.

Checked 430 file fingerprints, 15 native KiCad boards and seven Eagle XML pairs. Expanded each Eagle device, gate and pad mapping. All 1,341 numbered source pad instances matched cached pads. The original boards have 310 nonempty electrical groups and 1,208 assigned contacts. Every schematic PDF has one page. The review covered 382 purchasing rows, 59 unassigned schematic pins, 15 isolated FD1 lands and 94 electrical references without a confirmed component match. The receipts separate unmatched components from purchased parts.

Verified 223 diagram links, 97 anonymous block ports and all 32 header descriptions against far-end terminals. Checked each pin against its block and nested unit, including the multi-section LMV324. Six source groups have renamed routed nets. The recorded copper lengths describe whole nets. The 44 isolated via groups on 4ed183 and the 1.397 mm F.Cu segment on dda2cc have no assigned contacts.

## Source corrections and unresolved choices

- On 15a576 the export dropped four singleton groups. U2 pins 5, 6, 2 and 1 belong to N$42, N$43, N$44 and N$45 respectively. The original schematic, PCB and cached copper agree on all 42 groups. The analysis overlay restores the four singletons and 72 other pin labels, preserving the original export. ADDR_RST maps to ADDR_RST0. The STM8 controls the UT3232 transmit pair and reads the LMV324 receive chain through Q1. SWIM and NRST are separate from TRIG and ECHO and the two I²C ports.
- The first intake reported unassigned K2 on 69b36d. K2 is the PIR lens, with four unnumbered holes and no electrical pins. AM312 REL drives the NMOS gate, while NE555 OUT provides a separate timed signal. Q2 is marked PNP with its emitter grounded. R1 has a 105E value and a 103E footprint name. Check the assembly before reuse.
- On 2e25e9 the 1.27 mm K2 has a male PCB BOM value and female schematic symbol and footprint. I corrected the initial wording after comparing the sheet and purchasing row and reran this partition. The socket remains a candidate. On 12c54e the K3 switch has three separately wired feedback sections, so the DPDT match remains a candidate. K1 has two lands per pin. Rows measure 5 mm apart and opposite corners measure 7.0711 mm.
- On 90b439, U2 SDI reaches the header through D3 on the net labelled SDO_3V. SDO is direct. On dda2cc, R8 biases SPI clock. SJ1 selects FORCE2 while SJ3 and SJ4 span the force and sense pairs. The sheet mentions absent SJ2 and an example resistance different from the marked R1 options.
- On 3062dd the jack and row share LA, RA and RL. R18 and R20 are marked DNP. SJ4 lies on the LED return and its source package includes a 0.2032 mm copper stroke. On 4ed183 the FT232 transmit path has an SJ1 labelled NC with no package bridge. On 994c76 the SPDT symbol uses an SPST-named footprint and the third signal is open. These observations do not establish assembled switch or jumper states.

## Reuse and interfaces

All seven MQ-X boards match 8a0ace on symbols, footprints, units, pins, named nets, ordered roles, ports and terminals. All four circuit, placement, schematic and routing signatures agree for each. The initial allocation depended on the description text and missed this reuse after the profile was applied. After the registry switched to explicit source comparisons, I ran `regcheck.py` on each published analysis. All seven name 8a0ace as the reference and reuse its four part IDs, giving 28 exact matches. The H04 receipt retains each earlier boundary comparison for audit. The remaining 122 blocks include nine registry matches, six other matches within this scope and 107 distinct signatures at the recorded registry snapshot. A matching design does not establish the fitted gas sensor.

The fire and light boards 5a084e and 0924a4 share all six complete signatures. Their K3 is a JST-SH connector for an external element. The classifier had interpreted the part code as a magnetic sensor. On abd0ec the TCRT5000L collector and R3 establish the A0 function. Each LM393 circuit has a separate D0 output.

On 97405e, J3 shares primary clock and data with J1 and J2 and adds CS and AD0/SDO. Grounding AD0 via JP2 precludes SPI according to the drawing. J4 carries the auxiliary I²C pair plus FSYNC and INT. JP3 and JP4 select separate pull-up banks. On 6af9ea, channel A has a differential RC filter and channel B is direct. K3 carries PD_SCK and DOUT, insufficient evidence for SPI. On ef5a9d, the TLC555 drives the sensor and D1 detector. The SGM358 conditions VSEN and supplies the analog output.

## Receipt fingerprints

Queue SHA-256 `dd7dcf8bd4afedda27a2ccf0afc526c17fdf5bc9a066db273496cc15509a7037`

- H04 SHA-256 `67f09983b9165a3eff26174afaa583c21b83acfde55f8b4a11a5a5346c960f47`
- H05 SHA-256 `6771ca036640803daa6ab7c17166aafed98e4422c68a50b5fd4a6e26a8f8820f`
