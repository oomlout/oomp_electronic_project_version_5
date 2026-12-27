# Hardware/Qduino_Mini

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

OOMP matched **19 of 32 eligible references (59.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat20j`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 0.13_RGB_LEDPLCC | P-LCC-4-3 | Component family was inferred, but package size was not. |
| D3 | 0.13_RGB_LEDPLCC | P-LCC-4-3 | Component family was inferred, but package size was not. |
| J1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| Q1 | ZXMP6A13FTA | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | 1KΩ | 0603-ARV | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R2 | 1KΩ | 0603-ARV | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| S1 | POWER | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| U1 | ATMEGA32U41:1-LESS_PASTE | QFN-44-NOPAD_1_1-LESS_PASTE | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MAX17048 | DFN-8 | No supported OOMP component family could be inferred. |
| U4 | AP2112K-3.3TRG-1 | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | 8MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qduino_Mini_SFE)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qduino Mini modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Programming](#programming-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charge program](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_fa74d4/README.md) | U2 MCP73831 (unmatched) · SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) · [R5 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Fuel gauge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [fuel_gauge](../../navigation/functional_block/battery/fuel_gauge/README.md) / [sparkfun](../../navigation/functional_block/battery/fuel_gauge/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/battery/fuel_gauge/sparkfun/spar_fa74d4/README.md) | U3 MAX17048 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Input sources](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [sparkfun](../../navigation/functional_block/power_supply/source_selection/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/power_supply/source_selection/sparkfun/spar_8cdc26/README.md) | Q1 ZXMP6A13FTA (unmatched) · [D1 BAT20J](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat20j) |
| [B7 · AP2112K-3.3TRG-1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_8cdc26/README.md) | U4 AP2112K-3.3TRG-1 (unmatched) · [C7 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_90c707](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_90c707/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_8cdc26/README.md) | [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B26 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_8cdc26/README.md) | S1 POWER (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_fa74d4/README.md) | R2 1KΩ (unmatched) |
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_fa74d4_b4](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_fa74d4_b4/README.md) | R1 1KΩ (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_8cdc26/README.md) | [R11 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R12 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B15 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/spar_8cdc26/README.md) | [R3 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B16 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/README.md) / [spar_8cdc26_b16](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/spar_8cdc26_b16/README.md) | [R4 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATMEGA32U41:1-LESS_PASTE](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega32/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/controller/microcontroller/atmega32/sparkfun/spar_fa74d4/README.md) | U1 ATMEGA32U41:1-LESS_PASTE (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8cdc26/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8cdc26_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8cdc26_b9/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_8cdc26_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_8cdc26_b10/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_8cdc26/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B12 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_8cdc26/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/clock/resonator/sparkfun/spar_8cdc26/README.md) | Y1 8MHZ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/connector/battery/sparkfun/spar_8cdc26/README.md) | J1 LiPo (unmatched) |
| [B18 · Analog and digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8cdc26](../../navigation/functional_block/connector/header/sparkfun/spar_8cdc26/README.md) | [JP3 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B19 · I2C, SPI, UART and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/connector/header/sparkfun/spar_fa74d4/README.md) | [JP4 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B20 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/connector/usb/sparkfun/spar_fa74d4/README.md) | JP2 USB_MICROB_PLUGCONN-11752 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Rgb led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_fa74d4/README.md) | D2 0.13_RGB_LEDPLCC (unmatched) |
| [B22 · Rgb led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_fa74d4_b22](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_fa74d4_b22/README.md) | D3 0.13_RGB_LEDPLCC (unmatched) |
| [B23 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/indicator/status/sparkfun/spar_fa74d4/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa74d4&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_fa74d4](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_fa74d4/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4 takes serial, SPI, I2C and reset. JP3 brings out analog inputs. The gauge shares I2C. S1 switches INMOSFET to VINPUT. R1 serves the UART and charge LED, R2 serves GPIO and power indication. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 169 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Analog and digital I/O | A0 through A5 and D6, D8, D9 and D12 accompany VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | I2C, SPI, UART and GPIO | Access SDA/SCL, MOSI/MISO/SCK, RX/TX and D4/D5 beside reset, battery and USB supplies. |
<!-- catalogue-blocks:end -->
