# PEBBL3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_pebbl3_pebbl3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_pebbl3_pebbl3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 30 eligible references (50.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED10 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R7, R8, R9 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF 6.3V A TANT | EIA3216 | Polarized EIA-3216 requires a compatible polarized capacitor with a verified voltage rating. |
| C3 | 10uF 6.3V A TANT | EIA3216 | Polarized EIA-3216 requires a compatible polarized capacitor with a verified voltage rating. |
| IC1 | ESPWROOM32 | ESPWROOM32 | No supported OOMP component family could be inferred. |
| IC2 | LTC4054 | SOT23-5 | No supported OOMP component family could be inferred. |
| S1 | RESET | TACT-VERT-1TAB | No supported OOMP component family could be inferred. |
| S3 | MOMENTARY-SWITCH-SPST-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S4 | MOMENTARY-SWITCH-SPST-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S5 | MOMENTARY-SWITCH-SPST-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S6 | MOMENTARY-SWITCH-SPST-SMD-5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S7 | 2P-JST-PTH | JST-2MM-TH-RA | No supported OOMP component family could be inferred. |
| U1 | MPU-9250 | QFN24_PAD | No supported OOMP component family could be inferred. |
| U$1 | USB-C | USB-C-U52A | Component family was inferred, but package size was not. |
| U$2 | AP2112KSOT25 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$3 | CP2104 | QFN-24 | No supported OOMP component family could be inferred. |
| U$6 | M06X2RA | 2X6-SHROUDED-RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/PEBBL3)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_esp32](../board_pattern_mcu_esp32/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [ESP-WROOM-32](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_esp32](../functional_block_controller_esp32/README.md) | IC1, R1, R2, S1 |
| [Expansion and I2C](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | U$6, JP2 |
| [3.3 V regulator](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_linear_regulator](../functional_block_power_supply_linear_regulator/README.md) | U$2, C1, C3, LED10, R5 |
| [Battery connection](oomp_normalized/presentation/modules/B4.svg) | [functional_block_power_supply_battery_charger](../functional_block_power_supply_battery_charger/README.md) | IC2, C2, R3, R4, R6, S7, LED1 |
| [Serial positions](oomp_normalized/presentation/modules/B5.svg) | [functional_block_communication_usb_uart](../functional_block_communication_usb_uart/README.md) | U$3, U$1 |
| [Motion circuit](oomp_normalized/presentation/modules/B6.svg) | [functional_block_sensor_motion](../functional_block_sensor_motion/README.md) | U1, R7, R8, R9, C4, C5 |
| [Switch positions](oomp_normalized/presentation/modules/B7.svg) | [functional_block_input_button](../functional_block_input_button/README.md) | S3, S4, S5, S6 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 4b1b677861](https://github.com/freetronics/PEBBL3/tree/4b1b677861d32fc5099f2099243c0482623458f0) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_pebbl3_pebbl3_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 15 placements, 0 missing models and 0 placements to review. 15 footprints remain unmatched.

Original design from [freetronics/PEBBL3](https://github.com/freetronics/PEBBL3). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_pebbl3_pebbl3_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_pebbl3_pebbl3_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_pebbl3_pebbl3_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_pebbl3_pebbl3_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An ESP32 and expansion header sit alongside separately labelled battery, serial and motion circuits.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 182 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Multiple signal groups appear isolated, including the CP2104 data interface and four switches. Verify the design revision before interpreting this as a working circuit.
<!-- catalogue-blocks:end -->
