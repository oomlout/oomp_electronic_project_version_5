# Hardware/Extra/Boost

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

OOMP matched **13 of 16 eligible references (81.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J5, J7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_750000_ohm`](https://oom.lt/electronic_resistor_0603_750000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | 2.2µH/±20%/1.5A | INDUCTOR_2.2UHCOPY | No supported OOMP component family could be inferred. |
| R7 | 1.125M | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| U$3 | SPARKFUN-POWERIC_PAM2401 | SPARKFUN-POWERIC_MSOP8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LiPo_Charger_Booster_5V_1A)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_boost_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [boost](../../navigation/board_pattern/power_converter/boost/README.md) / [sparkfun](../../navigation/board_pattern/power_converter/boost/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Boost modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · PAM2401](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [pam2401](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/sparkfun/README.md) / [spar_a03977](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/sparkfun/spar_a03977/README.md) | U$3 SPARKFUN-POWERIC_PAM2401 (unmatched) · L1 2.2µH/±20%/1.5A (unmatched) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · R3 DNP (unmatched) |
| [B2 · Feedback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [selectable](../../navigation/functional_block/power_supply/feedback/divider/selectable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/feedback/divider/selectable/sparkfun/README.md) / [spar_a03977](../../navigation/functional_block/power_supply/feedback/divider/selectable/sparkfun/spar_a03977/README.md) | [R4 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R7 1.125M](https://oom.lt/electronic_resistor_0603_1125000_ohm) (candidate) · JP4 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B8 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/enable/sparkfun/README.md) / [spar_a03977](../../navigation/functional_block/power_supply/enable/sparkfun/spar_a03977/README.md) | JP1 NC (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_a03977](../../navigation/functional_block/indicator/status/power/sparkfun/spar_a03977/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a03977](../../navigation/functional_block/connector/header/sparkfun/spar_a03977/README.md) | [J6 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a03977_b5](../../navigation/functional_block/connector/header/sparkfun/spar_a03977_b5/README.md) | [J5 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a03977_b6](../../navigation/functional_block/connector/header/sparkfun/spar_a03977_b6/README.md) | [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a03977_b7](../../navigation/functional_block/connector/header/sparkfun/spar_a03977_b7/README.md) | [J7 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3.1 and VBATT meet separate J7 pins. JP1 spans EN and VBATT. R3 on RSET is marked DNP. U$3 LX joins L1. JP4 controls a parallel feedback branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 39 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify R4 and R7 marked 750K and 1.125M against 750OHM symbols and the 1.125k schematic note.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN` | control | 3 | B4, B8, B1 | 13.26 |
| `GND` | return | 10 | B1, B6, B5, B2, B3 | 0.00 |
| `Net-(L1-2)` | switch_node | 2 | B1 | 6.07 |
| `Net-(U$3-FB)` | feedback | 4 | B2, B1 | 6.55 |
| `VBATT` | supply | 5 | B1, B7, B8 | 25.07 |
| `VCC` | supply | 7 | B1, B3, B5, B2 | 13.68 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
