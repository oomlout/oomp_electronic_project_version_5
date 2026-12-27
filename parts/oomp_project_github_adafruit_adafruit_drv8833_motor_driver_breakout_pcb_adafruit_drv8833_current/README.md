# Adafruit DRV8833

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_drv8833_motor_driver_breakout_pcb_adafruit_drv8833_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 15 eligible references (66.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 22 footprints. The last render placed 8 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3, JP4 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$13, U$14 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | VMOTORIN | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| Q1 | DMG3415U | SOT23-WIDE | Component family was inferred, but package size was not. |
| R1 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | DRV8833PWPR | HTSSOP16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-DRV8833-Motor-Driver-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_drv8833_motor_driver_breakout_pcb_adafruit_drv8833_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [motor](../../navigation/board_pattern/driver/motor/README.md) / [adafruit](../../navigation/board_pattern/driver/motor/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit DRV8833 modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Drive](#drive-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sense A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [adafruit](../../navigation/functional_block/analog/current_sense/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/analog/current_sense/adafruit/adaf_d66ad8/README.md) | [R2 0.2Ω](https://oom.lt/electronic_resistor_1206_0_2_ohm) (candidate) · SJ1 ISENSEA (unmatched) |
| [B2 · Sense B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [adafruit](../../navigation/functional_block/analog/current_sense/adafruit/README.md) / [adaf_d66ad8_b2](../../navigation/functional_block/analog/current_sense/adafruit/adaf_d66ad8_b2/README.md) | [R1 0.2Ω](https://oom.lt/electronic_resistor_1206_0_2_ohm) (candidate) · SJ2 ISENSEB (unmatched) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/analog/capacitor/adafruit/adaf_d66ad8/README.md) | [C1 10µF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/analog/capacitor/adafruit/adaf_d66ad8/README.md) | [C4 10µF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · DRV8833PWPR](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8833](../../navigation/functional_block/drive/motor/drv8833/README.md) / [adafruit](../../navigation/functional_block/drive/motor/drv8833/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/drive/motor/drv8833/adafruit/adaf_d66ad8/README.md) | U1 DRV8833PWPR (unmatched) · [C2 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bridge A outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/connector/header/adafruit/adaf_d66ad8/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Bridge B outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66ad8_b7](../../navigation/functional_block/connector/header/adafruit/adaf_d66ad8_b7/README.md) | [JP3 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66ad8_b8](../../navigation/functional_block/connector/header/adafruit/adaf_d66ad8_b8/README.md) | [JP4 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Dual bridge control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66ad8_b9](../../navigation/functional_block/connector/header/adafruit/adaf_d66ad8_b9/README.md) | [JP5 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_8069ac](../../navigation/functional_block/connector/terminal/adafruit/adaf_8069ac/README.md) | J1 VMOTORIN (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Charge pump](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [adafruit](../../navigation/functional_block/power_supply/charge_pump/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/power_supply/charge_pump/adafruit/adaf_d66ad8/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · Mosfet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66ad8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [adafruit](../../navigation/functional_block/power_supply/mosfet/adafruit/README.md) / [adaf_d66ad8](../../navigation/functional_block/power_supply/mosfet/adafruit/adaf_d66ad8/README.md) | Q1 DMG3415U (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

PWRIN at J1 reaches VMOTOR via Q1. C3 spans VCP and VMOTOR. R2 and R1 sense channels A and B with optional parallel links SJ1 and SJ2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 52 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Bridge A outputs | AOUT1 and AOUT2 reach U1 bridge A. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Bridge B outputs | BOUT1 and BOUT2 reach U1 bridge B. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Current sense | ASEN and BSEN reach R2 and R1. Check SJ1 and SJ2 for shunts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Dual bridge control | AIN1/2 and BIN1/2 control U1. SLEEP and NFAULT share the row with VMOTOR and GND. |
<!-- catalogue-blocks:end -->
