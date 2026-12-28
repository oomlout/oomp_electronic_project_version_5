# Hardware/SparkFun_Venus_GPS_Logger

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

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J$1 | 1 | [`electronic_connector_sma_edge_mount`](https://oom.lt/electronic_connector_sma_edge_mount) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_inductor_0603_33_nano_henry`](https://oom.lt/electronic_inductor_0603_33_nano_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | Battery | S2B-PH | No supported OOMP component family could be inferred. |
| U1 | VENUS634SMD | LGA44 | No supported OOMP component family could be inferred. |
| U3 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | SPI_FLASH-X25XXSMD1 | SO08-EIAJ | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Venus_GPS_Logger_SMA)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_venus_gps_logger_sma_spark_fun_venus_gps_logger_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [logger](../../navigation/board_pattern/gnss/logger/README.md) / [example_0001](../board_pattern_gnss_logger/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Venus GPS Logger modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0344/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0536/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0598/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0395/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0522/README.md) |

[Reset bias](#circuit-1) | [Activity](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Gnss](#circuit-6) | [Radio](#circuit-7) | [Strap](#circuit-8) | [Coaxial](#circuit-9) | [Contact](#circuit-10) | [GPIO header](#circuit-11) | [UART header](#circuit-12) | [Spi flash](#circuit-13)

<a name="circuit-1"></a>
### Reset bias · R1 · 33k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0143](../functional_block_programming_reset_bias/example/example_0143/README.md) | [R1 33k](https://oom.lt/electronic_resistor_0603_33000_ohm) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Activity · LED3 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0767](../functional_block_indicator_activity/example/example_0767/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U3 · V_REG_LDOSMD

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0100](../functional_block_power_supply_linear_regulator/example/example_0100/README.md)<br>↳ Output bypass · C1 0.1uF · 3.3V to GND<br>↳ Output bypass · C2 10uF · 3.3V to GND | U3 V_REG_LDOSMD (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C4 · 22pF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1433](../functional_block_analog_capacitor/example/example_1433/README.md) | [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-5"></a>
### Rail bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1665](../functional_block_analog_rail_bias/example/example_1665/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Gnss · U1 · VENUS634SMD

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Gnss · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [venus634](../../navigation/functional_block/communication/gnss/venus634/README.md) / [example_0001](../functional_block_communication_gnss_venus634/example/example_0001/README.md) | U1 VENUS634SMD (unmatched) |

<a name="circuit-7"></a>
### Radio · U2 · 33nH

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Radio · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bias](../../navigation/functional_block/communication/radio/bias/README.md) / [example_0003](../functional_block_communication_radio_bias/example/example_0003/README.md) | [U2 33nH](https://oom.lt/electronic_inductor_0603_33_nano_henry) |

<a name="circuit-8"></a>
### Strap · Low Power Mode · VBAT Select

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0854](../functional_block_configuration_strap/example/example_0854/README.md) | JP4 Low Power Mode (unmatched) |
| [B9 · Strap · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0855](../functional_block_configuration_strap/example/example_0855/README.md) | JP5 VBAT Select (unmatched) |

<a name="circuit-9"></a>
### Coaxial · J$1 · SMA_EDGE

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Coaxial · J$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0012](../functional_block_connector_coaxial/example/example_0012/README.md) | [J$1 SMA_EDGE](https://oom.lt/electronic_connector_sma_edge_mount) |

<a name="circuit-10"></a>
### Contact · JP2 · Battery

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Contact · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0362](../functional_block_connector_contact/example/example_0362/README.md) | JP2 Battery (unmatched) |

<a name="circuit-11"></a>
### GPIO header · JP3 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2463](../functional_block_connector_header/example/example_2463/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 General](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-12"></a>
### UART header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2464](../functional_block_connector_header/example/example_2464/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 UART](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### Spi flash · U4 · SPI_FLASH-X25XXSMD1

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Spi flash · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [spi_flash](../../navigation/functional_block/memory/spi_flash/README.md) / [example_0002](../functional_block_memory_spi_flash/example/example_0002/README.md) | U4 SPI_FLASH-X25XXSMD1 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 RFIN and J$1 SIG share the antenna side of U2, a 33 nH feed from 3.3V. U4 shares CLK and CS with U1. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 85 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
