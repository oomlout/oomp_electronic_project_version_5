# Adafruit RGB Matrix Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 28 footprints. The last render placed 6 component models. Check model coverage for S4, JP15, U$41.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP15 | Shrouded 2x8 | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| MATRIX_PWR0 | PINHEAD | TERMBLOCK508 | No supported OOMP component family could be inferred. |
| S4 | 6mm | B3F-10XX | No supported OOMP component family could be inferred. |
| U$41 | ARDUINO_R3_ICSP_NODIM | ARDUINOR3_ICSP_NODIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **153 DRC violations** (80 errors and 73 warnings) and **11 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-Matrix-Shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [led_matrix](../../navigation/board_pattern/display/led_matrix/README.md) / [example_0007](../board_pattern_display_led_matrix/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit RGB Matrix Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0683/README.md) · [SPI](../interface_digital_spi/example/example_0300/README.md) |

[Strap](#circuit-1) | [Address](#circuit-2) | [GPIO header](#circuit-3) | [Data only header](#circuit-4) | [Power and data header](#circuit-5) | [Data only header](#circuit-6) | [Arduino shield](#circuit-7) | [Terminal](#circuit-8) | [Reset](#circuit-9)

<a name="circuit-1"></a>
### Strap · 9 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0276](../functional_block_configuration_strap/example/example_0276/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B2 · Strap · SJ10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0279](../functional_block_configuration_strap/example/example_0279/README.md) | SJ10 SOLDERJUMPERCLOSED (unmatched) |
| [B5 · Strap · SJ14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0280](../functional_block_configuration_strap/example/example_0280/README.md) | SJ14 SOLDERJUMPERCLOSED (unmatched) |
| [B6 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0281](../functional_block_configuration_strap/example/example_0281/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B7 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0282](../functional_block_configuration_strap/example/example_0282/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |
| [B8 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0283](../functional_block_configuration_strap/example/example_0283/README.md) | SJ4 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0284](../functional_block_configuration_strap/example/example_0284/README.md) | SJ5 SOLDERJUMPERCLOSED (unmatched) |
| [B12 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0277](../functional_block_configuration_strap/example/example_0277/README.md) | SJ8 SOLDERJUMPERCLOSED (unmatched) |
| [B13 · Strap · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0278](../functional_block_configuration_strap/example/example_0278/README.md) | SJ9 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-2"></a>
### Address · 4 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Address · SJ12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0075](../functional_block_configuration_address/example/example_0075/README.md) | SJ12 SOLDERJUMPERCLOSED (unmatched) |
| [B4 · Address · SJ13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0078](../functional_block_configuration_address/example/example_0078/README.md) | SJ13 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Address · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0076](../functional_block_configuration_address/example/example_0076/README.md) | SJ6 SOLDERJUMPERCLOSED (unmatched) |
| [B11 · Address · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0077](../functional_block_configuration_address/example/example_0077/README.md) | SJ7 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-3"></a>
### GPIO header · 10 pads · 2.54 mm · 6 pads · 2.54 mm + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B14 · GPIO header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0865](../functional_block_connector_header/example/example_0865/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP6 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B17 · GPIO header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0868](../functional_block_connector_header/example/example_0868/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP8 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B18 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0869](../functional_block_connector_header/example/example_0869/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-4"></a>
### Data only header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0866](../functional_block_connector_header/example/example_0866/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X876MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B16 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0867](../functional_block_connector_header/example/example_0867/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 HEADER-1X876MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-5"></a>
### Power and data header · JP4 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Power and data header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0870](../functional_block_connector_header/example/example_0870/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP4 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-6"></a>
### Data only header · JP15 · 2 × 8 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Data only header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0871](../functional_block_connector_header/example/example_0871/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP15 Shrouded 2x8 (unmatched) |

<a name="circuit-7"></a>
### Arduino shield · U$41 · 38 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Arduino shield · U$41](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0006](../functional_block_connector_header_arduino/example/example_0006/README.md)<br>U$41 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$41 ARDUINO_R3_ICSP_NODIM (unmatched) |

<a name="circuit-8"></a>
### Terminal · MATRIX_PWR0 · PINHEAD

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Terminal · MATRIX_PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0102](../functional_block_connector_terminal/example/example_0102/README.md) | MATRIX_PWR0 PINHEAD (unmatched) |

<a name="circuit-9"></a>
### Reset · S4 · 6mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Reset · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0066](../functional_block_programming_reset/example/example_0066/README.md) | S4 6mm (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check 13 links from D2 to D10 and A0 to A3. U$41 RESERVED shares JP4 pin 8. E contacts remain separate. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 134 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Clock and latch | D8 to D10 can feed CLK, OE and LAT. SCL and SDA pass to the host. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Matrix row 1 | OE, CLK, A and C addresses and red and blue data share JP15. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Matrix row 2 | Green data, LAT, B and D addresses, ground and separate E contacts share JP15. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B17) | Row address | A0 to A3 can reach ADDR_A through D via jumpers. A4 and A5 pass to U$41. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | Pixel data | D2 to D7 can route to both RGB groups through jumpers. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Shield power | Reset reaches S4 and +5V reaches MATRIX_PWR0. Pin 8 shares RESERVED. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B20) | Matrix output | JP2 and JP3 repeat RGB data, CLK, OE, LAT, addresses and separate E contacts. |
| [U$41](oomp_normalized/presentation/functional_blocks.html#B21) | Matrix host | D2 through D10 and A0 to A3 reach selectable matrix links. SDA and SCL also appear on JP6. |
<!-- catalogue-blocks:end -->
