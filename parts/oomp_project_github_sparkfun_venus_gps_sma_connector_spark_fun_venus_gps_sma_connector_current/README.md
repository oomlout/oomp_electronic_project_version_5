# Hardware/SparkFun_Venus_GPS_SMA_Connector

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_sma_edge_mount`](https://oom.lt/electronic_connector_sma_edge_mount) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_33000_ohm`](https://oom.lt/electronic_resistor_0402_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | BAS16 | SOD-323 | Component family was inferred, but package size was not. |
| L1 | 33nH | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 0 | GND-JUMP | Component family was inferred, but package size was not. |
| U1 | VENUS638FLPX-L | VENUS638FLPX | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Venus_GPS_SMA_Connector)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_venus_gps_sma_connector_spark_fun_venus_gps_sma_connector_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [uart](../../navigation/board_pattern/gnss/uart/README.md) / [example_0002](../board_pattern_gnss_uart/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Venus GPS SMA Connector modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0356/README.md) · [UART](../interface_digital_uart/example/example_0186/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0270/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0305/README.md) |

[Reset bias](#circuit-1) | [Backup](#circuit-2) | [Activity](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Gnss](#circuit-7) | [Radio](#circuit-8) | [Strap](#circuit-9) | [Coaxial](#circuit-10) | [Data only header](#circuit-11) | [UART header](#circuit-12) | [Power and data header](#circuit-13) | [SPI header](#circuit-14) | [3.3V rail bypass](#circuit-15) | [VBAT rail bypass](#circuit-16)

<a name="circuit-1"></a>
### Reset bias · R1 · 33k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0111](../functional_block_programming_reset_bias/example/example_0111/README.md) | [R1 33k](https://oom.lt/electronic_resistor_0402_33000_ohm) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-2"></a>
### Backup · D1 · BAS16

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backup · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0013](../functional_block_battery_backup/example/example_0013/README.md) | D1 BAS16 (unmatched) · [R3 330](https://oom.lt/electronic_resistor_0402_330_ohm) · SJ3 BAT (unmatched) |

<a name="circuit-3"></a>
### Activity · LED1 · Red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0555](../functional_block_indicator_activity/example/example_0555/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R4 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-4"></a>
### Capacitor · C4 · 22pF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1060](../functional_block_analog_capacitor/example/example_1060/README.md) | [C4 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-5"></a>
### Rail bias · R7 · 0

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1267](../functional_block_analog_rail_bias/example/example_1267/README.md) | R7 0 (unmatched) |

<a name="circuit-6"></a>
### Resistor · 10K · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0730](../functional_block_analog_resistor/example/example_0730/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0731](../functional_block_analog_resistor/example/example_0731/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-7"></a>
### Gnss · U1 · VENUS638FLPX-L

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gnss · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [venus638](../../navigation/functional_block/communication/gnss/venus638/README.md) / [example_0001](../functional_block_communication_gnss_venus638/example/example_0001/README.md) | U1 VENUS638FLPX-L (unmatched) |

<a name="circuit-8"></a>
### Radio · L1 · 33nH

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Radio · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bias](../../navigation/functional_block/communication/radio/bias/README.md) / [example_0001](../functional_block_communication_radio_bias/example/example_0001/README.md) | L1 33nH (unmatched) |

<a name="circuit-9"></a>
### Strap · BTS · PSE

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0664](../functional_block_configuration_strap/example/example_0664/README.md) | SJ1 BTS (unmatched) |
| [B11 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0665](../functional_block_configuration_strap/example/example_0665/README.md) | SJ2 PSE (unmatched) |

<a name="circuit-10"></a>
### Coaxial · JP5 · SMA_EDGE

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Coaxial · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0009](../functional_block_connector_coaxial/example/example_0009/README.md) | [JP5 SMA_EDGE](https://oom.lt/electronic_connector_sma_edge_mount) |

<a name="circuit-11"></a>
### Data only header · JP4 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1869](../functional_block_connector_header/example/example_1869/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 AUX](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-12"></a>
### UART header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1870](../functional_block_connector_header/example/example_1870/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 MAIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### Power and data header · JP2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1871](../functional_block_connector_header/example/example_1871/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 MISC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-14"></a>
### SPI header · JP3 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · SPI header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1872](../functional_block_connector_header/example/example_1872/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP3 SPI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-15"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B19 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0957](../functional_block_power_supply_bypass/example/example_0957/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-16"></a>
### VBAT rail bypass · 0.1uF · DNP

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · VBAT rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1091](../functional_block_power_supply_bypass/example/example_1091/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · VBAT rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=565307&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1092](../functional_block_power_supply_bypass/example/example_1092/README.md) | C7 DNP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R7 links RFGND and GND. L1 feeds ANT. JP3 carries SPI. R6 couples JP1 RX01 to U1 RX0.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
