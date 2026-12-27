# Hardware/EL_Sequencer

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **59 of 98 eligible references (60.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 106 footprints. The last render placed 53 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C6, C7 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP6, JP7, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16 | 11 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5, R7, R9 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R22, R23, R24, R25 | 8 | [`electronic_resistor_0402_390_ohm`](https://oom.lt/electronic_resistor_0402_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R14, R15, R16, R17, R18, R19, R20, R21, R26, R27, R28, R29, R30, R31, R32, R33 | 16 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$5, U$6, U$7, U$8 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Battery | JST-2-SMD | No supported OOMP component family could be inferred. |
| J2 | DC-OUTPUT | JST-2-SMD | No supported OOMP component family could be inferred. |
| J3 | AC-INPUT | JST-2-SMD | No supported OOMP component family could be inferred. |
| J4 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J6 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J7 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J8 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J9 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J10 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J11 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP5 | PROG | 2X3 | No supported OOMP component family could be inferred. |
| R2 | 240 | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| RA0 | A | AXIAL-0.4 | Component family was inferred, but package size was not. |
| RB0 | B | AXIAL-0.4 | Component family was inferred, but package size was not. |
| S1 | POWER | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | RESET | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SJ1 | SOLDERJUMPERROUND | SJ_ROUND | No supported OOMP component family could be inferred. |
| U1 | LM317 | V-REG_DPACK | No supported OOMP component family could be inferred. |
| U2 | MIC5219-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U4-DNP0 | XBEE HEADER | XBEE-LONGPAD | No supported OOMP component family could be inferred. |
| U5 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U6 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U7 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U8 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U9 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U10 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U11 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U12 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U13 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U14 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U15 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U16 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U17 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U18 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U19 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U20 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/EL_Sequencer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [sparkfun](../../navigation/board_pattern/lighting/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="EL Sequencer modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Drive](#drive-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Inverter supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm317](../../navigation/functional_block/power_supply/linear_regulator/lm317/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/lm317/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/power_supply/linear_regulator/lm317/sparkfun/spar_5cf2a6/README.md) | U1 LM317 (unmatched) · [R1 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R2 240](https://oom.lt/electronic_resistor_0603_240_ohm) (candidate) · RA0 A (unmatched) · RB0 B (unmatched) · SJ1 SOLDERJUMPERROUND (unmatched) |
| [B13 · MIC5219-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521933](../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic521933/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/power_supply/linear_regulator/mic521933/sparkfun/spar_5cf2a6/README.md) | U2 MIC5219-3.3 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B51 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e8b4db](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e8b4db/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · EL channel A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6/README.md) | U9 Z0103MN (unmatched) · U5 MOC3063S (unmatched) · [R10 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R14 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R15 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B3 · EL channel B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b3](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b3/README.md) | U10 Z0103MN (unmatched) · U6 MOC3063S (unmatched) · [R11 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R16 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R17 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · EL channel C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b4](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b4/README.md) | U11 Z0103MN (unmatched) · U7 MOC3063S (unmatched) · [R12 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R18 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R19 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B5 · EL channel D](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b5](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b5/README.md) | U12 Z0103MN (unmatched) · U8 MOC3063S (unmatched) · [R13 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R20 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R21 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B6 · EL channel E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b6](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b6/README.md) | U17 Z0103MN (unmatched) · U13 MOC3063S (unmatched) · [R22 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R26 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R27 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B7 · EL channel F](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b7](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b7/README.md) | U18 Z0103MN (unmatched) · U14 MOC3063S (unmatched) · [R23 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R28 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R29 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B8 · EL channel G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b8](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b8/README.md) | U19 Z0103MN (unmatched) · U15 MOC3063S (unmatched) · [R24 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R30 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R31 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B9 · EL channel H](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [triac](../../navigation/functional_block/drive/triac/README.md) / [sparkfun](../../navigation/functional_block/drive/triac/sparkfun/README.md) / [spar_5cf2a6_b9](../../navigation/functional_block/drive/triac/sparkfun/spar_5cf2a6_b9/README.md) | U20 Z0103MN (unmatched) · U16 MOC3063S (unmatched) · [R25 390](https://oom.lt/electronic_resistor_0402_390_ohm) · [R32 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R33 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/indicator/status/power/sparkfun/spar_5cf2a6/README.md) | [LED1 Power](https://oom.lt/electronic_led_0603) · [R7 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B11 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/indicator/activity/sparkfun/spar_5cf2a6/README.md) | [LED2 Status](https://oom.lt/electronic_led_0603) · [R9 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328p](../../navigation/functional_block/controller/microcontroller/atmega328p/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328p/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/controller/microcontroller/atmega328p/sparkfun/spar_5cf2a6/README.md) | U3 ATMEGA328P (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_5cf2a6/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_7b2a26_b15](../../navigation/functional_block/analog/capacitor/sparkfun/spar_7b2a26_b15/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_5cf2a6_b16](../../navigation/functional_block/analog/capacitor/sparkfun/spar_5cf2a6_b16/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5cf2a6/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_5cf2a6_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_5cf2a6_b18/README.md) | [R4 2K](https://oom.lt/electronic_resistor_0402_2000_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_7b2a26_b32](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_7b2a26_b32/README.md) | [R6 2K](https://oom.lt/electronic_resistor_0402_2000_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/analog/resistor/sparkfun/spar_5cf2a6/README.md) | [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_5cf2a6_b21](../../navigation/functional_block/analog/resistor/sparkfun/spar_5cf2a6_b21/README.md) | [R5 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/clock/resonator/sparkfun/spar_5cf2a6/README.md) | Y1 8MHz (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/configuration/strap/sparkfun/spar_5cf2a6/README.md) | SJ2 SOLDERJUMPERNO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/connector/battery/sparkfun/spar_5cf2a6/README.md) | J1 Battery (unmatched) |
| [B25 · FTDI serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6/README.md) | [JP3 5V_FTDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B26 · Analog row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b26](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b26/README.md) | [JP2 I/O](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B27 · Battery pair](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b27](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b27/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B28 · EL channel B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d70410_b22](../../navigation/functional_block/connector/header/sparkfun/spar_d70410_b22/README.md) | [JP10 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B29 · EL channel C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b29](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b29/README.md) | [JP11 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B30 · EL channel D](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d70410_b23](../../navigation/functional_block/connector/header/sparkfun/spar_d70410_b23/README.md) | [JP12 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B31 · EL channel E](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b31](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b31/README.md) | [JP13 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B32 · EL channel F](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b32](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b32/README.md) | [JP14 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B33 · EL channel G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b33](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b33/README.md) | [JP15 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B34 · EL channel H](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b34](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b34/README.md) | [JP16 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B35 · Inverter feed](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d70410_b17](../../navigation/functional_block/connector/header/sparkfun/spar_d70410_b17/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B36 · EL supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d70410_b18](../../navigation/functional_block/connector/header/sparkfun/spar_d70410_b18/README.md) | [JP7 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B37 · EL channel A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b37](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b37/README.md) | [JP9 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B38 · Radio option](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5cf2a6_b38](../../navigation/functional_block/connector/header/sparkfun/spar_5cf2a6_b38/README.md) | [JP4 nRF24L01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B39 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6/README.md) | J3 AC-INPUT (unmatched) |
| [B40 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b40](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b40/README.md) | J2 DC-OUTPUT (unmatched) |
| [B41 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b41](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b41/README.md) | J10 M02-JST-2MM-SMT (unmatched) |
| [B42 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b42](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b42/README.md) | J11 M02-JST-2MM-SMT (unmatched) |
| [B43 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b43](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b43/README.md) | J4 M02-JST-2MM-SMT (unmatched) |
| [B44 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_d70410_b31](../../navigation/functional_block/connector/jst/sparkfun/spar_d70410_b31/README.md) | J5 M02-JST-2MM-SMT (unmatched) |
| [B45 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b45](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b45/README.md) | J6 M02-JST-2MM-SMT (unmatched) |
| [B46 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_d70410_b32](../../navigation/functional_block/connector/jst/sparkfun/spar_d70410_b32/README.md) | J7 M02-JST-2MM-SMT (unmatched) |
| [B47 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b47](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b47/README.md) | J8 M02-JST-2MM-SMT (unmatched) |
| [B48 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_5cf2a6_b48](../../navigation/functional_block/connector/jst/sparkfun/spar_5cf2a6_b48/README.md) | J9 M02-JST-2MM-SMT (unmatched) |
| [B49 · Xbee](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [xbee](../../navigation/functional_block/connector/xbee/README.md) / [sparkfun](../../navigation/functional_block/connector/xbee/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/connector/xbee/sparkfun/spar_5cf2a6/README.md) | U4-DNP0 XBEE HEADER (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B50 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/input/switch/sparkfun/spar_5cf2a6/README.md) | S1 POWER (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B52 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/programming/debug_port/sparkfun/spar_5cf2a6/README.md) | JP5 PROG (unmatched) |
| [B53 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_5cf2a6](../../navigation/functional_block/programming/reset/sparkfun/spar_5cf2a6/README.md) | S2 RESET (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ATMEGA328P U3 controls eight optocoupler and triac pairs. HVGND and logic GND are distinct. RA and RB have placeholders. The inverter supply and jumper states require verification.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

53 blocks · 299 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B25) | FTDI serial | TXO, FTDI_RXI via R3/R4 and DTR via R5/R6 and C5 to U3. Includes 5VUSB and returns. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Analog row | ADC2-7 from U3 with VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Battery pair | VBATT and ground shared with J1. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B28) | EL channel B | U10 switched terminal and HVGND also reach J5. Verify external supply and assembly. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B29) | EL channel C | U11 switched terminal and HVGND also reach J6. Verify external supply and assembly. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B30) | EL channel D | U12 switched terminal and HVGND also reach J7. Verify external supply and assembly. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B31) | EL channel E | U17 switched terminal and HVGND also reach J8. Verify external supply and assembly. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B32) | EL channel F | U18 switched terminal and HVGND also reach J9. Verify external supply and assembly. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B33) | EL channel G | U19 switched terminal and HVGND also reach J10. Verify external supply and assembly. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B34) | EL channel H | U20 switched terminal and HVGND also reach J11. Verify external supply and assembly. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | Inverter feed | INV and logic ground shared with J2. Check U1 settings and SJ1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B36) | EL supply | HV and HVGND also reach J3. Separate from logic ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B37) | EL channel A | U9 switched terminal and HVGND also reach J4. Verify external supply and assembly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B38) | Radio option | U3 SPI plus CSN, IRQ and CE/SLEEP with VCC and ground for the labelled nRF24L01 option. |
| [U4-DNP0](oomp_normalized/presentation/functional_blocks.html#B49) | XBee option | DNP labelled footprint. DIN/DOUT reach TXO/RXI, DTR shares CE/SLEEP and SJ2 can link DIO3 to DTR. Includes VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B52) | AVR programming | MISO, MOSI and SCK plus reset, VCC and ground reach ATMEGA328P U3 for in-system programming. |
<!-- catalogue-blocks:end -->
