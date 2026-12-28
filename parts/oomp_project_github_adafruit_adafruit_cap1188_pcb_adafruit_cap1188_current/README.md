# Adafruit CAP1188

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

OOMP matched **21 of 25 eligible references (84.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8 | 8 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0805_150000_ohm`](https://oom.lt/electronic_resistor_0805_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R1 | 470 | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 470 | RESPACK_4X0603 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | CAP1188 | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-CAP1188-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [touch](../../navigation/board_pattern/sensor_breakout/touch/README.md) / [example_0001](../board_pattern_sensor_breakout_touch/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit CAP1188 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0303/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0322/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0622/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0392/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0423/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0553/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0246/README.md) |

[Resistor network](#circuit-1) | [Pullups · I²C](#circuit-2) | [Linear regulator](#circuit-3) | [Rail bias](#circuit-4) | [Address bias](#circuit-5) | [Power and data header](#circuit-6) | [Bus and LED lines header](#circuit-7) | [Status](#circuit-8) | [Touch](#circuit-9) | [Reset bias](#circuit-10)

<a name="circuit-1"></a>
### Resistor network · 2 × 470

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0213](../functional_block_configuration_resistor_network/example/example_0213/README.md) | R1 470 (unmatched) |
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0214](../functional_block_configuration_resistor_network/example/example_0214/README.md) | R2 470 (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R9 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0056](../functional_block_communication_i2c_pullups/example/example_0056/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U2 · MIC5225-3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0021](../functional_block_power_supply_linear_regulator_mic5225/example/example_0021/README.md)<br>↳ Input bypass · C2 10uF · VIN to GND<br>↳ Output bypass · C3 10uF · 3.3V to GND | U2 MIC5225-3 (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0492](../functional_block_analog_rail_bias/example/example_0492/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0493](../functional_block_analog_rail_bias/example/example_0493/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### Address bias · R13 · 150K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0018](../functional_block_configuration_address_bias/example/example_0018/README.md) | [R13 150K](https://oom.lt/electronic_resistor_0805_150000_ohm) |

<a name="circuit-6"></a>
### Power and data header · JP3 · 13 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0876](../functional_block_connector_header/example/example_0876/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

<a name="circuit-7"></a>
### Bus and LED lines header · JP4 · 13 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bus and LED lines header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0877](../functional_block_connector_header/example/example_0877/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

<a name="circuit-8"></a>
### Status · 8 × LED0805

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Status · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0181](../functional_block_indicator_status/example/example_0181/README.md) | [LED1 LED0805](https://oom.lt/electronic_led_0805) |
| [B11 · Status · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0182](../functional_block_indicator_status/example/example_0182/README.md) | [LED2 LED0805](https://oom.lt/electronic_led_0805) |
| [B12 · Status · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0183](../functional_block_indicator_status/example/example_0183/README.md) | [LED3 LED0805](https://oom.lt/electronic_led_0805) |
| [B13 · Status · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0184](../functional_block_indicator_status/example/example_0184/README.md) | [LED4 LED0805](https://oom.lt/electronic_led_0805) |
| [B14 · Status · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0185](../functional_block_indicator_status/example/example_0185/README.md) | [LED5 LED0805](https://oom.lt/electronic_led_0805) |
| [B15 · Status · LED6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0186](../functional_block_indicator_status/example/example_0186/README.md) | [LED6 LED0805](https://oom.lt/electronic_led_0805) |
| [B16 · Status · LED7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0187](../functional_block_indicator_status/example/example_0187/README.md) | [LED7 LED0805](https://oom.lt/electronic_led_0805) |
| [B17 · Status · LED8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0188](../functional_block_indicator_status/example/example_0188/README.md) | [LED8 LED0805](https://oom.lt/electronic_led_0805) |

<a name="circuit-9"></a>
### Touch · U1 · CAP1188

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Touch · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [cap1188](../../navigation/functional_block/input/touch/cap1188/README.md) / [example_0001](../functional_block_input_touch_cap1188/example/example_0001/README.md) | U1 CAP1188 (unmatched) |

<a name="circuit-10"></a>
### Reset bias · R12 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0053](../functional_block_programming_reset_bias/example/example_0053/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CS1–8 are touch channels. CS is separate. R1 and R2 feed eight LED branches. Check ADDR and bus mode.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 102 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Touch electrodes | CS1–8 reach U1. WAKE/MOSI, CS, RESET and ADDR select or control operation. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Bus and LED lines | SCK and SDA/MISO share U1 with IRQ and LED1–8. SPI also needs JP3. Verify mode. |
<!-- catalogue-blocks:end -->
