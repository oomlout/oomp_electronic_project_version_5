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


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [matrix](../../navigation/board_pattern/display_shield/matrix/README.md) / [adafruit](../../navigation/board_pattern/display_shield/matrix/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit RGB Matrix HAT modules">](oomp_normalized/presentation/module_square.svg)

[Protection](#protection-blocks) | [Memory](#memory-blocks) | [Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks)

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Matrix supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [power_input](../../navigation/functional_block/protection/power_input/README.md) / [adafruit](../../navigation/functional_block/protection/power_input/adafruit/README.md) / [adaf_b7d1fe](../../navigation/functional_block/protection/power_input/adafruit/adaf_b7d1fe/README.md) | IC3 MAX4866T (unmatched) · Q1 AOD514 (unmatched) · Q2 AOD417 (unmatched) · [R13 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · HAT identity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [adafruit](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/README.md) / [adaf_dc5d6d](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/adaf_dc5d6d/README.md) | U1 CAT24C32 (unmatched) · [R1 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R2 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R3 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · RTC and backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1307](../../navigation/functional_block/clock/realtime/ds1307/README.md) / [adafruit](../../navigation/functional_block/clock/realtime/ds1307/adafruit/README.md) / [adaf_b7d1fe](../../navigation/functional_block/clock/realtime/ds1307/adafruit/adaf_b7d1fe/README.md) | U4 DS1307 (unmatched) · Y1 32.768kHz (unmatched) · Y2 32.768kHz (unmatched) · B1 CR1220 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/indicator/status/power/adafruit/adaf_cdefc3/README.md) | [D2 green](https://oom.lt/electronic_led_0805_green) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/analog/diode/adafruit/adaf_cdefc3/README.md) | [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/configuration/strap/adafruit/adaf_cdefc3/README.md) | SJ2 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_b7d1fe](../../navigation/functional_block/connector/contact/adafruit/adaf_b7d1fe/README.md) | X1 2.1mm DC (unmatched) |
| [B8 · Pi buses and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b15](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b15/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B9 · RGB matrix](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/connector/header/adafruit/adaf_cdefc3/README.md) | JP15 HEADER-2X8_SHROUDED (unmatched) |
| [B10 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe/README.md) | [JP1 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b11](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b11/README.md) | [JP10 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b12](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b12/README.md) | [JP11 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b13](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b13/README.md) | [JP12 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b14](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b14/README.md) | [JP13 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b15](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b15/README.md) | [JP14 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b16](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b16/README.md) | [JP2 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b17](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b17/README.md) | [JP3 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B18 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b18](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b18/README.md) | [JP4 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B19 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b19](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b19/README.md) | [JP5 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b20](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b20/README.md) | [JP6 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B21 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b21](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b21/README.md) | [JP7 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B22 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b22](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b22/README.md) | [JP8 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B23 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b7d1fe_b23](../../navigation/functional_block/connector/header/adafruit/adaf_b7d1fe_b23/README.md) | [JP9 PINHD-1X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B24 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_b7d1fe](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_b7d1fe/README.md) | RPI1 RASPBERRYPI_BPLUS_HATSLOTS (unmatched) |
| [B25 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/connector/power/adafruit/adaf_cdefc3/README.md) | MATRIX_PWR0 PINHEAD (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_b7d1fe](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_b7d1fe/README.md) | U3 74AHCT245 (unmatched) |
| [B27 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7d1fe&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_b7d1fe_b27](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_b7d1fe_b27/README.md) | U5 74AHCT245 (unmatched) |
<!-- square:end -->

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
