# PicoDMXStepper/PicoDMXStepper

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_computergeek1507_ki_cad_designs_pico_dmxstepper_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_computergeek1507_ki_cad_designs_pico_dmxstepper_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 33 eligible references (48.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6, J7, J8 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R10, R11 | 3 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_120_ohm`](https://oom.lt/electronic_resistor_0603_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9 | 3 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Pololu_Breakout_A4988 | Module:Pololu_Breakout-16_15.2x20.3mm | No supported OOMP component family could be inferred. |
| C1 | 100uF | Capacitor_SMD:C_Elec_8x10.2 | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| H3 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| H4 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| J1 | Pwr In | PicoDMXStepper:BARRIER_BLOCK_1ROW_2POS_P8.26MM | No supported OOMP component family could be inferred. |
| J2 | DMX Serial | PicoDMXStepper:RJ45_Amphenol_54602-x08_Horizontal | No supported OOMP component family could be inferred. |
| J3 | Stepper Out | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-4_1x04_P5.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J4 | Limit SW | Connector_Phoenix_MC:PhoenixContact_MCV_1,5_4-G-3.81_1x04_P3.81mm_Vertical | No supported OOMP component family could be inferred. |
| J5 | Stepper Out 2 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| SW2 | SW_DIP_x04 | Button_Switch_THT:SW_DIP_SPSTx04_Slide_6.7x11.72mm_W7.62mm_P2.54mm_LowProfile | No supported OOMP component family could be inferred. |
| U1 | VR10S05 | PicoDMXStepper:VR10S05 | No supported OOMP component family could be inferred. |
| U2 | Pico | MCU_RaspberryPi_and_Boards:RPi_Pico_SMD_TH | No supported OOMP component family could be inferred. |
| U3 | SP3485EN | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | LTV-214G | PicoDMXStepper:LTV214 | No supported OOMP component family could be inferred. |
| U5 | LTV-214G | PicoDMXStepper:LTV214 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/computergeek1507/KiCad_Designs)
