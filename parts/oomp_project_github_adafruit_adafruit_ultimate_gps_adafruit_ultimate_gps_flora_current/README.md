# Adafruit Ultimate GPS Flora

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_flora_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_flora_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 13 eligible references (84.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 17 footprints. The last render placed 2 component models. Check model coverage for FB1, LED1, U$20, U1. The match total includes 7 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| GND0, GND1, RX0, TP1, TP4, TX0, UNK3V3IN0 | 7 | [`mechanical_mounting_hole_1_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| LED1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$20 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| U1 | FGPMMOPA6H | FGPMMOPA6H | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **82 DRC violations** (57 errors and 25 warnings) and **4 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Ultimate-GPS)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_flora_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [gps](../../navigation/board_pattern/radio/gps/README.md) / [example_0003](../board_pattern_radio_gps/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Ultimate GPS Flora modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0496/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0865/README.md) |

[Activity](#circuit-1) | [Sew tabs](#circuit-2) | [Radio](#circuit-3) | [U fl](#circuit-4) | [3.3V rail bypass](#circuit-5) | [Ferrite](#circuit-6)

<a name="circuit-1"></a>
### Activity · LED1 · FIX

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0300](../functional_block_indicator_activity/example/example_0300/README.md) | [LED1 FIX](https://oom.lt/electronic_led_0805) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Sew tabs · GND0 · SEWTAP-2.0IN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · GND0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0021](../functional_block_connector_sew_tab/example/example_0021/README.md) | [GND0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [GND1 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [RX0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [TP1 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [TP4 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [TX0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [UNK3V3IN0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) |

<a name="circuit-3"></a>
### Radio · U1 · FGPMMOPA6H

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [gps](../../navigation/functional_block/communication/radio/gps/README.md) / [example_0001](../functional_block_communication_radio_gps/example/example_0001/README.md) | U1 FGPMMOPA6H (unmatched) |

<a name="circuit-4"></a>
### U fl · U$20 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B4 · U fl · U$20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rf](../../navigation/functional_block/connector/rf/README.md) / [u_fl](../../navigation/functional_block/connector/rf/u_fl/README.md) / [example_0005](../functional_block_connector_rf_u_fl/example/example_0005/README.md) | [U$20 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-5"></a>
### 3.3V rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0717](../functional_block_power_supply_bypass/example/example_0717/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Ferrite · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f06207&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0095](../functional_block_power_supply_ferrite/example/example_0095/README.md) | FB1 Ferrite (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 RX and TX reach the sewing contacts. EX_ANT runs to U$20. FB1 feeds 3.3V. TP1 exposes VBACKUP separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
