# Adafruit TPL5111 Reset Enable Timer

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

OOMP matched **7 of 11 eligible references (63.6%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$8, U$9 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | JSTPH2 | JSTPH2 | No supported OOMP component family could be inferred. |
| SW1 | MANUAL | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U1 | TPL5111DDC | SOT23-6 | No supported OOMP component family could be inferred. |
| VR1 | 200k | TRIMPOT_BOURNS_TC33X-2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TPL5111-Reset-Enable-Timer-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=594594) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tpl5111_reset_enable_timer_pcb_adafruit_tpl5111_reset_enable_timer_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [timer](../../navigation/board_pattern/clock/timer/README.md) / [adafruit](../../navigation/board_pattern/clock/timer/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit TPL5111 Reset Enable Timer modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Enable timer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=594594&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [tpl5111](../../navigation/functional_block/clock/timer/tpl5111/README.md) / [adafruit](../../navigation/functional_block/clock/timer/tpl5111/adafruit/README.md) / [adaf_594594](../../navigation/functional_block/clock/timer/tpl5111/adafruit/adaf_594594/README.md) | U1 TPL5111DDC (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R1 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Delay setting](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=594594&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [timing](../../navigation/functional_block/configuration/timing/README.md) / [adafruit](../../navigation/functional_block/configuration/timing/adafruit/README.md) / [adaf_594594](../../navigation/functional_block/configuration/timing/adafruit/adaf_594594/README.md) | VR1 200k (unmatched) · SJ2 SOLDERJUMPERCLOSED (unmatched) · SW1 MANUAL (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=594594&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_594594](../../navigation/functional_block/indicator/activity/adafruit/adaf_594594/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0805_green) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=594594&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_594594](../../navigation/functional_block/connector/battery/adafruit/adaf_594594/README.md) | B1 JSTPH2 (unmatched) |
| [B5 · Timer control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=594594&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_594594](../../navigation/functional_block/connector/header/adafruit/adaf_594594/README.md) | [JP1 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

EN and VDD share VBAT. SJ1 may indicate ENOUT. SW1 can drive DELAY to VBAT. R1 pulls DONE down.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Timer control | Pins 3 to 5 expose DELAY, ENOUT from DRVN and DONE. Pins 1 and 2 share B1. |
<!-- catalogue-blocks:end -->
