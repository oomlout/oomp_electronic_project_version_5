# Hardware/Lilypad_Arduino_USB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 29 eligible references (75.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 47 footprints. The last render placed 20 component models. Check model coverage for S2, Y1, JP1, A4, U3, U5, S1, D1, U1, U2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_470_pico_farad`](https://oom.lt/electronic_capacitor_0603_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C8 | 2 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f`](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| LED1, LED2, LED3, LED4 | 4 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R6, R7, R8 | 4 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | JST-2 | JST-2-SMD | No supported OOMP component family could be inferred. |
| S2 | !RESET | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | MIC5219 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA32U41:1-LESS_PASTE | QFN-44-NOPAD_1_1-LESS_PASTE | No supported OOMP component family could be inferred. |
| U5 | USB-ABCONN-11794 | USB-AB-MICRO-SMD_V03 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Arduino_USB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0015](../board_pattern_mcu_avr/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lilypad Arduino USB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0104/README.md) · [UART](../interface_digital_uart/example/example_0129/README.md) · [USB data](../interface_digital_usb/example/example_0087/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0185/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0216/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0192/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0083/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0081/README.md) |

[Charger](#circuit-1) | [Reset](#circuit-2) | [Sew tabs](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Diode](#circuit-8) | [Resonator](#circuit-9) | [USB](#circuit-10) | [Power · JST](#circuit-11) | [USB](#circuit-12) | [5V rail bypass](#circuit-13) | [V_BATT rail bypass](#circuit-14) | [Input switch](#circuit-15)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0044](../functional_block_battery_charger_mcp73831/example/example_0044/README.md) | U1 MCP73831 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Reset · S2 · !RESET

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0129](../functional_block_programming_reset/example/example_0129/README.md) | S2 !RESET (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Sew tabs · +0 · SEWTAP9

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs · +0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0035](../functional_block_connector_sew_tab/example/example_0035/README.md) | +0 SEWTAP9 (unmatched) · -0 SEWTAP9 (unmatched) · A2 SEWTAP9 (unmatched) · A3 SEWTAP9 (unmatched) · A4 SEWTAP9 (unmatched) · A5 SEWTAP9 (unmatched) · D10 SEWTAP9 (unmatched) · D11 SEWTAP9 (unmatched) · D5 SEWTAP9 (unmatched) · D6 SEWTAP9 (unmatched) · D9 SEWTAP9 (unmatched) |

<a name="circuit-4"></a>
### Activity · 4 × RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0480](../functional_block_indicator_activity/example/example_0480/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B5 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0481](../functional_block_indicator_activity/example/example_0481/README.md) | [LED2 RED](https://oom.lt/electronic_led_0603_red) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B6 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0482](../functional_block_indicator_activity/example/example_0482/README.md) | [LED3 RED](https://oom.lt/electronic_led_0603_red) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B7 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0483](../functional_block_indicator_activity/example/example_0483/README.md) | [LED4 RED](https://oom.lt/electronic_led_0603_red) · [R8 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U3 · ATMEGA32U41:1-LESS_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [example_0005](../functional_block_controller_microcontroller_atmega32/example/example_0005/README.md) | U3 ATMEGA32U41:1-LESS_PASTE (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · U2 · MIC5219

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_mic5219/example/example_0003/README.md) | U2 MIC5219 (unmatched) · [C1 470pF](https://oom.lt/electronic_capacitor_0603_470_pico_farad) |

<a name="circuit-7"></a>
### Capacitor · 3 × .1uF · 1uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0958](../functional_block_analog_capacitor/example/example_0958/README.md) | [C2 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0958](../functional_block_analog_capacitor/example/example_0958/README.md) | [C3 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0958](../functional_block_analog_capacitor/example/example_0958/README.md) | [C4 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0959](../functional_block_analog_capacitor/example/example_0959/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0960](../functional_block_analog_capacitor/example/example_0960/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-8"></a>
### Diode · D1 · B340A

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0388](../functional_block_analog_diode/example/example_0388/README.md) | [D1 B340A](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |

<a name="circuit-9"></a>
### Resonator · Y1 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0023](../functional_block_clock_resonator/example/example_0023/README.md) | Y1 8MHz (unmatched) |

<a name="circuit-10"></a>
### USB · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B17 · USB · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0019](../functional_block_communication_usb_series_resistor/example/example_0019/README.md) | [R4 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B18 · USB · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0020](../functional_block_communication_usb_series_resistor/example/example_0020/README.md) | [R5 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-11"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0048](../functional_block_connector_battery/example/example_0048/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 JST-2 (unmatched) |

<a name="circuit-12"></a>
### USB · U5 · USB-ABCONN-11794

| Circuit and taxonomy | Components |
|---|---|
| [B20 · USB · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0229](../functional_block_connector_usb/example/example_0229/README.md) | U5 USB-ABCONN-11794 (unmatched) |

<a name="circuit-13"></a>
### 5V rail bypass · C7 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · 5V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1038](../functional_block_power_supply_bypass/example/example_1038/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) |

<a name="circuit-14"></a>
### V_BATT rail bypass · C8 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · V_BATT rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1039](../functional_block_power_supply_bypass/example/example_1039/README.md) | [C8 4.7uF](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) |

<a name="circuit-15"></a>
### Input switch · S1 · SWITCH-DPDTAYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b730e&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0025](../functional_block_power_supply_input_switch/example/example_0025/README.md) | [S1 SWITCH-DPDTAYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D5 and D6 tabs connect to SDA and SCL while A2 to A5 reach port F. USB data goes directly through resistors to U3. S1 controls the MIC5219 enable.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 125 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
