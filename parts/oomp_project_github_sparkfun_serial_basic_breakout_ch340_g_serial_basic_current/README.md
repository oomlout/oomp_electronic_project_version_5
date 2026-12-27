# Hardware/Serial-Basic

[Functional blocks](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/functional_blocks.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **11 of 16 eligible references (68.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | microB | USB-B-MICRO-SMD_V03 | No supported OOMP component family could be inferred. |
| J2 | M06SMD-FEMALE-V2 | 1X06-SMD-FEMALE-V2 | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | CH340G | SO016 | No supported OOMP component family could be inferred. |
| U4 | 74LVC1G08SE | SOT353 | No supported OOMP component family could be inferred. |
| Y2 | 12MHz | CRYSTAL-SMD-3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Basic_Breakout-CH340G)

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/functional_blocks.html)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Serial Basic CH340G modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Clock](#clock-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Micro-B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [micro_b](../../navigation/functional_block/connector/usb/micro_b/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/micro_b/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/connector/usb/micro_b/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/connector/usb/micro_b/sparkfun/serial_basic/spar_14050/README.md) | J1 microB (unmatched) |
| [B3 · Serial header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart_six](../../navigation/functional_block/connector/header/uart_six/README.md) / [sparkfun](../../navigation/functional_block/connector/header/uart_six/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/connector/header/uart_six/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/connector/header/uart_six/sparkfun/serial_basic/spar_14050/README.md) | J2  (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CH340G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340g](../../navigation/functional_block/communication/usb_uart/ch340g/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ch340g/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/communication/usb_uart/ch340g/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/communication/usb_uart/ch340g/sparkfun/serial_basic/spar_14050/README.md) | U2 CH340G (unmatched) · [C6 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2112K](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/sparkfun/serial_basic/spar_14050/README.md) | [U1 AP2112-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · VCC select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [three_pad](../../navigation/functional_block/power_supply/rail_selector/three_pad/README.md) / [paste](../../navigation/functional_block/power_supply/rail_selector/three_pad/paste/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/three_pad/paste/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/power_supply/rail_selector/three_pad/paste/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/power_supply/rail_selector/three_pad/paste/sparkfun/serial_basic/spar_14050/README.md) | JP1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Activity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [dual](../../navigation/functional_block/indicator/activity/dual/README.md) / [buffered_rx](../../navigation/functional_block/indicator/activity/dual/buffered_rx/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/dual/buffered_rx/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/indicator/activity/dual/buffered_rx/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/indicator/activity/dual/buffered_rx/sparkfun/serial_basic/spar_14050/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [D2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · U4 74LVC1G08SE (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 12 MHz clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [12_mhz](../../navigation/functional_block/clock/crystal/12_mhz/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/12_mhz/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/clock/crystal/12_mhz/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/clock/crystal/12_mhz/sparkfun/serial_basic/spar_14050/README.md) | Y2 12MHz (unmatched) · [C4 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) · [C5 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) |
<!-- square:end -->
