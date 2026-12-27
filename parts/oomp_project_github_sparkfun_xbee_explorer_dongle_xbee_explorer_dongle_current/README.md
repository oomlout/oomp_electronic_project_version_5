# Hardware/XBee-Explorer-Dongle

[Functional blocks](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/functional_blocks.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **21 of 27 eligible references (77.8%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C11, C14 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R11 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$9, U$10, U$11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| JP4 | USB-A-H | USB-A-H | No supported OOMP component family could be inferred. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U2 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U3 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | FTS31XS-U | SSOP20_L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee_Explorer_Dongle)

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/functional_blocks.html)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="XBee Explorer Dongle modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_a](../../navigation/functional_block/connector/usb/type_a/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/type_a/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/connector/usb/type_a/sparkfun/xbee_explorer/README.md) / [spar_11697](../../navigation/functional_block/connector/usb/type_a/sparkfun/xbee_explorer/spar_11697/README.md) | JP4 USB-A-H (unmatched) |
| [B8 · Breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [xbee](../../navigation/functional_block/connector/header/xbee/README.md) / [sparkfun](../../navigation/functional_block/connector/header/xbee/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/connector/header/xbee/sparkfun/xbee_explorer/README.md) / [spar_11812](../../navigation/functional_block/connector/header/xbee/sparkfun/xbee_explorer/spar_11812/README.md) | [JP2 M111X11_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) · [JP3 M111X11_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Data filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [dual_rc](../../navigation/functional_block/communication/usb_filter/dual_rc/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_filter/dual_rc/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/communication/usb_filter/dual_rc/sparkfun/xbee_explorer/README.md) / [spar_11812](../../navigation/functional_block/communication/usb_filter/dual_rc/sparkfun/xbee_explorer/spar_11812/README.md) | [R5 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C3 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [R2 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C4 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |
| [B3 · FT231XS ?](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231xs_unresolved](../../navigation/functional_block/communication/usb_uart/ft231xs_unresolved/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft231xs_unresolved/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/communication/usb_uart/ft231xs_unresolved/sparkfun/xbee_explorer/README.md) / [spar_11697](../../navigation/functional_block/communication/usb_uart/ft231xs_unresolved/sparkfun/xbee_explorer/spar_11697/README.md) | U4 FTS31XS-U (unmatched) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · XBee socket](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [xbee](../../navigation/functional_block/communication/radio/xbee/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/xbee/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/communication/radio/xbee/sparkfun/xbee_explorer/README.md) / [spar_11812](../../navigation/functional_block/communication/radio/xbee/sparkfun/xbee_explorer/spar_11812/README.md) | U2 XBEE-1B3 (unmatched) · S2 Reset (unmatched) |
| [B7 · Control links](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [xbee](../../navigation/functional_block/communication/handshake/xbee/README.md) / [sparkfun](../../navigation/functional_block/communication/handshake/xbee/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/communication/handshake/xbee/sparkfun/xbee_explorer/README.md) / [spar_11697](../../navigation/functional_block/communication/handshake/xbee/sparkfun/xbee_explorer/spar_11697/README.md) | SJ2 RSSI (unmatched) · SJ3 RSSI (unmatched) · SJ4 RSSI (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5219](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5219/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5219/sparkfun/xbee_explorer/README.md) / [spar_11812](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5219/sparkfun/xbee_explorer/spar_11812/README.md) | U3 MIC5219 3.3V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicators](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [xbee](../../navigation/functional_block/indicator/status/xbee/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/xbee/sparkfun/README.md) / [xbee_explorer](../../navigation/functional_block/indicator/status/xbee/sparkfun/xbee_explorer/README.md) / [spar_11697](../../navigation/functional_block/indicator/status/xbee/sparkfun/xbee_explorer/spar_11697/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D4 RED](https://oom.lt/electronic_led_0603_red) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R4 330](https://oom.lt/electronic_resistor_0603_330_ohm) · SJ1 RSSI (unmatched) |
<!-- square:end -->
