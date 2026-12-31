# HARDWARE/HAT/SparkFun_Pi_AVR_Programmer_HAT

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **40 of 49 eligible references (81.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 85 footprints. The last render placed 27 component models. Check model coverage for C6, D6, J1, U1, Q1, D3, D1, U2, D2, Q4, S1, D8, Q3, Q2, D9, D4, Q5, D5, C5, J2, D7, D10, JP5.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| D1, D4, D5, D6, D7, D9 | 6 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2, D3, D8, D10 | 4 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5, R6, R7, R8, R9, R19, R20 | 11 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R14, R15, R16, R17, R18, R21, R22 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_logic_quad_bilateral_switch_soic_14_nexperia_74lvc4066d_112`](https://oom.lt/electronic_ic_logic_quad_bilateral_switch_soic_14_nexperia_74lvc4066d_112) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | RASPBERRYPI-B+-GPIO | 2X20-SHROUDED | No supported OOMP component family could be inferred. |
| J2 | SPI | 1X06-SMD_RA_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q5 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | AT42QT1010 - UDFN | UDFN_USON_8_PAD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Pi_AVR_Programmer_HAT)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [isp](../../navigation/board_pattern/programming/isp/README.md) / [example_0002](../board_pattern_programming_isp/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Pi AVR Programmer HAT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0623/README.md) · [SPI](../interface_digital_spi/example/example_0266/README.md) · [UART](../interface_digital_uart/example/example_0323/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi HAT](../form_factor_raspberry_pi_hat/example/example_0011/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0499/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0558/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0560/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0214/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Bus channel](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Strap](#circuit-7) | [ISP header](#circuit-8) | [Power and data header](#circuit-9) | [Switch](#circuit-10) | [Touch](#circuit-11) | [74lvc4066](#circuit-12) | [3.3V rail bypass](#circuit-13) | [VCC_T_SELECTED rail bypass](#circuit-14)

<a name="circuit-1"></a>
### Bus channel · 5 × 220mA/50V/3.5Ω

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0007](../functional_block_level_translation_bus_channel/example/example_0007/README.md) | Q1 220mA/50V/3.5Ω (unmatched) · [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R14 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0008](../functional_block_level_translation_bus_channel/example/example_0008/README.md) | Q2 220mA/50V/3.5Ω (unmatched) · [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus channel · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0009](../functional_block_level_translation_bus_channel/example/example_0009/README.md) | Q3 220mA/50V/3.5Ω (unmatched) · [R15 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R16 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Bus channel · Q4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0010](../functional_block_level_translation_bus_channel/example/example_0010/README.md) | Q4 220mA/50V/3.5Ω (unmatched) · [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R18 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Bus channel · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0011](../functional_block_level_translation_bus_channel/example/example_0011/README.md) | Q5 220mA/50V/3.5Ω (unmatched) · [R21 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R22 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Indicator · D1 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0288](../functional_block_indicator_status_power/example/example_0288/README.md) | [D1 GREEN](https://oom.lt/electronic_led_1206_green) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Activity · 5 × GREEN · 4 × RED

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0736](../functional_block_indicator_activity/example/example_0736/README.md) | [D4 GREEN](https://oom.lt/electronic_led_1206_green) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0743](../functional_block_indicator_activity/example/example_0743/README.md) | [D5 GREEN](https://oom.lt/electronic_led_1206_green) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Activity · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0744](../functional_block_indicator_activity/example/example_0744/README.md) | [D6 GREEN](https://oom.lt/electronic_led_1206_green) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B10 · Activity · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0737](../functional_block_indicator_activity/example/example_0737/README.md) | [D7 GREEN](https://oom.lt/electronic_led_1206_green) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Activity · D9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0738](../functional_block_indicator_activity/example/example_0738/README.md) | [D9 GREEN](https://oom.lt/electronic_led_1206_green) · [R19 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B12 · Activity · D10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0739](../functional_block_indicator_activity/example/example_0739/README.md) | [D10 RED](https://oom.lt/electronic_led_1206_red) · [R20 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0740](../functional_block_indicator_activity/example/example_0740/README.md) | [D2 RED](https://oom.lt/electronic_led_1206_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0741](../functional_block_indicator_activity/example/example_0741/README.md) | [D3 RED](https://oom.lt/electronic_led_1206_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B15 · Activity · D8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0742](../functional_block_indicator_activity/example/example_0742/README.md) | [D8 RED](https://oom.lt/electronic_led_1206_red) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Capacitor · C2 · 10nF

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1417](../functional_block_analog_capacitor/example/example_1417/README.md) | [C2 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · R7 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1639](../functional_block_analog_rail_bias/example/example_1639/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Resistor · R11 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0992](../functional_block_analog_resistor/example/example_0992/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Strap · 2 × JUMPER-SMT_2_NO_SILK · JUMPER-SMT_2_NC_PASTE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Strap · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0841](../functional_block_configuration_strap/example/example_0841/README.md) | JP5 JUMPER-SMT_2_NC_PASTE_SILK (unmatched) |
| [B20 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0842](../functional_block_configuration_strap/example/example_0842/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B21 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0843](../functional_block_configuration_strap/example/example_0843/README.md) | JP3 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-8"></a>
### ISP header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · ISP header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2425](../functional_block_connector_header/example/example_2425/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) | J2 SPI (unmatched) |

<a name="circuit-9"></a>
### Power and data header · J1 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power and data header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0026](../functional_block_connector_host_raspberry_pi/example/example_0026/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | J1 RASPBERRYPI-B+-GPIO (unmatched) |

<a name="circuit-10"></a>
### Switch · S1 · SWITCH-MOMENTARY-2SMD

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0624](../functional_block_input_switch/example/example_0624/README.md) | S1 SWITCH-MOMENTARY-2SMD (unmatched) |

<a name="circuit-11"></a>
### Touch · U1 · AT42QT1010 - UDFN

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Touch · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [example_0013](../functional_block_input_touch/example/example_0013/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.27 mm) | U1 AT42QT1010 - UDFN (unmatched) |
| [B27 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-12"></a>
### 74lvc4066 · U2 · 74LVC4066

| Circuit and taxonomy | Components |
|---|---|
| [B26 · 74lvc4066 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc4066](../../navigation/functional_block/level_translation/integrated/74lvc4066/README.md) / [example_0001](../functional_block_level_translation_integrated_74lvc4066/example/example_0001/README.md)<br>↳ Local bypass · C7 0.1uF · VCC_T_SELECTED to GND (inferred, 2.32 mm) | [U2 74LVC4066](https://oom.lt/electronic_ic_logic_quad_bilateral_switch_soic_14_nexperia_74lvc4066d_112) |
| [B30 · Local bypass for U2 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1234](../functional_block_power_supply_bypass/example/example_1234/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-13"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B28 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B32 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1236](../functional_block_power_supply_bypass/example/example_1236/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-14"></a>
### VCC_T_SELECTED rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B29 · VCC_T_SELECTED rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1234](../functional_block_power_supply_bypass/example/example_1234/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B31 · VCC_T_SELECTED rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1235](../functional_block_power_supply_bypass/example/example_1235/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1, JP3 and JP5 select target bias. Check voltage and enable before connecting the target. U2 gates translated signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

32 blocks · 167 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B22) | AVR target | BRD_MOSI, BRD_MISO, BRD_SCK and BRD_RST reach U2. Check VCC_T. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B23) | Pi programmer control | SCK, MOSI, MISO, RST and PGM_CTRL serve programming. RXI and TXO have no other endpoint. |
<!-- catalogue-blocks:end -->
