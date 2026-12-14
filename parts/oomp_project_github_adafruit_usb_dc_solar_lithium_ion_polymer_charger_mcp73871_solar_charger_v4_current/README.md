# Adafruit MCP73871 Solar Charger v4

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_usb_dc_solar_lithium_ion_polymer_charger_mcp73871_solar_charger_v4_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 32 eligible references (75.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 36 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | `electronic_capacitor_0805_10_micro_farad` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHRG/LBO0 | 1 | `electronic_led_0805` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| DONE0 | 1 | `electronic_led_0805_green` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP3, JP4 | 3 | `electronic_connector_header_2_54_mm_pitch_through_hole_2_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5 | 1 | `electronic_connector_header_2_54_mm_pitch_through_hole_3_pin` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | `electronic_led_0805_red` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | `electronic_resistor_0805_0_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | `electronic_resistor_0805_270000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R12 | 2 | `electronic_resistor_0805_100000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R8, R9, R10 | 4 | `electronic_resistor_0805_1000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | `electronic_resistor_0805_2000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| RT2 | 1 | `electronic_resistor_0805_150000_ohm` | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$4, U$5, U$6, U$7 | 4 | `mechanical_mounting_hole_2_5_mm_round_plated` | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | JST_2PIN-SMT-RA | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| C4 | 4700uF/10V | E5-13 | Component family was inferred, but package size was not. |
| CN1 | DCIN | DCJACK_2MM_SMT | Component family was inferred, but package size was not. |
| CN4 | USBMINIBLARGE | USB-MINIB_LARGER | Component family was inferred, but package size was not. |
| D1 | MBR120VLSFT1G | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | MCP73871 | QFN20_4MM | No supported OOMP component family could be inferred. |
| LOAD0 | JST_2PIN-SMT-RA | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| THERM0 | 10K | 0805-THM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **209 DRC violations** (27 errors and 182 warnings) and **23 unconnected items**. 11 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/USB-DC-Solar-Lithium-Ion-Polymer-charger)
