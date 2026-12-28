# Adafruit-BeagleBone-ProtoBoard-v0.1

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_beagle_bone_proto_board_pcb_adafruit_beagle_bone_proto_board_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_beagle_bone_proto_board_pcb_adafruit_beagle_bone_proto_board_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **29 of 32 eligible references (90.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 33 footprints. The last render placed 27 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_23_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5, JP6, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19, JP20, JP21, JP22, JP23 | 15 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP7, JP8, JP24 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP9, JP10 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP26 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP34, JP35 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$22, U$23 | 2 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | BREAKOUT_SOIC8 | BREAKOUT_SOIC8 | No supported OOMP component family could be inferred. |
| U2 | BREAKOUT_SOT23-6 | BREAKOUT_SOT23-6 | No supported OOMP component family could be inferred. |
| U$2 | BEAGLEBONE_OUTLINE | BEAGLEBONE_SHIELD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **128 DRC violations** (10 errors and 118 warnings) and **0 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-BeagleBone-ProtoBoard-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_beagle_bone_proto_board_pcb_adafruit_beagle_bone_proto_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototyping](../../navigation/board_pattern/prototyping/README.md) / [adafruit](../../navigation/board_pattern/prototyping/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Beagle Bone Proto Board modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Beaglebone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [beaglebone](../../navigation/functional_block/connector/beaglebone/README.md) / [example_0001](../functional_block_connector_beaglebone/example/example_0001/README.md) | U$2 BEAGLEBONE_OUTLINE (unmatched) |
| [B2 · Breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakout](../../navigation/functional_block/connector/breakout/README.md) / [example_0001](../functional_block_connector_breakout/example/example_0001/README.md) | U1 BREAKOUT_SOIC8 (unmatched) |
| [B3 · Breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakout](../../navigation/functional_block/connector/breakout/README.md) / [example_0002](../functional_block_connector_breakout/example/example_0002/README.md) | U2 BREAKOUT_SOT23-6 (unmatched) |
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP11 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP12 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP13 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP14 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP15 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP16 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP17 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP18 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP19 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP20 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP21 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B15 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP22 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP23 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B17 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP5 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B18 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0502](../functional_block_connector_header/example/example_0502/README.md) | [JP6 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B19 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0503](../functional_block_connector_header/example/example_0503/README.md) | [JP1 HEADER-1X23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B20 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0504](../functional_block_connector_header/example/example_0504/README.md) | [JP2 HEADER-1X23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B21 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0505](../functional_block_connector_header/example/example_0505/README.md) | [JP3 HEADER-1X23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B22 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0506](../functional_block_connector_header/example/example_0506/README.md) | [JP4 HEADER-1X23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B23 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0507](../functional_block_connector_header/example/example_0507/README.md) | [JP34 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B24 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0508](../functional_block_connector_header/example/example_0508/README.md) | [JP35 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B25 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0509](../functional_block_connector_header/example/example_0509/README.md) | [JP10 HEADER-1X476MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B26 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0510](../functional_block_connector_header/example/example_0510/README.md) | [JP9 HEADER-1X476MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B27 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0511](../functional_block_connector_header/example/example_0511/README.md) | [JP26 HEADER-1X676MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B28 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0512](../functional_block_connector_header/example/example_0512/README.md) | [JP7 V_3.3V](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B29 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0513](../functional_block_connector_header/example/example_0513/README.md) | [JP24 V_5V](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B30 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61baf1&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0514](../functional_block_connector_header/example/example_0514/README.md) | [JP8 V_GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 407 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
