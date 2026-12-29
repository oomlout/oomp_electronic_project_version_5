# adafruit_rgblcdplate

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

OOMP matched **0 of 12 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BLUE0 | 220 | 0207_10 | No supported OOMP component family could be inferred. |
| DOWN0 | 10-XX | B3F-10XX | Component family was inferred, but package size was not. |
| GREEN0 | 330 | 0207_10 | No supported OOMP component family could be inferred. |
| IC1 | MCP23017SP2 | DIL28-3-ROUND | No supported OOMP component family could be inferred. |
| LEFT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| RED0 | 220 | 0207_10 | Component family was inferred, but package size was not. |
| RIGHT0 | 10-XX | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| TM1 | 10K | 6MM | No supported OOMP component family could be inferred. |
| U$1 | HD44780LCD_RGBLONGPINS | LCD1602-RGB | No supported OOMP component family could be inferred. |
| U$4 | RASPBERRYPI_BB | RASBERRYPI_SHIELD | No supported OOMP component family could be inferred. |
| UP0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-16x2-LCD-Pi-Plate)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16x2_lcd_pi_plate_adafruit_rgblcdplate_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [lcd](../../navigation/board_pattern/display/lcd/README.md) / [example_0003](../board_pattern_display_lcd/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="adafruit rgblcdplate modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0165/README.md) |

[Panel](#circuit-1) | [Switch](#circuit-2) | [Io expander](#circuit-3) | [Strap](#circuit-4) | [Raspberry pi](#circuit-5)

<a name="circuit-1"></a>
### Panel · U$1 · HD44780LCD_RGBLONGPINS

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0008](../functional_block_display_panel/example/example_0008/README.md) | U$1 HD44780LCD_RGBLONGPINS (unmatched) · TM1 10K (unmatched) · RED0 220 (unmatched) · GREEN0 330 (unmatched) · BLUE0 220 (unmatched) |

<a name="circuit-2"></a>
### Switch · SELECT0 · 10-XX

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switch · SELECT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0077](../functional_block_input_switch/example/example_0077/README.md) | SELECT0 10-XX (unmatched) · RIGHT0 10-XX (unmatched) · DOWN0 10-XX (unmatched) · UP0 10-XX (unmatched) · LEFT0 10-XX (unmatched) |

<a name="circuit-3"></a>
### Io expander · IC1 · MCP23017SP2

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Io expander · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [mcp23017](../../navigation/functional_block/communication/io_expander/mcp23017/README.md) / [example_0001](../functional_block_communication_io_expander_mcp23017/example/example_0001/README.md) | IC1 MCP23017SP2 (unmatched) |

<a name="circuit-4"></a>
### Strap · 3 × SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0057](../functional_block_configuration_strap/example/example_0057/README.md) | A0 SOLDERJUMPER_2WAY (unmatched) |
| [B5 · Strap · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0057](../functional_block_configuration_strap/example/example_0057/README.md) | A1 SOLDERJUMPER_2WAY (unmatched) |
| [B6 · Strap · A2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0057](../functional_block_configuration_strap/example/example_0057/README.md) | A2 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-5"></a>
### Raspberry pi · U$4 · RASPBERRYPI_BB

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Raspberry pi · U$4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=265590&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0006](../functional_block_connector_host_raspberry_pi/example/example_0006/README.md) | U$4 RASPBERRYPI_BB (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A0–2 are on GND with jumper pads 2 and 3 also grounded. Pad 1 on each is +5V. Do not infer selection. U$4.1 has no original contacts despite exported 3.3V. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 108 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
