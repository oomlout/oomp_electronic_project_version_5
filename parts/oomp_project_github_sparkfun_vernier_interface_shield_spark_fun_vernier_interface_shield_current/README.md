# Hardware/SparkFun_Vernier_Interface_Shield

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

OOMP matched **26 of 39 eligible references (66.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9, JP10 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6, R7, R11, R12, R13, R15, R17, R18, R20 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R8, R9, R10 | 6 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R16 | 2 | [`electronic_resistor_0603_15000_ohm`](https://oom.lt/electronic_resistor_0603_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R19 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | Male | 1X10_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | Male | 1X06_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP5 | BTA | BTA | No supported OOMP component family could be inferred. |
| JP6 | BTA | BTA | No supported OOMP component family could be inferred. |
| JP7 | BTD | BTD | No supported OOMP component family could be inferred. |
| JP8 | BTD | BTD | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| S3 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S4 | D12 | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | 74HC4052SO | SO16 | No supported OOMP component family could be inferred. |
| U2 | LMV358SOICT | SO08-TIGHT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Vernier_Interface_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_vernier_interface_shield_spark_fun_vernier_interface_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface_shield](../../navigation/board_pattern/interface_shield/README.md) / [analog](../../navigation/board_pattern/interface_shield/analog/README.md) / [sparkfun](../../navigation/board_pattern/interface_shield/analog/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Vernier Interface Shield modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sensor conditioning](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [sparkfun](../../navigation/functional_block/analog/amplifier/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/analog/amplifier/sparkfun/spar_46b6bf/README.md) | U2 LMV358SOICT (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R3 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R4 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R9 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R10 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · 74hc4052](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [multiplexer](../../navigation/functional_block/analog/multiplexer/README.md) / [74hc4052](../../navigation/functional_block/analog/multiplexer/74hc4052/README.md) / [sparkfun](../../navigation/functional_block/analog/multiplexer/74hc4052/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/analog/multiplexer/74hc4052/sparkfun/spar_46b6bf/README.md) | U1 74HC4052SO (unmatched) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_46b6bf/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_46b6bf_b6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_46b6bf_b6/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_46b6bf_b7](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_46b6bf_b7/README.md) | [R17 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_46b6bf_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_46b6bf_b8/README.md) | [R18 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_46b6bf_b9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_46b6bf_b9/README.md) | [R14 15K](https://oom.lt/electronic_resistor_0603_15000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_46b6bf_b10](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_46b6bf_b10/README.md) | [R16 15K](https://oom.lt/electronic_resistor_0603_15000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/programming/reset/sparkfun/spar_46b6bf/README.md) | S3 Reset (unmatched) · [R20 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/indicator/activity/sparkfun/spar_46b6bf/README.md) | LED1 LED5MM (unmatched) · [R19 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/connector/arduino/sparkfun/spar_46b6bf/README.md) | JP1 Male (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/connector/contact/sparkfun/spar_46b6bf/README.md) | JP5 BTA (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_46b6bf_b13](../../navigation/functional_block/connector/contact/sparkfun/spar_46b6bf_b13/README.md) | JP6 BTA (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_46b6bf_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_46b6bf_b14/README.md) | JP7 BTD (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_46b6bf_b15](../../navigation/functional_block/connector/contact/sparkfun/spar_46b6bf_b15/README.md) | JP8 BTD (unmatched) |
| [B16 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf/README.md) | [JP11 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B17 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf_b17](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf_b17/README.md) | [JP10 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B18 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf_b18](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf_b18/README.md) | [JP9 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B19 · Sensor channels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf_b19](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf_b19/README.md) | [JP12 Male](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B20 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf_b20](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf_b20/README.md) | JP2 Male (unmatched) |
| [B21 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf_b21](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf_b21/README.md) | JP3 Male (unmatched) |
| [B22 · Sensor channels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_46b6bf_b22](../../navigation/functional_block/connector/header/sparkfun/spar_46b6bf_b22/README.md) | JP4 Male (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_46b6bf](../../navigation/functional_block/input/switch/sparkfun/spar_46b6bf/README.md) | S4 D12 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 switches AUTOID, VRES and digital signals onto A5 and A4. U2 conditions AS1_AN1 and AS2_AN1 for A1 and A3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 144 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Arduino multiplexer control | MUX_A0 and MUX_A1 accompany digital I/O and ground. SCL, SDA and AREF have no peers. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | 0 and 1 reach JP2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | 12 reaches S4 and 13 reaches LED1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B18) | Power rails | Shared contacts on 5V, GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B19) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | The D1 and D2 I/O lines accompany shared contacts 0 and 1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Power and control | IOREF, RESET, VIN and rails reach JP1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
<!-- catalogue-blocks:end -->
