# Hardware/BC127_Breakout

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

OOMP matched **25 of 34 eligible references (73.5%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_15_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6, R7, R8, R9, R10, R13 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0805_0_22_ohm`](https://oom.lt/electronic_resistor_0805_0_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | BA340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D5 | BA340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D6 | BA340A | SMA-DIODE | Component family was inferred, but package size was not. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| Q1 | MOSFET-NCHANNELBSS138 | SOT23 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELBSS138 | SOT23 | Component family was inferred, but package size was not. |
| R11 | 0.75 | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | BC127 | BC127_XTRA_PASTE | No supported OOMP component family could be inferred. |
| U2 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BC127_Breakout_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0013](../board_pattern_radio_bluetooth/example/example_0013/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="BC127 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0445/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0701/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0780/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0516/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0678/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0305/README.md) |

[Diode or](#circuit-1) | [Uart](#circuit-2) | [Activity](#circuit-3) | [Linear regulator](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Series resistor](#circuit-8) | [Charger](#circuit-9) | [Radio](#circuit-10) | [Power header](#circuit-11) | [Speaker pairs header](#circuit-12) | [GPIO header](#circuit-13) | [UART header](#circuit-14) | [Reset bias](#circuit-15)

<a name="circuit-1"></a>
### Diode or · D4 · BA340A

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0034](../functional_block_power_supply_diode_or/example/example_0034/README.md) | D4 BA340A (unmatched) · D5 BA340A (unmatched) · D6 BA340A (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-2"></a>
### Uart · 2 × MOSFET-NCHANNELBSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Uart · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [uart](../../navigation/functional_block/level_translation/mosfet/uart/README.md) / [example_0006](../functional_block_level_translation_mosfet_uart/example/example_0006/README.md) | Q1 MOSFET-NCHANNELBSS138 (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Uart · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [uart](../../navigation/functional_block/level_translation/mosfet/uart/README.md) / [example_0007](../functional_block_level_translation_mosfet_uart/example/example_0007/README.md) | Q2 MOSFET-NCHANNELBSS138 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Activity · BLUE · GREEN + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0879](../functional_block_indicator_activity/example/example_0879/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0880](../functional_block_indicator_activity/example/example_0880/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 240](https://oom.lt/electronic_resistor_0603_240_ohm) |
| [B6 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0881](../functional_block_indicator_activity/example/example_0881/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R4 240](https://oom.lt/electronic_resistor_0603_240_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U2 · MIC5219 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0012](../functional_block_power_supply_linear_regulator_mic5219/example/example_0012/README.md)<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C2 1uF · 3.3V to GND | U2 MIC5219 3.3V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · C4 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1624](../functional_block_analog_capacitor/example/example_1624/README.md) | [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-6"></a>
### Rail bias · 0.75 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1902](../functional_block_analog_rail_bias/example/example_1902/README.md) | R11 0.75 (unmatched) |
| [B10 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1903](../functional_block_analog_rail_bias/example/example_1903/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Resistor · R12 · 0.22

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1219](../functional_block_analog_resistor/example/example_1219/README.md) | [R12 0.22](https://oom.lt/electronic_resistor_0805_0_22_ohm) |

<a name="circuit-8"></a>
### Series resistor · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Series resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0047](../functional_block_analog_series_resistor/example/example_0047/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Series resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0048](../functional_block_analog_series_resistor/example/example_0048/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Charger · Q3 · MMBT4403

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Charger · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0060](../functional_block_battery_charger/example/example_0060/README.md) | [Q3 MMBT4403](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403) |

<a name="circuit-10"></a>
### Radio · U1 · BC127

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [bc127](../../navigation/functional_block/communication/radio/bluetooth/bc127/README.md) / [example_0001](../functional_block_communication_radio_bluetooth_bc127/example/example_0001/README.md) | U1 BC127 (unmatched) |

<a name="circuit-11"></a>
### Power header · JP6 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2734](../functional_block_connector_header/example/example_2734/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Speaker pairs header · 2 × 6 pads · 2.54 mm · 15 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Speaker pairs header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2735](../functional_block_connector_header/example/example_2735/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B18 · Mic pairs header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2736](../functional_block_connector_header/example/example_2736/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B19 · Digital ports header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2737](../functional_block_connector_header/example/example_2737/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 M15](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |

<a name="circuit-13"></a>
### GPIO header · JP2 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2738](../functional_block_connector_header/example/example_2738/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 M16PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-14"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart](../../navigation/functional_block/connector/header/uart/README.md) / [example_0007](../functional_block_connector_header_uart/example/example_0007/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 FTDI_BASICPTH (unmatched) |

<a name="circuit-15"></a>
### Reset bias · R10 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Reset bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0162](../functional_block_programming_reset_bias/example/example_0162/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R5 and R7 go to VIN despite the converted 5V split. D4 to D6 combine battery, FTDI and USB sources. R11 links VBAT_SENSE to battery. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 162 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Battery | V_BAT feeds D4 and the R11 sense path. GND returns to U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | Speaker pairs | Both SPKR pairs run directly to U1 with 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | Mic pairs | Both MIC pairs, MIC_BIAS_A and ground reach U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Digital ports | RX/TX, CTS/RTS and USB_P/N reach U1. SPI and PCM share four pins under SPI/PCM control. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Module I/O | AIO_1, CAP_SENSE_1 to 4, LED outputs and PIO_0 to 7 reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | FTDI serial | TX and RTS use Q1 and Q2. RX and CTS go through R8 and R9. V_FTDI feeds D5. |
<!-- catalogue-blocks:end -->
