# Adafruit Eyes Bonnet

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 15 eligible references (86.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 18 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5, JP6, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP8, JP9, JP10 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| RPI1 | RASPBERRYPI_BPLUS_PHAT | PI_BONNET | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | ADS1015IDGST | MSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **424 DRC violations** (17 errors and 407 warnings) and **20 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Animated-Eyes-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [spi](../../navigation/board_pattern/display_breakout/spi/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Eyes Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Joystick ADC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1015](../../navigation/functional_block/analog/converter/ads1015/README.md) / [adafruit](../../navigation/functional_block/analog/converter/ads1015/adafruit/README.md) / [adaf_19b828](../../navigation/functional_block/analog/converter/ads1015/adafruit/adaf_19b828/README.md) | U1 ADS1015IDGST (unmatched) · [C1 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Display 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828](../../navigation/functional_block/connector/header/adafruit/adaf_19b828/README.md) | [JP1 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B3 · Display 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b3](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b3/README.md) | [JP2 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B4 · Display 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b4](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b4/README.md) | [JP3 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B5 · Display 4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b5](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b5/README.md) | [JP4 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B6 · Host fanout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b6](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b6/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B7 · 5.0V row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b7](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b7/README.md) | [JP5 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B8 · 3.3V row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b8](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b8/README.md) | [JP6 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B9 · GND row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b9](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b9/README.md) | [JP7 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B10 · GND row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b10](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b10/README.md) | [JP10 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · 3.3V row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b11](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b11/README.md) | [JP8 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B12 · ADC inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_19b828_b12](../../navigation/functional_block/connector/header/adafruit/adaf_19b828_b12/README.md) | [JP9 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B13 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b828&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/README.md) / [adaf_19b828](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/adaf_19b828/README.md) | RPI1 RASPBERRYPI_BPLUS_PHAT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SPI0 CE0 and SPI1 CE2 select separate display pairs. Each pair shares DC and RST. U1 ALERT reaches GPIO13. ADDR is grounded. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 144 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Display 1 | SPI0 CE0 selects this panel. DC and RST are common. Check the local 3V contact. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Display 2 | SPI1 CE2 selects this panel. DC and RST are common. Check the local 3V contact. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Display 3 | SPI0 CE0 selects this panel. DC and RST are common. Check the local 3V contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | Display 4 | SPI1 CE2 selects this panel. DC and RST are common. Check the local 3V contact. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B6) | Host fanout | SCL and SDA reach U1. SPI0, TXD, RXD, ALERT and control lines share RPI1. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | 5.0V row | All positions share 5.0V on RPI1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | 3.3V row | All positions share 3.3V on RPI1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | GND row | All positions share GND on RPI1. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | GND row | All positions share GND on RPI1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | 3.3V row | All positions share 3.3V on RPI1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B12) | ADC inputs | Pins 1 through 4 feed AIN0 through AIN3 on U1. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi interface | SPI0 and SPI1 feed the panels. I²C reaches the ADC. TXD and RXD pass through CONN1. |
<!-- catalogue-blocks:end -->
