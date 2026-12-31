# wings20

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_proto_screwshield_pcb_proto_screwshield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_proto_screwshield_pcb_proto_screwshield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 21 eligible references (66.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 22 footprints. The last render placed 4 component models. Check model coverage for R1, J1, JP6, W0, JP1, CN1, JP7, RESET0, JP5, Y0, Z0, R2, LED0, POWER0, X0, U$1, JP9.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2, JP8 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5, JP6, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP9, W0, X0, Y0, Z0 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | 1X4-3.5MM | 1X04-3.5MM | Component family was inferred, but package size was not. |
| LED0 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| POWER0 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| R1 | R-US_0207/10 | 0207_10 | Component family was inferred, but package size was not. |
| R2 | R-US_0207/10 | 0207_10 | Component family was inferred, but package size was not. |
| RESET0 | 10-XX | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| U$1 | ARDUINO-BPLACE | ARDUINO-BPLACE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **266 DRC violations** (0 errors and 266 warnings) and **60 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Screwshield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_screwshield_pcb_proto_screwshield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototyping](../../navigation/board_pattern/prototyping/README.md) / [example_0013](../board_pattern_prototyping/example/example_0013/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Proto Screwshield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0111/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0131/README.md) |

[Activity](#circuit-1) | [Indicator](#circuit-2) | [Arduino shield](#circuit-3) | [LED contact header](#circuit-4) | [Host breakout header](#circuit-5) | [Terminal](#circuit-6) | [Reset](#circuit-7)

<a name="circuit-1"></a>
### Activity · LED0 · LED3MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0042](../functional_block_indicator_activity/example/example_0042/README.md) | LED0 LED3MM (unmatched) · R1 R-US_0207/10 (unmatched) |

<a name="circuit-2"></a>
### Indicator · POWER0 · LED3MM

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · POWER0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0018](../functional_block_indicator_status_power/example/example_0018/README.md) | POWER0 LED3MM (unmatched) · R2 R-US_0207/10 (unmatched) |

<a name="circuit-3"></a>
### Arduino shield · U$1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Arduino shield · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0006](../functional_block_connector_arduino/example/example_0006/README.md)<br>U$1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$1 ARDUINO-BPLACE (unmatched) |

<a name="circuit-4"></a>
### LED contact header · 5 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LED contact header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0182](../functional_block_connector_header/example/example_0182/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP9 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · Host breakout header · W0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0186](../functional_block_connector_header/example/example_0186/README.md)<br>W0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [W0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B6 · Host breakout header · X0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0187](../functional_block_connector_header/example/example_0187/README.md)<br>X0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [X0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Host breakout header · Y0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0188](../functional_block_connector_header/example/example_0188/README.md)<br>Y0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [Y0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Host breakout header · Z0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0189](../functional_block_connector_header/example/example_0189/README.md)<br>Z0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [Z0 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### Host breakout header · 2 × 6 pads · 2.54 mm · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Host breakout header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0190](../functional_block_connector_header/example/example_0190/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B10 · Power and control header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0183](../functional_block_connector_header/example/example_0183/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP8 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B11 · Host breakout header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0184](../functional_block_connector_header/example/example_0184/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B12 · Host breakout header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0185](../functional_block_connector_header/example/example_0185/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-6"></a>
### Terminal · 3 × PINHD-1X8-3.5MM · 1X2-3.5MM + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0019](../functional_block_connector_terminal/example/example_0019/README.md) | [J1 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Terminal · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0020](../functional_block_connector_terminal/example/example_0020/README.md) | CN1 1X4-3.5MM (unmatched) |
| [B15 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0021](../functional_block_connector_terminal/example/example_0021/README.md) | [JP1 PINHD-1X6-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B16 · Terminal · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0022](../functional_block_connector_terminal/example/example_0022/README.md) | [JP5 PINHD-1X8-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B17 · Terminal · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0023](../functional_block_connector_terminal/example/example_0023/README.md) | [JP6 PINHD-1X8-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B18 · Terminal · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0024](../functional_block_connector_terminal/example/example_0024/README.md) | [JP7 PINHD-1X8-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-7"></a>
### Reset · RESET0 · 10-XX

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2336c5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0013](../functional_block_programming_reset/example/example_0013/README.md) | RESET0 10-XX (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and JP1/5/6/7 use 3.5 mm pitch. W through Z map to CN1. JP9 reaches LED0.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 109 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B3) | Arduino prototyping rows | Analog and digital positions fan out to prototyping contacts alongside power and ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B4) | LED contact | LED0 anode reaches JP9. |
| [W0](oomp_normalized/presentation/functional_blocks.html#B5) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [X0](oomp_normalized/presentation/functional_blocks.html#B6) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [Y0](oomp_normalized/presentation/functional_blocks.html#B7) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [Z0](oomp_normalized/presentation/functional_blocks.html#B8) | Host breakout | Four auxiliary contacts map individually to CN1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Host breakout | The host lines run to the 3.5 mm rows. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B10) | Power and control | 3V, VCC, VIN and RESET reach the power row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Host breakout | The host lines run to the 3.5 mm rows. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | The host lines run to the 3.5 mm rows. |
<!-- catalogue-blocks:end -->
