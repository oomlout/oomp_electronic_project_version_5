# menta

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **10 of 31 eligible references (32.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 60 footprints. The last render placed 6 component models. Check model coverage for IC3, S1, C6, R1, D2, JP3, U$2, C1, C3, D3, IC1, R3, IC2, C2, J1, R2, D1, C7, C5, C4. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP2, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR_SEL0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 10uF/25V | E2,5-6 | Component family was inferred, but package size was not. |
| C4 | 100/6VuF | E2,5-6 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C6 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C7 | 100/6VuF | E2,5-6 | Component family was inferred, but package size was not. |
| D1 | 1N4001 | DO41-10 | Component family was inferred, but package size was not. |
| D2 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| D3 | Green | LED3MM | Component family was inferred, but package size was not. |
| IC1 | ATMEGA168P | DIL28_3 | No supported OOMP component family could be inferred. |
| IC2 | MCP1700INLINE | TO92-INLINE | No supported OOMP component family could be inferred. |
| IC3 | 78T05 | TO220H | No supported OOMP component family could be inferred. |
| J1 | 2.1MMJACK | PJ-102A | No supported OOMP component family could be inferred. |
| JP3 | PINHD-2X3 | 2X03 | No supported OOMP component family could be inferred. |
| R1 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | RESET | B3F-10XX | No supported OOMP component family could be inferred. |
| U$2 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |
| X1 | 16.00MHz | CERM_OSC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **799 DRC violations** (543 errors and 256 warnings) and **21 unconnected items**. 20 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Menta-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0044](../board_pattern_mcu_avr/example/example_0044/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Menta modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0294/README.md) · [UART](../interface_digital_uart/example/example_0354/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0545/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0607/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0405/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0535/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0239/README.md) |

**Still to verify** · Review the 107 copper-only groups in the prototype area before whole-board reuse.

[Reset](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Linear regulator](#circuit-6) | [Diode](#circuit-7) | [Resonator](#circuit-8) | [Arduino shield](#circuit-9) | [Data only header](#circuit-10) | [Power and data header](#circuit-11) | [SPI header](#circuit-12) | [UART header](#circuit-13) | [Power](#circuit-14) | [+9V rail bypass](#circuit-15) | [+3V3 rail bypass](#circuit-16) | [N$5 rail bypass](#circuit-17) | [Rail selector](#circuit-18) | [Isp](#circuit-19)

<a name="circuit-1"></a>
### Reset · S1 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0064](../functional_block_programming_reset/example/example_0064/README.md) | S1 RESET (unmatched) · R1 10K (unmatched) · C6 0.1uF (unmatched) |

<a name="circuit-2"></a>
### Activity · D3 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0237](../functional_block_indicator_activity/example/example_0237/README.md) | D3 Green (unmatched) · R3 1.0 K (unmatched) |

<a name="circuit-3"></a>
### Indicator · D2 · LED3MM

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0087](../functional_block_indicator_status_power/example/example_0087/README.md) | D2 LED3MM (unmatched) · R2 1.0 K (unmatched) |

<a name="circuit-4"></a>
### Microcontroller · IC1 · ATMEGA168P

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [example_0004](../functional_block_controller_microcontroller_atmega168/example/example_0004/README.md) | IC1 ATMEGA168P (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · IC3 · 7805T

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [7805](../../navigation/functional_block/power_supply/linear_regulator/7805/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_7805/example/example_0001/README.md) | IC3 7805T (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · IC2 · MCP1700INLINE

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mcp1700](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_mcp1700/example/example_0002/README.md)<br>↳ Output bypass · C7 100/6VuF · +3V3 to GND | IC2 MCP1700INLINE (unmatched) · C7 100/6VuF (unmatched) |

<a name="circuit-7"></a>
### Diode · D1 · 1N4001

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0213](../functional_block_analog_diode/example/example_0213/README.md) | D1 1N4001 (unmatched) |

<a name="circuit-8"></a>
### Resonator · X1 · 16.00MHz

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resonator · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0011](../functional_block_clock_resonator/example/example_0011/README.md) | X1 16.00MHz (unmatched) |

<a name="circuit-9"></a>
### Arduino shield · U$2 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Arduino shield · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0020](../functional_block_connector_arduino/example/example_0020/README.md)<br>U$2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$2 ARDUINO-NOHOLE (unmatched) |

<a name="circuit-10"></a>
### Data only header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0831](../functional_block_connector_header/example/example_0831/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### Power and data header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0832](../functional_block_connector_header/example/example_0832/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### SPI header · JP4 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0833](../functional_block_connector_header/example/example_0833/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP4 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-13"></a>
### UART header · 8 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0834](../functional_block_connector_header/example/example_0834/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP5 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B15 · UART header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0004](../functional_block_connector_uart/example/example_0004/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP7 PINHD-1X6CLEAN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-14"></a>
### Power · J1 · 2.1MMJACK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0009](../functional_block_connector_power/example/example_0009/README.md) | J1 2.1MMJACK (unmatched) |

<a name="circuit-15"></a>
### +9V rail bypass · 0.1uF · 10uF/25V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · +9V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0606](../functional_block_power_supply_bypass/example/example_0606/README.md) | C1 0.1uF (unmatched) |
| [B20 · +9V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0610](../functional_block_power_supply_bypass/example/example_0610/README.md) | C3 10uF/25V (unmatched) |

<a name="circuit-16"></a>
### +3V3 rail bypass · C2 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · +3V3 rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0607](../functional_block_power_supply_bypass/example/example_0607/README.md) | C2 0.1uF (unmatched) |

<a name="circuit-17"></a>
### N$5 rail bypass · 0.1uF · 100/6VuF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · N$5 rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0608](../functional_block_power_supply_bypass/example/example_0608/README.md) | C5 0.1uF (unmatched) |
| [B19 · N$5 rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0609](../functional_block_power_supply_bypass/example/example_0609/README.md) | C4 100/6VuF (unmatched) |

<a name="circuit-18"></a>
### Rail selector · PWR_SEL0 · PINHD-1X3

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Rail selector · PWR_SEL0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [example_0002](../functional_block_power_supply_rail_selector/example/example_0002/README.md)<br>PWR_SEL0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [PWR_SEL0 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-19"></a>
### Isp · JP3 · PINHD-2X3

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Isp · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0003](../functional_block_programming_isp/example/example_0003/README.md) | JP3 PINHD-2X3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries analog inputs, JP4 and JP5 bring out digital lines, JP3 takes ISP and JP7 takes UART with RTS reset coupling. JP2 repeats reset and supply contacts. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 141 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Review the 107 copper-only groups in the prototype area before whole-board reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Power and reset | The shield row repeats RST alongside +3V3, +5V, +9V and two returns. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | SPI access | Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | UART serial | Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes GND, RTS#, RXD, TXD, USB_5V · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [PWR_SEL0](oomp_normalized/presentation/functional_blocks.html#B21) | 5V source selection | The selector exposes +5V, USB_5V and the 7805 output. Selection is unknown. |
<!-- catalogue-blocks:end -->
