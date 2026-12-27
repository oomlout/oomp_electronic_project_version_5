# Adafruit RGB Matrix Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_shield_pcb_adafruit_rgb_matrix_shield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 28 footprints. The last render placed 6 component models.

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
| MATRIX_PWR0 | PINHEAD | TERMBLOCK508 | Component family was inferred, but package size was not. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [parallel](../../navigation/board_pattern/display_breakout/parallel/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit RGB Matrix Shield modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B2 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b2](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b2/README.md) | SJ10 SOLDERJUMPERCLOSED (unmatched) |
| [B3 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/configuration/address/adafruit/adaf_ab7069/README.md) | SJ12 SOLDERJUMPERCLOSED (unmatched) |
| [B4 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_ab7069_b4](../../navigation/functional_block/configuration/address/adafruit/adaf_ab7069_b4/README.md) | SJ13 SOLDERJUMPERCLOSED (unmatched) |
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b5](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b5/README.md) | SJ14 SOLDERJUMPERCLOSED (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b6](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b6/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b7](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b7/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b8](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b8/README.md) | SJ4 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b9/README.md) | SJ5 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_ab7069_b10](../../navigation/functional_block/configuration/address/adafruit/adaf_ab7069_b10/README.md) | SJ6 SOLDERJUMPERCLOSED (unmatched) |
| [B11 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_ab7069_b11](../../navigation/functional_block/configuration/address/adafruit/adaf_ab7069_b11/README.md) | SJ7 SOLDERJUMPERCLOSED (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b12](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b12/README.md) | SJ8 SOLDERJUMPERCLOSED (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_ab7069_b13](../../navigation/functional_block/configuration/strap/adafruit/adaf_ab7069_b13/README.md) | SJ9 SOLDERJUMPERCLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Clock and latch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069/README.md) | [JP6 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B15 · Matrix row 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069_b15](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069_b15/README.md) | [JP2 HEADER-1X876MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B16 · Matrix row 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069_b16](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069_b16/README.md) | [JP3 HEADER-1X876MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B17 · Row address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069_b17](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069_b17/README.md) | [JP8 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B18 · Pixel data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069_b18](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069_b18/README.md) | [JP1 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B19 · Shield power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069_b19](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069_b19/README.md) | [JP4 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B20 · Matrix output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab7069_b20](../../navigation/functional_block/connector/header/adafruit/adaf_ab7069_b20/README.md) | JP15 Shrouded 2x8 (unmatched) |
| [B21 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/header/arduino/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/connector/header/arduino/adafruit/adaf_ab7069/README.md) | U$41 ARDUINO_R3_ICSP_NODIM (unmatched) |
| [B22 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/connector/terminal/adafruit/adaf_ab7069/README.md) | MATRIX_PWR0 PINHEAD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab7069&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_ab7069](../../navigation/functional_block/programming/reset/adafruit/adaf_ab7069/README.md) | S4 6mm (unmatched) |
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
