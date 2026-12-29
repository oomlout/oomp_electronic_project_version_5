# Hardware/Pioneer_Kit_Shield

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

OOMP matched **25 of 33 eligible references (75.8%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP4, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_180000_ohm`](https://oom.lt/electronic_resistor_0603_180000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_820000_ohm`](https://oom.lt/electronic_resistor_0603_820000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U4 | 1 | [`electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur`](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U5 | 1 | [`electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt`](https://oom.lt/electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3A/40V/500mV | SMA-DIODE | Component family was inferred, but package size was not. |
| J1 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| JP8 | XBEESMD | XBEE-SMD | No supported OOMP component family could be inferred. |
| L1 | 1uH | INDUCTOR-SRP4020 | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-2-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | USD-SOCKETNEW | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pioneer_IoT_Kit_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/functional_blocks.html)

Pattern awaiting review · [board_pattern](../../navigation/board_pattern/README.md) / [example_0004](../board_pattern/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pioneer Kit Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0056/README.md) · [SPI](../interface_digital_spi/example/example_0018/README.md) · [UART](../interface_digital_uart/example/example_0025/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0002/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0002/README.md) · [Qwiic](../connector_standard_i2c_qwiic/example/example_0014/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0027/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0035/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0041/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0041/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0036/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pca9306](#circuit-1) | [Switching converter](#circuit-2) | [Qwiic · I²C](#circuit-3) | [Indicator](#circuit-4) | [Activity](#circuit-5) | [Diode](#circuit-6) | [Arduino shield](#circuit-7) | [Data only header](#circuit-8) | [GPIO header](#circuit-9) | [Power and data header](#circuit-10) | [USB](#circuit-11) | [UART header](#circuit-12) | [Switch](#circuit-13) | [74hc4050](#circuit-14) | [Removable](#circuit-15) | [3.3V rail bypass](#circuit-16) | [Test contacts](#circuit-17)

<a name="circuit-1"></a>
### Pca9306 · U4 · PCA9306

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pca9306 · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [example_0001](../functional_block_level_translation_integrated_pca9306/example/example_0001/README.md) | [U4 PCA9306](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) · JP9 JUMPER-SMT_3_1-NC_PASTE_SILK (unmatched) |

<a name="circuit-2"></a>
### Switching converter · U5 · TPS62065

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switching converter · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62065](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/README.md) / [example_0001](../functional_block_power_supply_switching_converter_buck_tps62065/example/example_0001/README.md) | [U5 TPS62065](https://oom.lt/electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt) · L1 1uH (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C7 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [R8 180k](https://oom.lt/electronic_resistor_0603_180000_ohm) · [R9 820k](https://oom.lt/electronic_resistor_0603_820000_ohm) |

<a name="circuit-3"></a>
### Qwiic · I²C · J2 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Qwiic · I²C · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0017](../functional_block_connector_i2c_qwiic/example/example_0017/README.md) | [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-4"></a>
### Indicator · LED1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0311](../functional_block_indicator_status_power/example/example_0311/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Activity · LED2 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0370](../functional_block_indicator_activity/example/example_0370/README.md) | [LED2 RED](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Diode · D1 · 3A/40V/500mV

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0342](../functional_block_analog_diode/example/example_0342/README.md) | D1 3A/40V/500mV (unmatched) |

<a name="circuit-7"></a>
### Arduino shield · U2 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Arduino shield · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0030](../functional_block_connector_arduino/example/example_0030/README.md)<br>U2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U2 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK (unmatched) |

<a name="circuit-8"></a>
### Data only header · JP6 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1933](../functional_block_connector_header/example/example_1933/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP6 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-9"></a>
### GPIO header · 8 pads · 2.54 mm · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2743](../functional_block_connector_header/example/example_2743/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B11 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1391](../functional_block_connector_header/example/example_1391/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-10"></a>
### Power and data header · JP7 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2222](../functional_block_connector_header/example/example_2222/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP7 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-11"></a>
### USB · J1 · AMP FCI 10103594-0001LF

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0191](../functional_block_connector_usb/example/example_0191/README.md) | J1 AMP FCI 10103594-0001LF (unmatched) |

<a name="circuit-12"></a>
### UART header · JP8 · 20 pads

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [xbee](../../navigation/functional_block/connector/xbee/README.md) / [example_0001](../functional_block_connector_xbee/example/example_0001/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) | JP8 XBEESMD (unmatched) |

<a name="circuit-13"></a>
### Switch · 2 × MOMENTARY-SWITCH-SPST-2-SMD-5.2MM

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0452](../functional_block_input_switch/example/example_0452/README.md) | S1 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM (unmatched) |
| [B15 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0453](../functional_block_input_switch/example/example_0453/README.md) | S2 MOMENTARY-SWITCH-SPST-2-SMD-5.2MM (unmatched) |

<a name="circuit-14"></a>
### 74hc4050 · U3 · 74HC4050

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 74hc4050 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0034](../functional_block_level_translation_integrated_74hc4050/example/example_0034/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.62 mm) | [U3 74HC4050](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) |
| [B19 · Local bypass for U3 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1321](../functional_block_power_supply_bypass/example/example_1321/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-15"></a>
### Removable · U1 · USD-SOCKETNEW

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Removable · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0061](../functional_block_memory_removable/example/example_0061/README.md) | U1 USD-SOCKETNEW (unmatched) |

<a name="circuit-16"></a>
### 3.3V rail bypass · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1321](../functional_block_power_supply_bypass/example/example_1321/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B20 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1321](../functional_block_power_supply_bypass/example/example_1321/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-17"></a>
### Test contacts · 3 × TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0544](../functional_block_test_contact/example/example_0544/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B22 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0545](../functional_block_test_contact/example/example_0545/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B23 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0cf8dd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0546](../functional_block_test_contact/example/example_0546/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers card select, data in, clock and XBee TX_LV. MISO and RX return directly. JP9 selects host-side I2C bias. J1 powers the U5 stage without data.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 199 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino shield | U2 connects host SPI to U1 via U3, UART to JP8 and I2C via U4 to J2. Analog, GPIO, reset and supplies reach JP4-7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | Analog row | A0 through A5 pass directly to U2. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Digital and UART | D2-7 and RX/TX meet U2. S1 grounds D7. TX reaches JP8 via U3. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B10) | Host power | U2 VIN, IOREF, 5V, 3.3V, reset and returns plus an NC label. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | SPI and I2C | U2 card lines include CS, CD, MOSI, MISO and SCK. SCL/SDA reach U4. Also exposes AREF, ground and D9 at S2. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | XBee socket rows | DIN takes TX_LV from U3. DOUT reaches host RX. DIO5 drives LED2 and U5 supplies VCC. |
<!-- catalogue-blocks:end -->
