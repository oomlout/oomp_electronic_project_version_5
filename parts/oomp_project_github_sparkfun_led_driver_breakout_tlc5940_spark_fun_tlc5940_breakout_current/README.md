# Hardware/SparkFun_TLC5940_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 45 eligible references (88.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 51 footprints. The last render placed 38 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16 | 16 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP17, JP18 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP19, JP20 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP22, JP23 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19 | 17 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| R20 | R2 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| U2 | V_REG_MIC52055V | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | TLC5940-RHB | QFN-32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_Driver_Breakout-TLC5940)


<!-- catalogue-blocks:start -->
## Functional blocks

U3 logic uses 5V from U2. OUT0 through OUT15 have individual resistors to VCC. R19 and R20 parallel IREF to ground. R20 value reads R2, so verify assembly.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

40 blocks · 143 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP22](oomp_normalized/presentation/functional_blocks.html#B20) | Shift data input | SIN reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B21) | Driver mode and fault | VPRG reaches U3 and SJ2. XERR reaches U3 pin 22. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B22) | Driver mode and fault | VPRG reaches U3 and SJ2. XERR reaches U3 pin 22. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | LED channel 0 | U3 OUT0 reaches R3 to VCC. Header also carries VCC and GND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B24) | LED channel 6 | U3 OUT6 reaches R9 to VCC. Header also carries VCC and GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B25) | LED channel 10 | U3 OUT10 reaches R13 to VCC. Header also carries VCC and GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B26) | LED channel 14 | U3 OUT14 reaches R17 to VCC. Header also carries VCC and GND. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B27) | LED channel 3 | U3 OUT3 reaches R6 to VCC. Header also carries VCC and GND. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | LED channel 7 | U3 OUT7 reaches R10 to VCC. Header also carries VCC and GND. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | LED channel 11 | U3 OUT11 reaches R14 to VCC. Header also carries VCC and GND. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B30) | LED channel 15 | U3 OUT15 reaches R18 to VCC. Header also carries VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | LED channel 4 | U3 OUT4 reaches R7 to VCC. Header also carries VCC and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | LED channel 8 | U3 OUT8 reaches R11 to VCC. Header also carries VCC and GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B33) | LED channel 12 | U3 OUT12 reaches R15 to VCC. Header also carries VCC and GND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B34) | LED channel 1 | U3 OUT1 reaches R4 to VCC. Header also carries VCC and GND. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | LED channel 5 | U3 OUT5 reaches R8 to VCC. Header also carries VCC and GND. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B36) | LED channel 9 | U3 OUT9 reaches R12 to VCC. Header also carries VCC and GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B37) | LED channel 13 | U3 OUT13 reaches R16 to VCC. Header also carries VCC and GND. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B38) | LED channel 2 | U3 OUT2 reaches R5 to VCC. Header also carries VCC and GND. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B39) | Shift data output | SOUT reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND. |
<!-- catalogue-blocks:end -->
