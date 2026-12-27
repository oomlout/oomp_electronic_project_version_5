# Adafruit CH9102F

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

OOMP matched **18 of 20 eligible references (90.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$18, U$19 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | CH9102F | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| X2 | USB TYPE C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-WCH-CH9102F-Friend-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_wch_ch9102_f_friend_pcb_adafruit_ch9102_f_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_uart](../../navigation/board_pattern/usb_uart/README.md) / [adafruit](../../navigation/board_pattern/usb_uart/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit CH9102 F modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/indicator/activity/adafruit/adaf_3bc986/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_3bc986_b2](../../navigation/functional_block/indicator/activity/adafruit/adaf_3bc986_b2/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/analog/capacitor/adafruit/adaf_3bc986/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3bc986/README.md) | [R6 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3bc986_b5](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3bc986_b5/README.md) | [R5 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3bc986_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3bc986_b6/README.md) | [R3 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_3bc986_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_3bc986_b7/README.md) | [R4 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Usb uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/communication/usb_uart/adafruit/adaf_3bc986/README.md) | IC1 CH9102F (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/configuration/strap/adafruit/adaf_3bc986/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/connector/header/adafruit/adaf_3bc986/README.md) | [JP4 Control](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3bc986_b11](../../navigation/functional_block/connector/header/adafruit/adaf_3bc986_b11/README.md) | [JP1 FTDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3bc986_b12](../../navigation/functional_block/connector/header/adafruit/adaf_3bc986_b12/README.md) | [JP2 Modem](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B13 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/connector/usb/adafruit/adaf_3bc986/README.md) | [X2 USB TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3bc986](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3bc986/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3bc986_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3bc986_b15/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3bc986_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3bc986_b16/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bc986&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3bc986_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3bc986_b17/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 exposes TXD and RXD at JP1 and JP2. SJ1 selects VIO. Verify model before reuse.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 87 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

IC1 value CH9102F conflicts with CP2102N-24 symbol and CP2014VREG label.
<!-- catalogue-blocks:end -->
