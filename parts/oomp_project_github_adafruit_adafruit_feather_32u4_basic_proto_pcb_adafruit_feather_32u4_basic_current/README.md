# Adafruit Feather 32u4 Basic rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_32u4_basic_proto_pcb_adafruit_feather_32u4_basic_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_32u4_basic_proto_pcb_adafruit_feather_32u4_basic_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **20 of 28 eligible references (71.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 36 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C6, C8, C9 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C14 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R6, R9 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$31, U$32 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA32U4-MU | TQFN44_7MM | No supported OOMP component family could be inferred. |
| SW1 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| U2 | SPX3819-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X3 | microUSB | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **570 DRC violations** (94 errors and 476 warnings) and **24 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Feather-32u4-Basic-Proto-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_32u4_basic_proto_pcb_adafruit_feather_32u4_basic_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/avr/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Feather 32u4 Basic modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Usb filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [adafruit](../../navigation/functional_block/communication/usb_filter/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/communication/usb_filter/adafruit/adaf_512806/README.md) | X3 microUSB (unmatched) · [R4 22](https://oom.lt/electronic_resistor_0603_22_ohm) · [R5 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Voltage sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [voltage_sense](../../navigation/functional_block/battery/voltage_sense/README.md) / [adafruit](../../navigation/functional_block/battery/voltage_sense/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/battery/voltage_sense/adafruit/adaf_512806/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R6 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B3 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/battery/charger/adafruit/adaf_512806/README.md) | U3 MCP73831T-2ACI/OT (unmatched) · [R8 10K\](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/indicator/activity/adafruit/adaf_a3a917/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0805) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_512806_b6](../../navigation/functional_block/indicator/activity/adafruit/adaf_512806_b6/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATMEGA32U4-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/README.md) / [adaf_69c69d](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/adaf_69c69d/README.md) | IC1 ATMEGA32U4-MU (unmatched) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SPX3819-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [spx3819](../../navigation/functional_block/power_supply/linear_regulator/spx3819/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/spx3819/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/power_supply/linear_regulator/spx3819/adafruit/adaf_512806/README.md) | U2 SPX3819-3.3 (unmatched) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a3a917_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a3a917_b17/README.md) | [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [adafruit](../../navigation/functional_block/power_supply/enable/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/power_supply/enable/adafruit/adaf_512806/README.md) | [R9 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/analog/capacitor/adafruit/adaf_512806/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_a3a917](../../navigation/functional_block/analog/diode/adafruit/adaf_a3a917/README.md) | [D4 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/clock/resonator/adafruit/adaf_512806/README.md) | Y1 8MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/connector/battery/adafruit/adaf_47254b/README.md) | X1 JSTPH (unmatched) |
| [B12 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_512806](../../navigation/functional_block/connector/header/adafruit/adaf_512806/README.md) | [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B13 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_512806_b14](../../navigation/functional_block/connector/header/adafruit/adaf_512806_b14/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/programming/reset/adafruit/adaf_47254b/README.md) | SW1 SPST_TACT-KMR2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries SPI, analog and reset. JP3 exposes EN and battery access. Y1 clocks the AVR. JP3 pin net 9 taps the battery divider.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 136 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Control and status | Use the control or status pins · Exposes 2, 3, 5, 6, 9, 10, 11 and more · connects to IC1 ATMEGA32U4-MU / R3 100k |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes +3V3, 0, 1, A0, A1, A2, A3 and more · connects to IC1 ATMEGA32U4-MU / SW1 SPST_TACT-KMR2 |
<!-- catalogue-blocks:end -->
