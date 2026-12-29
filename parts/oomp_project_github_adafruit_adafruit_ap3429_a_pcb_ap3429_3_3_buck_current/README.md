# AP3429 3.3 Buck rev A

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **7 of 10 eligible references (70.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$9 | 1 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | VREG_BUCK_5PIN_AP3429/A | SOT23-5 | No supported OOMP component family could be inferred. |
| L1 | SDER041H-2R2MS | INDUCTOR_TAIYOYUDEN_NRH2412T | No supported OOMP component family could be inferred. |
| R2 | 450K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AP3429A-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92f702) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ap3429_a_pcb_ap3429_3_3_buck_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [buck](../../navigation/board_pattern/power/converter/buck/README.md) / [example_0006](../board_pattern_power_converter_buck/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="AP3429 3.3 Buck modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0330/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0459/README.md) |

**Still to verify** · Verify L1 marked SDER041H-2R2MS against the NRH2412T package before reuse.

[Switching converter](#circuit-1) | [Feedback](#circuit-2) | [Power and data header](#circuit-3) | [Enable](#circuit-4)

<a name="circuit-1"></a>
### Switching converter · IC1 · VREG_BUCK_5PIN_AP3429/A

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92f702&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [ap3429](../../navigation/functional_block/power_supply/switching_converter/buck/ap3429/README.md) / [example_0001](../functional_block_power_supply_switching_converter_buck_ap3429/example/example_0001/README.md)<br>↳ Input bypass · C2 22uF · VIN to GND | IC1 VREG_BUCK_5PIN_AP3429/A (unmatched) · L1 SDER041H-2R2MS (unmatched) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-2"></a>
### Feedback · R2 · 450K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Feedback · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92f702&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [example_0003](../functional_block_power_supply_feedback_divider/example/example_0003/README.md) | R2 450K (unmatched) · [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-3"></a>
### Power and data header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92f702&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0725](../functional_block_connector_header/example/example_0725/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Enable · R1 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Enable · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92f702&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0008](../functional_block_power_supply_enable/example/example_0008/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 SW drives L1 to 3.3V with C1 and C3. R1 pulls EN to VIN. FB sits between R2 and R3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 23 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify L1 marked SDER041H-2R2MS against the NRH2412T package before reuse.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 5 | B1, B3, B2 | 17.15 |
| `EN` | control | 3 | B1, B3, B4 | 10.75 |
| `FB` | feedback | 3 | B1, B2 | 3.28 |
| `GND` | return | 6 | B1, B3, B2 | 9.18 |
| `Net-(IC1-SW)` | switch_node | 2 | B1 | 2.20 |
| `VIN` | supply | 4 | B1, B3, B4 | 5.37 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
