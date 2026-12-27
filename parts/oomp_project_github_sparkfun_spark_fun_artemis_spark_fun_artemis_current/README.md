# Hardware/SparkFun_Artemis

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_artemis_spark_fun_artemis_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 25 eligible references (64.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 84 other references. The PCB contains 87 footprints. The last render placed 14 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C8, C16 | 4 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C12, C13, C14, C15 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7 | 2 | [`electronic_capacitor_0402_6_pico_farad`](https://oom.lt/electronic_capacitor_0402_6_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C18 | 1 | [`electronic_capacitor_0402_0_5_pico_farad`](https://oom.lt/electronic_capacitor_0402_0_5_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L1 | 1 | [`electronic_inductor_0805_2_2_micro_henry`](https://oom.lt/electronic_inductor_0805_2_2_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| L2 | 1 | [`electronic_inductor_0805_1_micro_henry`](https://oom.lt/electronic_inductor_0805_1_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | 2.4GHZ-3.2X1.6MM | ANT-2.4GHZ-8.0X1.0MM | No supported OOMP component family could be inferred. |
| C1 | 0.47uF | 0402-TIGHT | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 47nF | 0402-TIGHT | The exact normalized component is not present in the OOMP parts directory. |
| J22 | PAD.35X.35 | MODULE_MINI_PAD | No supported OOMP component family could be inferred. |
| J38 | PAD.35X.35 | MODULE_MINI_PAD | No supported OOMP component family could be inferred. |
| L3 | 2.7nH/?%/900mA/70mOhm | 0402-TIGHT | No supported OOMP component family could be inferred. |
| L4 | 2nH/?%/200mA/300mOhm | 0402-TIGHT | No supported OOMP component family could be inferred. |
| U1 | AMBIQ-APOLLO3KBR | BGA-81-5X5MM | No supported OOMP component family could be inferred. |
| Y1 | 32MHz | CRYSTAL-SMD-2.0X1.6MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Artemis)


<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J10 take SWD, J7 boot, J50 reset and J3/J9 UART. J34/J35 break out XI/XO separately from the loaded 32 MHz crystal. RFIOP feeds A1 through L3 and L4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

66 blocks · 185 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

A1 value says 3.2 by 1.6 mm while the source footprint is 8 by 1 mm. Confirm antenna fit.
<!-- catalogue-blocks:end -->
