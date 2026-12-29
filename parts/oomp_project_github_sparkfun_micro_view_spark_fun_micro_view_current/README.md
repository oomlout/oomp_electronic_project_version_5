# Hardware/MicroView/SparkFun_MicroView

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

OOMP matched **15 of 21 eligible references (71.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C7, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | OLED_SCREEN | OLED-SCREEN | Component family was inferred, but package size was not. |
| J2 | MICROVIEW-16 | MV-DIP16 | No supported OOMP component family could be inferred. |
| OLED1 | OLED0.66 | OLED-0.66-64X48 | Component family was inferred, but package size was not. |
| U2 | SPX3819M5-L-5-0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| Y2 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroView)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [oled](../../navigation/board_pattern/display/oled/README.md) / [example_0011](../board_pattern_display_oled/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Micro View modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0192/README.md) · [UART](../interface_digital_uart/example/example_0228/README.md) |
| [Component role](../component_role/README.md) | [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0257/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0337/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0156/README.md) |

**Still to verify** · U2 SPX3819M5-L-5-0 value differs from the MIC5219 symbol. Confirm variant.

[Panel](#circuit-1) | [Microcontroller](#circuit-2) | [Linear regulator](#circuit-3) | [Linear regulator](#circuit-4) | [Reference filter](#circuit-5) | [Resonator](#circuit-6) | [Microview](#circuit-7) | [5V rail bypass](#circuit-8) | [Reset bias](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### Panel · OLED1 · OLED0.66

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · OLED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0025](../functional_block_display_panel_oled/example/example_0025/README.md) | OLED1 OLED0.66 (unmatched) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C10 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [R2 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Microcontroller · U3 · ATMEGA328P

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0026](../functional_block_controller_microcontroller_atmega328/example/example_0026/README.md) | U3 ATMEGA328P (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U2 · SPX3819M5-L-5-0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0080](../functional_block_power_supply_linear_regulator/example/example_0080/README.md)<br>↳ Output bypass · C4 1.0uF · 5V to GND<br>↳ Output bypass · C7 0.1uF · 5V to GND | U2 SPX3819M5-L-5-0 (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U1 · MIC5205 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0009](../functional_block_power_supply_linear_regulator_mic5205/example/example_0009/README.md)<br>↳ Output bypass · C2 1.0uF · 3.3V to GND<br>↳ Output bypass · C3 0.1uF · 3.3V to GND | [U1 MIC5205 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Reference filter · C8 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Reference filter · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0016](../functional_block_analog_reference_filter/example/example_0016/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Resonator · Y2 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resonator · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0030](../functional_block_clock_resonator/example/example_0030/README.md) | Y2 16MHz (unmatched) |

<a name="circuit-7"></a>
### Microview · J2 · MICROVIEW-16

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microview · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microview](../../navigation/functional_block/connector/microview/README.md) / [example_0001](../functional_block_connector_microview/example/example_0001/README.md) | J2 MICROVIEW-16 (unmatched) |

<a name="circuit-8"></a>
### 5V rail bypass · C1 · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · 5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1131](../functional_block_power_supply_bypass/example/example_1131/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-9"></a>
### Reset bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0119](../functional_block_programming_reset_bias/example/example_0119/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Test contacts · 3 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0755](../functional_block_test_contact/example/example_0755/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B11 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0756](../functional_block_test_contact/example/example_0756/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B12 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0757](../functional_block_test_contact/example/example_0757/README.md) | TP3 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 takes analog, serial, GPIO and MCU reset. TP1 to TP3 expose SPI. D7 is OLED reset while D4 controls panel power. D11 and D13 have series resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 120 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U2 SPX3819M5-L-5-0 value differs from the MIC5219 symbol. Confirm variant.
<!-- catalogue-blocks:end -->
