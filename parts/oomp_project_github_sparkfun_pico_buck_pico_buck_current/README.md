# hardware/picoBuck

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

OOMP matched **22 of 29 eligible references (75.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C6 | 3 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0805_0_3_ohm`](https://oom.lt/electronic_resistor_0805_0_3_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1, U2, U3 | 3 | [`electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7`](https://oom.lt/electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CH1 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| CH2 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| CH3 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| JP2 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| L1 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |
| L2 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |
| L3 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/PicoBuck)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pico_buck_pico_buck_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [led_driver](../../navigation/board_pattern/power/converter/led_driver/README.md) / [example_0001](../board_pattern_power_converter_led_driver/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="pico Buck modules">](oomp_normalized/presentation/module_square.svg)

[Led driver](#circuit-1) | [Current sense](#circuit-2) | [Terminal](#circuit-3)

<a name="circuit-1"></a>
### Led driver · 3 × AL8860

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led driver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [example_0001](../functional_block_lighting_led_driver_buck_al8860/example/example_0001/README.md) | [U1 AL8860](https://oom.lt/electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7) · L1 33µH/±20%/1.4A (unmatched) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B3 · Led driver · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [example_0002](../functional_block_lighting_led_driver_buck_al8860/example/example_0002/README.md) | [U2 AL8860](https://oom.lt/electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7) · L2 33µH/±20%/1.4A (unmatched) · [D2 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B5 · Led driver · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [example_0003](../functional_block_lighting_led_driver_buck_al8860/example/example_0003/README.md) | [U3 AL8860](https://oom.lt/electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7) · L3 33µH/±20%/1.4A (unmatched) · [D3 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C5 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |

<a name="circuit-2"></a>
### Current sense · 3 × 0.3R

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Current sense · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0010](../functional_block_analog_current_sense/example/example_0010/README.md) | [R1 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · [R4 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · SJ1 JUMPER-SMT_2_NO_NO-SILK (unmatched) |
| [B4 · Current sense · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0011](../functional_block_analog_current_sense/example/example_0011/README.md) | [R2 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · [R5 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · SJ2 JUMPER-SMT_2_NO_NO-SILK (unmatched) |
| [B6 · Current sense · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0012](../functional_block_analog_current_sense/example/example_0012/README.md) | [R3 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · [R6 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · SJ3 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

<a name="circuit-3"></a>
### Terminal · 4 × CONN_023.5MM_LOCK · 2 × M022.54MM_SCREWTERM

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal · CH1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0196](../functional_block_connector_terminal/example/example_0196/README.md) | CH1 CONN_023.5MM_LOCK (unmatched) |
| [B8 · Terminal · CH2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0200](../functional_block_connector_terminal/example/example_0200/README.md) | CH2 CONN_023.5MM_LOCK (unmatched) |
| [B9 · Terminal · CH3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0201](../functional_block_connector_terminal/example/example_0201/README.md) | CH3 CONN_023.5MM_LOCK (unmatched) |
| [B10 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0197](../functional_block_connector_terminal/example/example_0197/README.md) | JP2 CONN_023.5MM_LOCK (unmatched) |
| [B11 · Terminal · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0198](../functional_block_connector_terminal/example/example_0198/README.md) | [JP3 M022.54MM_SCREWTERM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · Terminal · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0199](../functional_block_connector_terminal/example/example_0199/README.md) | [JP4 M022.54MM_SCREWTERM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Three CTRL lines reach JP3 and JP4. Each channel has its own SET, SW, coil and resistor link. The load capacitor spans SET to the coil return. Each diode runs from SW to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 69 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B1, B3, B5, B10, B12 | 11.49 |
| `IND1-1` | switch_node | 3 | B1 | 0.00 |
| `IND2-1` | switch_node | 3 | B3 | 0.00 |
| `IND3-1` | switch_node | 3 | B5 | 0.00 |
| `VIN` | supply | 16 | B1, B3, B5, B10, B2, B4, B6 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
