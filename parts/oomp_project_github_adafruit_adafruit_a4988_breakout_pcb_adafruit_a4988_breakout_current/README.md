# Adafruit A4988 Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_a4988_breakout_pcb_adafruit_a4988_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 28 eligible references (75.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 34 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5, C7, C8 | 5 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R6, R7, R8, R10 | 5 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$18, U$22, U$26, U$27 | 4 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 22uF/50V | PANASONIC_C | Component family was inferred, but package size was not. |
| R1 | 0.05Ω/0.25W | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 0.05Ω/0.25W | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 20K Pack | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 20K Pack | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | A4988QFN | QFN28_5MM | No supported OOMP component family could be inferred. |
| VR1 | 10K | RTRIM3314J | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-A4988-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_a4988_breakout_pcb_adafruit_a4988_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [adafruit](../../navigation/board_pattern/driver/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit A4988 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Stepper driver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [a4988](../../navigation/functional_block/drive/motor/a4988/README.md) / [adafruit](../../navigation/functional_block/drive/motor/a4988/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/drive/motor/a4988/adafruit/adaf_f91a07/README.md) | U1 A4988QFN (unmatched) · [R2 0.05Ω/0.25W](https://oom.lt/electronic_resistor_0603_0_05_ohm) (candidate) · [R1 0.05Ω/0.25W](https://oom.lt/electronic_resistor_0603_0_05_ohm) (candidate) · [C1 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C7 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C8 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Current reference](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [current_select](../../navigation/functional_block/configuration/current_select/README.md) / [adafruit](../../navigation/functional_block/configuration/current_select/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/configuration/current_select/adafruit/adaf_f91a07/README.md) | VR1 10K (unmatched) · [R4 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) |
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_f91a07/README.md) | [R9 20K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) (candidate) |
| [B12 · Mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/configuration/mode/adafruit/adaf_f91a07/README.md) | ROSC0 SOLDERJUMPER_2WAY (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Direction and step](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/indicator/activity/adafruit/adaf_f91a07/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R5 20K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/analog/capacitor/adafruit/adaf_f91a07/README.md) | [C5 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_f91a07_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_f91a07_b6/README.md) | C4 22uF/50V (unmatched) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f91a07/README.md) | [R10 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f91a07_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f91a07_b8/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f91a07_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f91a07_b9/README.md) | [R6 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f91a07_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f91a07_b10/README.md) | [R7 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f91a07_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f91a07_b11/README.md) | [R8 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Stepper controls](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/connector/header/adafruit/adaf_f91a07/README.md) | [JP4 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B14 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/connector/terminal/adafruit/adaf_f91a07/README.md) | [JP1 6-pin 2.54 Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f91a07/README.md) | [C3 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f91a07&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f91a07_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f91a07_b16/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 order 1B, 1A, 2A, 2B, GND, VMOTOR. R5 serves three LED paths on DIR and STEP. ROSC0 links ROSC to either rail. Setting unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 99 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Stepper controls | DIR, STEP, MS1–3, RESET, SLEEP and ENABLE reach U1 with VDD and GND. VMOTOR is separate on JP1. |
<!-- catalogue-blocks:end -->
