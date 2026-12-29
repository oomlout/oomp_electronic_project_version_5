# PCA9546 Breakout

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

OOMP matched **11 of 12 eligible references (91.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$4, U$5 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | PCA9546A TSSOP | TSSOP16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PCA9546-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c_multiplexer](../../navigation/board_pattern/interface/i2c_multiplexer/README.md) / [example_0002](../board_pattern_interface_i2c_multiplexer/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="PCA9546 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0047/README.md) |

[Rail bias](#circuit-1) | [Multiplexer · I²C](#circuit-2) | [Address](#circuit-3) | [Strap](#circuit-4) | [I²C header](#circuit-5) | [VCC rail bypass](#circuit-6) | [Reset bias](#circuit-7)

<a name="circuit-1"></a>
### Rail bias · 5 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0106](../functional_block_analog_rail_bias/example/example_0106/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0107](../functional_block_analog_rail_bias/example/example_0107/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0108](../functional_block_analog_rail_bias/example/example_0108/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0109](../functional_block_analog_rail_bias/example/example_0109/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0110](../functional_block_analog_rail_bias/example/example_0110/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Multiplexer · I²C · U2 · PCA9546A TSSOP

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Multiplexer · I²C · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [multiplexer](../../navigation/functional_block/communication/i2c/multiplexer/README.md) / [example_0001](../functional_block_communication_i2c_multiplexer/example/example_0001/README.md) | U2 PCA9546A TSSOP (unmatched) |

<a name="circuit-3"></a>
### Address · 3 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address · A2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0010](../functional_block_configuration_address/example/example_0010/README.md) | A2 SOLDERJUMPER (unmatched) |
| [B8 · Address · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0115](../functional_block_configuration_address/example/example_0115/README.md) | A0 SOLDERJUMPER (unmatched) |
| [B9 · Address · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0116](../functional_block_configuration_address/example/example_0116/README.md) | A1 SOLDERJUMPER (unmatched) |

<a name="circuit-4"></a>
### Strap · 2 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SCLPU0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0055](../functional_block_configuration_strap/example/example_0055/README.md) | SCLPU0 SOLDERJUMPERCLOSED (unmatched) |
| [B11 · Strap · SDAPU0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0056](../functional_block_configuration_strap/example/example_0056/README.md) | SDAPU0 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-5"></a>
### I²C header · 2 × 8 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0180](../functional_block_connector_header/example/example_0180/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B13 · I²C header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0181](../functional_block_connector_header/example/example_0181/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP4 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-6"></a>
### VCC rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Reset bias · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Reset bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=222e28&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0012](../functional_block_programming_reset_bias/example/example_0012/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 56 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
