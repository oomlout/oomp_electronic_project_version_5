# Hardware/BigEasyDriver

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

OOMP matched **32 of 44 eligible references (72.7%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C8, C9, C11 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP10, JP14 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8, JP9 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR_LED0 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R10, R11, R12, R20 | 9 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R14, R15 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C14 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| D1 | B340A-13-F | DO-214AC | Component family was inferred, but package size was not. |
| IC1 | A4988ALT1 | QFN-28-5MM_ALT1 | No supported OOMP component family could be inferred. |
| IC2 | LM317L | SCHMALZHAUS_SOT89 | No supported OOMP component family could be inferred. |
| JP5 | M04SCREW_LOCK | SCREWTERMINAL-3.5MM-4_LOCK | No supported OOMP component family could be inferred. |
| JP7 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| JP11 | M04SCREW_LOCK | SCREWTERMINAL-3.5MM-4_LOCK | No supported OOMP component family could be inferred. |
| JP12 | M04SCREW_LOCK | SCREWTERMINAL-3.5MM-4_LOCK | No supported OOMP component family could be inferred. |
| JP13 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| R16 | 10K | TRIMPOT-3MM-2 | PCB pad count or mounting type conflicts with the inferred part. |
| R18 | .11 | R2010 | Component family was inferred, but package size was not. |
| R19 | .11 | R2010 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Big_Easy_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [stepper](../../navigation/board_pattern/driver/stepper/README.md) / [sparkfun](../../navigation/board_pattern/driver/stepper/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Big Easy Driver modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Adjustable regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_6aaae5/README.md) | IC2 LM317L (unmatched) · [R6 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R8 240](https://oom.lt/electronic_resistor_0603_240_ohm) · UNK3/5V0 SOLDERJUMPERNO (unmatched) · APWR0 SOLDERJUMPERTRACE (unmatched) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_6aaae5/README.md) | [C7 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_120de7_b10](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_120de7_b10/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B37 · Charge pump](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [sparkfun](../../navigation/functional_block/power_supply/charge_pump/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/power_supply/charge_pump/sparkfun/spar_6aaae5/README.md) | [C11 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B38 · Flying capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [flying_capacitor](../../navigation/functional_block/power_supply/flying_capacitor/README.md) / [sparkfun](../../navigation/functional_block/power_supply/flying_capacitor/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/power_supply/flying_capacitor/sparkfun/spar_6aaae5/README.md) | [C6 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/indicator/status/power/sparkfun/spar_6aaae5/README.md) | [PWR_LED0 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · A4988ALT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [a4988](../../navigation/functional_block/drive/motor/a4988/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/a4988/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/drive/motor/a4988/sparkfun/spar_6aaae5/README.md) | IC1 A4988ALT1 (unmatched) · [C10 .22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6aaae5/README.md) | [C1 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6aaae5_b5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6aaae5_b5/README.md) | [C8 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6aaae5_b5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6aaae5_b5/README.md) | [C9 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6aaae5_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6aaae5_b7/README.md) | C14 47uF (unmatched) |
| [B8 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/analog/current_sense/sparkfun/spar_6aaae5/README.md) | R18 .11 (unmatched) |
| [B9 · Current sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [sparkfun](../../navigation/functional_block/analog/current_sense/sparkfun/README.md) / [spar_6aaae5_b9](../../navigation/functional_block/analog/current_sense/sparkfun/spar_6aaae5_b9/README.md) | R19 .11 (unmatched) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5/README.md) | [R1 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b11/README.md) | [R10 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b12/README.md) | [R11 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b13/README.md) | [R12 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b14/README.md) | [R2 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b15/README.md) | [R20 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b16](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b16/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b17](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b17/README.md) | [R4 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6aaae5_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6aaae5_b18/README.md) | [R13 8.2K](https://oom.lt/electronic_resistor_0603_8200_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/analog/resistor/sparkfun/spar_6aaae5/README.md) | [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6aaae5_b20](../../navigation/functional_block/analog/resistor/sparkfun/spar_6aaae5_b20/README.md) | [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B21 · Trimmer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [sparkfun](../../navigation/functional_block/analog/trimmer/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/analog/trimmer/sparkfun/spar_6aaae5/README.md) | R16 10K (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/connector/contact/sparkfun/spar_6aaae5/README.md) | U$3 PAD (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_6aaae5_b23](../../navigation/functional_block/connector/contact/sparkfun/spar_6aaae5_b23/README.md) | U$4 PAD (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_6aaae5_b24](../../navigation/functional_block/connector/contact/sparkfun/spar_6aaae5_b24/README.md) | U$5 PAD (unmatched) |
| [B25 · Motor supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/connector/header/sparkfun/spar_6aaae5/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B26 · Enable and mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6aaae5_b26](../../navigation/functional_block/connector/header/sparkfun/spar_6aaae5_b26/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B27 · Stepper modes](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6aaae5_b27](../../navigation/functional_block/connector/header/sparkfun/spar_6aaae5_b27/README.md) | [JP10 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B28 · Step and direction](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6aaae5_b28](../../navigation/functional_block/connector/header/sparkfun/spar_6aaae5_b28/README.md) | [JP14 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B29 · Winding outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6aaae5_b29](../../navigation/functional_block/connector/header/sparkfun/spar_6aaae5_b29/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B30 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/connector/terminal/sparkfun/spar_6aaae5/README.md) | JP13 M023.5MM_LOCK (unmatched) |
| [B31 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_6aaae5_b31](../../navigation/functional_block/connector/terminal/sparkfun/spar_6aaae5_b31/README.md) | JP7 M023.5MM_LOCK (unmatched) |
| [B32 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_6aaae5_b32](../../navigation/functional_block/connector/terminal/sparkfun/spar_6aaae5_b32/README.md) | JP11 M04SCREW_LOCK (unmatched) |
| [B33 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_6aaae5_b33](../../navigation/functional_block/connector/terminal/sparkfun/spar_6aaae5_b33/README.md) | JP12 M04SCREW_LOCK (unmatched) |
| [B34 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_6aaae5_b34](../../navigation/functional_block/connector/terminal/sparkfun/spar_6aaae5_b34/README.md) | JP5 M04SCREW_LOCK (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_6aaae5/README.md) | [R5 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Series diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [sparkfun](../../navigation/functional_block/protection/series_diode/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/protection/series_diode/sparkfun/spar_6aaae5/README.md) | D1 B340A-13-F (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_6aaae5](../../navigation/functional_block/test/contact/sparkfun/spar_6aaae5/README.md) | TP1 TPPAD1-13 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D1 feeds V+ from JP1 and JP7. R16 sets CUR_REF. U$3 to U$5 are small lands paired with IC1 pads 7, 20 and 25. APWR0 links 5V_ALT to VCC. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

41 blocks · 134 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Motor supply | Pin 2 feeds D1 to V+. Pin 1 is GND. JP7 shares the pair. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B26) | Enable and mode | ENABLE and MS1 reach IC1 and JP13. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Stepper modes | MS2, MS3, RESET and SLEEP reach IC1 and JP11. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Step and direction | DIR_IN and STEP_IN reach IC1 via R14 and R15. VCC and GND are separate contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B29) | Winding outputs | COILA± and COILB± reach IC1 and parallel JP5. |
<!-- catalogue-blocks:end -->
