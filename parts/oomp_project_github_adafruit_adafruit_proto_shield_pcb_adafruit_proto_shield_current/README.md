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

OOMP matched **11 of 41 eligible references (26.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 61 footprints. The last render placed 4 component models. Check model coverage for U$18, R1, C1, U$14, U$17, U$15, C2, LED1, U$23, U$29, S1, R2, U$31, U$26, U$5, U$22, M1, U$28, U$20, U$12, U$11, LED2, U$32, U$13, U$33, U$21, IC1, RESET0, U$10, U$30. The match total includes 7 mounting holes. The component BOM excludes them.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototype_shield](../../navigation/board_pattern/prototype_shield/README.md) / [example_0008](../board_pattern_prototype_shield/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Proto Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0821/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0917/README.md) |

[Activity](#circuit-1) | [Arduino shield](#circuit-2) | [Contact](#circuit-3) | [GPIO header](#circuit-4) | [Host breakout header](#circuit-5) | [Power and data header](#circuit-6) | [Package adapter](#circuit-7) | [Prototype strip](#circuit-8) | [Switch](#circuit-9) | [+5V rail bypass](#circuit-10) | [Reset](#circuit-11)

<a name="circuit-1"></a>
### Activity · 2 × LED3MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0341](../functional_block_indicator_activity/example/example_0341/README.md) | LED1 LED3MM (unmatched) · R1 R-US_0207/5V (unmatched) |
| [B2 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0342](../functional_block_indicator_activity/example/example_0342/README.md) | LED2 LED3MM (unmatched) · R2 R-US_0207/5V (unmatched) |

<a name="circuit-2"></a>
### Arduino shield · M1 · 38 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Arduino shield · M1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0027](../functional_block_connector_arduino/example/example_0027/README.md)<br>M1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | M1 ARDUINO_R3_ICSP (unmatched) |

<a name="circuit-3"></a>
### Contact · 17 × PERFHOLE

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Contact · U$16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0084](../functional_block_connector_contact/example/example_0084/README.md) | U$16 PERFHOLE (unmatched) |
| [B5 · Contact · U$19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0096](../functional_block_connector_contact/example/example_0096/README.md) | U$19 PERFHOLE (unmatched) |
| [B6 · Contact · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0097](../functional_block_connector_contact/example/example_0097/README.md) | U$2 PERFHOLE (unmatched) |
| [B7 · Contact · U$25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0098](../functional_block_connector_contact/example/example_0098/README.md) | U$25 PERFHOLE (unmatched) |
| [B8 · Contact · U$27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0099](../functional_block_connector_contact/example/example_0099/README.md) | U$27 PERFHOLE (unmatched) |
| [B9 · Contact · U$34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0100](../functional_block_connector_contact/example/example_0100/README.md) | U$34 PERFHOLE (unmatched) |
| [B10 · Contact · U$35](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0085](../functional_block_connector_contact/example/example_0085/README.md) | U$35 PERFHOLE (unmatched) |
| [B11 · Contact · U$37](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0086](../functional_block_connector_contact/example/example_0086/README.md) | U$37 PERFHOLE (unmatched) |
| [B12 · Contact · U$38](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0087](../functional_block_connector_contact/example/example_0087/README.md) | U$38 PERFHOLE (unmatched) |
| [B13 · Contact · U$39](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0088](../functional_block_connector_contact/example/example_0088/README.md) | U$39 PERFHOLE (unmatched) |
| [B14 · Contact · U$4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0089](../functional_block_connector_contact/example/example_0089/README.md) | U$4 PERFHOLE (unmatched) |
| [B15 · Contact · U$40](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0090](../functional_block_connector_contact/example/example_0090/README.md) | U$40 PERFHOLE (unmatched) |
| [B16 · Contact · U$41](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0091](../functional_block_connector_contact/example/example_0091/README.md) | U$41 PERFHOLE (unmatched) |
| [B17 · Contact · U$6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0092](../functional_block_connector_contact/example/example_0092/README.md) | U$6 PERFHOLE (unmatched) |
| [B18 · Contact · U$7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0093](../functional_block_connector_contact/example/example_0093/README.md) | U$7 PERFHOLE (unmatched) |
| [B19 · Contact · U$8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0094](../functional_block_connector_contact/example/example_0094/README.md) | U$8 PERFHOLE (unmatched) |
| [B20 · Contact · U$9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0095](../functional_block_connector_contact/example/example_0095/README.md) | U$9 PERFHOLE (unmatched) |

<a name="circuit-4"></a>
### GPIO header · 10 pads · 2.54 mm · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · GPIO header · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1263](../functional_block_connector_header/example/example_1263/README.md)<br>U$1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U$1 PINHD-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B24 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1266](../functional_block_connector_header/example/example_1266/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-5"></a>
### Host breakout header · JP9 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Host breakout header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1264](../functional_block_connector_header/example/example_1264/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP9 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-6"></a>
### Power and data header · JP1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1265](../functional_block_connector_header/example/example_1265/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-7"></a>
### Package adapter · IC1 · SMD-14

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Package adapter · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [package_adapter](../../navigation/functional_block/connector/package_adapter/README.md) / [example_0027](../functional_block_connector_package_adapter/example/example_0027/README.md) | IC1 SMD-14 (unmatched) |

<a name="circuit-8"></a>
### Prototype strip · 4 × 12-STRIP · 3 × 5-STRIP

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Prototype strip · GNDSTRIP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0001](../functional_block_connector_prototype_strip/example/example_0001/README.md) | [GNDSTRIP1 12-STRIP](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_plated) |
| [B27 · Prototype strip · GNDSTRIP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0001](../functional_block_connector_prototype_strip/example/example_0001/README.md) | [GNDSTRIP2 12-STRIP](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_plated) |
| [B28 · Prototype strip · VCCSTRIP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0002](../functional_block_connector_prototype_strip/example/example_0002/README.md) | [VCCSTRIP1 12-STRIP](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_plated) |
| [B29 · Prototype strip · VCCSTRIP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0002](../functional_block_connector_prototype_strip/example/example_0002/README.md) | [VCCSTRIP2 12-STRIP](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_plated) |
| [B30 · Prototype strip · U$24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0003](../functional_block_connector_prototype_strip/example/example_0003/README.md) | [U$24 5-STRIP](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) |
| [B31 · Prototype strip · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0004](../functional_block_connector_prototype_strip/example/example_0004/README.md) | [U$3 5-STRIP](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) |
| [B32 · Prototype strip · U$43](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [prototype_strip](../../navigation/functional_block/connector/prototype_strip/README.md) / [example_0005](../functional_block_connector_prototype_strip/example/example_0005/README.md) | [U$43 5-STRIP](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) |

<a name="circuit-9"></a>
### Switch · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0417](../functional_block_input_switch/example/example_0417/README.md) | S1 Reset (unmatched) |

<a name="circuit-10"></a>
### +5V rail bypass · 2 × C-US025-025X050

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B34 · +5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0801](../functional_block_power_supply_bypass/example/example_0801/README.md) | C1 C-US025-025X050 (unmatched) |
| [B35 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0801](../functional_block_power_supply_bypass/example/example_0801/README.md) | C2 C-US025-025X050 (unmatched) |

<a name="circuit-11"></a>
### Reset · RESET0 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd2db5&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0098](../functional_block_programming_reset/example/example_0098/README.md) | RESET0 Reset (unmatched) |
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
