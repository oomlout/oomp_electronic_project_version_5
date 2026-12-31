# FabScan-Shield_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_fab_scan_shield_fab_scan_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_fab_scan_shield_fab_scan_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **8 of 33 eligible references (24.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1, D2, D3 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | UNO | UNO | No supported OOMP component family could be inferred. |
| C1 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| D1A0 | MA08-1 | MA08-1 | Component family was inferred, but package size was not. |
| D1B0 | MA08-1 | MA08-1 | Component family was inferred, but package size was not. |
| D2A0 | MA08-1 | MA08-1 | Component family was inferred, but package size was not. |
| D2B0 | MA08-1 | MA08-1 | Component family was inferred, but package size was not. |
| D3A0 | MA08-1 | MA08-1 | Component family was inferred, but package size was not. |
| D3B0 | MA08-1 | MA08-1 | Component family was inferred, but package size was not. |
| D4 | 1N4148 | DO35-7 | Component family was inferred, but package size was not. |
| D5 | DIODE-SOD106-R | SOD106-R | Component family was inferred, but package size was not. |
| LASER0 | MPT2 | 2POL254 | No supported OOMP component family could be inferred. |
| LED0 | MPT2 | 2POL254 | Component family was inferred, but package size was not. |
| M1 | MA04-1 | MA04-1 | No supported OOMP component family could be inferred. |
| M2 | MA04-1 | MA04-1 | No supported OOMP component family could be inferred. |
| M3 | MA04-1 | MA04-1 | No supported OOMP component family could be inferred. |
| R4 | 4k7 | 0204_7 | Component family was inferred, but package size was not. |
| RESET0 | SW_SMDS | SW_SMD4 | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| S2 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| S3 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| T1 | BC547 | TO92 | No supported OOMP component family could be inferred. |
| T2 | IRLML2502 | MICRO3 | No supported OOMP component family could be inferred. |
| VMOT0 | MPT2 | 2POL254 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/FabScan-Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_fab_scan_shield_fab_scan_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [stepper](../../navigation/board_pattern/drive/stepper/README.md) / [example_0012](../board_pattern_drive_stepper/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="FabScan-Shield_v10 modules">](oomp_normalized/presentation/module_square.svg)

[UNO control](#circuit-1) | [Motor input](#circuit-2) | [Channel A](#circuit-3) | [Channel B](#circuit-4) | [Channel C](#circuit-5) | [Light output](#circuit-6) | [Laser output](#circuit-7)

<a name="circuit-1"></a>
### UNO control · A1 · UNO

| Circuit and taxonomy | Components |
|---|---|
| [B1 · UNO control · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [example_0022](../functional_block_connector_arduino_shield/example/example_0022/README.md) | A1 UNO (unmatched) · RESET0 SW_SMDS (unmatched) |

<a name="circuit-2"></a>
### Motor input · VMOT0 · MPT2

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motor input · VMOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [distribution](../../navigation/functional_block/power_supply/distribution/README.md) / [example_0001](../functional_block_power_supply_distribution/example/example_0001/README.md) | VMOT0 MPT2 (unmatched) · J_VMOT0 SJ (unmatched) · C1 2uF (unmatched) · C2 2uF (unmatched) · C3 2uF (unmatched) |

<a name="circuit-3"></a>
### Channel A · D1A0 · MA08-1

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Channel A · D1A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [stepper](../../navigation/functional_block/drive/stepper/README.md) / [example_0002](../functional_block_drive_stepper/example/example_0002/README.md) | D1A0 MA08-1 (unmatched) · D1B0 MA08-1 (unmatched) · M1 MA04-1 (unmatched) · S1 MA03-1 (unmatched) · [D1 LEDCHIPLED_0603](https://oom.lt/electronic_led_0603) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Channel B · D2A0 · MA08-1

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Channel B · D2A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [stepper](../../navigation/functional_block/drive/stepper/README.md) / [example_0002](../functional_block_drive_stepper/example/example_0002/README.md) | D2A0 MA08-1 (unmatched) · D2B0 MA08-1 (unmatched) · M2 MA04-1 (unmatched) · S2 MA03-1 (unmatched) · [D2 LEDCHIPLED_0603](https://oom.lt/electronic_led_0603) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Channel C · D3A0 · MA08-1

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Channel C · D3A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [stepper](../../navigation/functional_block/drive/stepper/README.md) / [example_0002](../functional_block_drive_stepper/example/example_0002/README.md) | D3A0 MA08-1 (unmatched) · D3B0 MA08-1 (unmatched) · M3 MA04-1 (unmatched) · S3 MA03-1 (unmatched) · [D3 LEDCHIPLED_0603](https://oom.lt/electronic_led_0603) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Light output · T1 · BC547

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Light output · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [driver](../../navigation/functional_block/driver/README.md) / [led](../../navigation/functional_block/driver/led/README.md) / [example_0002](../functional_block_driver_led/example/example_0002/README.md) | T1 BC547 (unmatched) · T2 IRLML2502 (unmatched) · R4 4k7 (unmatched) · [R5 4k7](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R6 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · LED0 MPT2 (unmatched) |

<a name="circuit-7"></a>
### Laser output · D4 · 1N4148

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Laser output · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18a0d5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0056](../functional_block_connector_header_power_data/example/example_0056/README.md) | D4 1N4148 (unmatched) · D5 DIODE-SOD106-R (unmatched) · LASER0 MPT2 (unmatched) |

### Circuit diagrams

[UNO control](oomp_normalized/presentation/modules/B1.svg) · [Motor input](oomp_normalized/presentation/modules/B2.svg) · [Channel A](oomp_normalized/presentation/modules/B3.svg) · [Channel B](oomp_normalized/presentation/modules/B4.svg) · [Channel C](oomp_normalized/presentation/modules/B5.svg) · [Light output](oomp_normalized/presentation/modules/B6.svg) · [Laser output](oomp_normalized/presentation/modules/B7.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 9846220127](https://github.com/watterott/FabScan-Shield/tree/98462201277275e1984864bb9fe643d1af214db9) · [Source manifest](../../config/part_details/oomp_project_github_watterott_fab_scan_shield_fab_scan_shield_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 8 placements, 0 missing models and 0 placements to review. 25 footprints remain unmatched.

Original design from [watterott/FabScan-Shield](https://github.com/watterott/FabScan-Shield). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_fab_scan_shield_fab_scan_shield_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Three socket pairs route UNO control signals and VMOT to plug-in drivers. Motor windings terminate at M1 through M3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 146 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Driver sockets alone do not establish which driver is fitted. Check the VIN jumper, motor supply and optical outputs.
<!-- catalogue-blocks:end -->
