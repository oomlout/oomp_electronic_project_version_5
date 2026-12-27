# Hardware/ZX_Distance_and_Gesture_Sensor_PTH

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

OOMP matched **23 of 35 eligible references (65.7%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5, C8 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5, R7 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED-IR-THRUTSAL6100 | LED5MM | Component family was inferred, but package size was not. |
| D2 | LED-IR-THRUTSAL6100 | LED5MM | Component family was inferred, but package size was not. |
| D3 | SFH4641SHORT2 | SFH4641-SHORT2 | Component family was inferred, but package size was not. |
| D4 | SFH4641SHORT2 | SFH4641-SHORT2 | Component family was inferred, but package size was not. |
| Q1 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNEL2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| U1 | PIC16F1823-14PINTSSOP | TSSOP14 | No supported OOMP component family could be inferred. |
| U2 | MCP6021T-E/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | DMC2700UDM | SOT26 | No supported OOMP component family could be inferred. |
| U4 | DMC2700UDM | SOT26 | No supported OOMP component family could be inferred. |
| U5 | BRM-2A18VERT | BRM-2508_VERT | No supported OOMP component family could be inferred. |
| U6 | TSOP57238TT1 | TSOP572 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ZX_Distance_and_Gesture_Sensor)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_zx_distance_and_gesture_sensor_zx_distance_and_gesture_sensor_pth_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c](../../navigation/board_pattern/interface/i2c/README.md) / [sparkfun](../../navigation/board_pattern/interface/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ZX Distance and Gesture Sensor PTH modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks) | [Unresolved](#unresolved-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_1b639e_b1](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_1b639e_b1/README.md) | [R10 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R11 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [sparkfun](../../navigation/functional_block/analog/amplifier/sparkfun/README.md) / [spar_1b639e_b2](../../navigation/functional_block/analog/amplifier/sparkfun/spar_1b639e_b2/README.md) | U2 MCP6021T-E/OT (unmatched) |
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b639e_b3](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b639e_b3/README.md) | [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b639e_b4](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b639e_b4/README.md) | [C6 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b639e_b5_revision_2](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b639e_b5_revision_2/README.md) | C2 DNP (unmatched) |
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_1b639e_b6](../../navigation/functional_block/analog/diode/sparkfun/spar_1b639e_b6/README.md) | D3 SFH4641SHORT2 (unmatched) |
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_1b639e_b7_revision_2](../../navigation/functional_block/analog/diode/sparkfun/spar_1b639e_b7_revision_2/README.md) | D4 SFH4641SHORT2 (unmatched) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b639e_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b639e_b8/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b639e_b9_revision_2](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b639e_b9_revision_2/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b639e_b10_revision_2](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b639e_b10_revision_2/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b639e_b12_revision_2](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b639e_b12_revision_2/README.md) | [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b639e_b13](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b639e_b13/README.md) | [R6 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b639e_b14_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b639e_b14_revision_2/README.md) | [R8 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b639e_b15_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b639e_b15_revision_2/README.md) | [R3 10](https://oom.lt/electronic_resistor_0603_10_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b639e_b16_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b639e_b16_revision_2/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B17 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b639e_b17_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b639e_b17_revision_2/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_1b639e_b18](../../navigation/functional_block/analog/transistor/sparkfun/spar_1b639e_b18/README.md) | Q1 MMBT2222A (unmatched) |
| [B19 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_1b639e_b19_revision_2](../../navigation/functional_block/analog/transistor/sparkfun/spar_1b639e_b19_revision_2/README.md) | Q2 MOSFET-NCHANNEL2N7002PW (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_1b639e_b11](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_1b639e_b11/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B20 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_1b639e_b20](../../navigation/functional_block/configuration/address/sparkfun/spar_1b639e_b20/README.md) | SJ2 JUMPER-PAD-2-NOYES_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1b639e_b21](../../navigation/functional_block/connector/header/sparkfun/spar_1b639e_b21/README.md) | [JP3 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1b639e_b22_revision_2](../../navigation/functional_block/connector/header/sparkfun/spar_1b639e_b22_revision_2/README.md) | [JP1 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_1b639e_b23](../../navigation/functional_block/indicator/status/sparkfun/spar_1b639e_b23/README.md) | D1 LED-IR-THRUTSAL6100 (unmatched) |
| [B24 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_1b639e_b24_revision_2](../../navigation/functional_block/indicator/status/sparkfun/spar_1b639e_b24_revision_2/README.md) | D2 LED-IR-THRUTSAL6100 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e_b25](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e_b25/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e_b26](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e_b26/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e_b27](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e_b27/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e_b28](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e_b28/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e_b29_revision_2](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e_b29_revision_2/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_1b639e_b30](../../navigation/functional_block/test/contact/sparkfun/spar_1b639e_b30/README.md) | TP1 TEST-POINT3X4 (unmatched) |
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_1b639e_b31_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_1b639e_b31_revision_2/README.md) | TP2 TEST-POINT3X4 (unmatched) |
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_1b639e_b32_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_1b639e_b32_revision_2/README.md) | TP3 TEST-POINT3X4 (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_1b639e_b33_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_1b639e_b33_revision_2/README.md) | TP4 TEST-POINT3X4 (unmatched) |
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_1b639e_b34_revision_2](../../navigation/functional_block/test/contact/sparkfun/spar_1b639e_b34_revision_2/README.md) | TP5 TEST-POINT3X4 (unmatched) |

### Unresolved blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [sparkfun](../../navigation/functional_block/unresolved/device/sparkfun/README.md) / [spar_1b639e_b35](../../navigation/functional_block/unresolved/device/sparkfun/spar_1b639e_b35/README.md) | U5 BRM-2A18VERT (unmatched) |
| [B36 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [sparkfun](../../navigation/functional_block/unresolved/device/sparkfun/README.md) / [spar_1b639e_b36_revision_2](../../navigation/functional_block/unresolved/device/sparkfun/spar_1b639e_b36_revision_2/README.md) | U3 DMC2700UDM (unmatched) |
| [B37 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [sparkfun](../../navigation/functional_block/unresolved/device/sparkfun/README.md) / [spar_1b639e_b37_revision_2](../../navigation/functional_block/unresolved/device/sparkfun/spar_1b639e_b37_revision_2/README.md) | U4 DMC2700UDM (unmatched) |
| [B38 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [sparkfun](../../navigation/functional_block/unresolved/device/sparkfun/README.md) / [spar_1b639e_b38_revision_2](../../navigation/functional_block/unresolved/device/sparkfun/spar_1b639e_b38_revision_2/README.md) | U1 PIC16F1823-14PINTSSOP (unmatched) |
| [B39 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b639e&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [sparkfun](../../navigation/functional_block/unresolved/device/sparkfun/README.md) / [spar_1b639e_b39_revision_2](../../navigation/functional_block/unresolved/device/sparkfun/spar_1b639e_b39_revision_2/README.md) | U6 TSOP57238TT1 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

39 blocks · 111 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Resolve controller, optical receiver and drive stages.
<!-- catalogue-blocks:end -->
