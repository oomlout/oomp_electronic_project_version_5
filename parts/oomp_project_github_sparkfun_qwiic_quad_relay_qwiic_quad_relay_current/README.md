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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [relay](../../navigation/board_pattern/drive/relay/README.md) / [example_0006](../board_pattern_drive_relay/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Quad Relay modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0282/README.md) · [SPI](../interface_digital_spi/example/example_0116/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0068/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0042/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0213/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0247/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0168/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0251/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0224/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0093/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Optocoupler](#circuit-2) | [Spdt](#circuit-3) | [I²C · JST](#circuit-4) | [Indicator](#circuit-5) | [Microcontroller](#circuit-6) | [Address](#circuit-7) | [Strap](#circuit-8) | [Barrel](#circuit-9) | [Terminal](#circuit-10) | [Debug port](#circuit-11) | [Reset bias](#circuit-12)

<a name="circuit-1"></a>
### Switching converter · U1 · LMR14010A

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [lmr14010a](../../navigation/functional_block/power_supply/switching_converter/lmr14010a/README.md) / [example_0001](../functional_block_power_supply_switching_converter_lmr14010a/example/example_0001/README.md)<br>↳ Input bypass · C1 10uF · VIN_DC_DC to GND | U1 LMR14010A (unmatched) · L1 15uH (unmatched) · D6 1A/23V/620mV (unmatched) · D3 1A/40V/500mV (unmatched) · C1 10uF (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [D12 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) · [R5 12k](https://oom.lt/electronic_resistor_0603_12000_ohm) · [R6 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

<a name="circuit-2"></a>
### Optocoupler · U2 · DUAL-OPTOISOLATOR_SOIC8

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Optocoupler · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [optocoupler](../../navigation/functional_block/interface/optocoupler/README.md) / [example_0001](../functional_block_interface_optocoupler/example/example_0001/README.md) | U2 DUAL-OPTOISOLATOR_SOIC8 (unmatched) · U3 DUAL-OPTOISOLATOR_SOIC8 (unmatched) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R14 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R16 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-3"></a>
### Spdt · 4 × RELAY-SPDT-JZC-11F

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Spdt · K1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [example_0001](../functional_block_relay_spdt/example/example_0001/README.md) | K1 RELAY-SPDT-JZC-11F (unmatched) · Q1 600mA/40V (unmatched) · D2 1A/23V/620mV (unmatched) · [R2 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Spdt · K2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [example_0002](../functional_block_relay_spdt/example/example_0002/README.md) | K2 RELAY-SPDT-JZC-11F (unmatched) · Q2 600mA/40V (unmatched) · D5 1A/23V/620mV (unmatched) · [R4 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Spdt · K3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [example_0003](../functional_block_relay_spdt/example/example_0003/README.md) | K3 RELAY-SPDT-JZC-11F (unmatched) · Q3 600mA/40V (unmatched) · D8 1A/23V/620mV (unmatched) · [R8 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D7 BLUE](https://oom.lt/electronic_led_0603_blue) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Spdt · K4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [relay](../../navigation/functional_block/relay/README.md) / [spdt](../../navigation/functional_block/relay/spdt/README.md) / [example_0004](../functional_block_relay_spdt/example/example_0004/README.md) | K4 RELAY-SPDT-JZC-11F (unmatched) · Q4 600mA/40V (unmatched) · D10 1A/23V/620mV (unmatched) · [R10 0](https://oom.lt/electronic_resistor_0603_0_ohm) · [D9 BLUE](https://oom.lt/electronic_led_0603_blue) · [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### I²C · JST · J2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I²C · JST · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0073](../functional_block_connector_i2c_qwiic/example/example_0073/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J1 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-5"></a>
### Indicator · D11 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator · D11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0206](../functional_block_indicator_status_power/example/example_0206/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Microcontroller · U4 · ATTINY84-ARDUINO

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [example_0014](../functional_block_controller_microcontroller_attiny84/example/example_0014/README.md)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND (inferred, 1.77 mm) | U4 ATTINY84-ARDUINO (unmatched) |
| [B17 · Local bypass for U4 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Address · ADR0 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Address · ADR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0177](../functional_block_configuration_address/example/example_0177/README.md) | ADR0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-8"></a>
### Strap · BYP0 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · BYP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0636](../functional_block_configuration_strap/example/example_0636/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-9"></a>
### Barrel · J4 · POWER_JACK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Barrel · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [barrel](../../navigation/functional_block/connector/power/barrel/README.md) / [example_0010](../functional_block_connector_power_barrel/example/example_0010/README.md) | J4 POWER_JACK (unmatched) |

<a name="circuit-10"></a>
### Terminal · 4 × CONN_03-SCREW-5MM

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Terminal · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0186](../functional_block_connector_terminal/example/example_0186/README.md) | J5 CONN_03-SCREW-5MM (unmatched) |
| [B14 · Terminal · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0187](../functional_block_connector_terminal/example/example_0187/README.md) | J6 CONN_03-SCREW-5MM (unmatched) |
| [B15 · Terminal · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0188](../functional_block_connector_terminal/example/example_0188/README.md) | J7 CONN_03-SCREW-5MM (unmatched) |
| [B16 · Terminal · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0189](../functional_block_connector_terminal/example/example_0189/README.md) | J8 CONN_03-SCREW-5MM (unmatched) |

<a name="circuit-11"></a>
### Debug port · J9 · AVR_SPI_PROG_3X2TESTPOINTS

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Debug port · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0025](../functional_block_programming_debug_port/example/example_0025/README.md) | J9 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |

<a name="circuit-12"></a>
### Reset bias · R17 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449dd6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0104](../functional_block_programming_reset_bias/example/example_0104/README.md) | [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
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
