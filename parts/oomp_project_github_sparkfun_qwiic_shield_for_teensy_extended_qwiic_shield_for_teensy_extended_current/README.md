# Hardware/Qwiic_Shield_for_Teensy_Extended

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

OOMP matched **8 of 10 eligible references (80.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J4, J5 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) | Vertical Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | TEENSY_EXTENDED | TEENSY_EXTENDED_NO_SILK | No supported OOMP component family could be inferred. |
| S1 | SMD_5.2MM | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Shield_for_Teensy_Extended)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_shield_for_teensy_extended_qwiic_shield_for_teensy_extended_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [i2c](../../navigation/board_pattern/passive_adapter/i2c/README.md) / [sparkfun](../../navigation/board_pattern/passive_adapter/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Shield for Teensy Extended modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_c6327b](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_c6327b/README.md) | [J2 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_Vertical](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) · [J5 QWIIC_Vertical](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) |
| [B4 · Alternate supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c6327b](../../navigation/functional_block/connector/header/sparkfun/spar_c6327b/README.md) | [J6 ALT PWR](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B5 · Teensy](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [teensy](../../navigation/functional_block/connector/header/teensy/README.md) / [sparkfun](../../navigation/functional_block/connector/header/teensy/sparkfun/README.md) / [spar_c601ee](../../navigation/functional_block/connector/header/teensy/sparkfun/spar_c601ee/README.md) | J1 TEENSY_EXTENDED (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_c6327b](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_c6327b/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_NO_SILK (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_c6327b](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_c6327b/README.md) | D1_BP0 JUMPER-SMT_2_NO_SILK (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_c601ee](../../navigation/functional_block/input/switch/sparkfun/spar_c601ee/README.md) | S1 SMD_5.2MM (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/README.md) / [spar_c601ee](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/spar_c601ee/README.md) | UNK3V3_ISO0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Series diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c601ee&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [sparkfun](../../navigation/functional_block/protection/series_diode/sparkfun/README.md) / [spar_c6327b](../../navigation/functional_block/protection/series_diode/sparkfun/spar_c6327b/README.md) | [D1 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

3V3_ISO maps to UNK3V3_ISO0. D1_BP0 can bypass the diode. D+ and D- are standalone pwr pins in the original symbol.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B4) | Alternate supply | Pin 2 feeds D1 anode. Pin 1 returns ground. Check D1_BP0 and the 3V isolation link. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B5) | Teensy host | SDA and SCL reach Qwiic. S1 takes PROG to ground. The host 3V feed uses an isolation link. |
<!-- catalogue-blocks:end -->
