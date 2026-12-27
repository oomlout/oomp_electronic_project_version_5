# hardware/picoBuck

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

OOMP matched **10 of 29 eligible references (34.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C6 | 3 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CH1 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| CH2 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| CH3 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| D3 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| JP2 | CONN_023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | Component family was inferred, but package size was not. |
| L1 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |
| L2 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |
| L3 | 33µH/±20%/1.4A | SRN6045 | No supported OOMP component family could be inferred. |
| R1 | 0.3R | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 0.3R | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 0.3R | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 0.3R | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 0.3R | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 0.3R | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | AL8860 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | AL8860 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | AL8860 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/PicoBuck)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pico_buck_pico_buck_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [led_driver](../../navigation/board_pattern/power_converter/led_driver/README.md) / [sparkfun](../../navigation/board_pattern/power_converter/led_driver/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="pico Buck modules">](oomp_normalized/presentation/module_square.svg)

[Lighting](#lighting-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · AL8860 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [sparkfun](../../navigation/functional_block/lighting/led_driver/buck/al8860/sparkfun/README.md) / [spar_60a77e](../../navigation/functional_block/lighting/led_driver/buck/al8860/sparkfun/spar_60a77e/README.md) | U1 AL8860 (unmatched) · L1 33µH/±20%/1.4A (unmatched) · D1 MBRA140 (unmatched) · [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B3 · AL8860 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [sparkfun](../../navigation/functional_block/lighting/led_driver/buck/al8860/sparkfun/README.md) / [spar_60a77e_b3](../../navigation/functional_block/lighting/led_driver/buck/al8860/sparkfun/spar_60a77e_b3/README.md) | U2 AL8860 (unmatched) · L2 33µH/±20%/1.4A (unmatched) · D2 MBRA140 (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B5 · AL8860 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [buck](../../navigation/functional_block/lighting/led_driver/buck/README.md) / [al8860](../../navigation/functional_block/lighting/led_driver/buck/al8860/README.md) / [sparkfun](../../navigation/functional_block/lighting/led_driver/buck/al8860/sparkfun/README.md) / [spar_60a77e_b5](../../navigation/functional_block/lighting/led_driver/buck/al8860/sparkfun/spar_60a77e_b5/README.md) | U3 AL8860 (unmatched) · L3 33µH/±20%/1.4A (unmatched) · D3 MBRA140 (unmatched) · [C5 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · SET network 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_60a77e](../../navigation/functional_block/analog/current_sense/sparkfun/spar_60a77e/README.md) | [R1 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) (candidate) · [R4 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) (candidate) · SJ1 JUMPER-SMT_2_NO_NO-SILK (unmatched) |
| [B4 · SET network 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_60a77e_b4](../../navigation/functional_block/analog/current_sense/sparkfun/spar_60a77e_b4/README.md) | [R2 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) (candidate) · [R5 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) (candidate) · SJ2 JUMPER-SMT_2_NO_NO-SILK (unmatched) |
| [B6 · SET network 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_60a77e_b6](../../navigation/functional_block/analog/current_sense/sparkfun/spar_60a77e_b6/README.md) | [R3 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) (candidate) · [R6 0.3R](https://oom.lt/electronic_resistor_0805_0_3_ohm) (candidate) · SJ3 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_60a77e](../../navigation/functional_block/connector/terminal/sparkfun/spar_60a77e/README.md) | CH1 CONN_023.5MM_LOCK (unmatched) |
| [B8 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_60a77e_b8](../../navigation/functional_block/connector/terminal/sparkfun/spar_60a77e_b8/README.md) | CH2 CONN_023.5MM_LOCK (unmatched) |
| [B9 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_60a77e_b9](../../navigation/functional_block/connector/terminal/sparkfun/spar_60a77e_b9/README.md) | CH3 CONN_023.5MM_LOCK (unmatched) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_60a77e_b10](../../navigation/functional_block/connector/terminal/sparkfun/spar_60a77e_b10/README.md) | JP2 CONN_023.5MM_LOCK (unmatched) |
| [B11 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_60a77e_b11](../../navigation/functional_block/connector/terminal/sparkfun/spar_60a77e_b11/README.md) | [JP3 M022.54MM_SCREWTERM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (candidate) |
| [B12 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60a77e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_60a77e_b12](../../navigation/functional_block/connector/terminal/sparkfun/spar_60a77e_b12/README.md) | [JP4 M022.54MM_SCREWTERM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Three CTRL lines reach JP3 and JP4. Each channel has its own SET, SW, coil and resistor link. The load capacitor spans SET to the coil return. Each diode runs from SW to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 69 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 8 | B1, B3, B5, B10, B12 | 11.49 |
| `IND1-1` | switch_node | 3 | B1 | 0.00 |
| `IND2-1` | switch_node | 3 | B3 | 0.00 |
| `IND3-1` | switch_node | 3 | B5 | 0.00 |
| `VIN` | supply | 16 | B1, B3, B5, B10, B2, B4, B6 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
