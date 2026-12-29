# Hardware/LilyPad_USB_Plus_Standalone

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

OOMP matched **34 of 42 eligible references (81.0%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 90 other references. The PCB contains 101 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8 | 3 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f`](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4, LED5, LED6, LED7, LED8, LED9 | 6 | [`electronic_led_0603_white`](https://oom.lt/electronic_led_0603_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7, R14 | 3 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R15, R16 | 4 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9, R10, R11, R12, R13 | 6 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D10 | XZM2CRKM2DGFBB45SCCB | PLCC4SMDLED | Component family was inferred, but package size was not. |
| J15 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| J16 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| S2 | !RESET | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | 32U4 | QFN-44-PAD_1_1-LESS_PASTE | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_USB_Plus_Standalone)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0045](../board_pattern_mcu_avr/example/example_0045/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad USB Plus Standalone modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0295/README.md) · [UART](../interface_digital_uart/example/example_0356/README.md) · [USB data](../interface_digital_usb/example/example_0242/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0546/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0608/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0612/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0406/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0536/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0240/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0213/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charger](#circuit-1) | [Sew tabs](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Capacitor](#circuit-6) | [Diode](#circuit-7) | [Resistor](#circuit-8) | [Crystal](#circuit-9) | [Power · JST](#circuit-10) | [USB](#circuit-11) | [Status](#circuit-12) | [Switch](#circuit-13) | [VCC_1 rail bypass](#circuit-14) | [Reset](#circuit-15) | [Reset bias](#circuit-16) | [Test contacts](#circuit-17)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0063](../functional_block_battery_charger_mcp73831/example/example_0063/README.md) | U1 MCP73831 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [LED1 RED](https://oom.lt/electronic_led_0603_red) |

<a name="circuit-2"></a>
### Sew tabs · J1 · SEWTAP_LONG-2SIDE

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0044](../functional_block_connector_sew_tab/example/example_0044/README.md) | J1 SEWTAP_LONG-2SIDE (unmatched) · J10 SEWTAP_LONG-2SIDE (unmatched) · J11 SEWTAP_LONG-2SIDE (unmatched) · J12 SEWTAP_LONG-2SIDE (unmatched) · J13 SEWTAP_LONG-2SIDE (unmatched) · J14 SEWTAP_LONG-2SIDE (unmatched) · J2 SEWTAP_LONG-2SIDE (unmatched) · J3 SEWTAP_LONG-2SIDE (unmatched) · J4 SEWTAP_LONG-2SIDE (unmatched) · J5 SEWTAP_LONG-2SIDE (unmatched) · J6 SEWTAP_LONG-2SIDE (unmatched) · J7 SEWTAP_LONG-2SIDE (unmatched) · J8 SEWTAP_LONG-2SIDE (unmatched) · J9 SEWTAP_LONG-2SIDE (unmatched) |

<a name="circuit-3"></a>
### Activity · 6 × WHITE · GREEN + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0774](../functional_block_indicator_activity/example/example_0774/README.md) | [LED3 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0776](../functional_block_indicator_activity/example/example_0776/README.md) | [LED4 WHITE](https://oom.lt/electronic_led_0603_white) · [R8 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B5 · Activity · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0777](../functional_block_indicator_activity/example/example_0777/README.md) | [LED5 WHITE](https://oom.lt/electronic_led_0603_white) · [R9 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B6 · Activity · LED6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0778](../functional_block_indicator_activity/example/example_0778/README.md) | [LED6 WHITE](https://oom.lt/electronic_led_0603_white) · [R10 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B7 · Activity · LED7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0779](../functional_block_indicator_activity/example/example_0779/README.md) | [LED7 WHITE](https://oom.lt/electronic_led_0603_white) · [R11 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B8 · Activity · LED8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0780](../functional_block_indicator_activity/example/example_0780/README.md) | [LED8 WHITE](https://oom.lt/electronic_led_0603_white) · [R12 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B9 · Activity · LED9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0781](../functional_block_indicator_activity/example/example_0781/README.md) | [LED9 WHITE](https://oom.lt/electronic_led_0603_white) · [R13 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B10 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0775](../functional_block_indicator_activity/example/example_0775/README.md) | [LED2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U5 · 32U4

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Microcontroller · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [example_0012](../functional_block_controller_microcontroller_atmega32u4/example/example_0012/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND<br>↳ Local bypass · C3 0.1uF · 3.3V to GND<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 2.07 mm)<br>↳ Local bypass · C5 1.0uF · 3.3V to GND | U5 32U4 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B25 · Local bypass for U5 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1255](../functional_block_power_supply_bypass/example/example_1255/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0125](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0125/README.md)<br>↳ Output bypass · C6 4.7uF · 3.3V to GND | U2 3.3V (unmatched) · [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-6"></a>
### Capacitor · C8 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1442](../functional_block_analog_capacitor/example/example_1442/README.md) | [C8 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-7"></a>
### Diode · D1 · 3A/40V/500mV

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0507](../functional_block_analog_diode/example/example_0507/README.md) | [D1 3A/40V/500mV](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |

<a name="circuit-8"></a>
### Resistor · 4 × 22 · 330

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1005](../functional_block_analog_resistor/example/example_1005/README.md) | [R15 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B16 · Resistor · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1006](../functional_block_analog_resistor/example/example_1006/README.md) | [R16 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B17 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1007](../functional_block_analog_resistor/example/example_1007/README.md) | [R4 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B18 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1008](../functional_block_analog_resistor/example/example_1008/README.md) | [R5 22](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B19 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1009](../functional_block_analog_resistor/example/example_1009/README.md) | [R14 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-9"></a>
### Crystal · Y1 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0161](../functional_block_clock_crystal/example/example_0161/README.md) | Y1 8MHz (unmatched) |

<a name="circuit-10"></a>
### Power · JST · J16 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power · JST · J16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0114](../functional_block_connector_jst/example/example_0114/README.md)<br>J16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J16 JST_2MM_MALE (unmatched) |

<a name="circuit-11"></a>
### USB · J15 · AMP FCI 10103594-0001LF

| Circuit and taxonomy | Components |
|---|---|
| [B22 · USB · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0316](../functional_block_connector_usb/example/example_0316/README.md) | J15 AMP FCI 10103594-0001LF (unmatched) |

<a name="circuit-12"></a>
### Status · D10 · XZM2CRKM2DGFBB45SCCB

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Status · D10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0409](../functional_block_indicator_status/example/example_0409/README.md) | D10 XZM2CRKM2DGFBB45SCCB (unmatched) |

<a name="circuit-13"></a>
### Switch · S1 · SWITCH-DPDT-SMD-AYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0636](../functional_block_input_switch/example/example_0636/README.md) | [S1 SWITCH-DPDT-SMD-AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-14"></a>
### VCC_1 rail bypass · C7 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · VCC_1 rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1256](../functional_block_power_supply_bypass/example/example_1256/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-15"></a>
### Reset · S2 · !RESET

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0183](../functional_block_programming_reset/example/example_0183/README.md) | S2 !RESET (unmatched) |

<a name="circuit-16"></a>
### Reset bias · R3 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0110](../functional_block_programming_reset_bias/example/example_0110/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-17"></a>
### Test contacts · 8 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0726](../functional_block_test_contact/example/example_0726/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B30 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0727](../functional_block_test_contact/example/example_0727/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B31 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0728](../functional_block_test_contact/example/example_0728/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B32 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0889](../functional_block_test_contact/example/example_0889/README.md) | TP4 TEST-POINT3 (unmatched) |
| [B33 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0696](../functional_block_test_contact/example/example_0696/README.md) | TP5 TEST-POINT3 (unmatched) |
| [B34 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1117](../functional_block_test_contact/example/example_1117/README.md) | TP6 TEST-POINT3 (unmatched) |
| [B35 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0890](../functional_block_test_contact/example/example_0890/README.md) | TP7 TEST-POINT3 (unmatched) |
| [B36 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0891](../functional_block_test_contact/example/example_0891/README.md) | TP8 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

USB data crosses R4 and R5. S1 controls regulator enable. D1 links the battery and VCC_1. J1 to J14 are sew contacts. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
