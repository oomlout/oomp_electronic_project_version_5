# Hardware/NanoBeacon/SparkFun NanoBeacon Board - IN100

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_nano_beacon_board_in100_spark_fun_nano_beacon_board_in100_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 68 other references. The PCB contains 63 footprints. The last render placed 8 component models. Check model coverage for BT1, U1, Y1, J3. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) | Vertical Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| R2 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | BATTERY-12MM_SMD_BOTH_PWR_PADS | BATTCON_12MM | No supported OOMP component family could be inferred. |
| U1 | IN100 | IN100 | No supported OOMP component family could be inferred. |
| Y1 | CRYSTAL-26MHZSMD-3.2X2.5 | CRYSTAL-SMD-3.2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_NanoBeacon_Board_-_IN100)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_nano_beacon_board_in100_spark_fun_nano_beacon_board_in100_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [beacon](../../navigation/board_pattern/radio/beacon/README.md) / [example_0002](../board_pattern_radio_beacon/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Nano Beacon Board IN100 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0336/README.md) · [UART](../interface_digital_uart/example/example_0173/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0249/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0284/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0292/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Enable](#circuit-2) | [I²C · JST](#circuit-3) | [Indicator](#circuit-4) | [Coin cell](#circuit-5) | [Crystal](#circuit-6) | [Radio](#circuit-7) | [Radio](#circuit-8) | [Supply select](#circuit-9) | [UART header](#circuit-10) | [GPIO header](#circuit-11) | [VCC rail bypass](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Pullups · I²C · R3 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0181](../functional_block_communication_i2c_pullups/example/example_0181/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) · [R4 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-2"></a>
### Enable · R2 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Enable · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0007](../functional_block_configuration_enable/example/example_0007/README.md) | [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · RST0 DNP (unmatched) |

<a name="circuit-3"></a>
### I²C · JST · J3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0083](../functional_block_connector_i2c_qwiic/example/example_0083/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J3 Vertical Qwiic Connector](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) |

<a name="circuit-4"></a>
### Indicator · D1 · DNP

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0216](../functional_block_indicator_status_power/example/example_0216/README.md) | D1 DNP (unmatched) · R1 DNP (unmatched) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Coin cell · BT1 · BATTERY-12MM_SMD_BOTH_PWR_PADS

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · BT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0024](../functional_block_battery_coin_cell/example/example_0024/README.md) | BT1 BATTERY-12MM_SMD_BOTH_PWR_PADS (unmatched) |

<a name="circuit-6"></a>
### Crystal · Y1 · CRYSTAL-26MHZSMD-3.2X2.5

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0106](../functional_block_clock_crystal/example/example_0106/README.md) | Y1 CRYSTAL-26MHZSMD-3.2X2.5 (unmatched) |

<a name="circuit-7"></a>
### Radio · E1 · ANTENNA-GROUNDEDTRACE-15.2MM-MIRROR

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Radio · E1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [example_0008](../functional_block_communication_radio_antenna/example/example_0008/README.md) | E1 ANTENNA-GROUNDEDTRACE-15.2MM-MIRROR (unmatched) |

<a name="circuit-8"></a>
### Radio · U1 · IN100

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [beacon](../../navigation/functional_block/communication/radio/beacon/README.md) / [in100](../../navigation/functional_block/communication/radio/beacon/in100/README.md) / [example_0001](../functional_block_communication_radio_beacon_in100/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND (inferred, 1.97 mm) | U1 IN100 (unmatched) |
| [B12 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1078](../functional_block_power_supply_bypass/example/example_1078/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Supply select · BUS0 · JUMPER-SMT_3_1-NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Supply select · BUS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0022](../functional_block_configuration_supply_select/example/example_0022/README.md) | BUS0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

<a name="circuit-10"></a>
### UART header · J1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · UART header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1827](../functional_block_connector_header/example/example_1827/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J1 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### GPIO header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1828](../functional_block_connector_header/example/example_1828/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J2 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### VCC rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1079](../functional_block_power_supply_bypass/example/example_1079/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |

<a name="circuit-13"></a>
### Test contacts · 3 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0723](../functional_block_test_contact/example/example_0723/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B15 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0724](../functional_block_test_contact/example/example_0724/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B16 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fd133&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0725](../functional_block_test_contact/example/example_0725/README.md) | TP3 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RF_TX reaches E1 directly. Y1 spans XO_N and XO_P. RTC pins are isolated. BUS0 selects the J3 rail from VCC or SW0. D1, R1 and RST0 read DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
