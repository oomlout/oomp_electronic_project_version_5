# Adafruit bq25185 with 5V Boost Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 34 eligible references (64.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 76 other references. The PCB contains 66 footprints. The last render placed 18 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C7, C8 | 5 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| FAULT0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R4 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12, R13, R16 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$9, U$10, U$11, U$12 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| D2 | NSR0320 | SOD-323_MINI | Component family was inferred, but package size was not. |
| IC1 | TPS61023 | SOT563 | No supported OOMP component family could be inferred. |
| IC2 | BQ25185 | WSON10 | No supported OOMP component family could be inferred. |
| L1 | 1uH | INDUCTOR_5045_SMALLTABS | Component family was inferred, but package size was not. |
| R1 | 600 | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 732K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R19 | 13K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R20 | 600 | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| VBAT0 | JST2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |
| X1 | 3.5mm 2p | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | USB C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **382 DRC violations** (94 errors and 288 warnings) and **51 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-bq25185-with-5V-Boost-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [charger](../../navigation/board_pattern/battery/charger/README.md) / [adafruit](../../navigation/board_pattern/battery/charger/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit bq25185 with 5 V Boost Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · BQ25185 charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [bq25185](../../navigation/functional_block/battery/charger/bq25185/README.md) / [adafruit](../../navigation/functional_block/battery/charger/bq25185/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/battery/charger/bq25185/adafruit/adaf_6839c7/README.md) | IC2 BQ25185 (unmatched) · [R19 13K](https://oom.lt/electronic_resistor_0402_13000_ohm) (candidate) · [R20 600](https://oom.lt/electronic_resistor_0402_600_ohm) (candidate) · [R1 600](https://oom.lt/electronic_resistor_0402_600_ohm) (candidate) · SJ1 SOLDERJUMPER_CLOSED (unmatched) · [R16 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · TPS61023 boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps61023](../../navigation/functional_block/power_supply/switching_converter/boost/tps61023/README.md) / [adafruit](../../navigation/functional_block/power_supply/switching_converter/boost/tps61023/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/power_supply/switching_converter/boost/tps61023/adafruit/adaf_6839c7/README.md) | IC1 TPS61023 (unmatched) · L1 1uH (unmatched) · [R2 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R3 732K](https://oom.lt/electronic_resistor_0402_732000_ohm) (candidate) · [R4 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B3 · Input selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_6839c7/README.md) | [D1 NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D2 NSR0320](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · USB C input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/connector/usb/adafruit/adaf_6839c7/README.md) | [X2 USB C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) · [R5 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R6 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B8 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_3246a5](../../navigation/functional_block/connector/battery/adafruit/adaf_3246a5/README.md) | VBAT0 JST2PH (unmatched) |
| [B9 · Charger access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/connector/header/adafruit/adaf_6839c7/README.md) | [JP3 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/connector/terminal/adafruit/adaf_6839c7/README.md) | X1 3.5mm 2p (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/indicator/status/power/adafruit/adaf_6839c7/README.md) | [LED3 GREEN](https://oom.lt/electronic_led_0603_green) · [R10 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6839c7](../../navigation/functional_block/indicator/activity/adafruit/adaf_6839c7/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0603) · [R12 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6839c7_b7](../../navigation/functional_block/indicator/activity/adafruit/adaf_6839c7_b7/README.md) | [FAULT0 RED](https://oom.lt/electronic_led_0603_red) · [R13 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

BQ25185 STAT1 reaches FAULT and STAT2 reaches CHG. SJ1 changes ISET via R1 in parallel with R20. The cut state is unknown. USB data bypasses the charger.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 97 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Charger access | VIN and USB VBUS feed D1/D2. Access D± on X2, VBAT, ground and IC1 enable and +5V output. |
<!-- catalogue-blocks:end -->
