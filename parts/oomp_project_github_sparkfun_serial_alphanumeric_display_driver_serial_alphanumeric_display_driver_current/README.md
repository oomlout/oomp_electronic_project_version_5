# hardware/AlphaNumeric-Display-Driver

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 9 eligible references (55.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 17 footprints. The last render placed 2 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R1 | 1 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| INPUT0 | M06SMD-FEMALE-V2 | 1X06-SMD-FEMALE-V2 | PCB pad count or mounting type conflicts with the inferred part. |
| OUTPUT0 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | V_REG_LDOSMD | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | A6282-LP | TSSOP-24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Alphanumeric_Display_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [sparkfun](../../navigation/board_pattern/display_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Serial Alphanumeric Display Driver modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Segment driver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [a6282](../../navigation/functional_block/display/led_driver/a6282/README.md) / [sparkfun](../../navigation/functional_block/display/led_driver/a6282/sparkfun/README.md) / [spar_936b9e](../../navigation/functional_block/display/led_driver/a6282/sparkfun/spar_936b9e/README.md) | U3 A6282-LP (unmatched) · [R1 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · R2 DNP (unmatched) |
| [B2 · DNP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_936b9e](../../navigation/functional_block/display/segment/sparkfun/spar_936b9e/README.md) | U1 DNP (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · V_REG_LDOSMD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_936b9e](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_936b9e/README.md) | U2 V_REG_LDOSMD (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Display chain output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_936b9e](../../navigation/functional_block/connector/header/sparkfun/spar_936b9e/README.md) | OUTPUT0 M06SMD (unmatched) |
| [B5 · Display chain input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_936b9e_b5](../../navigation/functional_block/connector/header/sparkfun/spar_936b9e_b5/README.md) | INPUT0 M06SMD-FEMALE-V2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Converted A6282 outputs reach 16 segment nets on DNP U1. R2 also DNP. Local 3.3V feeds U3 while both connectors carry VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 70 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle pair prevents independent verification of original signal and gate assignments. Recover XML or an independent native export.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [OUTPUT0](oomp_normalized/presentation/functional_blocks.html#B4) | Display chain output | SDO reaches U3. CLK, LE, OE, VCC and GND are shared with the other header. Converted evidence only. |
| [INPUT0](oomp_normalized/presentation/functional_blocks.html#B5) | Display chain input | SDI reaches U3. CLK, LE, OE, VCC and GND are shared with the other header. Converted evidence only. |
<!-- catalogue-blocks:end -->
