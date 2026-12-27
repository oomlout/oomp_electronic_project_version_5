# Hardware/Qwiic_Quad_Relay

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

OOMP matched **35 of 60 eligible references (58.3%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 98 other references. The PCB contains 129 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D4, D7, D9 | 4 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D11 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D12 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP1, JP4, JP5, JP6, JP7 | 5 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R7, R9, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R8, R10 | 4 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_12000_ohm`](https://oom.lt/electronic_resistor_0603_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14, R15 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D3 | 1A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| D5 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D8 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J4 | POWER_JACK | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| J5 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| J6 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| J7 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| J8 | CONN_03-SCREW-5MM | SCREWTERMINAL-5MM-3 | Component family was inferred, but package size was not. |
| K1 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| K2 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| K3 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| K4 | RELAY-SPDT-JZC-11F | RELAY-JZC | No supported OOMP component family could be inferred. |
| L1 | 15uH | INDUCTOR_15UH | Component family was inferred, but package size was not. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | LMR14010A | SOT23-6 | No supported OOMP component family could be inferred. |
| U2 | DUAL-OPTOISOLATOR_SOIC8 | SO08 | No supported OOMP component family could be inferred. |
| U3 | DUAL-OPTOISOLATOR_SOIC8 | SO08 | No supported OOMP component family could be inferred. |
| U4 | ATTINY84-ARDUINO | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Quad_Relay)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [relay](../../navigation/board_pattern/relay/README.md) / [i2c](../../navigation/board_pattern/relay/i2c/README.md) / [sparkfun](../../navigation/board_pattern/relay/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Quad Relay modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Interface](#interface-blocks) | [Relay](#relay-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Programming](#programming-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Coil supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [lmr14010a](../../navigation/functional_block/power_supply/switching_converter/lmr14010a/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/lmr14010a/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/power_supply/switching_converter/lmr14010a/sparkfun/spar_449dd6/README.md) | U1 LMR14010A (unmatched) · L1 15uH (unmatched) · [D6 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · D3 1A/40V/500mV (unmatched) · C1 10uF (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [D12 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) · [R5 12k](https://oom.lt/electronic_resistor_0603_12000_ohm) · [R6 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Interface blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Relay control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [optocoupler](../../navigation/functional_block/interface/optocoupler/README.md) / [sparkfun](../../navigation/functional_block/interface/optocoupler/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/interface/optocoupler/sparkfun/spar_449dd6/README.md) | U2 DUAL-OPTOISOLATOR_SOIC8 (unmatched) · U3 DUAL-OPTOISOLATOR_SOIC8 (unmatched) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R14 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R16 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Relay blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Relay 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [sparkfun](../../navigation/functional_block/relay/spdt/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/relay/spdt/sparkfun/spar_449dd6/README.md) | K1 RELAY-SPDT-JZC-11F (unmatched) · Q1 600mA/40V (unmatched) · [D2 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R2 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Relay 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [sparkfun](../../navigation/functional_block/relay/spdt/sparkfun/README.md) / [spar_449dd6_b4](../../navigation/functional_block/relay/spdt/sparkfun/spar_449dd6_b4/README.md) | K2 RELAY-SPDT-JZC-11F (unmatched) · Q2 600mA/40V (unmatched) · [D5 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R4 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Relay 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [sparkfun](../../navigation/functional_block/relay/spdt/sparkfun/README.md) / [spar_449dd6_b5](../../navigation/functional_block/relay/spdt/sparkfun/spar_449dd6_b5/README.md) | K3 RELAY-SPDT-JZC-11F (unmatched) · Q3 600mA/40V (unmatched) · [D8 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R8 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D7 BLUE](https://oom.lt/electronic_led_0603_blue) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Relay 4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [sparkfun](../../navigation/functional_block/relay/spdt/sparkfun/README.md) / [spar_449dd6_b6](../../navigation/functional_block/relay/spdt/sparkfun/spar_449dd6_b6/README.md) | K4 RELAY-SPDT-JZC-11F (unmatched) · Q4 600mA/40V (unmatched) · [D10 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R10 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D9 BLUE](https://oom.lt/electronic_led_0603_blue) · [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_449dd6/README.md) | [J2 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J1 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B12 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [sparkfun](../../navigation/functional_block/connector/power/barrel/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/connector/power/barrel/sparkfun/spar_449dd6/README.md) | J4 POWER_JACK (unmatched) |
| [B13 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/connector/terminal/sparkfun/spar_449dd6/README.md) | J5 CONN_03-SCREW-5MM (unmatched) |
| [B14 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_449dd6_b14](../../navigation/functional_block/connector/terminal/sparkfun/spar_449dd6_b14/README.md) | J6 CONN_03-SCREW-5MM (unmatched) |
| [B15 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_449dd6_b15](../../navigation/functional_block/connector/terminal/sparkfun/spar_449dd6_b15/README.md) | J7 CONN_03-SCREW-5MM (unmatched) |
| [B16 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_449dd6_b16](../../navigation/functional_block/connector/terminal/sparkfun/spar_449dd6_b16/README.md) | J8 CONN_03-SCREW-5MM (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/indicator/status/power/sparkfun/spar_449dd6/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · ATTINY84-ARDUINO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_f5e937](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_f5e937/README.md) | U4 ATTINY84-ARDUINO (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/configuration/address/sparkfun/spar_449dd6/README.md) | ADR0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/configuration/strap/sparkfun/spar_449dd6/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/programming/debug_port/sparkfun/spar_449dd6/README.md) | J9 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |
| [B19 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_449dd6](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_449dd6/README.md) | [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Control and coil returns share ground. U2 takes controls 1 and 2 to OPTO_3 and OPTO_4. U3 takes controls 3 and 4 to OPTO_1 and OPTO_2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | Qwiic bus | No-pop row. SDA/MOSI and SCL/SCK share J2, J3 and the J9 programming pads. 3.3V and ground accompany the bus. |
<!-- catalogue-blocks:end -->
