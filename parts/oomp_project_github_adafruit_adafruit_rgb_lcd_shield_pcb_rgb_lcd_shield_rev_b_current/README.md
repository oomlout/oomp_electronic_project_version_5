# Adafruit RGB LCD Shield Rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_lcd_shield_pcb_rgb_lcd_shield_rev_b_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

![Studio render of the populated PCB](oomp_normalized/presentation/images/pcb_studio.png)

## OOMP component placement

![OOMP component placement](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| ![KiCad populated view](oomp_normalized/presentation/images/pcb_3d_populated.png) | ![Isometric view](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| ![Back placement](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | ![Mechanical drawing](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **3 of 16 eligible references (18.8%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 38 footprints. The last render placed 3 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2 | 2 | `electronic_resistor_0805_4700_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RED0 | 1 | `electronic_resistor_0805_220_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BLUE0 | 220 | 0805-NO | No supported OOMP component family could be inferred. |
| DOWN0 | 6mm | 6MMX6MM_TACTILE_SMT | Component family was inferred, but package size was not. |
| E$1 | — | PCBFEAT-REV-040 | No supported OOMP component family could be inferred. |
| GRN0 | 330 | 0805-NO | No supported OOMP component family could be inferred. |
| IC1 | MCP23017SS | SSOP28 | No supported OOMP component family could be inferred. |
| LEFT0 | 6mm | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| RESET0 | 6mm | 6MMX6MM_TACTILE_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| RIGHT0 | 6mm | 6MMX6MM_TACTILE_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | 6mm | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |
| TM1 | 10K | RTRIM3314J | No supported OOMP component family could be inferred. |
| U1 | ARDUINOR3-NOIOREF-NOTEXT | ARDUINOR3-NOTEXT-NOIOREF | No supported OOMP component family could be inferred. |
| U$1 | HD44780LCD_RGBLONGPINS | LCD1602-RGB | No supported OOMP component family could be inferred. |
| UP0 | 6mm | 6MMX6MM_TACTILE_SMT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **105 DRC violations** (34 errors and 71 warnings) and **22 unconnected items**. 13 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-LCD-shield-PCB)
