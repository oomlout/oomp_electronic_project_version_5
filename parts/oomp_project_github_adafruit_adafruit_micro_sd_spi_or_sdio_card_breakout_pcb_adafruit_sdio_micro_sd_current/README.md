# Adafruit SDIO microSD

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_micro_sd_spi_or_sdio_card_breakout_pcb_adafruit_sdio_micro_sd_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_micro_sd_spi_or_sdio_card_breakout_pcb_adafruit_sdio_micro_sd_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 8 eligible references (75.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 12 footprints. The last render placed 3 component models. Check model coverage for X1, R1, R2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_47000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_47000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | unmatched |
| U$1, U$2 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R2 | 47K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| X1 | microSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **18 DRC violations** (2 errors and 16 warnings) and **9 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-MicroSD-SPI-or-SDIO-card-breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_micro_sd_spi_or_sdio_card_breakout_pcb_adafruit_sdio_micro_sd_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [storage](../../navigation/board_pattern/storage/README.md) / [example_0001](../board_pattern_storage/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit SDIO micro SD modules">](oomp_normalized/presentation/module_square.svg)

[Resistor network](#circuit-1) | [SPI header](#circuit-2) | [Microsd socket](#circuit-3) | [3.3V rail bypass](#circuit-4)

<a name="circuit-1"></a>
### Resistor network · 2 × 47K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0001](../functional_block_configuration_resistor_network/example/example_0001/README.md) | R2 47K (unmatched) |
| [B2 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0002](../functional_block_configuration_resistor_network/example/example_0002/README.md) | [R1 47K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_47000_ohm_8_pin) |

<a name="circuit-2"></a>
### SPI header · JP1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0007](../functional_block_connector_header/example/example_0007/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-3"></a>
### Microsd socket · X1 · microSD

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microsd socket · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microsd_socket](../../navigation/functional_block/connector/microsd_socket/README.md) / [example_0001](../functional_block_connector_microsd_socket/example/example_0001/README.md) | X1 microSD (unmatched) |

<a name="circuit-4"></a>
### 3.3V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01cf49&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R1 and R2 bias clock, data, command, CS and CARDDET. JP1 exposes DI, DO, DAT1 and DAT2. One R2 section has no assignments.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 41 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
