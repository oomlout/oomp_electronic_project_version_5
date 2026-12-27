# Adafruit Proto Doubler PiCowbell

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **18 of 25 eligible references (72.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 87 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_19_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$7, U$15, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB2 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| ENA_SW0 | SPDT_RA | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| Q3 | DMG3415UFY | DFN2015-3 | Component family was inferred, but package size was not. |
| SW1 | RA Tact | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| U1 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X3 | JST_2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Doubler-PiCowbell-PCB)


<!-- catalogue-blocks:start -->
## Functional blocks

X3.2 is VBAT. SJ2 separates U1 VBAT from X3. Q3 drain is VBAT, source VSYS and gate VBUS. SW1 and ENA_SW0 have separate functions.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 445 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Reconstruct PR1 through PR23, each with two wires and three vias but no schematic contacts. Three additional single vias are separate.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 11 | B12, B13, B11, B10, B8 | 62.23 |
| `GND` | return | 95 | B1, B14, B12, B13, B11, B5, B9, B10, B7, B8, B4, B2, B3, B16, B6 | 374.02 |
| `Net-(U1-PROG)` | control | 3 | B2, B1 | 2.64 |
| `Net-(U1-STAT)` | control | 3 | B4, B1 | 2.38 |
| `Net-(U1-VBAT)` | supply | 2 | B15, B1 | 2.84 |
| `VBAT` | supply | 4 | B14, B3, B15, B6 | 11.34 |
| `VBUS` | supply | 14 | B1, B12, B13, B10, B4, B3 | 65.15 |
| `VREF` | reference_or_sense | 10 | B12, B13, B10, B8 | 40.24 |
| `VSYS` | supply | 11 | B12, B13, B10, B8, B3 | 49.14 |
| `~{EN}` | control | 11 | B12, B13, B5, B10, B8 | 87.34 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
