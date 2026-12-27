# Hardware/Serial LCD Backpack v28

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_enabled_lcd_backpack_serial_lcd_backpack_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **3 of 11 eligible references (27.3%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 16 footprints. The last render placed 3 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CAP0402-CAP | 0402-CAP | The component value could not be normalized into an OOMP ID. |
| IC1 | PIC16F88-SSOP | SSOP20 | No supported OOMP component family could be inferred. |
| JP4 | M03SCREW_LOCK | SCREWTERMINAL-3.5MM-3_LOCK.007S | No supported OOMP component family could be inferred. |
| Q1 | TRANSISTOR_PNPSMD | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | RESISTOR0402-RES | 0402-RES | The component value could not be normalized into an OOMP ID. |
| R2 | TRIMPOTSMD | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| U$1 | PIC-ICSP-MINI | PIC-ICSP-MINI | No supported OOMP component family could be inferred. |
| Y1 | RESONATORSMD | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Enabled_LCD_Backpack)


<!-- catalogue-blocks:start -->
## Functional blocks

PIC16F88 RX reaches JP3 and JP4. TX is open. RB1/SDA and RB4/SCL drive LCD data nets. Y1 centre returns to GND. Passive values unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 57 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B5) | Serial LCD receive | RX reaches PIC RB2/RX and JP4. No TX contact. VCC and GND supply the backpack. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | LCD control and contrast | E, R/W and RS reach RA0, RA3 and RA1. CONTRAST reaches R2 wiper between VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | LCD data and lighting | D4–7 reach RB0, RB1, RB3 and RB4. BL+ comes from Q1 collector. Pin 1 is GND. |
<!-- catalogue-blocks:end -->
