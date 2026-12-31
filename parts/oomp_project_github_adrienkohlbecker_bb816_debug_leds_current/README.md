# debug_leds

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **20 of 27 eligible references (74.1%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_1206_3300_ohm`](https://oom.lt/electronic_resistor_1206_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R14, R15, R16, R17, R18 | 9 | [`electronic_resistor_1206_6800_ohm`](https://oom.lt/electronic_resistor_1206_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R12, R13 | 5 | [`electronic_resistor_1206_1000_ohm`](https://oom.lt/electronic_resistor_1206_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10, R11 | 3 | [`electronic_resistor_1206_1500_ohm`](https://oom.lt/electronic_resistor_1206_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAR1 | LED-Array-10-BGYR | Package_DIP:DIP-20_W7.62mm | Component family was inferred, but package size was not. |
| BAR2 | LED-Array-8-GYR | Package_DIP:DIP-16_W7.62mm | Component family was inferred, but package size was not. |
| C1 | 100n | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 100n | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| U1 | 74HC04 | Package_DIP:DIP-14_W7.62mm | Component family was inferred, but package size was not. |
| U2 | 74HC04 | Package_DIP:DIP-14_W7.62mm | Component family was inferred, but package size was not. |
| U3 | 74HC04 | Package_DIP:DIP-14_W7.62mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adrienkohlbecker/BB816)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=86e2a1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [bargraph](../../navigation/board_pattern/display/bargraph/README.md) / [example_0002](../board_pattern_display_bargraph/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="debug_leds modules">](oomp_normalized/presentation/module_square.svg)

[Logic bus pass-through](#circuit-1) | [74HC04 buffer bank](#circuit-2) | [Ten-segment indicator](#circuit-3) | [Eight-segment indicator](#circuit-4)

<a name="circuit-1"></a>
### Logic bus pass-through · J1 · 20 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Logic bus pass-through · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=86e2a1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0023](../functional_block_connector_header_gpio/example/example_0023/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J1 Conn_01x20](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) · [J2 Conn_01x20](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-2"></a>
### 74HC04 buffer bank · U1 · 74HC04

| Circuit and taxonomy | Components |
|---|---|
| [B2 · 74HC04 buffer bank · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=86e2a1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [example_0016](../functional_block_logic_inverter/example/example_0016/README.md) | U1 74HC04 (unmatched) · U2 74HC04 (unmatched) · U3 74HC04 (unmatched) · C1 100n (unmatched) · C2 100n (unmatched) |

<a name="circuit-3"></a>
### Ten-segment indicator · BAR1 · LED-Array-10-BGYR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Ten-segment indicator · BAR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=86e2a1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [bargraph](../../navigation/functional_block/display/bargraph/README.md) / [example_0001](../functional_block_display_bargraph/example/example_0001/README.md) | BAR1 LED-Array-10-BGYR (unmatched) · [R1 3.3k](https://oom.lt/electronic_resistor_1206_3300_ohm) · [R2 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R3 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R4 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R5 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R6 1k](https://oom.lt/electronic_resistor_1206_1000_ohm) · [R7 1k](https://oom.lt/electronic_resistor_1206_1000_ohm) · [R8 1k](https://oom.lt/electronic_resistor_1206_1000_ohm) · [R9 1.5k](https://oom.lt/electronic_resistor_1206_1500_ohm) · [R10 1.5k](https://oom.lt/electronic_resistor_1206_1500_ohm) |

<a name="circuit-4"></a>
### Eight-segment indicator · BAR2 · LED-Array-8-GYR

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Eight-segment indicator · BAR2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=86e2a1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [bargraph](../../navigation/functional_block/display/bargraph/README.md) / [example_0002](../functional_block_display_bargraph/example/example_0002/README.md) | BAR2 LED-Array-8-GYR (unmatched) · [R11 1.5k](https://oom.lt/electronic_resistor_1206_1500_ohm) · [R12 1k](https://oom.lt/electronic_resistor_1206_1000_ohm) · [R13 1k](https://oom.lt/electronic_resistor_1206_1000_ohm) · [R14 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R15 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R16 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R17 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) · [R18 6.8k](https://oom.lt/electronic_resistor_1206_6800_ohm) |

### Circuit diagrams

[Logic bus pass-through](oomp_normalized/presentation/modules/B1.svg) · [74HC04 buffer bank](oomp_normalized/presentation/modules/B2.svg) · [Ten-segment indicator](oomp_normalized/presentation/modules/B3.svg) · [Eight-segment indicator](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 7cd52d3e5f](https://github.com/adrienkohlbecker/BB816/tree/7cd52d3e5fd7cdf47ea94bcc063ab2456148a424) · [Source manifest](../../config/part_details/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 20 placements, 0 missing models and 0 placements to review. 7 footprints remain unmatched.

Original design from [adrienkohlbecker/BB816](https://github.com/adrienkohlbecker/BB816). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/original/upstream/1-README.md) · [2-LICENSE.txt](../../config/part_details/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/original/upstream/2-LICENSE.txt) · [3-LICENSE.txt](../../config/part_details/oomp_project_github_adrienkohlbecker_bb816_debug_leds_current/original/upstream/3-LICENSE.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The bus is passed through to J2. Eighteen inverter outputs and resistor paths drive two bargraphs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 158 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check which LED segments indicate active-low signals. The inverters and LED polarities both affect the display.
<!-- catalogue-blocks:end -->
