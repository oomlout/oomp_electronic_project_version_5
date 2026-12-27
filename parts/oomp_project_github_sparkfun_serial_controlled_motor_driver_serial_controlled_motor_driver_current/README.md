# Hardware/Serial Controlled Motor Driver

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

OOMP matched **23 of 29 eligible references (79.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C8, C9 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C11 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R7, R8 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C12 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| J8 | CORTEX_DEBUGPTH | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| U1 | CY8C4245LQI-483 | QFN-40 | No supported OOMP component family could be inferred. |
| U2 | DRV8835 | WSON-12 | No supported OOMP component family could be inferred. |
| U$3 | SPX3819M5_3_3 | SOT-23-5-VREG | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Controlled_Motor_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [motor](../../navigation/board_pattern/driver/motor/README.md) / [sparkfun](../../navigation/board_pattern/driver/motor/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Serial Controlled Motor Driver modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Logic regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [spx3819](../../navigation/functional_block/power_supply/linear_regulator/spx3819/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/spx3819/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/power_supply/linear_regulator/spx3819/sparkfun/spar_c0ff5d/README.md) | U$3 SPX3819M5_3_3 (unmatched) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · JP5 JUMPER-PAD-2 (unmatched) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c0ff5d/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c0ff5d_b28](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c0ff5d_b28/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c0ff5d_b28](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c0ff5d_b28/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_c0ff5d/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP6 JUMPER-PAD-3-NOYES_SILK (unmatched) |
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_c0ff5d_b3](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_c0ff5d_b3/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP7 JUMPER-PAD-3-NOYES_SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/indicator/activity/sparkfun/spar_c0ff5d/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R6 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · CY8C4245LQI-483](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [cy8c4245](../../navigation/functional_block/controller/microcontroller/cy8c4245/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/cy8c4245/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/controller/microcontroller/cy8c4245/sparkfun/spar_c0ff5d/README.md) | U1 CY8C4245LQI-483 (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · DRV8835](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8835](../../navigation/functional_block/drive/motor/drv8835/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/drv8835/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/drive/motor/drv8835/sparkfun/spar_c0ff5d/README.md) | U2 DRV8835 (unmatched) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d_b8/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d_b9/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d_b10/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d_b11](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d_b11/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_c0ff5d_b12](../../navigation/functional_block/analog/capacitor/sparkfun/spar_c0ff5d_b12/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c0ff5d/README.md) | [R1 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c0ff5d_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c0ff5d_b14/README.md) | [R2 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c0ff5d_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c0ff5d_b15/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/configuration/strap/sparkfun/spar_c0ff5d/README.md) | JP1 JUMPER-PAD-2 (unmatched) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c0ff5d_b17](../../navigation/functional_block/configuration/strap/sparkfun/spar_c0ff5d_b17/README.md) | JP2 JUMPER-PAD-2 (unmatched) |
| [B18 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c0ff5d_b18](../../navigation/functional_block/configuration/strap/sparkfun/spar_c0ff5d_b18/README.md) | JP3 JUMPER-PAD-2 (unmatched) |
| [B19 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_c0ff5d_b19](../../navigation/functional_block/configuration/strap/sparkfun/spar_c0ff5d_b19/README.md) | JP4 JUMPER-PAD-2 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bridge A outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d/README.md) | J1 DNP (unmatched) |
| [B21 · Selectable serial bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d_b21](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d_b21/README.md) | J2 DNP (unmatched) |
| [B22 · Bridge B outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d_b22](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d_b22/README.md) | J3 DNP (unmatched) |
| [B23 · Expansion and configuration](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d_b23](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d_b23/README.md) | J4 DNP (unmatched) |
| [B24 · Bridge supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d_b24](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d_b24/README.md) | J5 DNP (unmatched) |
| [B25 · Bridge return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d_b25](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d_b25/README.md) | J6 DNP (unmatched) |
| [B26 · Logic supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c0ff5d_b26](../../navigation/functional_block/connector/header/sparkfun/spar_c0ff5d_b26/README.md) | J7 DNP (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/programming/debug_port/sparkfun/spar_c0ff5d/README.md) | J8 CORTEX_DEBUGPTH (unmatched) |
| [B31 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0ff5d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_c0ff5d](../../navigation/functional_block/programming/reset/sparkfun/spar_c0ff5d/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 to JP4 ground mode inputs. JP5 can feed VCC from the local regulator. J1 to J7 are DNP. U1 drives DRV8835 MODE and both input pairs via P2.0 through P2.4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 146 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B20) | Bridge A outputs | DNP row carries U2 AOUT1 and AOUT2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable serial bus | DNP row shares TX/SDA/MISO and RX/SCL/MOSI at U1. CLK_IN and SS_IN support SPI. Check mode and JP6. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B22) | Bridge B outputs | DNP row carries U2 BOUT1 and BOUT2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B23) | Expansion and configuration | DNP row has SDA_OUT, SCL_OUT, CONFIG_IN and CONFIG_OUT on U1. Check JP7 pull-ups. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B24) | Bridge supply | Both DNP contacts share VIN with U2 and the regulator. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B25) | Bridge return | Both DNP contacts share GND with U2. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B26) | Logic supply | DNP contact shares VCC with U2 logic. JP5 selects local regulator feed. |
<!-- catalogue-blocks:end -->
