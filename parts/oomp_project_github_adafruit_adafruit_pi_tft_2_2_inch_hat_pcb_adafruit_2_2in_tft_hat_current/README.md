# Adafruit 2.2in TFT HAT rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 24 eligible references (62.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 69 other references. The PCB contains 69 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R7, R8 | 4 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R10 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | RESET_SUPERVISORAPX80X_SA | SOT23-WIDE | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_HATNODIM | PI_HAT_NODIM | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | 6mm Tact | EVQ-Q2 | No supported OOMP component family could be inferred. |
| SW2 | 6mm Tact | EVQ-Q2 | No supported OOMP component family could be inferred. |
| SW3 | 6mm Tact | EVQ-Q2 | No supported OOMP component family could be inferred. |
| SW4 | 6mm Tact | EVQ-Q2 | No supported OOMP component family could be inferred. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | 2.2TFT | TM022HDH26_2.2IN_LCD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **191 DRC violations** (27 errors and 164 warnings) and **16 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiTFT-2.2-Inch-HAT-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 2.2in TFT HAT modules">](oomp_normalized/presentation/module_square.svg)

[Memory](#memory-blocks) | [Drive](#drive-blocks) | [Programming](#programming-blocks) | [Display](#display-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · HAT identity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [adafruit](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/adaf_dc5d6d/README.md) | U1 CAT24C32 (unmatched) · [R1 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R2 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R3 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/drive/backlight/adafruit/adaf_dc5d6d/README.md) | Q1 MMBT2222 (unmatched) · [R4 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R7 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R8 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R10 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · SJ2 BACKLITE (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/programming/reset/adafruit/adaf_dc5d6d/README.md) | IC1 RESET_SUPERVISORAPX80X_SA (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 2.2TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/display/panel/adafruit/adaf_dc5d6d/README.md) | U2 2.2TFT (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/connector/header/adafruit/adaf_dc5d6d/README.md) | [JP1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B6 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dc5d6d_b6](../../navigation/functional_block/connector/header/adafruit/adaf_dc5d6d_b6/README.md) | [JP2 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/connector/header/adafruit/adaf_dc5d6d/README.md) | [JP3 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dc5d6d_b8](../../navigation/functional_block/connector/header/adafruit/adaf_dc5d6d_b8/README.md) | [JP4 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Pi buses and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dc5d6d_b9](../../navigation/functional_block/connector/header/adafruit/adaf_dc5d6d_b9/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B10 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_dc5d6d/README.md) | RPI1 RASPBERRYPI_BPLUS_HATNODIM (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/input/switch/adafruit/adaf_dc5d6d/README.md) | SW1 6mm Tact (unmatched) |
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dc5d6d_b12](../../navigation/functional_block/input/switch/adafruit/adaf_dc5d6d_b12/README.md) | SW2 6mm Tact (unmatched) |
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dc5d6d_b13](../../navigation/functional_block/input/switch/adafruit/adaf_dc5d6d_b13/README.md) | SW3 6mm Tact (unmatched) |
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc5d6d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dc5d6d_b14](../../navigation/functional_block/input/switch/adafruit/adaf_dc5d6d_b14/README.md) | SW4 6mm Tact (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SPI_CE0 selects the TFT. SJ2 can couple GPIO18 into the backlight switch. Check SJ1 before writing U1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 137 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Ground access | Shared contacts on GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Shared contacts on 5.0V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Ground access | Shared contacts on GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Power rails | Shared contacts on 3.3V. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B9) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B10) | Pi TFT control | SPI clock and data share the rows with TFT_DC, chip selects and GPIO. |
<!-- catalogue-blocks:end -->
