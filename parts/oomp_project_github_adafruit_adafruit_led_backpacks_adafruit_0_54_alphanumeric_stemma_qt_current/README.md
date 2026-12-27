# Adafruit 0.54 Alphanumeric STEMMA QT

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_0_54_alphanumeric_stemma_qt_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_0_54_alphanumeric_stemma_qt_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 16 eligible references (56.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 30 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R6 | 4 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN1 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| CONN2 | STEMMA_I2C_QTRA | JST_SH4_RA | Component family was inferred, but package size was not. |
| D1 | CUS530 | SOD-323F | Component family was inferred, but package size was not. |
| D3 | CUS530 | SOD-323F | Component family was inferred, but package size was not. |
| LED1 | DISP_SEGMENT_STARBURST_DUAL_COMMONCATHODE | SEGMENT_STARTBUST_DUAL_KWA-541CBB | Component family was inferred, but package size was not. |
| LED2 | DISP_SEGMENT_STARBURST_DUAL_COMMONCATHODE | SEGMENT_STARTBUST_DUAL_KWA-541CBB | Component family was inferred, but package size was not. |
| U2 | HT16K33 | SOP28_300MIL_SKINNY | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **108 DRC violations** (29 errors and 79 warnings) and **19 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-LED-Backpacks)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_0_54_alphanumeric_stemma_qt_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 0.54 Alphanumeric STEMMA QT modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · HT16K33 scan](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [ht16k33](../../navigation/functional_block/display/led_driver/ht16k33/README.md) / [adafruit](../../navigation/functional_block/display/led_driver/ht16k33/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/display/led_driver/ht16k33/adafruit/adaf_4145b6/README.md) | U2 HT16K33 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B6 · Dual starburst display](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [adafruit](../../navigation/functional_block/display/segment/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/display/segment/adafruit/adaf_4145b6/README.md) | LED1 DISP_SEGMENT_STARBURST_DUAL_COMMONCATHODE (unmatched) |
| [B7 · Dual starburst display](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [adafruit](../../navigation/functional_block/display/segment/adafruit/README.md) / [adaf_4145b6_b7](../../navigation/functional_block/display/segment/adafruit/adaf_4145b6_b7/README.md) | LED2 DISP_SEGMENT_STARBURST_DUAL_COMMONCATHODE (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Scan address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/configuration/address/adafruit/adaf_4145b6/README.md) | [D1 CUS530](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R4 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R3 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R5 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus reference](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_4145b6/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_4145b6/README.md) | CONN1 STEMMA_I2C_QTRA (unmatched) · CONN2 STEMMA_I2C_QTRA (unmatched) · [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/indicator/activity/adafruit/adaf_4145b6/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · LEDJMP0 SOLDERJUMPERCLOSED (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4145b6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_4145b6](../../navigation/functional_block/analog/diode/adafruit/adaf_4145b6/README.md) | [D3 CUS530](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

VDDIO feeds QT and bus pulls. D3 anode is VDDIO, cathode V+ on the panel side. D1 is CUS530. D1 runs from COM0 to the address branches. Link states and diode suffix unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 107 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Display and bus supply | SCL/SDA pull to pin 4 VDDIO shared by both QT ports. Pin 5 V+ feeds U2 and reaches D3 cathode. |
<!-- catalogue-blocks:end -->
