# Hardware/SparkFun_QwiicBus_Endpoint

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 26 eligible references (84.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 80 other references. The PCB contains 76 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D11 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J4, J6, J8 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R3, R4, R6 | 4 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J2 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J3 | RJ45 | RJ45-8 | No supported OOMP component family could be inferred. |
| U1 | PCA9615 | TSSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/QwiicBus_EndPoint)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [differential_i2c](../../navigation/board_pattern/interface/differential_i2c/README.md) / [sparkfun](../../navigation/board_pattern/interface/differential_i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Qwiic Bus Endpoint modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · PCA9615](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [buffer](../../navigation/functional_block/communication/i2c/buffer/README.md) / [pca9615](../../navigation/functional_block/communication/i2c/buffer/pca9615/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/buffer/pca9615/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/communication/i2c/buffer/pca9615/sparkfun/spar_af47ff/README.md) | U1 PCA9615 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B2 · DSCL termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [termination](../../navigation/functional_block/communication/i2c/termination/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/termination/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/communication/i2c/termination/sparkfun/spar_af47ff/README.md) | [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R1 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R3 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B3 · DSDA termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [termination](../../navigation/functional_block/communication/i2c/termination/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/termination/sparkfun/README.md) / [spar_af47ff_b3](../../navigation/functional_block/communication/i2c/termination/sparkfun/spar_af47ff_b3/README.md) | [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R4 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R6 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_af47ff/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_af47ff/README.md) | J1 QWIIC (unmatched) · J2 QWIIC (unmatched) · [J8 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B7 · Buffer enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_090baa](../../navigation/functional_block/connector/header/sparkfun/spar_090baa/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Cable access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/connector/header/sparkfun/spar_af47ff/README.md) | [J4 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Cable access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/connector/header/sparkfun/spar_af47ff/README.md) | [J6 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/connector/modular/sparkfun/spar_af47ff/README.md) | J3 RJ45 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/indicator/status/power/sparkfun/spar_af47ff/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/README.md) / [spar_af47ff](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/spar_af47ff/README.md) | GND0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B12 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/README.md) / [spar_af47ff_b12](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/spar_af47ff_b12/README.md) | UNK0-1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B13 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/README.md) / [spar_af47ff_b13](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/spar_af47ff_b13/README.md) | VCC1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

0-1 becomes UNK0-1 between VCC and VCC_1. GND0 and VCC1 can connect RJ45 pins 5 and 4. Green conductors stay separate.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 78 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B4) | Local bus | SCL and SDA reach U1 and the Qwiic ports. I2C0 selects pull-ups. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B7) | Buffer enable | EN goes directly to U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B8) | Cable access | GRN_P and GRN_N reach J3 pins 3 and 6. The row also carries VCC_1 and GND. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B9) | Cable access | GRN_P and GRN_N reach J3 pins 3 and 6. The row also carries VCC_1 and GND. |
<!-- catalogue-blocks:end -->
