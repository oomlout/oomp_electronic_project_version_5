# Hardware/Qwiic MP3 Trigger

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **39 of 46 eligible references (84.8%)**. Those matches cover 19 distinct catalogue entries. The matcher excluded 103 other references. The PCB contains 104 footprints. The last render placed 30 component models. Check model coverage for J4, J2, J8, J5, J15, U4, J9, J10, U1, U2, J1, J7. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C7, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C6 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5, C9, C16 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J3, J11, J12 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J5, J10 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J8 | 1 | [`electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs`](https://oom.lt/electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| JP3, JP4, JP11, JP13 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP10 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R5, R7, R9, R10 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R4, R6 | 3 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13, R14 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICRO-SD | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| J7 | ISP | 2X3_TEST_POINTS | No supported OOMP component family could be inferred. |
| J9 | Poke-Home | 1X02_POKEHOME | PCB pad count or mounting type conflicts with the inferred part. |
| J15 | USB_C16PIN | USB-C-16P | Component family was inferred, but package size was not. |
| U1 | TPA2005D1 | QFN-8_PAD | No supported OOMP component family could be inferred. |
| U2 | WT2003S | SO16 | No supported OOMP component family could be inferred. |
| U4 | ATTINY84-ARDUINO | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_MP3_Trigger)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0045](../board_pattern_audio/example/example_0045/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic MP3 Trigger modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0935/README.md) · [USB data](../interface_digital_usb/example/example_0332/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0223/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0143/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0250/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0761/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0843/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0837/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0574/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0750/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0329/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Decoder](#circuit-1) | [Amplifier](#circuit-2) | [Qwiic · I²C](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Capacitor](#circuit-8) | [Rail bias](#circuit-9) | [Resistor](#circuit-10) | [Address](#circuit-11) | [Strap](#circuit-12) | [Audio](#circuit-13) | [Data only header](#circuit-14) | [Return only header](#circuit-15) | [Data only header](#circuit-16) | [Line outputs header](#circuit-17) | [Terminal](#circuit-18) | [USB](#circuit-19) | [Removable](#circuit-20) | [5V rail bypass](#circuit-21) | [Debug port](#circuit-22)

<a name="circuit-1"></a>
### Decoder · U2 · WT2003S

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Decoder · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [decoder](../../navigation/functional_block/audio/decoder/README.md) / [wt2003s](../../navigation/functional_block/audio/decoder/wt2003s/README.md) / [example_0001](../functional_block_audio_decoder_wt2003s/example/example_0001/README.md)<br>↳ Local bypass · C1 10uF · VCCIO to GND<br>↳ Local bypass · C9 1.0uF · VCCIO to GND | U2 WT2003S (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Amplifier · U1 · TPA2005D1

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [tpa2005d1](../../navigation/functional_block/audio/amplifier/tpa2005d1/README.md) / [example_0001](../functional_block_audio_amplifier_tpa2005d1/example/example_0001/README.md) | U1 TPA2005D1 (unmatched) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R11 4.7k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Qwiic · I²C · J2 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Qwiic · I²C · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0139](../functional_block_connector_i2c_qwiic/example/example_0139/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R2 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0217](../functional_block_communication_i2c_pullups/example/example_0217/README.md) | [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP9 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0300](../functional_block_indicator_status_power/example/example_0300/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Microcontroller · U4 · ATTINY84-ARDUINO

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [example_0010](../functional_block_controller_microcontroller_attiny84/example/example_0010/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 2.73 mm) | U4 ATTINY84-ARDUINO (unmatched) |
| [B26 · Local bypass for U4 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Linear regulator · U3 · AP2112-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [example_0053](../functional_block_power_supply_linear_regulator_ap2112/example/example_0053/README.md)<br>↳ Output bypass · C16 1.0uF · 3.3V to GND | [U3 AP2112-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C16 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Capacitor · 2 × 0.22uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1713](../functional_block_analog_capacitor/example/example_1713/README.md) | [C3 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B9 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1714](../functional_block_analog_capacitor/example/example_1714/README.md) | [C6 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-9"></a>
### Rail bias · 2 × 5.1k · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0932](../functional_block_analog_rail_bias/example/example_0932/README.md) | [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B11 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1999](../functional_block_analog_rail_bias/example/example_1999/README.md) | [R13 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B12 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2000](../functional_block_analog_rail_bias/example/example_2000/README.md) | [R14 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-10"></a>
### Resistor · R7 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1297](../functional_block_analog_resistor/example/example_1297/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-11"></a>
### Address · JP7 · ADR

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Address · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0200](../functional_block_configuration_address/example/example_0200/README.md) | JP7 ADR (unmatched) |

<a name="circuit-12"></a>
### Strap · JP8 · INT

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Strap · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1050](../functional_block_configuration_strap/example/example_1050/README.md) | JP8 INT (unmatched) |

<a name="circuit-13"></a>
### Audio · J8 · 3.5mm Audio

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Audio · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0051](../functional_block_connector_audio/example/example_0051/README.md) | [J8 3.5mm Audio](https://oom.lt/electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs) |

<a name="circuit-14"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Data only header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1803](../functional_block_connector_header/example/example_1803/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J10 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B18 · Data only header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2484](../functional_block_connector_header/example/example_2484/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-15"></a>
### Return only header · J11 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Return only header · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2851](../functional_block_connector_header/example/example_2851/README.md)<br>J11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [J11 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-16"></a>
### Data only header · J12 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Data only header · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2852](../functional_block_connector_header/example/example_2852/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J12 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-17"></a>
### Line outputs header · 3 pads · 2.54 mm · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Line outputs header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2853](../functional_block_connector_header/example/example_2853/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP10 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · Speaker pair header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2854](../functional_block_connector_header/example/example_2854/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP12 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-18"></a>
### Terminal · J9 · Poke-Home

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Terminal · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0244](../functional_block_connector_terminal/example/example_0244/README.md) | J9 Poke-Home (unmatched) |

<a name="circuit-19"></a>
### USB · J15 · USB_C16PIN

| Circuit and taxonomy | Components |
|---|---|
| [B24 · USB · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0373](../functional_block_connector_usb/example/example_0373/README.md) | J15 USB_C16PIN (unmatched) |

<a name="circuit-20"></a>
### Removable · J1 · MICRO-SD

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Removable · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0103](../functional_block_memory_removable/example/example_0103/README.md) | J1 MICRO-SD (unmatched) |

<a name="circuit-21"></a>
### 5V rail bypass · C4 · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · 5V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1390](../functional_block_power_supply_bypass/example/example_1390/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-22"></a>
### Debug port · J7 · ISP

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Debug port · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0056](../functional_block_programming_debug_port/example/example_0056/README.md) | J7 ISP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The ATtiny shares programming lines with SCL, SDA and TRIGGER1. U2 BUSY drives PLAYING and the amplifier enable.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 170 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Trigger bus | SCL and SDA join U4 and J2/J4. JP9 supplies the 2.2k pull-ups when bridged. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B17) | Reset | RST reaches U4, J7 and the R8 pull-up. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B18) | Interrupt | U4 INT has a 10k pull to 3.3V through JP8 if closed. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B19) | Trigger returns | Four ground contacts beside the trigger inputs. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B20) | Audio triggers | TRIGGER1 to TRIGGER4 reach U4. TRIGGER1 shares the ISP MISO pin. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Line outputs | C3 and C6 couple VOUTL and VOUTR to AC-L and AC-R, also on J8. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B22) | Speaker pair | OUT+ and OUT- share J9 and the U1 bridge outputs. |
<!-- catalogue-blocks:end -->
