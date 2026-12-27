# Adafruit USB Isolator

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 25 eligible references (64.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 30 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C7, C8, C10 | 8 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C9 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R5 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R1 | 24 | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 24 | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 24 | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 24 | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SWITCH_DPDTEG1390 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | ADuM4160 | SOIC16WIDE | No supported OOMP component family could be inferred. |
| U2 | ADuM5000 | SOIC16WIDE | No supported OOMP component family could be inferred. |
| X2 | 05241 | USB_HOST-PTH | No supported OOMP component family could be inferred. |
| X3 | 06564 | USB-MINIB_LARGER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **61 DRC violations** (4 errors and 57 warnings) and **44 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Isolator-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [usb_isolator](../../navigation/board_pattern/usb_isolator/README.md) / [adafruit](../../navigation/board_pattern/usb_isolator/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit USB Isolator modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/indicator/activity/adafruit/adaf_5b8893/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0805_green) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Series](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/communication/usb/series/adafruit/adaf_5b8893/README.md) | [R1 24](https://oom.lt/electronic_resistor_0805_24_ohm) (candidate) |
| [B3 · Series](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series/adafruit/README.md) / [adaf_5b8893_b3](../../navigation/functional_block/communication/usb/series/adafruit/adaf_5b8893_b3/README.md) | [R2 24](https://oom.lt/electronic_resistor_0805_24_ohm) (candidate) |
| [B4 · Series](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series/adafruit/README.md) / [adaf_5b8893_b4](../../navigation/functional_block/communication/usb/series/adafruit/adaf_5b8893_b4/README.md) | [R3 24](https://oom.lt/electronic_resistor_0805_24_ohm) (candidate) |
| [B5 · Series](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series/adafruit/README.md) / [adaf_5b8893_b5](../../navigation/functional_block/communication/usb/series/adafruit/adaf_5b8893_b5/README.md) | [R4 24](https://oom.lt/electronic_resistor_0805_24_ohm) (candidate) |
| [B6 · Adum4160](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_isolator](../../navigation/functional_block/communication/usb_isolator/README.md) / [adum4160](../../navigation/functional_block/communication/usb_isolator/adum4160/README.md) / [adafruit](../../navigation/functional_block/communication/usb_isolator/adum4160/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/communication/usb_isolator/adum4160/adafruit/adaf_5b8893/README.md) | U1 ADuM4160 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/connector/usb/adafruit/adaf_5b8893/README.md) | X2 05241 (unmatched) |
| [B8 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_5b8893_b8](../../navigation/functional_block/connector/usb/adafruit/adaf_5b8893_b8/README.md) | X3 06564 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/input/switch/adafruit/adaf_5b8893/README.md) | SW1 SWITCH_DPDTEG1390 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_1edd22](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_1edd22/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893_b12/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893_b13/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893_b14](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893_b14/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893_b15/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893_b13/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_1edd22](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_1edd22/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5b8893_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5b8893_b18/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Isolated converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [isolated_converter](../../navigation/functional_block/power_supply/isolated_converter/README.md) / [adafruit](../../navigation/functional_block/power_supply/isolated_converter/adafruit/README.md) / [adaf_5b8893](../../navigation/functional_block/power_supply/isolated_converter/adafruit/adaf_5b8893/README.md) | U2 ADuM5000 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 UD pair faces X3 and DD pair faces X2. SW1 selects SPU and SPD on separate returns. U2 links VCC and AVCC domains. Isolation performance unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 83 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
