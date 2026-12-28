# adafruit flora mainboard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 47 eligible references (74.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 51 footprints. The last render placed 17 component models. Check model coverage for JP1, BATT0, PWR0, RXLED0, L0, BOOT0, IC2, T1, D2, ON/OFF0, IC1, TXLED0, X3, D1, CN1, L1. The match total includes 14 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0805_18_pico_farad`](https://oom.lt/electronic_capacitor_0805_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5, C6, C7, C8, C9 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D6, GND3TAP0, GNDTAP0, GNDTAP2, IO9, IO10, IO12, RX0, SCL0, SDA0, TX0, UNK3.3VTAP0, UNK3V3TAP2, VCC2 | 14 | [`mechanical_mounting_hole_1_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R9 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0805_150000_ohm`](https://oom.lt/electronic_resistor_0805_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RXLED0, TXLED0 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | 3-9VDC | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| BOOT0 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| CN1 | MiniB USB | USB-MINIB_LARGER | Component family was inferred, but package size was not. |
| D1 | SCHOTTKY | SOD-123 | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA32U4-AU | TQFP44 | No supported OOMP component family could be inferred. |
| IC2 | LP2985-3.3v | SOT23-5L | No supported OOMP component family could be inferred. |
| JP1 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| L1 | 500mA | R1206 | No supported OOMP component family could be inferred. |
| ON/OFF0 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| T1 | IRLML2246 | SOT-23 | No supported OOMP component family could be inferred. |
| X3 | 8MHz | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **277 DRC violations** (118 errors and 159 warnings) and **45 unconnected items**. 16 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Flora-Mainboard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wearable](../../navigation/board_pattern/mcu_breakout/wearable/README.md) / [example_0007](../board_pattern_mcu_breakout_wearable/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="adafruit flora mainboard modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0348/README.md) · [UART](../interface_digital_uart/example/example_0405/README.md) · [In-system programming](../interface_programming_isp/example/example_0027/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0027/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0446/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0476/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0622/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0250/README.md) |

[Crystal](#circuit-1) | [Voltage sense](#circuit-2) | [Input switch](#circuit-3) | [Sew tabs](#circuit-4) | [Indicator](#circuit-5) | [Activity](#circuit-6) | [Microcontroller](#circuit-7) | [Linear regulator](#circuit-8) | [Diode](#circuit-9) | [USB](#circuit-10) | [Power · JST PH](#circuit-11) | [USB](#circuit-12) | [+3V3 rail bypass](#circuit-13) | [+5V rail bypass](#circuit-14) | [Isp](#circuit-15) | [Reset](#circuit-16) | [Overcurrent](#circuit-17)

<a name="circuit-1"></a>
### Crystal · X3 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0052](../functional_block_clock_crystal/example/example_0052/README.md) | X3 8MHz (unmatched) · [C2 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) · [C3 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |

<a name="circuit-2"></a>
### Voltage sense · R8 · 150K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Voltage sense · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [example_0006](../functional_block_power_supply_voltage_sense/example/example_0006/README.md) | [R8 150K](https://oom.lt/electronic_resistor_0805_150000_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Input switch · T1 · IRLML2246

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Input switch · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0014](../functional_block_power_supply_input_switch/example/example_0014/README.md) | T1 IRLML2246 (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · D2 SCHOTTKY (unmatched) · ON/OFF0 EG1390 (unmatched) |

<a name="circuit-4"></a>
### Sew tabs · D6 · SEWTAP-2.0IN

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Sew tabs · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0019](../functional_block_connector_sew_tab/example/example_0019/README.md) | [D6 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [GND3TAP0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [GNDTAP0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [GNDTAP2 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [IO10 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [IO12 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [IO9 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [RX0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [SCL0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [SDA0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [TX0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [UNK3.3VTAP0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [UNK3V3TAP2 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [VCC2 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) |

<a name="circuit-5"></a>
### Indicator · PWR0 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0114](../functional_block_indicator_status_power/example/example_0114/README.md) | [PWR0 GREEN](https://oom.lt/electronic_led_0805_green) · [R3 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-6"></a>
### Activity · 2 × YELLOW · RED

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Activity · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0283](../functional_block_indicator_activity/example/example_0283/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B7 · Activity · RXLED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0284](../functional_block_indicator_activity/example/example_0284/README.md) | [RXLED0 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R6 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B8 · Activity · TXLED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0285](../functional_block_indicator_activity/example/example_0285/README.md) | [TXLED0 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-7"></a>
### Microcontroller · IC1 · ATMEGA32U4-AU

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [example_0002](../functional_block_controller_microcontroller_atmega32/example/example_0002/README.md) | IC1 ATMEGA32U4-AU (unmatched) |

<a name="circuit-8"></a>
### Linear regulator · IC2 · LP2985-3.3v

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lp298533](../../navigation/functional_block/power_supply/linear_regulator/lp298533/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_lp298533/example/example_0001/README.md)<br>↳ Input bypass · C4 10uF · VCC to GND<br>↳ Input bypass · C5 10uF · VCC to GND<br>↳ Output bypass · C7 10uF · +3V3 to GND | IC2 LP2985-3.3v (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-9"></a>
### Diode · D1 · SCHOTTKY

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0260](../functional_block_analog_diode/example/example_0260/README.md) | D1 SCHOTTKY (unmatched) |

<a name="circuit-10"></a>
### USB · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0007](../functional_block_communication_usb_series_resistor/example/example_0007/README.md) | [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B13 · USB · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0008](../functional_block_communication_usb_series_resistor/example/example_0008/README.md) | [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

<a name="circuit-11"></a>
### Power · JST PH · BATT0 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · JST PH · BATT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0032](../functional_block_connector_battery/example/example_0032/README.md)<br>BATT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | BATT0 3-9VDC (unmatched) |

<a name="circuit-12"></a>
### USB · CN1 · MiniB USB

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0145](../functional_block_connector_usb/example/example_0145/README.md) | CN1 MiniB USB (unmatched) |

<a name="circuit-13"></a>
### +3V3 rail bypass · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · +3V3 rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0692](../functional_block_power_supply_bypass/example/example_0692/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · +3V3 rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0692](../functional_block_power_supply_bypass/example/example_0692/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-14"></a>
### +5V rail bypass · C9 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · +5V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0693](../functional_block_power_supply_bypass/example/example_0693/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-15"></a>
### Isp · JP1 · ICSP

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Isp · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0006](../functional_block_programming_isp/example/example_0006/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP1 ICSP (unmatched) |

<a name="circuit-16"></a>
### Reset · BOOT0 · SPST_TACT-KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset · BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0033](../functional_block_programming_reset/example/example_0033/README.md) | BOOT0 SPST_TACT-KMR2 (unmatched) |

<a name="circuit-17"></a>
### Overcurrent · L1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Overcurrent · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0008](../functional_block_protection_overcurrent/example/example_0008/README.md) | L1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 provides SPI and reset. BOOT0 grounds RST. The tabs expose PD0/PD1 and UART. A5 senses VCC. X3 has two loads and CN1 is Mini-B.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 139 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | SPI programming | Access MISO, MOSI, SCK, reset and ground. Pin 2 has no assigned supply in this CAD. |
<!-- catalogue-blocks:end -->
