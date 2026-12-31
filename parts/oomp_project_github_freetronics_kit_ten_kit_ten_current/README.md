# KitTen

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_kit_ten_kit_ten_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_kit_ten_kit_ten_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 33 eligible references (18.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2, H6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 47uF 25V | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C2 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C3 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C4 | 47uF 25V | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C5 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C6 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C7 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C8 | 22pF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C9 | 22pF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C10 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C11 | 100nF | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| D1 | 1N4001 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| H5 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| IC1 | ATMEGA328P | DIL28-3 | No supported OOMP component family could be inferred. |
| LED1 | PWR/BLUE | LED3MM | Component family was inferred, but package size was not. |
| LED2 | D13 | LED3MM | Component family was inferred, but package size was not. |
| P5V0 | M01SMD | LUXEON-PAD | No supported OOMP component family could be inferred. |
| PGND0 | M01SMD | LUXEON-PAD | No supported OOMP component family could be inferred. |
| Q1 | 2N7000 | TO92 | Component family was inferred, but package size was not. |
| R1 | 2K2 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 1K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| REG1 | 7805 | 78XXL | PCB pad count or mounting type conflicts with the inferred part. |
| REG2 | 78L33 | TO92 | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | RESET | TACTILE-PTH | No supported OOMP component family could be inferred. |
| SCK1 | DC_2_1MM | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| X1 | 16MHz HC49S | HC49U-V | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/KitTen)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18e808) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_freetronics_kit_ten_kit_ten_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0063](../board_pattern_mcu_avr/example/example_0063/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="KitTen modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1041/README.md) · [SPI](../interface_digital_spi/example/example_0449/README.md) · [UART](../interface_digital_uart/example/example_0539/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0851/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0950/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0937/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0373/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0329/README.md) |

[ATmega328P](#circuit-1) | [Expansion headers](#circuit-2) | [ICSP and serial](#circuit-3) | [Supply selection](#circuit-4) | [Power and D13](#circuit-5)

<a name="circuit-1"></a>
### ATmega328P · IC1 · ATMEGA328P

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ATmega328P · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18e808&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [avr](../../navigation/functional_block/controller/avr/README.md) / [example_0009](../functional_block_controller_avr/example/example_0009/README.md)<br>↳ Local bypass · C10 100nF · 5V to GND | IC1 ATMEGA328P (unmatched) · S1 RESET (unmatched) · R3 10K (unmatched) · C6 100nF (unmatched) · C7 100nF (unmatched) · C8 22pF (unmatched) · C9 22pF (unmatched) · C10 100nF (unmatched) · X1 16MHz HC49S (unmatched) |

<a name="circuit-2"></a>
### Expansion headers · H1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Expansion headers · H1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18e808&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [example_0015](../functional_block_connector_arduino_shield/example/example_0015/README.md)<br>H1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md)<br>H2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md)<br>H3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md)<br>H4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [H1 Digital_0_7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) · [H2 Analog](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · [H3 Digital_0_7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) · [H4 M100.1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-3"></a>
### ICSP and serial · H5 · ICSP

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ICSP and serial · H5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18e808&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [avr](../../navigation/functional_block/programming/avr/README.md) / [example_0004](../functional_block_programming_avr/example/example_0004/README.md)<br>H6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | H5 ICSP (unmatched) · [H6 USB-TTL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-4"></a>
### Supply selection · SCK1 · DC_2_1MM

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply selection · SCK1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18e808&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0146](../functional_block_power_supply_linear_regulator/example/example_0146/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | SCK1 DC_2_1MM (unmatched) · D1 1N4001 (unmatched) · C1 47uF 25V (unmatched) · C2 100nF (unmatched) · C3 100nF (unmatched) · C4 47uF 25V (unmatched) · C5 100nF (unmatched) · REG1 7805 (unmatched) · REG2 78L33 (unmatched) · [JP1 PWR SELECT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) · C11 100nF (unmatched) · P5V0 M01SMD (unmatched) · PGND0 M01SMD (unmatched) |

<a name="circuit-5"></a>
### Power and D13 · LED1 · PWR/BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and D13 · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18e808&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [led](../../navigation/functional_block/indicator/led/README.md) / [example_0016](../functional_block_indicator_led/example/example_0016/README.md) | LED1 PWR/BLUE (unmatched) · R1 2K2 (unmatched) · LED2 D13 (unmatched) · R2 1K (unmatched) · Q1 2N7000 (unmatched) |

### Circuit diagrams

[ATmega328P](oomp_normalized/presentation/modules/B1.svg) · [Expansion headers](oomp_normalized/presentation/modules/B2.svg) · [ICSP and serial](oomp_normalized/presentation/modules/B3.svg) · [Supply selection](oomp_normalized/presentation/modules/B4.svg) · [Power and D13](oomp_normalized/presentation/modules/B5.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at a1b4b43b29](https://github.com/freetronics/KitTen/tree/a1b4b43b29c317db4e3cbd6d460b3b3d5dd29d35) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_kit_ten_kit_ten_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 6 placements, 0 missing models and 0 placements to review. 27 footprints remain unmatched.

Original design from [freetronics/KitTen](https://github.com/freetronics/KitTen). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_kit_ten_kit_ten_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_kit_ten_kit_ten_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_kit_ten_kit_ten_current/original/upstream/3-Contrib.txt) · [4-License_CC_BY-SA.txt](../../config/part_details/oomp_project_github_freetronics_kit_ten_kit_ten_current/original/upstream/4-License_CC_BY-SA.txt)

KitTen by Jonathan Oxer and Marc Alexander · © 2010–2013 Freetronics Pty Ltd. Design and adaptation under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The KiCad conversion checks the SPI clock label at IC1 pin 19 against the Eagle design.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The ATmega328P connects to shield headers, serial programming and an ICSP header. A jumper selects the 5 V source.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 129 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check JP1 before applying separate USB and barrel supplies. The pinned Eagle board and schematic place IC1.19 on D13_SCK. The converter checks the full netlist and restores a misplaced clock label in the converted copy if needed.
<!-- catalogue-blocks:end -->
