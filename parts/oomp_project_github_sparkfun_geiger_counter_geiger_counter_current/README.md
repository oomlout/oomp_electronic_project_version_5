# Hardware/Geiger_Counter

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 50 eligible references (44.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 55 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C7, C11 | 4 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C10 | 2 | `electronic_capacitor_1206_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_6_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | `electronic_led_1206_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | `electronic_led_1206_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| Q3 | 1 | `electronic_transistor_sot_23_bipolar_pnp_40_volt_600_milliamp_onsemi_mmbt4403` | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R2 | 2 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | `electronic_resistor_0603_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | `electronic_resistor_0603_150000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | `electronic_resistor_0603_1800_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12, R13 | 2 | `electronic_resistor_0603_330_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$3, U$4 | 4 | `mechanical_mounting_hole_3_302_mm_round_unplated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 0.01uF | CAP-PTH-LARGE | Component family was inferred, but package size was not. |
| C5 | 0.01uF | CAP-PTH-LARGE | Component family was inferred, but package size was not. |
| C6 | 0.01uF | CAP-PTH-LARGE | Component family was inferred, but package size was not. |
| D1 | 1N4007 | DIODE-HV | Component family was inferred, but package size was not. |
| D2 | 1N4007 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| D3 | 1N4007 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| D4 | 1N4007 | DIODE-1N4001 | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | MPSA42 | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MPSA18 | TO-92 | Component family was inferred, but package size was not. |
| Q4 | MPSA18 | TO-92 | Component family was inferred, but package size was not. |
| R6 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R8 | 10M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R9 | 10M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R14 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R15 | 10M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R16 | 15k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R17 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-DPDTGPI | GPI-152-3013 | No supported OOMP component family could be inferred. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U7 | TRANSFORMERAUDIO | TRANSFORMER | No supported OOMP component family could be inferred. |
| U8 | ATMEGA328_SMT | TQFP32-08 | No supported OOMP component family could be inferred. |
| U10 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U17 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U$6 | DIODE-ZENERSMB | SMB-DIODE | No supported OOMP component family could be inferred. |
| U$7 | DIODE-ZENERSMB | SMB-DIODE | No supported OOMP component family could be inferred. |
| U$8 | GEIGER_TUBELND712 | GEIGER_TUBE | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Geiger_Counter)
