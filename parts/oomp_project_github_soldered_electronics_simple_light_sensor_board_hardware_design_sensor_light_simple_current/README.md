# CAD/V1.1.1/Simple_sensor

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **12 of 13 eligible references (92.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 34 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| K2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| K3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_2_pin_jst_sm02b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_2_pin_jst_sm02b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_logic_comparator_soic_8_lm393`](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R4 | tc33x-2-103e | e-radionica.com footprinti:tc33x-2-103e | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/SolderedElectronics/Simple-light-sensor-board-hardware-design)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [analog](../../navigation/board_pattern/sensor_breakout/analog/README.md) / [soldered_electronics](../../navigation/board_pattern/sensor_breakout/analog/soldered_electronics/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Simple Light Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LM393 threshold](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [comparator](../../navigation/functional_block/analog/comparator/README.md) / [adjustable](../../navigation/functional_block/analog/comparator/adjustable/README.md) / [lm393](../../navigation/functional_block/analog/comparator/adjustable/lm393/README.md) / [soldered_electronics](../../navigation/functional_block/analog/comparator/adjustable/lm393/soldered_electronics/README.md) / [sold_5a084e](../../navigation/functional_block/analog/comparator/adjustable/lm393/soldered_electronics/sold_5a084e/README.md) | [U1 LM393](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) · R4 tc33x-2-103e (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [soldered_electronics](../../navigation/functional_block/indicator/activity/soldered_electronics/README.md) / [sold_ccb118](../../navigation/functional_block/indicator/activity/soldered_electronics/sold_ccb118/README.md) | [D1 purple](https://oom.lt/electronic_led_0402) · [R3 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [soldered_electronics](../../navigation/functional_block/configuration/pullup/soldered_electronics/README.md) / [sold_5a084e](../../navigation/functional_block/configuration/pullup/soldered_electronics/sold_5a084e/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · External sensor input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [soldered_electronics](../../navigation/functional_block/connector/header/soldered_electronics/README.md) / [sold_5a084e](../../navigation/functional_block/connector/header/soldered_electronics/sold_5a084e/README.md) | [K1 HEADER_MALE_2X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B5 · Analog and threshold outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [soldered_electronics](../../navigation/functional_block/connector/header/soldered_electronics/README.md) / [sold_abd0ec](../../navigation/functional_block/connector/header/soldered_electronics/sold_abd0ec/README.md) | [K2 HEADER_MALE_4X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [soldered_electronics](../../navigation/functional_block/connector/jst/soldered_electronics/README.md) / [sold_5a084e](../../navigation/functional_block/connector/jst/soldered_electronics/sold_5a084e/README.md) | [K3 JST-SH_2pin_1mm_C145954](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_2_pin_jst_sm02b_srss_tb) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

K1 and the 1 mm JST-SH K3 expose A0 and GND for an external element. R1 biases A0. U1 compares A0 with the R4 wiper and drives D0. Fire and light editions share the circuit. The external element is unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 31 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B4) | External sensor input | A0 and GND parallel K3. R1 pulls A0 toward 5V and C1 shunts it to GND at U1 pin 3. |
| [K2](oomp_normalized/presentation/functional_blocks.html#B5) | Analog and threshold outputs | A0 shares K1 and K3 with U1 pin 3. D0 taps U1 pin 1, R2 and the LED branch. Pins 1 and 4 carry GND and 5V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K1.2 | A0 | K2.2, K3.1, U1.3 (1_IN+) | C1 0.1uF to GND, R1 10k to 5V | 29.84 |
| K2.2 | A0 | K1.2, K3.1, U1.3 (1_IN+) | C1 0.1uF to GND, R1 10k to 5V | 29.84 |
| K2.3 | D0 | U1.1 (1_OUT) | R2 10k to 5V, R3 2k2 to Net-(D1-A) | 22.41 |
<!-- catalogue-blocks:end -->
