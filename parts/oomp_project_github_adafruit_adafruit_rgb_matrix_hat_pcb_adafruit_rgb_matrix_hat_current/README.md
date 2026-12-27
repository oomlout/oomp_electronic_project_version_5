# Adafruit RGB Matrix HAT

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 36 eligible references (58.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 88 other references. The PCB contains 97 footprints. The last render placed 6 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14 | 14 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R13 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220 | No supported OOMP component family could be inferred. |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC3 | MAX4866T | SOT23-6 | No supported OOMP component family could be inferred. |
| JP15 | HEADER-2X8_SHROUDED | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| MATRIX_PWR0 | PINHEAD | TERMBLOCK508 | Component family was inferred, but package size was not. |
| Q1 | AOD514 | TO252 | Component family was inferred, but package size was not. |
| Q2 | AOD417 | TO252 | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | PI_HAT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U3 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U4 | DS1307 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U5 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| X1 | 2.1mm DC | DCJACK_2MM_SMT | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz | CRYSTAL_8X3.8 | Component family was inferred, but package size was not. |
| Y2 | 32.768kHz | XTAL3215 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **213 DRC violations** (27 errors and 186 warnings) and **11 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-Matrix-HAT-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

IC3 controls Q1 and Q2 between 5VIN and 5.0V. Y1 and Y2 both span X1/X2 on U4. Verify the fitted crystal.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 195 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B8) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B9) | RGB matrix | Data and address lines share CLK and LAT. Check the E selection link. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Digital I/O | GPIO24 reaches the Pi row. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | GPIO13 reaches the Pi row. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | GPIO16 reaches the Pi row. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | GPIO26 reaches the Pi row. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | GPIO20 reaches the Pi row. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B15) | Digital I/O | GPIO21 reaches the Pi row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | Digital I/O | GPIO4 reaches the Pi row. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | GPIO17 reaches the Pi row. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Digital I/O | GPIO27 reaches the Pi row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | GPIO22 reaches the Pi row. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | GPIO23 reaches the Pi row. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | GPIO5 reaches the Pi row. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B22) | Digital I/O | GPIO6 reaches the Pi row. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B23) | Digital I/O | GPIO12 reaches the Pi row. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B24) | Pi matrix display I/O | Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground. |
<!-- catalogue-blocks:end -->
