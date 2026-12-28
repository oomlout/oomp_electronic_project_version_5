# Hardware/SparkFun_ZOE-M8Q GPS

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 69 other references. The PCB contains 69 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| B1 | 1 | [`electronic_battery_coin_cell_6_8_mm_maxell_ml414h`](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C1 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y1 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 0.5A/40V/420mV | SOD-323 | Component family was inferred, but package size was not. |
| FB1 | FERRITE_BEAD-120_OHM-0402 | 0402 | The component value could not be normalized into an OOMP ID. |
| L2 | 2.2uH | 0806 | Component family was inferred, but package size was not. |
| U1 | U-BLOX_ZOE_M8Q-0-10 | UBLOX_ZOE_M8-0-10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_u-blox_ZOE-M8Q)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_u_blox_zoe_m8_q_spark_fun_zoe_m8_q_gps_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [i2c_uart](../../navigation/board_pattern/gnss/i2c_uart/README.md) / [example_0005](../board_pattern_gnss_i2c_uart/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun ZOE M8 Q GPS modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0921/README.md) · [UART](../interface_digital_uart/example/example_0471/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0219/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0433/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0751/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0832/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0824/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Backup](#circuit-1) | [Radio](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Capacitor](#circuit-6) | [Crystal](#circuit-7) | [Gnss](#circuit-8) | [Strap](#circuit-9) | [Coaxial](#circuit-10) | [Data only header](#circuit-11) | [Inductor](#circuit-12)

<a name="circuit-1"></a>
### Backup · B1 · ML414H_IV01E_BATTERY

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backup · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0027](../functional_block_battery_backup/example/example_0027/README.md) | [B1 ML414H_IV01E_BATTERY](https://oom.lt/electronic_battery_coin_cell_6_8_mm_maxell_ml414h) · D1 0.5A/40V/420mV (unmatched) · [R1 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) |

<a name="circuit-2"></a>
### Radio · FB1 · FERRITE_BEAD-120_OHM-0402

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Radio · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bias](../../navigation/functional_block/communication/radio/bias/README.md) / [example_0007](../functional_block_communication_radio_bias/example/example_0007/README.md) | FB1 FERRITE_BEAD-120_OHM-0402 (unmatched) · [C3 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [R5 10](https://oom.lt/electronic_resistor_0603_10_ohm) |

<a name="circuit-3"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0180](../functional_block_connector_i2c_qwiic/example/example_0180/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R3 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0320](../functional_block_communication_i2c_pullups/example/example_0320/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP2 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D2 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0355](../functional_block_indicator_status_power/example/example_0355/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP4 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Capacitor · C1 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1702](../functional_block_analog_capacitor/example/example_1702/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-7"></a>
### Crystal · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0187](../functional_block_clock_crystal/example/example_0187/README.md) | [Y1 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |

<a name="circuit-8"></a>
### Gnss · U1 · U-BLOX_ZOE_M8Q-0-10

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gnss · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gnss](../../navigation/functional_block/communication/gnss/README.md) / [zoe_m8q](../../navigation/functional_block/communication/gnss/zoe_m8q/README.md) / [example_0001](../functional_block_communication_gnss_zoe_m8q/example/example_0001/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 2.22 mm) | U1 U-BLOX_ZOE_M8Q-0-10 (unmatched) |
| [B12 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Strap · JP1 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1039](../functional_block_configuration_strap/example/example_1039/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-10"></a>
### Coaxial · J4 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Coaxial · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [example_0024](../functional_block_connector_coaxial/example/example_0024/README.md) | [J4 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-11"></a>
### Data only header · J5 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2831](../functional_block_connector_header/example/example_2831/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J5 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-12"></a>
### Inductor · L2 · 2.2uH

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Inductor · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e57a8d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0087](../functional_block_power_supply_inductor/example/example_0087/README.md) | L2 2.2uH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Y1 spans RTC_0 and RTC_1. L2 couples V_DCDC_OUT to V_CORE. JP1 can ground D_SEL. J4 exposes ANT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 105 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
