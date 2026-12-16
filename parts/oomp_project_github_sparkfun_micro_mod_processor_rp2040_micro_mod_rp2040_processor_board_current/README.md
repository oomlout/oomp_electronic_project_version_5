# Hardware/MicroMod-RP2040-ProcessorBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **27 of 31 eligible references (87.1%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 47 footprints. The last render placed 26 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C15 | 4 | `electronic_capacitor_0402_2_2_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C6, C7, C8, C9, C10, C12, C14, C29 | 10 | `electronic_capacitor_0402_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C13 | 2 | `electronic_capacitor_0402_15_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | `electronic_led_0603_blue` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R8, R9, R18 | 4 | `electronic_resistor_0402_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0402_200_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | `electronic_resistor_0402_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | `electronic_resistor_0402_27_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | `electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| U1 | W25QXX128MBIT | WSON-8-6X5-SKINNY_CENTERPAD | No supported OOMP component family could be inferred. |
| U2 | FSUSB30MUX_MSOP10 | MSOP10 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | CRYSTAL-SMD-2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Processor-RP2040)
