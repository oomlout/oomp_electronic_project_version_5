# Adafruit Terminal Block BFF

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_block_bff_pcb_adafruit_terminal_block_bff_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_block_bff_pcb_adafruit_terminal_block_bff_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 89 other references. The PCB contains 96 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C20 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CHG0 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| DONE0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R8 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2, U$3, U$4 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | PMEG2020 | SOD-123FL | Component family was inferred, but package size was not. |
| U3 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | QTPY_SOCKET_DUAL_SMT | QTPY_SMT | No supported OOMP component family could be inferred. |
| X2 | JSTPH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **149 DRC violations** (66 errors and 83 warnings) and **22 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Terminal-Block-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_block_bff_pcb_adafruit_terminal_block_bff_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [charger](../../navigation/board_pattern/battery/charger/README.md) / [terminal_breakout](../../navigation/board_pattern/battery/charger/terminal_breakout/README.md) / [adafruit](../../navigation/board_pattern/battery/charger/terminal_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Terminal Block BFF modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MCP73831](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [adafruit](../../navigation/functional_block/battery/charger/mcp73831/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/battery/charger/mcp73831/adafruit/adaf_5586cc/README.md) | U3 MCP73831T-2ACI/OT (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C20 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B2 · PROG network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [adafruit](../../navigation/functional_block/battery/charge_program/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/battery/charge_program/adafruit/adaf_5586cc/README.md) | [R8 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R1 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) · SJ1 SOLDERJUMPER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_db9d54/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/connector/battery/adafruit/adaf_5586cc/README.md) | X2 JSTPH (unmatched) |
| [B7 · Socket](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [socket](../../navigation/functional_block/connector/socket/README.md) / [adafruit](../../navigation/functional_block/connector/socket/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/connector/socket/adafruit/adaf_5586cc/README.md) | X1 QTPY_SOCKET_DUAL_SMT (unmatched) |
| [B8 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/connector/terminal/adafruit/adaf_5586cc/README.md) | [JP1 Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |
| [B9 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_5586cc_b9](../../navigation/functional_block/connector/terminal/adafruit/adaf_5586cc_b9/README.md) | [JP2 Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/indicator/activity/adafruit/adaf_5586cc/README.md) | [DONE0 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_5586cc_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_5586cc_b5/README.md) | [CHG0 ORANGE](https://oom.lt/electronic_led_0603) · [R2 5.1K](https://oom.lt/electronic_resistor_0402_5100_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5586cc&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [adafruit](../../navigation/functional_block/power_supply/rail_isolation/adafruit/README.md) / [adaf_5586cc](../../navigation/functional_block/power_supply/rail_isolation/adafruit/adaf_5586cc/README.md) | [D2 PMEG2020](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X2.2 is VBAT and X2.1 is GND. D2 runs from VBAT to +5V. SJ2 links +5V to U3 VDD. CHG0 and DONE0 oppose each other at STAT. Silkscreen and schematic programming notes differ.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 79 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 7 | B1, B5, B10, B8, B7 | 37.33 |
| `3.3V` | supply | 4 | B3, B8, B7 | 28.33 |
| `GND` | return | 15 | B1, B3, B4, B8, B2, B7, B6 | 17.12 |
| `Net-(U3-PROG)` | control | 3 | B2, B1 | 2.85 |
| `Net-(U3-STAT)` | control | 3 | B5, B4, B1 | 26.43 |
| `Net-(U3-VDD)` | supply | 2 | B1 | 3.07 |
| `VBAT` | supply | 4 | B1, B10, B6 | 8.53 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
