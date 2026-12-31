# Hardware/SparkFun_MicroViewUSB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 22 eligible references (86.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 28 footprints. The last render placed 13 component models. Check model coverage for D1, JP1, F1, D3, C4, D2, Q1, J1, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| D1 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q1 | 1 | [`electronic_transistor_sot_323_mosfet_n_channel_enhancement_mode_60_volt_310_milliamp_nexperia_2n7002pw_115`](https://oom.lt/electronic_transistor_sot_323_mosfet_n_channel_enhancement_mode_60_volt_310_milliamp_nexperia_2n7002pw_115) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r`](https://oom.lt/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 500mA | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| J1 | MICROVIEW-16ND | MV-DIP16-NODIMENSION | No supported OOMP component family could be inferred. |
| JP1 | USBA-SMD-MALE | USB-A-SMT-MALE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroView_USB_Programmer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [example_0003](../board_pattern_programming/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Micro View USB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0267/README.md) · [USB data](../interface_digital_usb/example/example_0183/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0411/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0457/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0467/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Usb filter](#circuit-2) | [Indicator](#circuit-3) | [Activity](#circuit-4) | [Usb uart](#circuit-5) | [Microview](#circuit-6) | [USB](#circuit-7) | [VUSB rail bypass](#circuit-8) | [3.3V rail bypass](#circuit-9) | [Overcurrent](#circuit-10)

<a name="circuit-1"></a>
### Reset · Q1 · 2N7002PW

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0168](../functional_block_programming_reset/example/example_0168/README.md) | [Q1 2N7002PW](https://oom.lt/electronic_transistor_sot_323_mosfet_n_channel_enhancement_mode_60_volt_310_milliamp_nexperia_2n7002pw_115) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Usb filter · 2 × 27

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [single_rc](../../navigation/functional_block/communication/usb_filter/single_rc/README.md) / [example_0003](../functional_block_communication_usb_filter_single_rc/example/example_0003/README.md) | [R6 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C2 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |
| [B3 · Usb filter · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [single_rc](../../navigation/functional_block/communication/usb_filter/single_rc/README.md) / [example_0004](../functional_block_communication_usb_filter_single_rc/example/example_0004/README.md) | [R7 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C3 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |

<a name="circuit-3"></a>
### Indicator · D1 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0266](../functional_block_indicator_status_power/example/example_0266/README.md) | [D1 GREEN](https://oom.lt/electronic_led_1206_green) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Activity · RED · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0660](../functional_block_indicator_activity/example/example_0660/README.md) | [D2 RED](https://oom.lt/electronic_led_1206_red) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0661](../functional_block_indicator_activity/example/example_0661/README.md) | [D3 Yellow](https://oom.lt/electronic_led_1206_yellow) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Usb uart · U1 · FT231XS

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [example_0008](../functional_block_communication_usb_uart_ft231/example/example_0008/README.md)<br>↳ Local bypass · C4 10uF · 5V to GND (inferred, 3.18 mm)<br>↳ Local bypass · C5 0.1uF · 5V to GND (inferred, 1.58 mm) | [U1 FT231XS](https://oom.lt/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r) |
| [B13 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1182](../functional_block_power_supply_bypass/example/example_1182/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |
| [B11 · Local bypass for U1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Microview · J1 · MICROVIEW-16ND

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Microview · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microview](../../navigation/functional_block/connector/microview/README.md) / [example_0002](../functional_block_connector_microview/example/example_0002/README.md) | J1 MICROVIEW-16ND (unmatched) |

<a name="circuit-7"></a>
### USB · JP1 · USBA-SMD-MALE

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0285](../functional_block_connector_usb/example/example_0285/README.md) | JP1 USBA-SMD-MALE (unmatched) |

<a name="circuit-8"></a>
### VUSB rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · VUSB rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1181](../functional_block_power_supply_bypass/example/example_1181/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### 3.3V rail bypass · C6 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Overcurrent · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ffbf1&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0048](../functional_block_protection_overcurrent/example/example_0048/README.md) | F1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 DTR drives Q1 source. C7 couples drain to J1 reset. Separate USB branches use 27 ohms and 47 pF.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 79 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
