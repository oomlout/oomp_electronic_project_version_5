# Adafruit Proto Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 41 eligible references (26.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 61 footprints. The last render placed 4 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| GNDSTRIP1, GNDSTRIP2, VCCSTRIP1, VCCSTRIP2 | 4 | [`mechanical_mounting_hole_1_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$3, U$24, U$43 | 3 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C-US025-025X050 | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | C-US025-025X050 | C025-025X050 | Component family was inferred, but package size was not. |
| IC1 | SMD-14 | SO-14NMW | No supported OOMP component family could be inferred. |
| LED1 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| LED2 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| M1 | ARDUINO_R3_ICSP | ARDUINOR3_ICSP | No supported OOMP component family could be inferred. |
| R1 | R-US_0207/5V | 0207_5V | Component family was inferred, but package size was not. |
| R2 | R-US_0207/5V | 0207_5V | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | Reset | B3F-10XX | No supported OOMP component family could be inferred. |
| U$5 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$10 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$11 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$12 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$13 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$14 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$15 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$17 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$18 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$20 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$21 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$22 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$23 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$26 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$28 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$29 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$30 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$31 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$32 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |
| U$33 | 3-STRIP | 3-STRIP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **721 DRC violations** (459 errors and 262 warnings) and **0 unconnected items**. 30 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_shield_pcb_adafruit_proto_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototype_shield](../../navigation/board_pattern/prototype_shield/README.md) / [adafruit](../../navigation/board_pattern/prototype_shield/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Proto Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/indicator/activity/adafruit/adaf_fd2db5/README.md) | LED1 LED3MM (unmatched) · R1 R-US_0207/5V (unmatched) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_fd2db5_b2](../../navigation/functional_block/indicator/activity/adafruit/adaf_fd2db5_b2/README.md) | LED2 LED3MM (unmatched) · R2 R-US_0207/5V (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/connector/arduino/adafruit/adaf_fd2db5/README.md) | M1 ARDUINO_R3_ICSP (unmatched) |
| [B4 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5/README.md) | U$16 PERFHOLE (unmatched) |
| [B5 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b5](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b5/README.md) | U$19 PERFHOLE (unmatched) |
| [B6 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b6](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b6/README.md) | U$2 PERFHOLE (unmatched) |
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b7](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b7/README.md) | U$25 PERFHOLE (unmatched) |
| [B8 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b8](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b8/README.md) | U$27 PERFHOLE (unmatched) |
| [B9 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b9](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b9/README.md) | U$34 PERFHOLE (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b10](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b10/README.md) | U$35 PERFHOLE (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b11](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b11/README.md) | U$37 PERFHOLE (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b12](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b12/README.md) | U$38 PERFHOLE (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b13](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b13/README.md) | U$39 PERFHOLE (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b14](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b14/README.md) | U$4 PERFHOLE (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b15](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b15/README.md) | U$40 PERFHOLE (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b16](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b16/README.md) | U$41 PERFHOLE (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b17](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b17/README.md) | U$6 PERFHOLE (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b18](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b18/README.md) | U$7 PERFHOLE (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b19](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b19/README.md) | U$8 PERFHOLE (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_fd2db5_b20](../../navigation/functional_block/connector/contact/adafruit/adaf_fd2db5_b20/README.md) | U$9 PERFHOLE (unmatched) |
| [B21 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/connector/header/adafruit/adaf_fd2db5/README.md) | [U$1 PINHD-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B22 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fd2db5_b22](../../navigation/functional_block/connector/header/adafruit/adaf_fd2db5_b22/README.md) | [JP9 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B23 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fd2db5_b23](../../navigation/functional_block/connector/header/adafruit/adaf_fd2db5_b23/README.md) | [JP1 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B24 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fd2db5_b24](../../navigation/functional_block/connector/header/adafruit/adaf_fd2db5_b24/README.md) | [JP4 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B25 · Package adapter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [package_adapter](../../navigation/functional_block/connector/package_adapter/README.md) / [adafruit](../../navigation/functional_block/connector/package_adapter/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/connector/package_adapter/adafruit/adaf_fd2db5/README.md) | IC1 SMD-14 (unmatched) |
| [B26 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5/README.md) | GNDSTRIP1 12-STRIP (unmatched) |
| [B27 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5/README.md) | GNDSTRIP2 12-STRIP (unmatched) |
| [B28 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5_b28](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5_b28/README.md) | VCCSTRIP1 12-STRIP (unmatched) |
| [B29 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5_b28](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5_b28/README.md) | VCCSTRIP2 12-STRIP (unmatched) |
| [B30 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5_b30](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5_b30/README.md) | U$24 5-STRIP (unmatched) |
| [B31 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5_b31](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5_b31/README.md) | U$3 5-STRIP (unmatched) |
| [B32 · Prototype strip](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [adafruit](../../navigation/functional_block/connector/prototype_strip/adafruit/README.md) / [adaf_fd2db5_b32](../../navigation/functional_block/connector/prototype_strip/adafruit/adaf_fd2db5_b32/README.md) | U$43 5-STRIP (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/input/switch/adafruit/adaf_fd2db5/README.md) | S1 Reset (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fd2db5/README.md) | C1 C-US025-025X050 (unmatched) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fd2db5/README.md) | C2 C-US025-025X050 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_fd2db5](../../navigation/functional_block/programming/reset/adafruit/adaf_fd2db5/README.md) | RESET0 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Twenty 3-STRIPs have no mapped pins or signal contacts. IC1 is an SMD-14 footprint with 14 individual hole taps. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 128 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [M1](oomp_normalized/presentation/functional_blocks.html#B3) | Arduino prototyping rows | Analog and digital positions fan out to prototyping contacts alongside power and ground. |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | Host digital row. Check individual D pins against M1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B22) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host rails, reset and the reserved contact reach M1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Digital I/O | Host digital row. Check individual D pins against M1. |
<!-- catalogue-blocks:end -->
