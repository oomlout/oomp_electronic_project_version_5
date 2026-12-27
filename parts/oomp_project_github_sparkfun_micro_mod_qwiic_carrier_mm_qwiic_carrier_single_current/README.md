# Hardware/Single/MM-Qwiic-Carrier-Single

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

OOMP matched **25 of 36 eligible references (69.4%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 94 other references. The PCB contains 89 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C13 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D5 | 2 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) | Vertical Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R11 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 3.3V | SOD-323 | Component family was inferred, but package size was not. |
| F2 | 6V/2A | 1210 | No supported OOMP component family could be inferred. |
| H5 | STAND-OFF-REFLOW2.5MM_TALL | STAND-OFF-REFLOW-M2.5 | No supported OOMP component family could be inferred. |
| J1 | USB_C_2-LAYER_PADS | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| J3 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J15 | MICROMOD-2222-C | M.2-CONNECTOR-E | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | BOOT | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | AP7361C-33FGEUDFN-8 | UDFN-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Qwiic_Carrier)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_single_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [carrier](../../navigation/board_pattern/carrier/README.md) / [micromod](../../navigation/board_pattern/carrier/micromod/README.md) / [sparkfun](../../navigation/board_pattern/carrier/micromod/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="MM Qwiic Carrier Single modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_336e10/README.md) | U1 MCP73831 (unmatched) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C3 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B8 · Charge program](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [sparkfun](../../navigation/functional_block/battery/charge_program/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/battery/charge_program/sparkfun/spar_336e10/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/charge/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/indicator/status/charge/sparkfun/spar_336e10/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/indicator/status/power/sparkfun/spar_336e10/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP4 3V3 LED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Input paths](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [sparkfun](../../navigation/functional_block/power_supply/diode_or/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/power_supply/diode_or/sparkfun/spar_336e10/README.md) | [D3 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) · [D5 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) · F2 6V/2A (unmatched) · BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B4 · VIN regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7361c](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/power_supply/linear_regulator/ap7361c/sparkfun/spar_336e10/README.md) | U5 AP7361C-33FGEUDFN-8 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C13 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C9 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C10 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C11 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B17 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/power_supply/rail_isolation/sparkfun/spar_336e10/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Regulator enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable_bias/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/configuration/enable_bias/sparkfun/spar_336e10/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [D1 3.3V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · JP6 VE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_336e10/README.md) | [J2 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J5 Vertical Qwiic Connector](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) |
| [B11 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/battery/sparkfun/spar_268023/README.md) | J3 JST_2MM_MALE (unmatched) |
| [B12 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [sparkfun](../../navigation/functional_block/connector/electrical_standoff/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/connector/electrical_standoff/sparkfun/spar_336e10/README.md) | H5 STAND-OFF-REFLOW2.5MM_TALL (unmatched) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/header/sparkfun/spar_268023/README.md) | [J4 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/connector/header/sparkfun/spar_336e10/README.md) | [J6 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B15 · Micromod](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [sparkfun](../../navigation/functional_block/connector/micromod/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/connector/micromod/sparkfun/spar_336e10/README.md) | J15 MICROMOD-2222-C (unmatched) |
| [B16 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/connector/usb/sparkfun/spar_336e10/README.md) | [J1 USB_C_2-LAYER_PADS](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Cc pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/spar_336e10/README.md) | [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B10 · Cc pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/README.md) / [spar_336e10_b10](../../navigation/functional_block/communication/usb/cc_pulldown/sparkfun/spar_336e10_b10/README.md) | [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/programming/boot/sparkfun/spar_336e10/README.md) | S2 BOOT (unmatched) |
| [B19 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/programming/reset/sparkfun/spar_336e10/README.md) | S1 Reset (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_336e10](../../navigation/functional_block/test/contact/sparkfun/spar_336e10/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_336e10_b21](../../navigation/functional_block/test/contact/sparkfun/spar_336e10_b21/README.md) | TP2 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3.2 feeds D3 toward VIN. J1 V_USB feeds D5 then F2 with BYP0 across F2. MEAS0 separates U5 OUT from 3.3V. J15.49 is unassigned. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 175 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 8 | B6, B14, B15, B7, B17 | 82.84 |
| `GND` | return | 35 | B4, B1, B5, B7, B12, B16, B6, B11, B13, B14, B15, B8, B9, B10, B19, B18 | 6.40 |
| `N$2` | control | 2 | B8, B1 | 2.41 |
| `N$8` | control | 2 | B2, B1 | 1.69 |
| `VIN` | supply | 9 | B3, B4, B15, B5 | 29.29 |
| `VREG_EN` | control | 4 | B5, B4 | 8.49 |
| `V_BATT` | supply | 5 | B1, B3, B11, B13 | 21.66 |
| `V_USB` | supply | 6 | B1, B2, B3, B16 | 39.92 |
| `V_USB_2` | supply | 3 | B3 | 8.01 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
