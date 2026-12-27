# Adafruit S-35710 Breakout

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_470000_ohm`](https://oom.lt/electronic_resistor_0603_470000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | S-35710 | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| Q2 | AO3400 | SOT23-WIDE | Component family was inferred, but package size was not. |
| SW1 | SLIDE_SPDT | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| Y1 | 32.768KHz / 6pF | XTAL3215 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-S-35710-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_s_35710_breakout_pcb_adafruit_s_35710_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [timer](../../navigation/board_pattern/clock/timer/README.md) / [adafruit](../../navigation/board_pattern/clock/timer/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit S 35710 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Wake timer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [s35710](../../navigation/functional_block/clock/timer/s35710/README.md) / [adafruit](../../navigation/functional_block/clock/timer/s35710/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/clock/timer/s35710/adafruit/adaf_8f0e80/README.md) | IC1 S-35710 (unmatched) · Y1 32.768KHz / 6pF (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R4 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_8f0e80/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_8f0e80/README.md) | [R3 10K Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B7 · Mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/configuration/mode/adafruit/adaf_8f0e80/README.md) | SW1 SLIDE_SPDT (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/configuration/strap/adafruit/adaf_8f0e80/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_8f0e80_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_8f0e80_b9/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_8f0e80_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_8f0e80_b10/README.md) | SJ3 SOLDERJUMPER_2WAY (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AO3400](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [adafruit](../../navigation/functional_block/drive/low_side_mosfet/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/drive/low_side_mosfet/adafruit/adaf_8f0e80/README.md) | Q2 AO3400 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_8f0e80/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_8f0e80_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_8f0e80_b6/README.md) | [R1 470K](https://oom.lt/electronic_resistor_0603_470000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_8f0e80](../../navigation/functional_block/indicator/status/adafruit/adaf_8f0e80/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) |
| [B12 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f0e80&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_8f0e80_b12](../../navigation/functional_block/indicator/status/adafruit/adaf_8f0e80_b12/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW1 selects INT direct to OUT or to Q2 gate. R1 biases the gate low. OUT also reaches the D2 cathode. Check SJ2 and SJ3 pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 63 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Timer control | SCL and SDA reach IC1. RESET goes directly to IC1. SW1 changes the OUT path. |
<!-- catalogue-blocks:end -->
