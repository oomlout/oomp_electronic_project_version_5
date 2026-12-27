# Adafruit TCA9548A

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tca9548_a_i2_c_multiplexer_pcb_adafruit_tca9548_a_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tca9548_a_i2_c_multiplexer_pcb_adafruit_tca9548_a_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [3D-printable OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_interface_i2c_multiplexer_tca9548a_header_breakout_adafruit_2717/)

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

OOMP matched **11 of 12 eligible references (91.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 21 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$4, U$5 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | TCA9548APWR | TSSOP24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **138 DRC violations** (89 errors and 49 warnings) and **0 unconnected items**. 1 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-TCA9548A-I2C-Multiplexer-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tca9548_a_i2_c_multiplexer_pcb_adafruit_tca9548_a_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c_multiplexer](../../navigation/board_pattern/interface/i2c_multiplexer/README.md) / [adafruit](../../navigation/board_pattern/interface/i2c_multiplexer/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit TCA9548 A modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Input pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_ce29e4](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_ce29e4/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · SDAPU0 SOLDERJUMPERCLOSED (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · SCLPU0 SOLDERJUMPERCLOSED (unmatched) |
| [B5 · Multiplexer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [multiplexer](../../navigation/functional_block/communication/i2c/multiplexer/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/multiplexer/adafruit/README.md) / [adaf_ce29e4_b5](../../navigation/functional_block/communication/i2c/multiplexer/adafruit/adaf_ce29e4_b5/README.md) | U1  TCA9548APWR (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ce29e4](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ce29e4/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ce29e4_b3](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ce29e4_b3/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_ce29e4_b4](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_ce29e4_b4/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_1d2135](../../navigation/functional_block/configuration/address/adafruit/adaf_1d2135/README.md) | A2 SOLDERJUMPER (unmatched) |
| [B7 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_da5691](../../navigation/functional_block/configuration/address/adafruit/adaf_da5691/README.md) | A0 SOLDERJUMPER (unmatched) |
| [B8 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_da5691_b8](../../navigation/functional_block/configuration/address/adafruit/adaf_da5691_b8/README.md) | A1 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ce29e4](../../navigation/functional_block/connector/header/adafruit/adaf_ce29e4/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ce29e4_b10](../../navigation/functional_block/connector/header/adafruit/adaf_ce29e4_b10/README.md) | [JP3 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce29e4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_ce29e4](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_ce29e4/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP3 carries the input and channels 0 and 1. JP1 carries channels 2 to 7. R3 to R5 bias A2 to A0 low. R6 biases RESET high.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
