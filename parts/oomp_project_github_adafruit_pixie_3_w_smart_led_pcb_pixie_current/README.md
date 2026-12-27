# Pixie

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 21 eligible references (38.1%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 34 footprints. The last render placed 8 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R4, R6 | 3 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R9 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_33_ohm`](https://oom.lt/electronic_resistor_0603_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | PIC12(L)F157X | MSOP-8 | No supported OOMP component family could be inferred. |
| IN0 | M030.1PWR+SIG | 1X03-0.1PWR+SIG | Component family was inferred, but package size was not. |
| LED1 | RGBLED_CA | RGBLED3W4PIN | Component family was inferred, but package size was not. |
| OUT0 | M030.1PWR+SIG | 1X03-0.1PWR+SIG | Component family was inferred, but package size was not. |
| Q1 | IRLML2060TRPBF | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | IRLML2060TRPBF | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q5 | IRLML2060TRPBF | SOT23-3 | Component family was inferred, but package size was not. |
| Q6 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| R1 | 1.74 0.25W | 1206 | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 1.74 0.25W | 1206 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 1.74 0.25W | 1206 | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **67 DRC violations** (12 errors and 55 warnings) and **17 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Pixie-3W-Smart-LED-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

IC1 gives PIC12(L)F157X without exact variant. PGD and PGC share red and green drive. R9 separates DGND and GND.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [IN0](oomp_normalized/presentation/functional_blocks.html#B6) | Pixel in | DIN feeds IC1 RA5. Pins 1 and 3 carry 5V and GND. |
| [OUT0](oomp_normalized/presentation/functional_blocks.html#B7) | Pixel out | DOUT from RA4 reaches pin 2 via R8. Pins 1 and 3 carry 5V and GND. |
<!-- catalogue-blocks:end -->
