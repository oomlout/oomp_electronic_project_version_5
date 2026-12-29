# Hardware/SparkFun_Beefcake_Relay_Control_Kit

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

OOMP matched **4 of 13 eligible references (30.8%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| U$3, U$4, U$5, U$7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1N4148 | DIODE-1N4148-KIT | Component family was inferred, but package size was not. |
| D2 | Zener | DIODE-1N4148-KIT | Component family was inferred, but package size was not. |
| J1 | M03-SCREW-5MM | SCREWTERMINAL-5MM-3 | No supported OOMP component family could be inferred. |
| J2 | M03SCREW | SCREWTERMINAL-3.5MM-3 | No supported OOMP component family could be inferred. |
| K1 | JQX-15F | RELAY-T90 | No supported OOMP component family could be inferred. |
| LED1 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| Q1 | 2N3904 | TO-92-EZ | Component family was inferred, but package size was not. |
| R1 | 1K | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R2 | 1K | AXIAL-0.3EZ | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Beefcake_Relay_Control_Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d41792) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_beefcake_relay_control_kit_spark_fun_beefcake_relay_control_kit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [relay](../../navigation/board_pattern/drive/relay/README.md) / [example_0007](../board_pattern_drive_relay/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Beefcake Relay Control Kit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0687/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0765/README.md) |

[Relay](#circuit-1) | [Activity](#circuit-2) | [Terminal](#circuit-3)

<a name="circuit-1"></a>
### Relay · K1 · JQX-15F

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Relay · K1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d41792&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [relay](../../navigation/functional_block/drive/relay/README.md) / [example_0007](../functional_block_drive_relay/example/example_0007/README.md) | K1 JQX-15F (unmatched) · Q1 2N3904 (unmatched) · R2 1K (unmatched) · D1 1N4148 (unmatched) · D2 Zener (unmatched) · JP1 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-2"></a>
### Activity · LED1 · LED5MM-KIT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d41792&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0869](../functional_block_indicator_activity/example/example_0869/README.md) | LED1 LED5MM-KIT (unmatched) · R1 1K (unmatched) |

<a name="circuit-3"></a>
### Terminal · M03-SCREW-5MM · M03SCREW

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d41792&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0234](../functional_block_connector_terminal/example/example_0234/README.md) | J1 M03-SCREW-5MM (unmatched) |
| [B4 · Terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d41792&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0235](../functional_block_connector_terminal/example/example_0235/README.md) | J2 M03SCREW (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

K1 JQX-15F uses T90 lands. D2 Zener uses 1N4148 kit lands. JP1 can bypass D2 between COIL and DIODENODE. Ratings and state unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 26 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
