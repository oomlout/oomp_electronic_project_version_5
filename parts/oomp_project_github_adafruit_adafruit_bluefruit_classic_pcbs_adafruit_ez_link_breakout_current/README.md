# Adafruit EZ-Link Breakout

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

OOMP matched **17 of 21 eligible references (81.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_logic_dual_buffer_sot_23_6_texas_instruments_sn74lvc2g34dbvr`](https://oom.lt/electronic_ic_logic_dual_buffer_sot_23_6_texas_instruments_sn74lvc2g34dbvr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4 | 2 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R10 | 2 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| JP5 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| U1 | BlueFruit | BLUETOOTH_MODULE | No supported OOMP component family could be inferred. |
| VBAT0 | JST-2PH | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-Classic-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_classic_pcbs_adafruit_ez_link_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0012](../board_pattern_radio_bluetooth/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit EZ Link Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0443/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0698/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0776/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0480/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0514/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0675/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0304/README.md) |

[Activity](#circuit-1) | [Linear regulator](#circuit-2) | [Rail bias](#circuit-3) | [Resistor](#circuit-4) | [Radio](#circuit-5) | [Uart](#circuit-6) | [Power · JST PH](#circuit-7) | [SPI header](#circuit-8) | [Power header](#circuit-9) | [Data only header](#circuit-10) | [UART header](#circuit-11) | [Switch](#circuit-12) | [74lvc2g34](#circuit-13) | [Diode](#circuit-14) | [Reset bias](#circuit-15)

<a name="circuit-1"></a>
### Activity · 2 × Blue · RED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0297](../functional_block_indicator_activity/example/example_0297/README.md) | [LED3 Blue](https://oom.lt/electronic_led_0805_blue) · [R8 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B2 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0298](../functional_block_indicator_activity/example/example_0298/README.md) | [LED4 Blue](https://oom.lt/electronic_led_0805_blue) · [R10 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0299](../functional_block_indicator_activity/example/example_0299/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R2 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-2"></a>
### Linear regulator · U2 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0025](../functional_block_power_supply_linear_regulator_mic5225/example/example_0025/README.md)<br>↳ Input bypass · C4 10uF · +5V to GND<br>↳ Output bypass · C1 10uF · +3V3 to GND | [U2 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Rail bias · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0596](../functional_block_analog_rail_bias/example/example_0596/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-4"></a>
### Resistor · R5 · 2.2K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0304](../functional_block_analog_resistor/example/example_0304/README.md) | [R5 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |

<a name="circuit-5"></a>
### Radio · U1 · BlueFruit

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [example_0005](../functional_block_communication_radio_bluetooth/example/example_0005/README.md) | U1 BlueFruit (unmatched) |

<a name="circuit-6"></a>
### Uart · SJ1 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Uart · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [example_0001](../functional_block_communication_uart_selector/example/example_0001/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-7"></a>
### Power · JST PH · VBAT0 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power · JST PH · VBAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0034](../functional_block_connector_battery/example/example_0034/README.md)<br>VBAT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | VBAT0 JST-2PH (unmatched) |

<a name="circuit-8"></a>
### SPI header · JP5 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · SPI header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1090](../functional_block_connector_header/example/example_1090/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | JP5 HEADER-2X3 (unmatched) |

<a name="circuit-9"></a>
### Power header · JP1 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1091](../functional_block_connector_header/example/example_1091/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP1 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-10"></a>
### Data only header · JP2 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1092](../functional_block_connector_header/example/example_1092/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### UART header · JP4 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1093](../functional_block_connector_header/example/example_1093/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP4 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### Switch · SW1 · SPST_TACT-KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0357](../functional_block_input_switch/example/example_0357/README.md) | [SW1 SPST_TACT-KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-13"></a>
### 74lvc2g34 · IC1 · 74LVC2G34DBVR

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 74lvc2g34 · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc2g34](../../navigation/functional_block/level_translation/integrated/74lvc2g34/README.md) / [example_0003](../functional_block_level_translation_integrated_74lvc2g34/example/example_0003/README.md) | [IC1 74LVC2G34DBVR](https://oom.lt/electronic_ic_logic_dual_buffer_sot_23_6_texas_instruments_sn74lvc2g34dbvr) |

<a name="circuit-14"></a>
### Diode · D2 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode](../../navigation/functional_block/power_supply/diode/README.md) / [example_0001](../functional_block_power_supply_diode/example/example_0001/README.md) | D2 MBR120 (unmatched) |

<a name="circuit-15"></a>
### Reset bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d68dc2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0069](../functional_block_programming_reset_bias/example/example_0069/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 selects RTS or DTR. IC1 buffers RXD and DSR. TXD stays direct. VBAT0 names the JST connector.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B10) | Module SPI | CLK, MISO, MOSI and CS reach U1 with VBAT and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | +3V3 taps | All assigned contacts share +3V3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | Status | STATE reaches the BlueFruit module directly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | UART and flow | RXD_5V and DSR_5V reach IC1. TXD reaches U1. Check SJ1 for RTS or DTR. |
<!-- catalogue-blocks:end -->
