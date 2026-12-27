# Hardware/Qwiic GPS - Titan X1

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

OOMP matched **22 of 27 eligible references (81.5%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R11 | 3 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | 6.8MM_COIN_CELL | BATTCON-6.8MM | No supported OOMP component family could be inferred. |
| D2 | 0.5A/40V/420mV | SOD-323 | Component family was inferred, but package size was not. |
| JP1 | JUMPER-SMT_3_2-NC_PASTE_SILK | SMT-JUMPER_3_2-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| L1 | 33nH/±5%/500mA | 0603 | No supported OOMP component family could be inferred. |
| U1 | Titan X1 GPS | TITAN_X1_GPS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_GPS_Breakout_XA1110_Qwiic)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_gps_breakout_xa1110_qwiic_qwiic_gps_titan_x1_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [i2c_uart](../../navigation/board_pattern/gnss/i2c_uart/README.md) / [sparkfun](../../navigation/board_pattern/gnss/i2c_uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic GPS Titan X1 modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · GNSS backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [sparkfun](../../navigation/functional_block/battery/backup/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/battery/backup/sparkfun/spar_d0db7f/README.md) | B1 6.8MM_COIN_CELL (unmatched) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D2 0.5A/40V/420mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_d0db7f/README.md) | [J2 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/connector/coaxial/sparkfun/spar_d0db7f/README.md) | [J1 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f7782f_b16](../../navigation/functional_block/connector/header/sparkfun/spar_f7782f_b16/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/connector/header/sparkfun/spar_d0db7f/README.md) | [J7 CONN_05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_9edaa5](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_9edaa5/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_PASTE_SILK (unmatched) |
| [B8 · Titan x1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [titan_x1](../../navigation/functional_block/communication/gnss/titan_x1/README.md) / [sparkfun](../../navigation/functional_block/communication/gnss/titan_x1/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/communication/gnss/titan_x1/sparkfun/spar_d0db7f/README.md) | U1 Titan X1 GPS (unmatched) |
| [B9 · Bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bias](../../navigation/functional_block/communication/radio/bias/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/bias/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/communication/radio/bias/sparkfun/spar_d0db7f/README.md) | L1 33nH/±5%/500mA (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/indicator/activity/sparkfun/spar_d0db7f/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R11 470](https://oom.lt/electronic_resistor_0603_470_ohm) · JP5 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_d0db7f/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/analog/resistor/sparkfun/spar_d0db7f/README.md) | [R3 470](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_d0db7f_b7](../../navigation/functional_block/analog/resistor/sparkfun/spar_d0db7f_b7/README.md) | [R6 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_d0db7f/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_d0db7f_b14](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_d0db7f_b14/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_d0db7f_b15](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_d0db7f_b15/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B16 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [sparkfun](../../navigation/functional_block/power_supply/ferrite/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/power_supply/ferrite/sparkfun/spar_d0db7f/README.md) | [FB1 600Ohm/100MHz](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d0db7f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_d0db7f](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_d0db7f/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J7 RX and TX use separate 470 ohm links. L1 feeds EXT_ANT from 3.3V. FB1 supplies VCC_FILTERED.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 84 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — The 600 ohm value does not establish a 500 mA rating. Verify the exact part against the device attributes.
<!-- catalogue-blocks:end -->
