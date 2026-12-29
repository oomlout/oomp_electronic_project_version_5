# Adafruit PowerRelay Wing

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

OOMP matched **7 of 11 eligible references (63.6%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | HEADER-1X3_508TERM | TERMBLOCK_1X3_5.08MM | Component family was inferred, but package size was not. |
| MS2 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-R | Component family was inferred, but package size was not. |
| U$1 | RELAY_G5LE | RELAY_G5LE-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Power-Relay-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_relay_feather_wing_pcb_adafruit_power_relay_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [relay](../../navigation/board_pattern/drive/relay/README.md) / [example_0002](../board_pattern_drive_relay/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Power Relay Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0561/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0626/README.md) |

[Relay](#circuit-1) | [Activity](#circuit-2) | [Strap](#circuit-3) | [Data only header](#circuit-4) | [GPIO header](#circuit-5) | [Terminal](#circuit-6) | [Reset](#circuit-7)

<a name="circuit-1"></a>
### Relay · U$1 · RELAY_G5LE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Relay · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [relay](../../navigation/functional_block/drive/relay/README.md) / [example_0003](../functional_block_drive_relay/example/example_0003/README.md) | U$1 RELAY_G5LE (unmatched) · Q1 MMBT2222 (unmatched) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-2"></a>
### Activity · D2 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0248](../functional_block_indicator_activity/example/example_0248/README.md) | [D2 RED](https://oom.lt/electronic_led_0805_red) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-3"></a>
### Strap · 11 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Strap · SJ16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0286](../functional_block_configuration_strap/example/example_0286/README.md) | SJ16 SOLDERJUMPER (unmatched) |
| [B4 · Strap · SJ17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0291](../functional_block_configuration_strap/example/example_0291/README.md) | SJ17 SOLDERJUMPER (unmatched) |
| [B5 · Strap · SJ18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0292](../functional_block_configuration_strap/example/example_0292/README.md) | SJ18 SOLDERJUMPER (unmatched) |
| [B6 · Strap · SJ19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0293](../functional_block_configuration_strap/example/example_0293/README.md) | SJ19 SOLDERJUMPER (unmatched) |
| [B7 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0294](../functional_block_configuration_strap/example/example_0294/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B8 · Strap · SJ20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0295](../functional_block_configuration_strap/example/example_0295/README.md) | SJ20 SOLDERJUMPER (unmatched) |
| [B9 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0296](../functional_block_configuration_strap/example/example_0296/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B10 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0287](../functional_block_configuration_strap/example/example_0287/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B11 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0288](../functional_block_configuration_strap/example/example_0288/README.md) | SJ7 SOLDERJUMPER (unmatched) |
| [B12 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0289](../functional_block_configuration_strap/example/example_0289/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B13 · Strap · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0290](../functional_block_configuration_strap/example/example_0290/README.md) | SJ9 SOLDERJUMPER (unmatched) |

<a name="circuit-4"></a>
### Data only header · JP2 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0878](../functional_block_connector_header/example/example_0878/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### GPIO header · MS2 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B15 · GPIO header · MS2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0017](../functional_block_connector_header_feather/example/example_0017/README.md)<br>MS2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS2 FEATHERWING (unmatched) |

<a name="circuit-6"></a>
### Terminal · JP1 · HEADER-1X3_508TERM

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0103](../functional_block_connector_terminal/example/example_0103/README.md) | JP1 HEADER-1X3_508TERM (unmatched) |

<a name="circuit-7"></a>
### Reset · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acfd49&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0067](../functional_block_programming_reset/example/example_0067/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

One coil sink. SJ1 selects the indicator. Eleven links may route RELAYSIGNAL. Inspect cut states. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 78 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Relay control | R1 feeds Q1 base from this contact. R2 returns it to GND. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B15) | Feather host | Relay control can use selectable GPIO, SCK or MOSI links. SW1 reaches reset. |
<!-- catalogue-blocks:end -->
