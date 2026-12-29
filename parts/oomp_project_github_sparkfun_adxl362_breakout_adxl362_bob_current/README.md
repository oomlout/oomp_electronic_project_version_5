# Hardware/ADXL362_BOB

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

OOMP matched **3 of 4 eligible references (75.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | ADXL362ADXL362-1{colon}1 | ADXL362-1_1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ADXL362_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ee3a8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adxl362_breakout_adxl362_bob_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [acceleration](../../navigation/board_pattern/sensor/motion/acceleration/README.md) / [example_0005](../board_pattern_sensor_motion_acceleration/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ADXL362 BOB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0120/README.md) |

[Motion sensor](#circuit-1) | [SPI header](#circuit-2) | [Power and data header](#circuit-3)

<a name="circuit-1"></a>
### Motion sensor · U1 · ADXL362ADXL362-1:1

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ee3a8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl362](../../navigation/functional_block/sensor/motion/adxl362/README.md) / [example_0001](../functional_block_sensor_motion_adxl362/example/example_0001/README.md)<br>↳ Local bypass · C1 .1uF · 3.3V to GND | U1 ADXL362ADXL362-1:1 (unmatched) · [C1 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### SPI header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ee3a8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1535](../functional_block_connector_header/example/example_1535/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-3"></a>
### Power and data header · JP2 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ee3a8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1536](../functional_block_connector_header/example/example_1536/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ADXL362 has separate SPI and interrupt headers. VDDIO and VS share 3.3V and C1. Original P$2/3/5/10/15 pads have no signal assignment.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 21 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | ADXL362 SPI | Pins 1–4 run to U1 CS, MISO, MOSI and SCLK at P$8, P$7, P$6 and P$4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Interrupts and supply | Pins 1–4 carry 3.3V, GND, INT1 and INT2. Both interrupt pins lead directly to U1. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP1.2 | Net-(U1-MISO) | U1.P$7 (MISO) | — | 7.67 |
| JP1.3 | Net-(U1-MOSI) | U1.P$6 (MOSI) | — | 8.07 |
| JP1.4 | Net-(U1-SCLK) | U1.P$4 (SCLK) | — | 6.18 |
| JP1.1 | Net-(U1-~{CS}) | U1.P$8 (~{CS}) | — | 7.70 |
| JP2.3 | Net-(U1-INT1) | U1.P$11 (INT1) | — | 4.18 |
| JP2.4 | Net-(U1-INT2) | U1.P$9 (INT2) | — | 5.78 |
<!-- catalogue-blocks:end -->
