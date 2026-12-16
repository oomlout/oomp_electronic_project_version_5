# Hardware/SparkFun_MicroViewUSB

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_view_usb_programmer_spark_fun_micro_view_usb_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 22 eligible references (72.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 28 footprints. The last render placed 13 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7 | 4 | `electronic_capacitor_0603_100_nano_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | `electronic_capacitor_0603_47_pico_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | `electronic_led_1206_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2 | 1 | `electronic_led_1206_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | `electronic_led_1206_yellow` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | `electronic_resistor_0603_10000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5 | 3 | `electronic_resistor_0603_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7 | 2 | `electronic_resistor_0603_27_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| F1 | 500mA | PTC-1206-WIDE | No supported OOMP component family could be inferred. |
| J1 | MICROVIEW-16ND | MV-DIP16-NODIMENSION | No supported OOMP component family could be inferred. |
| JP1 | USBA-SMD-MALE | USB-A-SMT-MALE | No supported OOMP component family could be inferred. |
| Q1 | 2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| U1 | FT231XS | SSOP20_L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroView_USB_Programmer)
