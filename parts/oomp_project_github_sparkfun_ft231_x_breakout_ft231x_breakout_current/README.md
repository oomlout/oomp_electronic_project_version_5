# hardware/ft231x-breakout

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

OOMP matched **16 of 19 eligible references (84.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_47_pico_farad`](https://oom.lt/electronic_capacitor_0402_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP10, JP11 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| U1 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |
| X1 | USB-MICROB | USB-MICROB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/FT231X_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ft231_x_breakout_ft231x_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_uart](../../navigation/board_pattern/usb_uart/README.md) / [sparkfun](../../navigation/board_pattern/usb_uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ft231x breakout modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Level translation](#level-translation-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB minus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [single_rc](../../navigation/functional_block/communication/usb_filter/single_rc/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_filter/single_rc/sparkfun/README.md) / [spar_597d60](../../navigation/functional_block/communication/usb_filter/single_rc/sparkfun/spar_597d60/README.md) | [R1 27](https://oom.lt/electronic_resistor_0402_27_ohm) · [C4 47pF](https://oom.lt/electronic_capacitor_0402_47_pico_farad) |
| [B2 · USB plus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [single_rc](../../navigation/functional_block/communication/usb_filter/single_rc/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_filter/single_rc/sparkfun/README.md) / [spar_597d60_b2](../../navigation/functional_block/communication/usb_filter/single_rc/sparkfun/spar_597d60_b2/README.md) | [R2 27](https://oom.lt/electronic_resistor_0402_27_ohm) · [C3 47pF](https://oom.lt/electronic_capacitor_0402_47_pico_farad) |
| [B6 · Ft231](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231](../../navigation/functional_block/communication/usb_uart/ft231/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft231/sparkfun/README.md) / [spar_597d60_b6](../../navigation/functional_block/communication/usb_uart/ft231/sparkfun/spar_597d60_b6/README.md) | U1 FT231XS (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reset interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [reset](../../navigation/functional_block/level_translation/mosfet/reset/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/reset/sparkfun/README.md) / [spar_597d60](../../navigation/functional_block/level_translation/mosfet/reset/sparkfun/spar_597d60/README.md) | Q1 2N7002PW (unmatched) · [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_597d60](../../navigation/functional_block/indicator/activity/sparkfun/spar_597d60/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · SJ3 RXLED (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_597d60_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_597d60_b5/README.md) | [LED2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · SJ2 TXLED (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_597d60](../../navigation/functional_block/configuration/strap/sparkfun/spar_597d60/README.md) | SJ1 SOLDERJUMPER_2WAYS (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_597d60](../../navigation/functional_block/connector/header/sparkfun/spar_597d60/README.md) | [JP1 M06SIP-NS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_597d60_b9](../../navigation/functional_block/connector/header/sparkfun/spar_597d60_b9/README.md) | [JP10 M07NS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_597d60_b10](../../navigation/functional_block/connector/header/sparkfun/spar_597d60_b10/README.md) | [JP11 M07NS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B11 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_597d60_b11](../../navigation/functional_block/connector/usb/sparkfun/spar_597d60_b11/README.md) | X1 USB-MICROB (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e8b4db](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e8b4db/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c38e76_b7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c38e76_b7/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=597d60&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_66f9ca](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_66f9ca/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R1 and R2 are 27 ohm USB series elements. SJ1 chooses VOUT. Q1 links DTR to RESET with separate pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
