# Hardware/RTC-Module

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

OOMP matched **14 of 20 eligible references (70.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R7 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$6, U$7 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | BATTERY-12MM_PTH | BATTCON_12MM_PTH | No supported OOMP component family could be inferred. |
| C1 | .22F-SUPERCAP | DSK-RADIAL-6.8MM | Component family was inferred, but package size was not. |
| J1 | SMD | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J2 | SMD | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| SJ2 | JUMPER-SMT_3_2-NC_PASTE_SILK | SMT-JUMPER_3_2-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| U2 | RV-1805 | RV-1805 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_RTC_Module)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_rtc_module_rtc_module_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [realtime_clock](../../navigation/board_pattern/realtime_clock/README.md) / [i2c](../../navigation/board_pattern/realtime_clock/i2c/README.md) / [example_0001](../board_pattern_realtime_clock_i2c/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RTC Module modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0018/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0003/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0009/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0012/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0009/README.md) |

[Backup](#circuit-1) | [Qwiic · I²C](#circuit-2) | [Pullups · I²C](#circuit-3) | [Realtime](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Data only header](#circuit-7)

<a name="circuit-1"></a>
### Backup · JP1 · JUMPER-SMT_3_1-NC_TRACE_NO-SILK

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backup · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0004](../functional_block_battery_backup/example/example_0004/README.md) | JP1 JUMPER-SMT_3_1-NC_TRACE_NO-SILK (unmatched) · BT1 BATTERY-12MM_PTH (unmatched) · [R5 470](https://oom.lt/electronic_resistor_0603_470_ohm) · C1 .22F-SUPERCAP (unmatched) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [C3 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-2"></a>
### Qwiic · I²C · J1 · SMD

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Qwiic · I²C · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0008](../functional_block_connector_i2c_qwiic/example/example_0008/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J1 SMD (unmatched) · J2 SMD (unmatched) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0102](../functional_block_communication_i2c_pullups/example/example_0102/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · SJ2 JUMPER-SMT_3_2-NC_PASTE_SILK (unmatched) |

<a name="circuit-4"></a>
### Realtime · U2 · RV-1805

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Realtime · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [rv1805](../../navigation/functional_block/clock/realtime/rv1805/README.md) / [example_0001](../functional_block_clock_realtime_rv1805/example/example_0001/README.md)<br>↳ Local bypass · C4 10nF · 3.3V to GND | U2 RV-1805 (unmatched) · [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-5"></a>
### Capacitor · C2 · 47pF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0767](../functional_block_analog_capacitor/example/example_0767/README.md) | [C2 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |

<a name="circuit-6"></a>
### Rail bias · 3 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1095](../functional_block_analog_rail_bias/example/example_1095/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1777](../functional_block_analog_rail_bias/example/example_1777/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0826](../functional_block_analog_rail_bias/example/example_0826/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Data only header · J4 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=041ec4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1335](../functional_block_connector_header/example/example_1335/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J4 CONN_031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 selects a backup branch via R6 to VBACKUP. C2 is on CAP_RC. J4 exposes PSW, INT and RST. U2 pad 11 is a zero-area unassigned Eagle placeholder.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 55 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
