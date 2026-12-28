# Adafruit QT Py CH32V203

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 23 eligible references (52.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 48 footprints. The last render placed 10 component models. Check model coverage for JP3, IC2, LED1, JP1, B2, D1, CONN1, X6, B1, TP2, TP1, SWDIO0, SWCLK0.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | BTN_RST | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| B2 | BTN_BOOT | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| CONN1 | STEMMA_I2C_QTSKINNY | JST_SH4_SKINNY | Component family was inferred, but package size was not. |
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| IC2 | CH32V203G6U6_ | QFN28_4MM_0.4MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| SWCLK0 | SWCLK | B1,27 | No supported OOMP component family could be inferred. |
| SWDIO0 | SWDIO | B1,27 | No supported OOMP component family could be inferred. |
| TP1 | TESTPOINT_PLUS13 | TESTPOINT_PLUS_1X3MM | No supported OOMP component family could be inferred. |
| TP2 | TESTPOINT_MINUS | TESTPOINT_MINUS_1X3MM | No supported OOMP component family could be inferred. |
| X6 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **264 DRC violations** (151 errors and 113 warnings) and **26 unconnected items**. 14 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-QT-Py-CH32V203-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [ch32](../../navigation/board_pattern/mcu_breakout/ch32/README.md) / [example_0001](../board_pattern_mcu_breakout_ch32/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit QT Py CH32 V203 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0435/README.md) · [SPI](../interface_digital_spi/example/example_0195/README.md) · [UART](../interface_digital_uart/example/example_0231/README.md) · [USB data](../interface_digital_usb/example/example_0158/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0113/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0045/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0122/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0248/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0394/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0259/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0340/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0159/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0140/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[USB](#circuit-1) | [Boot](#circuit-2) | [Reset](#circuit-3) | [I²C · JST SH](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Diode](#circuit-7) | [Castellated](#circuit-8) | [Addressable LED](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Debug port](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### USB · X6 · USB TYPE C

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0070](../functional_block_connector_usb/example/example_0070/README.md) | X6 USB TYPE C (unmatched) · [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-2"></a>
### Boot · B2 · BTN_BOOT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Boot · B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0012](../functional_block_programming_boot/example/example_0012/README.md) | B2 BTN_BOOT (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-3"></a>
### Reset · B1 · BTN_RST

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reset · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0044](../functional_block_programming_reset/example/example_0044/README.md) | B1 BTN_RST (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-4"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0065](../functional_block_connector_i2c_stemma_qt/example/example_0065/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 STEMMA_I2C_QTSKINNY (unmatched) |

<a name="circuit-5"></a>
### Microcontroller · IC2 · CH32V203G6U6_

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch32v203](../../navigation/functional_block/controller/microcontroller/ch32v203/README.md) / [example_0001](../functional_block_controller_microcontroller_ch32v203/example/example_0001/README.md)<br>↳ Local bypass · C4 1uF · 3.3V to GND (inferred, 2.42 mm) | IC2 CH32V203G6U6_ (unmatched) |
| [B13 · Local bypass for IC2 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0026](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0026/README.md)<br>↳ Input bypass · C1 10uF · +5V to GND<br>↳ Input bypass · C3 1uF · +5V to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND (inferred, 1.84 mm) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Local bypass for U1 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0473](../functional_block_power_supply_bypass/example/example_0473/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Diode · D1 · NSR0320

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0109](../functional_block_analog_diode/example/example_0109/README.md) | D1 NSR0320 (unmatched) |

<a name="circuit-8"></a>
### Castellated · 2 × HEADER-1X7_CASTEL

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Castellated · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0015](../functional_block_connector_castellated/example/example_0015/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B9 · Castellated · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0016](../functional_block_connector_castellated/example/example_0016/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-9"></a>
### Addressable LED · LED1 · WS2812B_SK6805_1515

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0021](../functional_block_indicator_addressable_led/example/example_0021/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C2 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0104](../functional_block_power_supply_bypass/example/example_0104/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-11"></a>
### Debug port · SWCLK · SWDIO

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Debug port · SWCLK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0003](../functional_block_programming_debug_port/example/example_0003/README.md) | SWCLK0 SWCLK (unmatched) |
| [B15 · Debug port · SWDIO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0004](../functional_block_programming_debug_port/example/example_0004/README.md) | SWDIO0 SWDIO (unmatched) |

<a name="circuit-12"></a>
### Test contacts · 2 × TPB1,27 · TESTPOINT_MINUS + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0165](../functional_block_test_contact/example/example_0165/README.md) | TP2 TESTPOINT_MINUS (unmatched) |
| [B17 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0166](../functional_block_test_contact/example/example_0166/README.md) | TP1 TESTPOINT_PLUS13 (unmatched) |
| [B18 · Test contacts · BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0181](../functional_block_test_contact/example/example_0181/README.md) | BOOT0 TPB1,27 (unmatched) |
| [B19 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0182](../functional_block_test_contact/example/example_0182/README.md) | RST0 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

B2 pulls BOOT0 high and B1 grounds reset. SWCLK0 and SWDIO0 carry SWC and SWD. JP1 includes the bus and JP3 the SPI lines. GND covers IC2 pad 16 and THERMAL. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 122 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
