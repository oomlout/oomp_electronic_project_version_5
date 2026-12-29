# Hardware/Qwiic_Scale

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

OOMP matched **20 of 23 eligible references (87.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 69 other references. The PCB contains 68 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C8, C9, C10 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0603_330_pico_farad`](https://oom.lt/electronic_capacitor_0603_330_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP31, JP41, JP91, JP101 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_47_ohm`](https://oom.lt/electronic_resistor_0603_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| U1 | NAU7802 | SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Scale)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [load_cell](../../navigation/board_pattern/sensor/load_cell/README.md) / [example_0004](../board_pattern_sensor_load_cell/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Scale modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0348/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0085/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0156/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0263/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0298/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0307/README.md) |

[Converter](#circuit-1) | [RC filter](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Capacitor](#circuit-6) | [Signal link](#circuit-7) | [Power and data header](#circuit-8) | [Data only header](#circuit-9) | [Terminal](#circuit-10)

<a name="circuit-1"></a>
### Converter · U1 · NAU7802

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [nau7802](../../navigation/functional_block/analog/converter/nau7802/README.md) / [example_0002](../functional_block_analog_converter_nau7802/example/example_0002/README.md)<br>↳ Local bypass · C12 1.0uF · VDDA to GND<br>↳ Local bypass · C9 0.1uF · VDDA to GND | U1 NAU7802 (unmatched) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C12 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### RC filter · R9 · 47

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RC filter · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [example_0006](../functional_block_analog_rc_filter_differential/example/example_0006/README.md) | [R9 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R10 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### I²C · JST · J2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0124](../functional_block_connector_i2c_qwiic/example/example_0124/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J2 Qwiic Right Angle (unmatched) · J4 Qwiic Right Angle (unmatched) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R2 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0144](../functional_block_communication_i2c_pullups/example/example_0144/README.md) | [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP3 I2C (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0300](../functional_block_indicator_status_power/example/example_0300/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Capacitor · C11 · 330pF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1057](../functional_block_analog_capacitor/example/example_1057/README.md) | [C11 330pF](https://oom.lt/electronic_capacitor_0603_330_pico_farad) |

<a name="circuit-7"></a>
### Signal link · J1 · CAP

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Signal link · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0029](../functional_block_configuration_signal_link/example/example_0029/README.md) | J1 CAP (unmatched) |

<a name="circuit-8"></a>
### Power and data header · 2 pads · 2.54 mm · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1846](../functional_block_connector_header/example/example_1846/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J5 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1847](../functional_block_connector_header/example/example_1847/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 CONN_05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-9"></a>
### Data only header · JP2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1848](../functional_block_connector_header/example/example_1848/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Terminal · J7 · Spring Terminal

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Terminal · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0190](../functional_block_connector_terminal/example/example_0190/README.md) | [J7 Spring Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 controls the optional 330 pF bridge across B inputs. Only A uses two 47 ohm series resistors. J7 is a spring terminal.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | Scale control | SCL and SDA reach U1 and both Qwiic sockets with 3.3V and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B8) | ADC alert | INT and VDDA reach U1 directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Bridge B | B+ and B- reach U1 directly. J1 selects the C11 branch. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Bridge A | A+ and A- share J7. VDDA and GND supply excitation. |
<!-- catalogue-blocks:end -->
