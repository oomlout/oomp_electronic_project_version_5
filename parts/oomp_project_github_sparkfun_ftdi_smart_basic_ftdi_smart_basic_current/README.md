# Hardware/FTDI_SmartBasic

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

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4, C5, C6 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D4 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R5 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| CLIENT0 | FTDI_BASICPTH | FTDI_BASIC | Component family was inferred, but package size was not. |
| HOST0 | FTDI_DEVICE | FTDI_DEVICE_SIDE | No supported OOMP component family could be inferred. |
| JP4 | USB Micro B | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| U1 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U2 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | TS3USB221A | QFN-10-RSE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/FTDI_SmartBasic)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_uart](../../navigation/board_pattern/usb_uart/README.md) / [multiplexer](../../navigation/board_pattern/usb_uart/multiplexer/README.md) / [sparkfun](../../navigation/board_pattern/usb_uart/multiplexer/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="FTDI Smart Basic modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · UART switching](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [switch](../../navigation/functional_block/communication/uart/switch/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/switch/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/communication/uart/switch/sparkfun/spar_40d394/README.md) | U3 TS3USB221A (unmatched) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_40d394/README.md) | U1 FT232RLSSOP (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/indicator/activity/sparkfun/spar_40d394/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_40d394_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_40d394_b3/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_40d394_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_40d394_b4/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5219 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/spar_40d394/README.md) | U2 MIC5219 3.3V (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C3 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/analog/capacitor/sparkfun/spar_40d394/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/configuration/strap/sparkfun/spar_40d394/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/connector/header/sparkfun/spar_40d394/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/connector/uart/sparkfun/spar_40d394/README.md) | CLIENT0 FTDI_BASICPTH (unmatched) |
| [B11 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_40d394_b11](../../navigation/functional_block/connector/uart/sparkfun/spar_40d394_b11/README.md) | HOST0 FTDI_DEVICE (unmatched) |
| [B12 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_40d394](../../navigation/functional_block/connector/usb/sparkfun/spar_40d394/README.md) | JP4 USB Micro B (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 switches CLIENT RX and TX between HOST and U1 UART paths. U3 does not switch JP4 USB data here.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 94 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
