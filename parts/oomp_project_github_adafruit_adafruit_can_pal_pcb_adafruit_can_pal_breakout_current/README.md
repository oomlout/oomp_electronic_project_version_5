# Adafruit CAN Pal Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 13 eligible references (61.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 30 footprints. The last render placed 5 component models. Check model coverage for R10, IC1, SW2, R11, X4, IC3. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0603_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C16, C17 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C18 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC3 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | TJA1051T/3 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| R10 | 60 ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 60 ohm | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| SW2 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| X4 | 3.5mm Terminal | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **44 DRC violations** (15 errors and 29 warnings) and **6 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-CAN-Pal-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [example_0005](../board_pattern_interface/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit CAN Pal Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0148/README.md) · [CAN](../interface_industrial_can/example/example_0003/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0256/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0228/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Can](#circuit-1) | [Charge pump](#circuit-2) | [Can](#circuit-3) | [CAN header](#circuit-4) | [Terminal](#circuit-5) | [5.0V rail bypass](#circuit-6)

<a name="circuit-1"></a>
### Can · SW2 · EG1390

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Can · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [split_termination](../../navigation/functional_block/communication/can/split_termination/README.md) / [example_0001](../functional_block_communication_can_split_termination/example/example_0001/README.md) | SW2 EG1390 (unmatched) · R10 60 ohm (unmatched) · R11 60 ohm (unmatched) · [C1 4.7nF](https://oom.lt/electronic_capacitor_0603_4_7_nano_farad) |

<a name="circuit-2"></a>
### Charge pump · IC3 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge pump · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0005](../functional_block_power_supply_charge_pump/example/example_0005/README.md) | [IC3 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C18 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-3"></a>
### Can · IC1 · TJA1051T/3

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Can · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [transceiver](../../navigation/functional_block/communication/can/transceiver/README.md) / [example_0002](../functional_block_communication_can_transceiver/example/example_0002/README.md)<br>↳ Local bypass · C17 10uF · VCC to GND (inferred, 2.98 mm) | IC1 TJA1051T/3 (unmatched) |
| [B7 · Local bypass for IC1 (inferred) · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C17 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### CAN header · JP2 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · CAN header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0394](../functional_block_connector_header/example/example_0394/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [can](../../navigation/functional_block/connector/can/README.md) / [header](../../navigation/functional_block/connector/can/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/can/header/2_54_mm/README.md) | [JP2 HEADER-1X770MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-5"></a>
### Terminal · X4 · 3.5mm Terminal

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Terminal · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0048](../functional_block_connector_terminal/example/example_0048/README.md) | X4 3.5mm Terminal (unmatched) |

<a name="circuit-6"></a>
### 5.0V rail bypass · C16 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 5.0V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=468122&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0425](../functional_block_power_supply_bypass/example/example_0425/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Board text and schematic value support TJA1051T/3. Library symbol differs. Verify fitted identity.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 42 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
