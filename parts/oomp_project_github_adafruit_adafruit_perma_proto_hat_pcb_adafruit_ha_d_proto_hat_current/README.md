# Adafruit HaD Proto HAT rev A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_perma_proto_hat_pcb_adafruit_ha_d_proto_hat_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_perma_proto_hat_pcb_adafruit_ha_d_proto_hat_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 6 eligible references (83.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 13 footprints. The last render placed 4 component models. Check model coverage for U1, RPI1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_memory_serial_eeprom_32_kilobit_soic_8_onsemi_cat24c32wi_gt3`](https://oom.lt/electronic_ic_memory_serial_eeprom_32_kilobit_soic_8_onsemi_cat24c32wi_gt3) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| RPI1 | RASPBERRYPI_BPLUS_HATNOSLOTS | PI_HAT_NOSLOTS | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **237 DRC violations** (27 errors and 210 warnings) and **0 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Perma-Proto-HAT-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951afc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_perma_proto_hat_pcb_adafruit_ha_d_proto_hat_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototyping](../../navigation/board_pattern/prototyping/README.md) / [example_0016](../board_pattern_prototyping/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Ha D Proto HAT modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0604/README.md) · [SPI](../interface_digital_spi/example/example_0261/README.md) · [UART](../interface_digital_uart/example/example_0321/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi HAT](../form_factor_raspberry_pi_hat/example/example_0010/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0019/README.md) |

[Eeprom](#circuit-1) | [GPIO header](#circuit-2) | [GPIO header](#circuit-3)

<a name="circuit-1"></a>
### Eeprom · U1 · CAT24C32

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951afc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [example_0001](../functional_block_memory_eeprom_cat24c32/example/example_0001/README.md) | [U1 CAT24C32](https://oom.lt/electronic_ic_memory_serial_eeprom_32_kilobit_soic_8_onsemi_cat24c32wi_gt3) · [R1 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R2 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R3 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

<a name="circuit-2"></a>
### GPIO header · CONN1 · 25 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · GPIO header · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951afc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1200](../functional_block_connector_header/example/example_1200/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |

<a name="circuit-3"></a>
### GPIO header · RPI1 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951afc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0014](../functional_block_connector_host_raspberry_pi/example/example_0014/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 RASPBERRYPI_BPLUS_HATNOSLOTS (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The identity EEPROM uses EECLK and EEDATA. The main SCL and SDA pair passes to CONN1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B2) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B3) | Pi prototyping rows | GPIO, SCL, SDA, SPI, RXD and TXD reach prototype rows. The 5 V label has no peer. |
<!-- catalogue-blocks:end -->
