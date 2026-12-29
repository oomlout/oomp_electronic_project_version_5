# Adafruit MPL115A2 Breakout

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

OOMP matched **9 of 10 eligible references (90.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$8, U$9 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | MPL115A2T1 | LGA8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MPL115A2-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_mpl115_a2_breakout_pcb_adafruit_mpl115_a2_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [atmospheric_pressure](../../navigation/board_pattern/sensor/environmental/atmospheric_pressure/README.md) / [example_0012](../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MPL115 A2 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0397/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0181/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0354/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0138/README.md) |

[Pullups · I²C](#circuit-1) | [Environmental sensor](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [I²C header](#circuit-5) | [Reset bias](#circuit-6)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0033](../functional_block_communication_i2c_pullups/example/example_0033/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Environmental sensor · U1 · MPL115A2T1

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [mpl115a2](../../navigation/functional_block/sensor/environmental/mpl115a2/README.md) / [example_0001](../functional_block_sensor_environmental_mpl115a2/example/example_0001/README.md)<br>↳ Local bypass · C2 1µF · VDD to GND | U1 MPL115A2T1 (unmatched) · [C2 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-3"></a>
### Capacitor · C1 · 1µF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0187](../functional_block_analog_capacitor/example/example_0187/README.md) | [C1 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0278](../functional_block_analog_rail_bias/example/example_0278/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### I²C header · JP1 · 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0497](../functional_block_connector_header/example/example_0497/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-6"></a>
### Reset bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a096&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0029](../functional_block_programming_reset_bias/example/example_0029/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 26 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
