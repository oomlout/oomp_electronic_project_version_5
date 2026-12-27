# Adafruit Pixel Shifter

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pixel_shifter_pcb_adafruit_pixel_shifter_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pixel_shifter_pcb_adafruit_pixel_shifter_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 14 eligible references (71.4%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 18 footprints. The last render placed 8 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$6, U$9 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | AP3602 | SOT23-6 | No supported OOMP component family could be inferred. |
| IC2 | 74HCT2G34 | SC70-6L | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| U1 | 74LVC1G04 | SC70-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **140 DRC violations** (12 errors and 128 warnings) and **10 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Pixel-Shifter-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pixel_shifter_pcb_adafruit_pixel_shifter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [level_shifter](../../navigation/board_pattern/lighting/level_shifter/README.md) / [adafruit](../../navigation/board_pattern/lighting/level_shifter/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pixel Shifter modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Level translation](#level-translation-blocks) | [Logic](#logic-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · AP3602 pump](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [ap3602](../../navigation/functional_block/power_supply/charge_pump/ap3602/README.md) / [adafruit](../../navigation/functional_block/power_supply/charge_pump/ap3602/adafruit/README.md) / [adaf_f8ff1a](../../navigation/functional_block/power_supply/charge_pump/ap3602/adafruit/adaf_f8ff1a/README.md) | IC1 AP3602 (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pixel buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hct2g34](../../navigation/functional_block/level_translation/integrated/74hct2g34/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hct2g34/adafruit/README.md) / [adaf_f8ff1a](../../navigation/functional_block/level_translation/integrated/74hct2g34/adafruit/adaf_f8ff1a/README.md) | IC2 74HCT2G34 (unmatched) · [R1 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0402_100_ohm) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Inverted data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [74lvc1g04](../../navigation/functional_block/logic/inverter/74lvc1g04/README.md) / [adafruit](../../navigation/functional_block/logic/inverter/74lvc1g04/adafruit/README.md) / [adaf_f8ff1a](../../navigation/functional_block/logic/inverter/74lvc1g04/adafruit/adaf_f8ff1a/README.md) | U1 74LVC1G04 (unmatched) · [R3 100](https://oom.lt/electronic_resistor_0402_100_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [adafruit](../../navigation/functional_block/configuration/supply_select/adafruit/README.md) / [adaf_f8ff1a](../../navigation/functional_block/configuration/supply_select/adafruit/adaf_f8ff1a/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_f8ff1a](../../navigation/functional_block/connector/terminal/adafruit/adaf_f8ff1a/README.md) | [JP1 1x4_2.54mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_f8ff1a_b6](../../navigation/functional_block/connector/terminal/adafruit/adaf_f8ff1a_b6/README.md) | [JP4 1x4_2.54mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ff1a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_f8ff1a](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_f8ff1a/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC2 is labelled 74HCT2G34. JP4 brings CLK and DAT in. JP1 has true and inverted data. SJ1 powers LED1, whose DO has no peer.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 43 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B7)

Input side · JP1.3, R2.2 (100, other side IC2.6, U1.2)

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
