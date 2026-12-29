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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [boost](../../navigation/board_pattern/power/converter/boost/README.md) / [example_0005](../board_pattern_power_converter_boost/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Boost modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0517/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0578/README.md) |

**Still to verify** · Verify R4 and R7 marked 750K and 1.125M against 750OHM symbols and the 1.125k schematic note.

[Switching converter](#circuit-1) | [Feedback](#circuit-2) | [Indicator](#circuit-3) | [Data only header](#circuit-4) | [Power header](#circuit-5) | [Header](#circuit-6) | [Enable](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U$3 · SPARKFUN-POWERIC_PAM2401

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [pam2401](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) / [example_0003](../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0003/README.md) | U$3 SPARKFUN-POWERIC_PAM2401 (unmatched) · L1 2.2µH/±20%/1.5A (unmatched) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · R3 DNP (unmatched) |

<a name="circuit-2"></a>
### Feedback · R4 · 750K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Feedback · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [selectable](../../navigation/functional_block/power_supply/feedback/divider/selectable/README.md) / [example_0004](../functional_block_power_supply_feedback_divider_selectable/example/example_0004/README.md) | [R4 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R7 1.125M (unmatched) · JP4 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-3"></a>
### Indicator · D3 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0294](../functional_block_indicator_status_power/example/example_0294/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-4"></a>
### Data only header · J6 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Data only header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2443](../functional_block_connector_header/example/example_2443/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J6 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2444](../functional_block_connector_header/example/example_2444/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J5 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B6 · Power header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2445](../functional_block_connector_header/example/example_2445/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-6"></a>
### Header · J7 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2446](../functional_block_connector_header/example/example_2446/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J7 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-7"></a>
### Enable · JP1 · NC

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Enable · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a03977&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0025](../functional_block_power_supply_enable/example/example_0025/README.md) | JP1 NC (unmatched) |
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
