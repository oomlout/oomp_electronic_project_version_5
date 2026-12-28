# hardware/pmod_hdmi/picodvi_pmod

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_picodvi_pmod_current/board_explorer.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 12 eligible references (91.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 12 footprints. The last render placed 11 component models. Check model coverage for J3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8, C9 | 9 | [`electronic_capacitor_0402_220_nano_farad`](https://oom.lt/electronic_capacitor_0402_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J3 | HDMI_A | picodvi:HDMI-SS-53000 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/PicoDVI)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_picodvi_pmod_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0027](../board_pattern_unclassified_pcb_only/example/example_0027/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="picodvi pmod modules">](oomp_normalized/presentation/module_square.svg)

**Still to verify** · Obtain the matching schematic for the recorded upstream design and compare every terminal group.

[Capacitor](#circuit-1) | [+5V rail bypass](#circuit-2) | [Power and data header](#circuit-3) | [Power header](#circuit-4) | [Contact](#circuit-5)

<a name="circuit-1"></a>
### Capacitor · 8 × 220n

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0459](../functional_block_analog_capacitor/example/example_0459/README.md) | [C1 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B2 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0460](../functional_block_analog_capacitor/example/example_0460/README.md) | [C2 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B3 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0461](../functional_block_analog_capacitor/example/example_0461/README.md) | [C3 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B4 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0462](../functional_block_analog_capacitor/example/example_0462/README.md) | [C4 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B5 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0463](../functional_block_analog_capacitor/example/example_0463/README.md) | [C5 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B6 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0464](../functional_block_analog_capacitor/example/example_0464/README.md) | [C6 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B7 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0465](../functional_block_analog_capacitor/example/example_0465/README.md) | [C7 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |
| [B8 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0466](../functional_block_analog_capacitor/example/example_0466/README.md) | [C8 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |

<a name="circuit-2"></a>
### +5V rail bypass · C9 · 220n

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · +5V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0700](../functional_block_power_supply_bypass/example/example_0700/README.md) | [C9 220n](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |

<a name="circuit-3"></a>
### Power and data header · J1 · 2 × 6 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1035](../functional_block_connector_header/example/example_1035/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/dual_row/README.md) | [J1 02x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) |

<a name="circuit-4"></a>
### Power header · J2 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1036](../functional_block_connector_header/example/example_1036/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J2 Conn_01x02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-5"></a>
### Contact · J3 · HDMI_A

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca8884&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0067](../functional_block_connector_contact/example/example_0067/README.md) | J3 HDMI_A (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J3 are labelled 02x06 and HDMI_A. The PCB separates /PMOD_CK+ from /CK+.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 52 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->
