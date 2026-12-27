# Adafruit PiUART USB C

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$18 | 1 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ON/OFF0 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| T2 | DMG3415U | SOT-23 | No supported OOMP component family could be inferred. |
| U1 | CP2104 | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| U$9 | RASPBERRYPI_2X5 | RASPBERRYPI_2X5_THMSMT | No supported OOMP component family could be inferred. |
| X2 | USB_C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiUART-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_uart](../../navigation/board_pattern/usb_uart/README.md) / [raspberry_pi](../../navigation/board_pattern/usb_uart/raspberry_pi/README.md) / [adafruit](../../navigation/board_pattern/usb_uart/raspberry_pi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi UART USB C modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pi supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_0d8397/README.md) | T2 DMG3415U (unmatched) · ON/OFF0 EG1390 (unmatched) · SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_0d8397/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_29f99e](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_29f99e/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_0d8397/README.md) | [R1 5.1K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_5100_ohm_8_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/indicator/status/power/adafruit/adaf_0d8397/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B11 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/indicator/status/adafruit/adaf_0d8397/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) |
| [B12 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_0d8397_b12](../../navigation/functional_block/indicator/status/adafruit/adaf_0d8397_b12/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/analog/capacitor/adafruit/adaf_0d8397/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0d8397/README.md) | [R6 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0d8397_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0d8397_b6/README.md) | [R5 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_0d8397_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_0d8397_b7/README.md) | [R3 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Cp2104](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2104](../../navigation/functional_block/communication/usb_uart/cp2104/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/cp2104/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/communication/usb_uart/cp2104/adafruit/adaf_0d8397/README.md) | U1 CP2104 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [raspberry_pi](../../navigation/functional_block/connector/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/raspberry_pi/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/connector/raspberry_pi/adafruit/adaf_0d8397/README.md) | U$9 RASPBERRYPI_2X5 (unmatched) |
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_0d8397](../../navigation/functional_block/connector/usb/adafruit/adaf_0d8397/README.md) | [X2 USB_C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 TXD reaches Pi RXD and conversely. T2 switches VBUS to VIN and SJ1 links VIN to Pi supply. R1 also carries a CC return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 98 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
