# Hardware/SparkFun_Micro_Bit_Moto_Bit

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 36 eligible references (58.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 51 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C7 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C6, C8, C11 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | 1210 | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 10uF | 1210 | The exact normalized component is not present in the OOMP parts directory. |
| J1 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| J2 | CORTEX_DEBUGPTH | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| J3 | CONN_04SMD_STRAIGHT_COMBO | 1X04_SMD_VERTICAL_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| J6 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| J7 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| J8 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| J9 | CONN_03X2SMT | 2X3_SMT_POSTS | Component family was inferred, but package size was not. |
| L1 | 2.2µH | INDUCTOR_2.2UH | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDT-PTH-11.6X4.0MM | SWITCH_SPDT_PTH_11.6X4.0MM | No supported OOMP component family could be inferred. |
| U1 | CY8C4245LQI-483 | QFN-40 | No supported OOMP component family could be inferred. |
| U2 | TPS62172 | WSON-8-PAD | No supported OOMP component family could be inferred. |
| U3 | micro:bit | MICRO_BIT_RA_PTH | Component family was inferred, but package size was not. |
| U4 | DRV8835 | WSON-12 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Micro_Bit_Moto_Bit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_bit_moto_bit_spark_fun_micro_bit_moto_bit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [motor](../../navigation/board_pattern/driver/motor/README.md) / [sparkfun](../../navigation/board_pattern/driver/motor/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Micro Bit Moto Bit modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Logic buck](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/buck/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/power_supply/switching_converter/buck/sparkfun/spar_45b3d3/README.md) | U2 TPS62172 (unmatched) · L1 2.2µH (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) (candidate) · [C9 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/indicator/activity/sparkfun/spar_c0ff5d/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R2 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · CY8C4245LQI-483](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c4245](../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/cy8c4245/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/controller/microcontroller/cy8c4245/sparkfun/spar_45b3d3/README.md) | U1 CY8C4245LQI-483 (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · DRV8835](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8835](../../navigation/functional_block/drive/motor/drv8835/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/drv8835/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/drive/motor/drv8835/sparkfun/spar_45b3d3/README.md) | U4 DRV8835 (unmatched) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/analog/capacitor/sparkfun/spar_45b3d3/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_45b3d3_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_45b3d3_b6/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_45b3d3_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_45b3d3_b7/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_45b3d3_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_45b3d3_b8/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_45b3d3_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_45b3d3_b9/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_45b3d3_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_45b3d3_b10/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_45b3d3/README.md) | [R1 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_45b3d3_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_45b3d3_b12/README.md) | [R3 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_45b3d3_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_45b3d3_b13/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_45b3d3_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_45b3d3_b14/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Bridge B outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3/README.md) | [J4 CONN_02PTH_RA_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · Bridge A outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3_b16](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3_b16/README.md) | [J5 CONN_02PTH_RA_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B17 · Host analog inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3_b17](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3_b17/README.md) | J6 CONN_03X2SMT (unmatched) |
| [B18 · Host mixed I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3_b18](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3_b18/README.md) | J7 CONN_03X2SMT (unmatched) |
| [B19 · Host digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3_b19](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3_b19/README.md) | J8 CONN_03X2SMT (unmatched) |
| [B20 · Servo control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3_b20](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3_b20/README.md) | J9 CONN_03X2SMT (unmatched) |
| [B21 · Host I²C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45b3d3_b21](../../navigation/functional_block/connector/header/sparkfun/spar_45b3d3_b21/README.md) | J3 CONN_04SMD_STRAIGHT_COMBO (unmatched) |
| [B22 · Microbit](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microbit](../../navigation/functional_block/connector/microbit/README.md) / [sparkfun](../../navigation/functional_block/connector/microbit/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/connector/microbit/sparkfun/spar_45b3d3/README.md) | U3 micro:bit (unmatched) |
| [B23 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/connector/power/sparkfun/spar_45b3d3/README.md) | J1 POWER_JACKPTH_LOCK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/input/switch/sparkfun/spar_45b3d3/README.md) | S1 SWITCH-SPDT-PTH-11.6X4.0MM (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/programming/debug_port/sparkfun/spar_45b3d3/README.md) | J2 CORTEX_DEBUGPTH (unmatched) |
| [B26 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/programming/reset/sparkfun/spar_45b3d3/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_45b3d3](../../navigation/functional_block/test/contact/sparkfun/spar_45b3d3/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_45b3d3_b28](../../navigation/functional_block/test/contact/sparkfun/spar_45b3d3_b28/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_dc4543](../../navigation/functional_block/test/contact/sparkfun/spar_dc4543/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45b3d3&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_45b3d3_b30](../../navigation/functional_block/test/contact/sparkfun/spar_45b3d3_b30/README.md) | TP4 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 supplies host signals. S1 grounds a controller input in one position. J9 carries VCC instead of the 3.3V on J6 to J8. U1 drives DRV8835 MODE and both input pairs via P2.0 through P2.4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 191 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B15) | Bridge B outputs | BO1 and BO2 reach U4 bridge B. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B16) | Bridge A outputs | AO1 and AO2 reach U4 bridge A. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B17) | Host analog inputs | ANALOG_0 and ANALOG_1 reach U3 with 3.3V and GND contacts. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B18) | Host mixed I/O | ANALOG_2 and DIGITAL_8 reach U3 with 3.3V and GND contacts. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B19) | Host digital I/O | DIGITAL_12 and DIGITAL_14 reach U3 with 3.3V and GND contacts. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B20) | Servo control | SERVO_15 and SERVO_16 reach U3 with VCC and GND contacts. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B21) | Host I²C | SDA and SCL reach both the micro:bit interface and U1 with 3.3V and GND. |
<!-- catalogue-blocks:end -->
