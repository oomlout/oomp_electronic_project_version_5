# Pro Micro-ATX/Micro-ATX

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

OOMP matched **18 of 37 eligible references (48.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C6, C7 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7, J8, J10, J11, J12, J14, J15, J17 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |
| J1 | CONN_01X05 | Connectors:1X05 | Component family was inferred, but package size was not. |
| J2 | ATX24RH | Connectors:ATX24_RIGHT_ANGLE | No supported OOMP component family could be inferred. |
| J3 | CONN_02X03 | Connectors:2X3-NS | Component family was inferred, but package size was not. |
| J4 | CONN_02X04 | Connectors:2X4 | Component family was inferred, but package size was not. |
| J5 | CONN_02X03 | Connectors:2X3-NS | Component family was inferred, but package size was not. |
| J6 | CONN_02X03 | Connectors:2X3-NS | Component family was inferred, but package size was not. |
| J9 | USB_B_PTH | Connectors:USB-B-PTH | No supported OOMP component family could be inferred. |
| M1 | ATMEGA32U4TQFP-44 | IC:TQFP44 | No supported OOMP component family could be inferred. |
| REF** | MountingHole_3.7mm | Mounting_Holes:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| U1 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U2 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U3 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U4 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U5 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U6 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U7 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| U8 | EEPROM-I2CEIAJ | SO08-EIAJ | No supported OOMP component family could be inferred. |
| Y1 | CRYSTAL-16MHZSMD-5X3.2 | Clocks:CRYSTAL-SMD-5X3.2-4PAD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/StupidArduinos)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0031](../board_pattern_unclassified_pcb_only/example/example_0031/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro ATX modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0380/README.md) · [USB data](../interface_digital_usb/example/example_0312/README.md) · [In-system programming](../interface_programming_isp/example/example_0034/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0028/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0028/README.md) · [AVR ISP](../connector_standard_programming_avr_isp/example/example_0034/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0312/README.md) |

**Still to verify** · Recover provenance-backed library definitions for the missing symbols before export.

[Device](#circuit-1) | [Capacitor](#circuit-2) | [Header](#circuit-3) | [SPI header](#circuit-4) | [GPIO header](#circuit-5) | [Contact](#circuit-6) | [Power and data header](#circuit-7) | [USB header](#circuit-8) | [ISP header](#circuit-9) | [USB](#circuit-10) | [Microcontroller](#circuit-11) | [Resistor](#circuit-12) | [Reset bias](#circuit-13) | [Rail bias](#circuit-14) | [Eeprom](#circuit-15) | [Crystal](#circuit-16)

<a name="circuit-1"></a>
### Device · B1 · ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Device · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0177](../functional_block_unresolved_device/example/example_0177/README.md)<br>B1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | B1 ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK (unmatched) |

<a name="circuit-2"></a>
### Capacitor · 2 × 22PF-0603-50V-5% · 2 × 1.0UF-0603-16V-10% + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1672](../functional_block_analog_capacitor/example/example_1672/README.md) | [C10 22PF-0603-50V-5%](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B3 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1673](../functional_block_analog_capacitor/example/example_1673/README.md) | [C6 1.0UF-0603-16V-10%](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B4 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1674](../functional_block_analog_capacitor/example/example_1674/README.md) | [C7 1.0UF-0603-16V-10%](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1675](../functional_block_analog_capacitor/example/example_1675/README.md) | [C8 0.1UF-0603-100V-10%](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1676](../functional_block_analog_capacitor/example/example_1676/README.md) | [C9 22PF-0603-50V-5%](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-3"></a>
### Header · J1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2778](../functional_block_connector_header/example/example_2778/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J1 CONN_01X05 (unmatched) |

<a name="circuit-4"></a>
### SPI header · 4 × 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · SPI header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2789](../functional_block_connector_header/example/example_2789/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J10 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B9 · SPI header · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2790](../functional_block_connector_header/example/example_2790/README.md)<br>J11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J11 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B12 · SPI header · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2781](../functional_block_connector_header/example/example_2781/README.md)<br>J15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J15 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B13 · SPI header · J17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2782](../functional_block_connector_header/example/example_2782/README.md)<br>J17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J17 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-5"></a>
### GPIO header · 4 × 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · GPIO header · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2779](../functional_block_connector_header/example/example_2779/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J12 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B11 · GPIO header · J14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2780](../functional_block_connector_header/example/example_2780/README.md)<br>J14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J14 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B19 · GPIO header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2787](../functional_block_connector_header/example/example_2787/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J7 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B20 · GPIO header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2788](../functional_block_connector_header/example/example_2788/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J8 CONN_14NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-6"></a>
### Contact · J2 · ATX24RH

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0426](../functional_block_connector_contact/example/example_0426/README.md) | J2 ATX24RH (unmatched) |

<a name="circuit-7"></a>
### Power and data header · J3 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Power and data header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2783](../functional_block_connector_header/example/example_2783/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | J3 CONN_02X03 (unmatched) |

<a name="circuit-8"></a>
### USB header · J4 · 2 × 4 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · USB header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2784](../functional_block_connector_header/example/example_2784/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [header](../../navigation/functional_block/connector/usb/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/usb/header/2_54_mm/dual_row/README.md) | J4 CONN_02X04 (unmatched) |

<a name="circuit-9"></a>
### ISP header · 2 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · ISP header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2785](../functional_block_connector_header/example/example_2785/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J5 CONN_02X03 (unmatched) |
| [B18 · ISP header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2786](../functional_block_connector_header/example/example_2786/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J6 CONN_02X03 (unmatched) |

<a name="circuit-10"></a>
### USB · J9 · USB_B_PTH

| Circuit and taxonomy | Components |
|---|---|
| [B21 · USB · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0365](../functional_block_connector_usb/example/example_0365/README.md) | J9 USB_B_PTH (unmatched) |

<a name="circuit-11"></a>
### Microcontroller · M1 · ATMEGA32U4TQFP-44

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Microcontroller · M1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [example_0005](../functional_block_controller_microcontroller/example/example_0005/README.md) | M1 ATMEGA32U4TQFP-44 (unmatched) |

<a name="circuit-12"></a>
### Resistor · 2 × 22OHM

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1258](../functional_block_analog_resistor/example/example_1258/README.md) | [R1 22OHM](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B24 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1259](../functional_block_analog_resistor/example/example_1259/README.md) | [R2 22OHM](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-13"></a>
### Reset bias · R3 · 10KOHM-0603-1_10W-1%

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0165](../functional_block_programming_reset_bias/example/example_0165/README.md) | [R3 10KOHM-0603-1_10W-1%](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-14"></a>
### Rail bias · 2 × 4.7KOHM

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1955](../functional_block_analog_rail_bias/example/example_1955/README.md) | [R4 4.7KOHM](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B27 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1956](../functional_block_analog_rail_bias/example/example_1956/README.md) | [R5 4.7KOHM](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-15"></a>
### Eeprom · 8 × EEPROM-I2CEIAJ

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0014](../functional_block_memory_eeprom/example/example_0014/README.md) | U1 EEPROM-I2CEIAJ (unmatched) |
| [B29 · Eeprom · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0015](../functional_block_memory_eeprom/example/example_0015/README.md) | U2 EEPROM-I2CEIAJ (unmatched) |
| [B30 · Eeprom · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0016](../functional_block_memory_eeprom/example/example_0016/README.md) | U3 EEPROM-I2CEIAJ (unmatched) |
| [B31 · Eeprom · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0017](../functional_block_memory_eeprom/example/example_0017/README.md) | U4 EEPROM-I2CEIAJ (unmatched) |
| [B32 · Eeprom · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0018](../functional_block_memory_eeprom/example/example_0018/README.md) | U5 EEPROM-I2CEIAJ (unmatched) |
| [B33 · Eeprom · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0019](../functional_block_memory_eeprom/example/example_0019/README.md) | U6 EEPROM-I2CEIAJ (unmatched) |
| [B34 · Eeprom · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0020](../functional_block_memory_eeprom/example/example_0020/README.md) | U7 EEPROM-I2CEIAJ (unmatched) |
| [B35 · Eeprom · U8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0021](../functional_block_memory_eeprom/example/example_0021/README.md) | U8 EEPROM-I2CEIAJ (unmatched) |

<a name="circuit-16"></a>
### Crystal · Y1 · CRYSTAL-16MHZSMD-5X3.2

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9253&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0183](../functional_block_clock_crystal/example/example_0183/README.md) | Y1 CRYSTAL-16MHZSMD-5X3.2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Micro-ATX lacks the legacy library cache. J13 and J16 are schematic-only references.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 334 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->
