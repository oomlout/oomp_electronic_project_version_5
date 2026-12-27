# Hardware/EasyDriver_v45

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_easy_driver_easy_driver_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 38 eligible references (78.9%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 47 footprints. The last render placed 28 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0603_680_pico_farad`](https://oom.lt/electronic_capacitor_0603_680_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP4, JP5, JP6, JP7 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP8, JP9 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| PWR_LED0 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9, R18, R19 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R14, R15, R20, R21 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17 | 1 | [`electronic_resistor_0603_6800_ohm`](https://oom.lt/electronic_resistor_0603_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| IC1 | A3967SLB | SO24W | No supported OOMP component family could be inferred. |
| IC2 | V_REG_317SMD | SOT223 | No supported OOMP component family could be inferred. |
| R1 | .75 | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | .75 | 0805 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 2.49K | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 240 | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 10K | TRIMPOT-3MM-2 | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Easy_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_easy_driver_easy_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [stepper](../../navigation/board_pattern/driver/stepper/README.md) / [sparkfun](../../navigation/board_pattern/driver/stepper/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Easy Driver modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Adjustable regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_2b196a/README.md) | IC2 V_REG_317SMD (unmatched) · [R6 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R8 240](https://oom.lt/electronic_resistor_0603_240_ohm) (candidate) · SJ2 SOLDERJUMPERNO (unmatched) · SJ1 SOLDERJUMPERTRACE (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Timing network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [timing](../../navigation/functional_block/configuration/timing/README.md) / [sparkfun](../../navigation/functional_block/configuration/timing/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/configuration/timing/sparkfun/spar_2b196a/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) · [C4 680pF](https://oom.lt/electronic_capacitor_0603_680_pico_farad) |
| [B3 · Timing network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [timing](../../navigation/functional_block/configuration/timing/README.md) / [sparkfun](../../navigation/functional_block/configuration/timing/sparkfun/README.md) / [spar_2b196a_b3](../../navigation/functional_block/configuration/timing/sparkfun/spar_2b196a_b3/README.md) | [R4 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) · [C5 680pF](https://oom.lt/electronic_capacitor_0603_680_pico_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/indicator/status/power/sparkfun/spar_2b196a/README.md) | [PWR_LED0 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · A3967SLB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [a3967](../../navigation/functional_block/drive/motor/a3967/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/a3967/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/drive/motor/a3967/sparkfun/spar_2b196a/README.md) | IC1 A3967SLB (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/analog/capacitor/sparkfun/spar_2b196a/README.md) | [C1 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_2b196a_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_2b196a_b7/README.md) | [C2 1uf](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_2b196a_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_2b196a_b8/README.md) | C3 47uF (unmatched) |
| [B9 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/analog/current_sense/sparkfun/spar_2b196a/README.md) | [R1 .75](https://oom.lt/electronic_resistor_0805_0_75_ohm) (candidate) |
| [B10 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_2b196a_b10](../../navigation/functional_block/analog/current_sense/sparkfun/spar_2b196a_b10/README.md) | [R2 .75](https://oom.lt/electronic_resistor_0805_0_75_ohm) (candidate) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b12/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b13/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b14/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b15/README.md) | [R14 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b16](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b16/README.md) | [R20 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b17](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b17/README.md) | [R21 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b18/README.md) | [R5 2.49K](https://oom.lt/electronic_resistor_0603_2490_ohm) (candidate) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_2b196a_b19](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_2b196a_b19/README.md) | [R17 6.8K](https://oom.lt/electronic_resistor_0603_6800_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/analog/resistor/sparkfun/spar_2b196a/README.md) | [R18 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_2b196a_b21](../../navigation/functional_block/analog/resistor/sparkfun/spar_2b196a_b21/README.md) | [R19 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B22 · Trimmer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [sparkfun](../../navigation/functional_block/analog/trimmer/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/analog/trimmer/sparkfun/spar_2b196a/README.md) | R16 10K (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Motor supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/connector/header/sparkfun/spar_2b196a/README.md) | [JP1 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · Logic rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b2ff23_b6](../../navigation/functional_block/connector/header/sparkfun/spar_b2ff23_b6/README.md) | [JP4 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B25 · Mode and sleep](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_2b196a_b25](../../navigation/functional_block/connector/header/sparkfun/spar_2b196a_b25/README.md) | [JP5 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B26 · Mode and enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_2b196a_b26](../../navigation/functional_block/connector/header/sparkfun/spar_2b196a_b26/README.md) | [JP6 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B27 · Decay and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_2b196a_b27](../../navigation/functional_block/connector/header/sparkfun/spar_2b196a_b27/README.md) | [JP7 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B28 · Step and direction](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_2b196a_b28](../../navigation/functional_block/connector/header/sparkfun/spar_2b196a_b28/README.md) | [JP2 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B29 · Winding outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_2b196a_b29](../../navigation/functional_block/connector/header/sparkfun/spar_2b196a_b29/README.md) | [JP3 M041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_2b196a/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b196a&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_2b196a](../../navigation/functional_block/test/contact/sparkfun/spar_2b196a/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 senses through R1 and R2. The two RC pins have independent timing branches. R16 sets VREF. SJ1 links 5V_ALT to VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 105 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Motor supply | V+ reaches IC1 and the IC2 regulator. GND returns both. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Logic rail | VCC and GND reach IC1. SJ1 can link VCC to 5V_ALT. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B25) | Mode and sleep | MS1 and SLEEP reach IC1 with R14 and R11 pull-ups. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B26) | Mode and enable | MS2 and ENABLE reach IC1 with R10 and R13 bias. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B27) | Decay and reset | PFD reaches R12 and R17. RESET has R15 to VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B28) | Step and direction | DIR_IN and STEP_IN reach IC1 via R18 and R19. R20 and R21 bias the inputs. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B29) | Winding outputs | OUT1A, OUT1B, OUT2A and OUT2B connect to IC1. |
<!-- catalogue-blocks:end -->
