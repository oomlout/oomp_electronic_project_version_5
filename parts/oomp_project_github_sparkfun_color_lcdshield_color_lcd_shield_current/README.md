# hardware/Color-LCD-Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 26 eligible references (57.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 32 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| ANALOG0, POWER0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C1 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R5, R7, R9, R11 | 5 | [`electronic_resistor_0402_3300_ohm`](https://oom.lt/electronic_resistor_0402_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_15000_ohm`](https://oom.lt/electronic_resistor_0402_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_180_ohm`](https://oom.lt/electronic_resistor_0402_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R8, R10, R12 | 4 | [`electronic_resistor_0402_1800_ohm`](https://oom.lt/electronic_resistor_0402_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | EIA7343 | Component family was inferred, but package size was not. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| DIGITAL_0_7 | M08 | 1X08 | Component family was inferred, but package size was not. |
| DIGITAL_8_13 | M08 | 1X08 | Component family was inferred, but package size was not. |
| L1 | 220uH | NPI75C | Component family was inferred, but package size was not. |
| R4 | .27 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S3 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S4 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MC34063SMD | SO08 | No supported OOMP component family could be inferred. |
| U$1 | NOKIA6100_LCD | NOKIA6100_LCD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ColorLCDShield)


<!-- catalogue-blocks:start -->
## Functional blocks

Binary Eagle. Converted D8, D9, D11 and D13 reach four separate LCD dividers. Three switch jumpers route to D3 through D5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 97 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ANALOG0](oomp_normalized/presentation/functional_blocks.html#B10) | Analog row | A0 through A5 have no other terminal in this export. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B11) | Shield supply | 3.3V feeds the panel. 5V feeds the VLED converter. VIN and RESET have no peer. |
| [DIGITAL_0_7](oomp_normalized/presentation/functional_blocks.html#B12) | Switch row | D3, D4 and D5 can reach S4, S3 and S1 through SJ2, SJ1 and SJ3 respectively. |
| [DIGITAL_8_13](oomp_normalized/presentation/functional_blocks.html#B13) | Panel bus | D8, D9, D11 and D13 feed reset, select, data and clock dividers. |
<!-- catalogue-blocks:end -->
