# Adafruit 555 PWM Output STEMMA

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

OOMP matched **18 of 21 eligible references (85.7%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_2800_ohm`](https://oom.lt/electronic_resistor_0603_2800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U1 | 1 | [`electronic_ic_logic_single_inverter_sot_353_5_nexperia_74hc1g04gw_125`](https://oom.lt/electronic_ic_logic_single_inverter_sot_353_5_nexperia_74hc1g04gw_125) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_23_5_microchip_mic5225_5_0ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_23_5_microchip_mic5225_5_0ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$1, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | TLC555 | SO08 | No supported OOMP component family could be inferred. |
| R2 | 3314J-1-503E 50K | RTRIM3314J | PCB pad count or mounting type conflicts with the inferred part. |
| X4 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-555-PWM-Output-STEMMA-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_555_pwm_output_stemma_pcb_adafruit_555_pwm_output_stemma_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [timer](../../navigation/board_pattern/clock/timer/README.md) / [example_0003](../board_pattern_clock_timer/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 555 PWM Output STEMMA modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0547/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0609/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0380/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0407/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0537/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Timer](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Linear regulator](#circuit-4) | [Power and data header](#circuit-5) | [Power and data · JST PH](#circuit-6) | [Inverter](#circuit-7)

<a name="circuit-1"></a>
### Timer · IC1 · TLC555

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Timer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [tlc555](../../navigation/functional_block/clock/timer/tlc555/README.md) / [example_0001](../functional_block_clock_timer_tlc555/example/example_0001/README.md) | IC1 TLC555 (unmatched) · [C3 10 nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [SW1 SLIDE_SWITCH](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) · R2 3314J-1-503E 50K (unmatched) · [R4 1Mohm](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R5 2.8K](https://oom.lt/electronic_resistor_0603_2800_ohm) · [C2 1 uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 10 nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-2"></a>
### Indicator · D2 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0088](../functional_block_indicator_status_power/example/example_0088/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 33K](https://oom.lt/electronic_resistor_0603_33000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-3"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0186](../functional_block_indicator_activity/example/example_0186/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U2 · MIC5225-5.0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0020](../functional_block_power_supply_linear_regulator_mic5225/example/example_0020/README.md)<br>↳ Input bypass · C5 1 uF · VIN to GND<br>↳ Output bypass · C1 10uF · +5V to GND (inferred, 2.47 mm) | [U2 MIC5225-5.0](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_23_5_microchip_mic5225_5_0ym5_tr) · [C5 1 uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Local bypass for U2 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Power and data header · 2 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0677](../functional_block_connector_header/example/example_0677/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B6 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0908](../functional_block_connector_header/example/example_0908/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-6"></a>
### Power and data · JST PH · X4 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data · JST PH · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0029](../functional_block_connector_jst/example/example_0029/README.md)<br>X4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | X4 JST PH 3 (unmatched) |

<a name="circuit-7"></a>
### Inverter · U1 · 74HC1G04

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Inverter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a99137&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [74hc1g04](../../navigation/functional_block/logic/inverter/74hc1g04/README.md) / [example_0001](../functional_block_logic_inverter_74hc1g04/example/example_0001/README.md) | [U1 74HC1G04](https://oom.lt/electronic_ic_logic_single_inverter_sot_353_5_nexperia_74hc1g04gw_125) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW1 selects C2 or C4 on THR. R2 and R5 feed back Q. U1 is labelled 74HC1G04. SJ2 selects the output LED.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | PWM output | Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | PWM output | Pin 1 takes SIGNAL from U1 after inversion. Pins 2 and 3 supply VIN and GND. |
<!-- catalogue-blocks:end -->
