# Adafruit PCA9685

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [3D-printable OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_pwm_16_channel_pca9685_16_channel_servo_driver_adafruit_815/)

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

OOMP matched **35 of 42 eligible references (83.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 62 other references. The PCB contains 51 footprints. The last render placed 29 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5, R6, R7, R8, R9 | 9 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26 | 17 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$47, U$48, U$49, U$50 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | CPOL-USE3.5-8 | E3,5-8 | Component family was inferred, but package size was not. |
| JP1 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP2 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP5 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP6 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| Q1 | IRLML6401 | SOT23-WIDE | Component family was inferred, but package size was not. |
| U1 | PCA9685 | TSSOP28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **293 DRC violations** (6 errors and 287 warnings) and **25 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

Q1 separates PWRIN from the 5.0V servo rail. U1 uses VCC. Six address links oppose individual pulldowns. The sixteen PWM lines have series resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 163 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | PWM 7 to 4 | Series resistors connect PWM7 through PWM4 with separate 5.0V and GND contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B28) | PWM 3 to 0 | Series resistors connect PWM3 through PWM0 with separate 5.0V and GND contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B29) | PWM 15 to 12 | Series resistors connect PWM15 through PWM12 with separate 5.0V and GND contacts. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B30) | PWM 11 to 8 | Series resistors connect PWM11 through PWM8 with separate 5.0V and GND contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B31) | PWM controller I²C | SDA, SCL and OE reach U1. VCC and 5.0V are distinct rails with common GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | PWM controller I²C | SDA, SCL and OE reach U1. VCC and 5.0V are distinct rails with common GND. |
<!-- catalogue-blocks:end -->
