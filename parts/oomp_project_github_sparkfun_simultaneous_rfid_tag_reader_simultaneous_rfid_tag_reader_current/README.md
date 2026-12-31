# Hardware/Simultaneous_RFID_Tag_Reader

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 28 eligible references (67.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 40 footprints. The last render placed 9 component models. Check model coverage for J3, SG1, S1, JP2, D2, U3, U4, SJ2, C7, E1, J4, J6, L1, U2, B1. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C12 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f`](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J5, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | unmatched |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4, STANDOFF7, STANDOFF8 | 6 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| U2 | 1 | [`electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d`](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | ARDUINO_UNO_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| C7 | 0.0 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| E1 | Trace Antenna | 915MHZ_ANTENNA_TRIMBLE | No supported OOMP component family could be inferred. |
| J3 | JST | JST-2-PTH | Component family was inferred, but package size was not. |
| J6 | Screw Terminal | SCREWTERMINAL-3.5MM-2 | Component family was inferred, but package size was not. |
| L1 | 3.9nH | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| SG1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| U3 | ESD Diode | SOT-23-6 | No supported OOMP component family could be inferred. |
| U4 | Nano | NANO_MODULE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Simultaneous_RFID_Tag_Reader)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_simultaneous_rfid_tag_reader_simultaneous_rfid_tag_reader_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [rfid_reader](../../navigation/board_pattern/radio/rfid_reader/README.md) / [example_0003](../board_pattern_radio_rfid_reader/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Simultaneous RFID Tag Reader modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0399/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0020/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0631/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0709/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0704/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Radio](#circuit-1) | [Radio](#circuit-2) | [Indicator](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Buzzer](#circuit-6) | [Rfid](#circuit-7) | [Strap](#circuit-8) | [Arduino shield](#circuit-9) | [Coaxial](#circuit-10) | [GPIO header](#circuit-11) | [UART header](#circuit-12) | [Header](#circuit-13) | [Terminal](#circuit-14) | [Switch](#circuit-15) | [Txb0104](#circuit-16) | [VCC rail bypass](#circuit-17) | [Transient suppression](#circuit-18) | [Test contacts](#circuit-19)

<a name="circuit-1"></a>
### Radio · E1 · Trace Antenna

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Radio · E1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [example_0015](../functional_block_communication_radio_antenna/example/example_0015/README.md) | E1 Trace Antenna (unmatched) · L1 3.9nH (unmatched) · JP2 SJ1 (unmatched) · C3 DNP (unmatched) |

<a name="circuit-2"></a>
### Radio · SJ2 · JUMPER-SMT_2_NO_NO-SILK

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Radio · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [feed](../../navigation/functional_block/communication/radio/feed/README.md) / [example_0001](../functional_block_communication_radio_feed/example/example_0001/README.md) | SJ2 JUMPER-SMT_2_NO_NO-SILK (unmatched) · C7 0.0 (unmatched) · C4 DNP (unmatched) |

<a name="circuit-3"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0300](../functional_block_indicator_status_power/example/example_0300/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Diode · D2 · B340A

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0534](../functional_block_analog_diode/example/example_0534/README.md) | [D2 B340A](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |

<a name="circuit-5"></a>
### Rail bias · R3 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1809](../functional_block_analog_rail_bias/example/example_1809/README.md) | [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Buzzer · SG1 · Buzzer

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Buzzer · SG1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0021](../functional_block_audio_buzzer/example/example_0021/README.md) | SG1 Buzzer (unmatched) |

<a name="circuit-7"></a>
### Rfid · U4 · Nano

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rfid · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [nano](../../navigation/functional_block/communication/rfid/nano/README.md) / [example_0001](../functional_block_communication_rfid_nano/example/example_0001/README.md) | U4 Nano (unmatched) |

<a name="circuit-8"></a>
### Strap · JP1 · JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0931](../functional_block_configuration_strap/example/example_0931/README.md) | JP1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-9"></a>
### Arduino shield · B1 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Arduino shield · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0055](../functional_block_connector_arduino/example/example_0055/README.md)<br>B1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | B1 ARDUINO_UNO_SHIELD (unmatched) |

<a name="circuit-10"></a>
### Coaxial · J4 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Coaxial · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0019](../functional_block_connector_coaxial/example/example_0019/README.md) | [J4 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-11"></a>
### GPIO header · 2 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2615](../functional_block_connector_header/example/example_2615/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J5 Extra](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B13 · GPIO header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2617](../functional_block_connector_header/example/example_2617/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J7 GPIOs](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-12"></a>
### UART header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · UART header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2616](../functional_block_connector_header/example/example_2616/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J2 FTDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-13"></a>
### Header · J3 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2618](../functional_block_connector_header/example/example_2618/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [2_mm](../../navigation/functional_block/connector/unclassified/jst/2_mm/README.md) | J3 JST (unmatched) |

<a name="circuit-14"></a>
### Terminal · J6 · Screw Terminal

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Terminal · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0229](../functional_block_connector_terminal/example/example_0229/README.md) | J6 Screw Terminal (unmatched) |

<a name="circuit-15"></a>
### Switch · S1 · Serial Select

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0670](../functional_block_input_switch/example/example_0670/README.md) | [S1 Serial Select](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-16"></a>
### Txb0104 · U2 · TXB0104

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Txb0104 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [example_0008](../functional_block_level_translation_integrated_txb0104/example/example_0008/README.md)<br>↳ Local bypass · C9 0.1uF · 3.3V to GND (inferred, 3.20 mm) | [U2 TXB0104](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) |
| [B19 · Local bypass for U2 (inferred) · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-17"></a>
### VCC rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · VCC rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1213](../functional_block_power_supply_bypass/example/example_1213/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B20 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1300](../functional_block_power_supply_bypass/example/example_1300/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-18"></a>
### Transient suppression · U3 · ESD Diode

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Transient suppression · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0090](../functional_block_protection_transient_suppression/example/example_0090/README.md) | U3 ESD Diode (unmatched) |

<a name="circuit-19"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0e8d2&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1117](../functional_block_test_contact/example/example_1117/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1 chooses serial paths. U2 translates RXI and TXO for U4. JP2 and SJ2 provide distinct ANT3 options. C7 value 0.0 needs assembly verification.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 152 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
