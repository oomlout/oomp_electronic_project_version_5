# Adafruit STSPIN220 Stepper Motor Driver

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

OOMP matched **24 of 30 eligible references (80.0%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 61 other references. The PCB contains 62 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C8 | 3 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CEN0 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| COFF0 | 1 | [`electronic_capacitor_0603_22_nano_farad`](https://oom.lt/electronic_capacitor_0603_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CSTBY0 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RCOFF0 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ROFF0 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$18, U$22, U$26, U$27 | 4 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 47uF/16V | PANASONIC_C | Component family was inferred, but package size was not. |
| R4 | 60K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| RSNSA0 | 0.5Ω/1W | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| RSNSB0 | 0.5Ω/1W | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| VR1 | 10Ktrimmer | RTRIM3314J | No supported OOMP component family could be inferred. |
| X1 | STSPIN220 | PVQFN-16_3MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-STSPIN220-Stepper-Motor-Driver-Breakout-Board-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stspin220_stepper_motor_driver_breakout_board_pcb_adafruit_stspin220_stepper_motor_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [stepper](../../navigation/board_pattern/driver/stepper/README.md) / [adafruit](../../navigation/board_pattern/driver/stepper/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit STSPIN220 Stepper Motor Driver modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current reference](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [adafruit](../../navigation/functional_block/analog/trimmer/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/analog/trimmer/adafruit/adaf_6a1dc0/README.md) | VR1 10Ktrimmer (unmatched) · [R4 60K](https://oom.lt/electronic_resistor_0603_60000_ohm) (candidate) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/analog/capacitor/adafruit/adaf_f91a07/README.md) | [C5 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/analog/capacitor/adafruit/adaf_f91a07/README.md) | [C8 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6a1dc0/README.md) | [CEN0 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6a1dc0_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6a1dc0_b11/README.md) | [CSTBY0 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_6a1dc0_b12](../../navigation/functional_block/analog/capacitor/adafruit/adaf_6a1dc0_b12/README.md) | C4 47uF/16V (unmatched) |
| [B13 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [adafruit](../../navigation/functional_block/analog/current_sense/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/analog/current_sense/adafruit/adaf_6a1dc0/README.md) | [RSNSA0 0.5Ω/1W](https://oom.lt/electronic_resistor_1206_0_5_ohm) (candidate) |
| [B14 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [adafruit](../../navigation/functional_block/analog/current_sense/adafruit/README.md) / [adaf_6a1dc0_b14](../../navigation/functional_block/analog/current_sense/adafruit/adaf_6a1dc0_b14/README.md) | [RSNSB0 0.5Ω/1W](https://oom.lt/electronic_resistor_1206_0_5_ohm) (candidate) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6a1dc0/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Off time](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [timing](../../navigation/functional_block/configuration/timing/README.md) / [adafruit](../../navigation/functional_block/configuration/timing/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/configuration/timing/adafruit/adaf_6a1dc0/README.md) | [ROFF0 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [RCOFF0 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [COFF0 22nF](https://oom.lt/electronic_capacitor_0603_22_nano_farad) |
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_6a1dc0/README.md) | [R1 20K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_20000_ohm_8_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/indicator/activity/adafruit/adaf_6a1dc0/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6a1dc0_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_6a1dc0_b5/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6a1dc0_b6](../../navigation/functional_block/indicator/activity/adafruit/adaf_6a1dc0_b6/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · STSPIN220](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [stspin220](../../navigation/functional_block/drive/motor/stspin220/README.md) / [adafruit](../../navigation/functional_block/drive/motor/stspin220/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/drive/motor/stspin220/adafruit/adaf_6a1dc0/README.md) | X1 STSPIN220 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Stepper control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/connector/header/adafruit/adaf_6a1dc0/README.md) | [JP2 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B17 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/connector/terminal/adafruit/adaf_6a1dc0/README.md) | [JP1 6-pin 2.54 Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f91a07](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f91a07/README.md) | [C3 0.22uF/50V](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f91a07_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f91a07_b16/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a1dc0&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_6a1dc0](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_6a1dc0/README.md) | [R2 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 STEP and DIR double as MS3 and MS4. JP1 carries VMOTOR and both output pairs. TOFF, SENSEA, SENSEB and CURREF have separate networks.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 84 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Stepper control | STEP, DIR, MS1 and MS2 reach X1. RESET shares STBY and ENABLE shares FAULT. VDD feeds R1 bias. |
<!-- catalogue-blocks:end -->
