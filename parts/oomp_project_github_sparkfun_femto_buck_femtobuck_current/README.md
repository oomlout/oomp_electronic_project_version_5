# hardware/femtobuck

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_femto_buck_femtobuck_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **8 of 10 eligible references (80.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 16 footprints. The last render placed 4 component models. Check model coverage for CH1, R2, L1, R1, D1, SJ2, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_1_micro_farad`](https://oom.lt/electronic_capacitor_1206_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_1206_2_2_micro_farad`](https://oom.lt/electronic_capacitor_1206_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0805_0_3_ohm`](https://oom.lt/electronic_resistor_0805_0_3_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| U1 | 1 | [`electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7`](https://oom.lt/electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CH1 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| L1 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/FemtoBuck)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a377d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_femto_buck_femtobuck_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [led_driver](../../navigation/board_pattern/power/converter/led_driver/README.md) / [example_0002](../board_pattern_power_converter_led_driver/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="femtobuck modules">](oomp_normalized/presentation/module_square.svg)

[Led driver](#circuit-1) | [Current sense](#circuit-2) | [Header](#circuit-3) | [Power and data header](#circuit-4) | [Terminal](#circuit-5)

<a name="circuit-1"></a>
### Led driver · U1 · AL8860

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led driver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a377d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [example_0004](../functional_block_lighting_led_driver_buck_al8860/example/example_0004/README.md) | [U1 AL8860](https://oom.lt/electronic_ic_driver_buck_led_tsot_25_diodes_incorporated_al8860wt_7) · L1 33µH/±20%/1.4A (unmatched) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C1 1uF](https://oom.lt/electronic_capacitor_1206_1_micro_farad) · [C2 2.2uF](https://oom.lt/electronic_capacitor_1206_2_2_micro_farad) |

<a name="circuit-2"></a>
### Current sense · R2 · 0.3R

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Current sense · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a377d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0015](../functional_block_analog_current_sense/example/example_0015/README.md) | [R2 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · [R1 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) · SJ2 NO Jumper (unmatched) |

<a name="circuit-3"></a>
### Header · JP2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a377d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2262](../functional_block_connector_header/example/example_2262/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-4"></a>
### Power and data header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a377d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2263](../functional_block_connector_header/example/example_2263/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-5"></a>
### Terminal · CH1 · CONN_023.5MM_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Terminal · CH1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a377d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0216](../functional_block_connector_terminal/example/example_0216/README.md) | CH1 CONN_023.5MM_LOCK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CTRL_CH1 reaches JP1. CH1 and JP2 share both output terminals. The load capacitor spans SET to the coil return. Each diode runs from SW to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 27 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 4 | B1, B4 | 24.07 |
| `SW` | switch_node | 3 | B1 | 0.00 |
| `VIN` | supply | 6 | B1, B4, B2 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
