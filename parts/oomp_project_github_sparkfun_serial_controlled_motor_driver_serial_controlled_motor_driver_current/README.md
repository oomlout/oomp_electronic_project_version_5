# Hardware/Serial Controlled Motor Driver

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

OOMP matched **23 of 29 eligible references (79.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C8, C9 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C11 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R7, R8 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C12 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| J8 | CORTEX_DEBUGPTH | 2X5-PTH-1.27MM | No supported OOMP component family could be inferred. |
| U1 | CY8C4245LQI-483 | QFN-40 | No supported OOMP component family could be inferred. |
| U2 | DRV8835 | WSON-12 | No supported OOMP component family could be inferred. |
| U$3 | SPX3819M5_3_3 | SOT-23-5-VREG | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Controlled_Motor_Driver)


<!-- catalogue-blocks:start -->
## Functional blocks

JP1 to JP4 ground mode inputs. JP5 can feed VCC from the local regulator. J1 to J7 are DNP. U1 drives DRV8835 MODE and both input pairs via P2.0 through P2.4.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 146 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B20) | Bridge A outputs | DNP row carries U2 AOUT1 and AOUT2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable serial bus | DNP row shares TX/SDA/MISO and RX/SCL/MOSI at U1. CLK_IN and SS_IN support SPI. Check mode and JP6. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B22) | Bridge B outputs | DNP row carries U2 BOUT1 and BOUT2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B23) | Expansion and configuration | DNP row has SDA_OUT, SCL_OUT, CONFIG_IN and CONFIG_OUT on U1. Check JP7 pull-ups. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B24) | Bridge supply | Both DNP contacts share VIN with U2 and the regulator. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B25) | Bridge return | Both DNP contacts share GND with U2. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B26) | Logic supply | DNP contact shares VCC with U2 logic. JP5 selects local regulator feed. |
<!-- catalogue-blocks:end -->
