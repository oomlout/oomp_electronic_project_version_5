# Hardware/LTC4150_BOB

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 17 eligible references (70.6%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 25 footprints. The last render placed 12 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R6 | 2 | [`electronic_resistor_0603_75000_ohm`](https://oom.lt/electronic_resistor_0603_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R8 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7, R9 | 3 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | JST | JST-2-SMD | No supported OOMP component family could be inferred. |
| R1 | 0.05 | 1206 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | DNP | AXIAL-0.3 | Component family was inferred, but package size was not. |
| SJ1 | SOLDERJUMPERNC | SJ_2S | No supported OOMP component family could be inferred. |
| U1 | LTC4150 | MSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LTC4150_Coulomb_Counter_BOB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ltc4150_coulomb_counter_bob_ltc4150_bob_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [battery](../../navigation/board_pattern/battery/README.md) / [coulomb_counter](../../navigation/board_pattern/battery/coulomb_counter/README.md) / [sparkfun](../../navigation/board_pattern/battery/coulomb_counter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="LTC4150 BOB modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LTC4150](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coulomb_counter](../../navigation/functional_block/battery/coulomb_counter/README.md) / [ltc4150](../../navigation/functional_block/battery/coulomb_counter/ltc4150/README.md) / [sparkfun](../../navigation/functional_block/battery/coulomb_counter/ltc4150/sparkfun/README.md) / [spar_bdc24b](../../navigation/functional_block/battery/coulomb_counter/ltc4150/sparkfun/spar_bdc24b/README.md) | U1 LTC4150 (unmatched) · [R1 0.05](https://oom.lt/electronic_resistor_1206_0_05_ohm) (candidate) · R2 DNP (unmatched) · [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Clear network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [clear](../../navigation/functional_block/configuration/clear/README.md) / [sparkfun](../../navigation/functional_block/configuration/clear/sparkfun/README.md) / [spar_bdc24b](../../navigation/functional_block/configuration/clear/sparkfun/spar_bdc24b/README.md) | SJ1 SOLDERJUMPERNC (unmatched) · [R4 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R3 75K](https://oom.lt/electronic_resistor_0603_75000_ohm) · SJ2 SOLDERJUMPERNO (unmatched) |
| [B4 · INT and POL](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/pullup/sparkfun/README.md) / [spar_bdc24b](../../navigation/functional_block/configuration/pullup/sparkfun/spar_bdc24b/README.md) | [R5 3.3K](https://oom.lt/electronic_resistor_0603_3300_ohm) · [R7 3.3K](https://oom.lt/electronic_resistor_0603_3300_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Shutdown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [shutdown](../../navigation/functional_block/power_supply/shutdown/README.md) / [sparkfun](../../navigation/functional_block/power_supply/shutdown/sparkfun/README.md) / [spar_bdc24b](../../navigation/functional_block/power_supply/shutdown/sparkfun/spar_bdc24b/README.md) | [R8 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R6 75K](https://oom.lt/electronic_resistor_0603_75000_ohm) · [R9 3.3K](https://oom.lt/electronic_resistor_0603_3300_ohm) · SJ3 SOLDERJUMPERNO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_bdc24b](../../navigation/functional_block/connector/battery/sparkfun/spar_bdc24b/README.md) | JP1 JST (unmatched) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_bdc24b](../../navigation/functional_block/connector/header/sparkfun/spar_bdc24b/README.md) | [JP2 IN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_bdc24b_b7](../../navigation/functional_block/connector/header/sparkfun/spar_bdc24b_b7/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdc24b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_bdc24b_b8](../../navigation/functional_block/connector/header/sparkfun/spar_bdc24b_b8/README.md) | [JP3 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1.2 is IN and JP1.1 is GND. SENSE- reads IN and SENSE+ reads OUT with VDD. C2 spans CF+ to CF-. R2 parallels R1 and is marked DNP. JP4 exposes VIO and control lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 50 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B1, B5, B6, B8, B7, B2, B3 | 5.78 |
| `IN` | feedback | 5 | B5, B6, B1 | 14.32 |
| `Net-(U1-~{SHDN})` | control | 4 | B3, B1 | 15.09 |
| `OUT` | feedback, supply | 6 | B1, B8 | 21.87 |
| `VIO` | supply | 4 | B7, B4, B3 | 45.87 |
| `~{SHDN}` | control | 4 | B7, B3 | 17.06 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
