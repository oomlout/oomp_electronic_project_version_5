# Hardware/IOIO-OTG

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ioio_otg_ioio_otg_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **32 of 50 eligible references (64.0%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 60 footprints. The last render placed 25 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C9 | 6 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6 | 1 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | `electronic_capacitor_0603_3_3_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | `electronic_led_0603_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D5 | 1 | `electronic_led_0603_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2, JP4, JP5, JP6, JP17 | 6 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP14, JP15 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_1_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP7 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_16_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP9 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_11_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP10, JP11, JP12, JP13 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP20 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_19_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_3300_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | `electronic_resistor_0603_750_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | `electronic_resistor_0603_470_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | `electronic_resistor_0603_1600_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 10uF | 1210 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | DZ2J160M0L | PANASONIC_SMINI2-F5-B | Component family was inferred, but package size was not. |
| F1 | 0.75A | PTC-1206 | No supported OOMP component family could be inferred. |
| JP19 | JST | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP21 | AB MICRO USB | USB-AB-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| L1 | 30Ohm,1.8A | 0603 | No supported OOMP component family could be inferred. |
| L2 | VLC5045T-3R3N | CR54 | No supported OOMP component family could be inferred. |
| Q1 | IRLML2244 | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| Q3 | MOSFET-NCHANNELAO3404A | SOT23-3 | Component family was inferred, but package size was not. |
| R3 | TS53YL502MR10 | TRIMPOT_5MM | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | SWITCH_SPDT | KPS-1290 | No supported OOMP component family could be inferred. |
| U1 | PIC24FJ256GB206 | PIC24FXXX_TQFP64 | No supported OOMP component family could be inferred. |
| U2 | TPS62133RGTT | QFN16-3X3MM_1_1_V03 | No supported OOMP component family could be inferred. |
| U3 | MIC5216 | MSOP8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/IOIO-OTG)
