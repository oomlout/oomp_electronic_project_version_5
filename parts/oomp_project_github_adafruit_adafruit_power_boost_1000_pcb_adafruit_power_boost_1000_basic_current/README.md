# Adafruit PowerBoost 1000 Basic

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 28 eligible references (46.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 37 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R4, R13 | 2 | [`electronic_resistor_0805_200000_ohm`](https://oom.lt/electronic_resistor_0805_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R20 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0805_75000_ohm`](https://oom.lt/electronic_resistor_0805_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$10, U$11 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | 1.8-5V | JSTPH2 | No supported OOMP component family could be inferred. |
| C3 | 100uF | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 100uF | C1210 | The exact normalized component is not present in the OOMP parts directory. |
| CN1 | USBA_FEMALE | USB_HOST-PTH | Component family was inferred, but package size was not. |
| L1 | 6.8uH | INDUCTOR_8X8MM | Component family was inferred, but package size was not. |
| R1 | 1.87M | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 340K | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 1.87M | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 43K 1% | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 49.9K 1% | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 49.9K 1% | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| T1 | MMUN2133LT1G | SC59-BEC | No supported OOMP component family could be inferred. |
| U1 | TPS61030RSAR | PVQFN-16 | No supported OOMP component family could be inferred. |
| X1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **125 DRC violations** (16 errors and 109 warnings) and **49 unconnected items**. 17 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-PowerBoost-1000-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

B1.2 reaches VBAT. LBI senses VBAT and FB senses 5.0V. R9 and R11 give different upper data biases.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 78 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 13 | B1, B11, B8, B2, B6, B5, B10 | 29.35 |
| `ENABLE` | control | 3 | B8, B12, B1 | 18.65 |
| `GND` | return | 28 | B7, B1, B11, B8, B4, B6, B3, B2, B5, B10, B9 | 8.02 |
| `LBO` | control | 3 | B8, B4, B1 | 27.81 |
| `Net-(L1-2)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-FB)` | feedback | 3 | B2, B1 | 9.32 |
| `Net-(U1-LBI)` | control | 3 | B3, B1 | 4.02 |
| `VBAT` | supply | 10 | B7, B1, B8, B3, B12, B4, B9 | 38.63 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
