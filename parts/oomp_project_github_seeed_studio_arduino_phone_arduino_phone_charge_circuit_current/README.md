# ArduinoPhone charger

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_seeed_studio_arduino_phone_arduino_phone_charge_circuit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_seeed_studio_arduino_phone_arduino_phone_charge_circuit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 36 eligible references (50.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C9, C26 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16, C17 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18 | 1 | [`electronic_capacitor_0603_33_nano_farad`](https://oom.lt/electronic_capacitor_0603_33_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C19 | 1 | [`electronic_capacitor_0603_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0603_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C20, C21, C22 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R32 | 1 | [`electronic_resistor_0603_3900_ohm`](https://oom.lt/electronic_resistor_0603_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R33, R34 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R35, R37 | 2 | [`electronic_resistor_0805_1500_ohm`](https://oom.lt/electronic_resistor_0805_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R36, R38 | 2 | [`electronic_resistor_0805_5100_ohm`](https://oom.lt/electronic_resistor_0805_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R40 | 1 | [`electronic_resistor_0603_120000_ohm`](https://oom.lt/electronic_resistor_0603_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R41 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 16V-47uF | AVX-C | Component family was inferred, but package size was not. |
| C15 | 47uF | 1210 | The exact normalized component is not present in the OOMP parts directory. |
| C23 | 16V_470uF | AVX-E | Component family was inferred, but package size was not. |
| C24 | 47uF | AVX-C | Component family was inferred, but package size was not. |
| C25 | 47uF | AVX-A | Component family was inferred, but package size was not. |
| D22 | SS54B | SMB | Component family was inferred, but package size was not. |
| D23 | red | LED-2P-2.54-3MM | Component family was inferred, but package size was not. |
| D24 | green | LED-2P-2.54-3MM | Component family was inferred, but package size was not. |
| D25 | SS54B | SMB | Component family was inferred, but package size was not. |
| J1 | USB-MINIUSB-5P-STRONG | MINI-SMD-5P | No supported OOMP component family could be inferred. |
| J3 | JACK-JST-2P-SMD-PW'2.0' | JST-SMD-2.0-90D | No supported OOMP component family could be inferred. |
| J4 | JACK-JST-2P-SMD-PW'2.0' | JST-SMD-2.0-90D | No supported OOMP component family could be inferred. |
| L1 | 10uH | 2626 | Component family was inferred, but package size was not. |
| L2 | 470R_1A | L0805 | No supported OOMP component family could be inferred. |
| Q3 | SI2305DS | SOT23 | Component family was inferred, but package size was not. |
| R39 | 0.5w_0.15R  1% | R2512 | The component value could not be normalized into an OOMP ID. |
| U5 | BQ2057WPW | TSSOP8 | No supported OOMP component family could be inferred. |
| U7 | ISL97516 | MSOP8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Seeed-Studio/ArduinoPhone)


<!-- square:start -->
## Inside the board

[board_pattern_power_battery_charger](../board_pattern_power_battery_charger/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | D24, R37 |
| [Indicator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | D23, R35 |
| [Capacitors · VCC-5V](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C16, C15 |
| [Capacitors · OUTPUT](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C17, C20, C1 |
| [Capacitors · V_LIPO](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C26, C25 |
| [Capacitors · VCC-9V](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C9, C24 |
| [Capacitors · OUTPUT2](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C21, C22, C23 |
| [Capacitor](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C18 |
| [Capacitor](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C19 |
| [Diode](oomp_normalized/presentation/modules/B10.svg) | [functional_block_analog_diode](../functional_block_analog_diode/README.md) | D22 |
| [Diode](oomp_normalized/presentation/modules/B11.svg) | [functional_block_analog_diode](../functional_block_analog_diode/README.md) | D25 |
| [Rail bias](oomp_normalized/presentation/modules/B12.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R34 |
| [Rail bias](oomp_normalized/presentation/modules/B13.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R41 |
| [Rail bias](oomp_normalized/presentation/modules/B14.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R36 |
| [Resistor](oomp_normalized/presentation/modules/B15.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R39 |
| [Resistor](oomp_normalized/presentation/modules/B16.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R40 |
| [Resistor](oomp_normalized/presentation/modules/B17.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R33 |
| [Resistor](oomp_normalized/presentation/modules/B18.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R32 |
| [Resistor](oomp_normalized/presentation/modules/B19.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R38 |
| [Transistor](oomp_normalized/presentation/modules/B20.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) | Q3 |
| [Contact](oomp_normalized/presentation/modules/B21.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J3 |
| [Contact](oomp_normalized/presentation/modules/B22.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J4 |
| [Usb](oomp_normalized/presentation/modules/B23.svg) | [functional_block_connector_usb](../functional_block_connector_usb/README.md) | J1 |
| [Inductor](oomp_normalized/presentation/modules/B24.svg) | [functional_block_power_supply_inductor](../functional_block_power_supply_inductor/README.md) | L1 |
| [Inductor](oomp_normalized/presentation/modules/B25.svg) | [functional_block_power_supply_inductor](../functional_block_power_supply_inductor/README.md) | L2 |
| [Device](oomp_normalized/presentation/modules/B26.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U5 |
| [Device](oomp_normalized/presentation/modules/B27.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U7 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

[Source at 783f45cf09](https://github.com/Seeed-Studio/ArduinoPhone/tree/783f45cf09461840eb0728144bf98124aa40df36) · [Source manifest](../../config/part_details/oomp_project_github_seeed_studio_arduino_phone_arduino_phone_charge_circuit_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 18 placements, 0 missing models and 0 placements to review. 18 footprints remain unmatched.

Original design from [Seeed-Studio/ArduinoPhone](https://github.com/Seeed-Studio/ArduinoPhone). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-License.txt](../../config/part_details/oomp_project_github_seeed_studio_arduino_phone_arduino_phone_charge_circuit_current/original/upstream/1-License.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ISL97516. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
