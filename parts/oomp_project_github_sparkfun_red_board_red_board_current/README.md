# Hardware/RedBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_board_red_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 59 eligible references (50.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 65 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C8, C10, C12, C14 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C13 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| LED1 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED3 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED4 | 1 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R6, R7, R8, R9 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R11, R13 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R10 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | 6V/0.5A | 1206 | No supported OOMP component family could be inferred. |
| IC3 | LM1117 | SOT223-ALT1 | No supported OOMP component family could be inferred. |
| J2 | ICSP | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| J3 | POWER_JACKSUPER_BOMB_DIGITY | POWER_JACK_SMD_OVERPASTE_SUPER_BOMB_DIGITY | No supported OOMP component family could be inferred. |
| JP2 | M10SMD_COMBO | 1X10_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP10 | JP10 | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP11 | IOL | 1X08_SMD_COMBINED | PCB pad count or mounting type conflicts with the inferred part. |
| JP12 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP13 | AD | 1X06_SMD_STRAIGHT_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | 1A/60V/500mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| R14 | 715 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 240 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| TP1 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP2 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP3 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP4 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP5 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| TP6 | TP-3x5 | PAD.03X.05 | No supported OOMP component family could be inferred. |
| U1 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328P_TQFP | TQFP32-08 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD-3.2X1.3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBoard)


<!-- catalogue-blocks:start -->
## Functional blocks

U1 handles serial via FT231XS. Q2 shifts DTR. JP2 and JP13 share AD4 and AD5. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

47 blocks · 230 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B28) | Analog inputs | Analog inputs 0 to 5. Lines 4 and 5 share SDA and SCL. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B29) | AVR programming | MISO and MOSI reach U4 with SCK, reset, ground and 5V. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B30) | Lower digital | RX-I and TX-O with digital lines 2 to 7. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B31) | Shield rails | VIN, 5V, 3.3V, reset and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B32) | Upper digital | SCK, MISO and MOSI share the row with digital I/O and AD4/SDA and AD5/SCL. |
<!-- catalogue-blocks:end -->
