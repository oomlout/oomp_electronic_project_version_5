# Hardware/UART_Block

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

OOMP matched **16 of 21 eligible references (76.2%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R15 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_120000_ohm`](https://oom.lt/electronic_resistor_0603_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| U4 | 1 | [`electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt`](https://oom.lt/electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$3 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E1 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| JP2 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| L1 | INDUCTOR | INDUCTOR-SRP4020 | No supported OOMP component family could be inferred. |
| S1 | POWER | TACTILE_SWITCH-SMD-RIGHT-ANGLE | No supported OOMP component family could be inferred. |
| U1 | TXB0104PWRSOIC14 | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_UART_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_uart_block_uart_block_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [example_0017](../board_pattern_interface/example/example_0017/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="UART Block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0478/README.md) · [UART](../interface_digital_uart/example/example_0246/README.md) · [USB data](../interface_digital_usb/example/example_0170/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0375/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0419/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0427/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0368/README.md) |

[Switching converter](#circuit-1) | [Switch](#circuit-2) | [Switch](#circuit-3) | [Txb0104](#circuit-4) | [Activity](#circuit-5) | [UART header](#circuit-6) | [GPIO header](#circuit-7) | [Edison](#circuit-8)

<a name="circuit-1"></a>
### Switching converter · U4 · TPS62065

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62065](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/README.md) / [example_0003](../functional_block_power_supply_switching_converter_buck_tps62065/example/example_0003/README.md) | [U4 TPS62065](https://oom.lt/electronic_ic_power_management_buck_converter_adjustable_wson_8_2x2_mm_texas_instruments_tps62065dsgt) · L1 INDUCTOR (unmatched) · [R13 680k](https://oom.lt/electronic_resistor_0603_680000_ohm) · [R14 120k](https://oom.lt/electronic_resistor_0603_120000_ohm) · [C9 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Switch · Q1 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switch · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch](../../navigation/functional_block/power_supply/switch/README.md) / [example_0004](../functional_block_power_supply_switch/example/example_0004/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Switch · POWER · DPDT

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0557](../functional_block_input_switch/example/example_0557/README.md) | S1 POWER (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B9 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0558](../functional_block_input_switch/example/example_0558/README.md) | [S2 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-4"></a>
### Txb0104 · U1 · TXB0104PWRSOIC14

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Txb0104 · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [example_0005](../functional_block_level_translation_integrated_txb0104/example/example_0005/README.md)<br>↳ Local bypass · C2 0.1uF · 1.8V to GND | U1 TXB0104PWRSOIC14 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Activity · D3 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0623](../functional_block_indicator_activity/example/example_0623/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-6"></a>
### UART header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2109](../functional_block_connector_header/example/example_2109/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 M06SMD (unmatched) |

<a name="circuit-7"></a>
### GPIO header · U$3 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>U$3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [U$3 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-8"></a>
### Edison · E1 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Edison · E1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=754d32&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | E1 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

TXB0104 maps two Edison UART pairs to the VCC domain. S2 selects one pair. The TPS62065 feeds VSYS from VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 198 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Selectable UART | RXI/TXO pass via S2 to UART1 or UART2 on U1. VCC feeds U4. Two returns and one open pad. |
| [U$3](oomp_normalized/presentation/functional_blocks.html#B7) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP130/131 and GP134/135 feed the selector via U1. |
<!-- catalogue-blocks:end -->
