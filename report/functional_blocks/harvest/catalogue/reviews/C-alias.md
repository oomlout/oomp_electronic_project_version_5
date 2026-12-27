# Wave C electrical review of three EAGLE discrepancies

The two OPT4048 discrepancies resolve with reference aliases. Keep the DS3231 export discrepancy open. This review covers numbered terminal assignments only. It does not establish routed continuity, assembly state, hardware performance or approval of a board partition.

| Board and evidence | EAGLE schematic, EAGLE PCB and converted PCB | Saved KiCad netlist |
| --- | --- | --- |
| [6d421f · OPT4048](../analysis/6d421f.json) | 11 groups, 44 terminals | All 44 agree after reference mapping |
| [b0346a · OPT4048 Mini](../analysis/b0346a.json) | 11 groups, 44 terminals | All 44 agree after reference mapping |
| [4afe56 · DS3231 STEMMA QT](../analysis/4afe56.json) | 10 groups, 53 terminals | 10 groups with 45 connected terminals and eight generated singletons |

## OPT4048 address jumpers

The initial analyses recorded the first two aliases below. The three additional references beginning with a digit appear with the prefix `UNK` on sheet 1, in the exported symbols and on the converted footprints. Both normalized files already use the same references. Apply the mapping on the EAGLE side only.

| EAGLE part and element | Converted reference | Numbered pads in the original PCB signals, full size then Mini |
| --- | --- | --- |
| `LED` | `LED0` | 1 GND, 2 D1.C via N$3 or N$4 |
| `I2C_PU` | `I2C_PU0` | 1 R1.2 via N$5 or N$1, 2 3.3V, 3 R2.2 via N$6 or N$2 |
| `0X44` | `UNK0X44` | 1 ADDR, 2 GND |
| `0X45` | `UNK0X45` | 1 ADDR, 2 R5.1 via N$4 or R8.1 via N$9 |
| `0X46` | `UNK0X46` | 1 ADDR, 2 SDA |

On both boards ADDR contains U1.P2 and exactly the three address jumper pad 1 contacts. R5 or R8 is 10 kΩ with pad 2 on 3.3V. SDA includes U1.P8 and R2.1. The second pads distinguish the jumpers even where two have identical packages. The B.Cu pad centres also agree with the mirrored EAGLE placement after changing the Y origin. In 44, 45, 46 order the full board centres in mm are (8.89, 16.256), (8.89, 13.97), (8.89, 11.7348). The Mini centres are (5.8928, 7.9502), (5.8928, 3.556), (5.8928, 5.7404). The Mini reverses the orientation of 45 relative to its neighbours.

Each has 16 electrical references and 11 purchasing rows. The five jumpers are outside the purchasing BOM. U1 remains unmatched. The ten unassigned PCB pads on each are U1.P3 and P6, NC1 and NC2 on both Qwiic connectors (J1/J2 or J4/J5) and four fiducials. No further connected terminal difference remains. The five-pin breakout changes from J3 to J1, the capacitor from C1 to C2 and the INT resistor from R3 to R7.

## DS3231 ground

In `working.sch` the `adafruit_sensor` DS3231 device `/SO`, gate `G$1`, maps NC, NC1 through NC7 to pads 5 through 12 in ascending order. Although the library gives them direction `nc`, the GND net explicitly contains all eight pinrefs. One segment joins NC through NC3 to GND8. The other joins NC4 through NC7 and GND pin 13 to GND3. Original GND contactrefs and converted SO16W F.Cu pad assignments both include IC2.5–13. GND has 20 terminals.

The converted drawing retains the wires. At IC2 on sheet 1, unit 1, a vertical wire runs at x = 66.04 mm from y = 152.4 to 162.56 mm across pins 5–8. Pins 9–12 have branches to x = 99.06 mm on the same vertical run as pin 13. Both runs end at ground symbols. The converted symbol declares the eight pins `no_connect`. The saved netlist assigns each its own `unconnected-(IC2-…)` net and leaves 12 terminals on GND. This accounts for all eight unexpected copper flags and the one group difference. The reset label change from `!RTC_RST` to `~{RTC_RST}` preserves IC2.4 and JP1.8.

Keep the explicit EAGLE ground assignments and the contradictory exported nets separately visible. No reference alias resolves them. Retain the exception until an independently checked export reconciles those exact pins or a documented source-specific decision records both representations. IC2 and B1 are unmatched. The seven unassigned pads are four fiducials, U$9.P$1, U$17.P$1 and SJ1.WIRE.

## Verification and regression checks

For each linked record use its full `project_id` and `evidence.files` hash map. A read-only Python check verified all 17 file hashes per board, both original manifest hashes and the generated CAD PCB hash. All three source manifests identify a branch without a pinned commit. The comparison used these local bytes. The final checks started at 21:14:59 UTC on 2026-12-26 and took 3.937, 4.016 and 0.875 seconds respectively, excluding earlier manual inspection.

1. Under `config/part_details/<project_id>/original`, expand every packaged schematic pinref via part, library, deviceset, device, gate and pin. Split multi-pad connections. Compare sorted lists of numbered terminals per net against nonempty board signal contactrefs.
2. Under `parts/<project_id>/oomp_normalized`, compare those groups to the net-bearing pads in `original_converted/working.kicad_pcb`, the catalogue route terminal lists and the symbol pin groups in `mcp_assets/schematic/netlist.json`. Inspect `original_converted/working.kicad_sch` and `mcp_assets/schematic/sheets.pdf` for the references and pin types. Group equality allows renamed nets and preserves repeated terminals.
3. For each OPT4048 fixture require five one-to-one aliases and zero residual differences. In negative checks, omitting the three address aliases disturbed ADDR, GND, SDA and the local address resistor group. Swapping 45 and 46 failed on their second pads, affecting SDA and N$4 or N$9. Reject collisions and retain native pad numbering.
4. For 4afe56 require exactly IC2.5–12 as the GND difference in the current export. Adding those eight terminals to a temporary comparison copy of the exported GND group makes every group equal. Any other change warrants review. Never infer a global rule for NC pins from this board.
