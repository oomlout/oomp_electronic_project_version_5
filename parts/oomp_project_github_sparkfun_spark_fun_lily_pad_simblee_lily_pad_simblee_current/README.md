# Hardware/LilyPad-Simblee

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

OOMP matched **14 of 21 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | BAT20JFILM | SOD-323 | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| S3 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ADP160 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | RFD77101 | RFD77101 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_LilyPad_Simblee)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [example_0001](../board_pattern_mcu/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Pad Simblee modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0003/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0003/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0003/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0002/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0005/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0006/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0003/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0004/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charger](#circuit-1) | [Charge status](#circuit-2) | [Linear regulator](#circuit-3) | [Reset](#circuit-4) | [Sew tabs](#circuit-5) | [Activity](#circuit-6) | [Diode](#circuit-7) | [Series resistor](#circuit-8) | [Charge program](#circuit-9) | [Radio](#circuit-10) | [Enable](#circuit-11) | [Power · JST](#circuit-12) | [UART header](#circuit-13)

<a name="circuit-1"></a>
### Charger · U2 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0035](../functional_block_battery_charger_mcp73831/example/example_0035/README.md)<br>↳ Local bypass · C10 22uF · V_BATT to GND | U2 MCP73831 (unmatched) · [C9 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C10 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-2"></a>
### Charge status · D4 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge status · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [example_0015](../functional_block_indicator_status_charge/example/example_0015/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R9 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U1 · ADP160

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adp160](../../navigation/functional_block/power_supply/linear_regulator/adp160/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_adp160/example/example_0001/README.md)<br>↳ Output bypass · C2 2.2uF · 3.3V to GND | U1 ADP160 (unmatched) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-4"></a>
### Reset · C4 · 10nF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reset · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [dtr](../../navigation/functional_block/programming/reset/dtr/README.md) / [example_0001](../functional_block_programming_reset_dtr/example/example_0001/README.md) | [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · S3 Reset (unmatched) |

<a name="circuit-5"></a>
### Sew tabs · A4/18 · SEWTAP9

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Sew tabs · A4/18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0027](../functional_block_connector_sew_tab/example/example_0027/README.md) | A4/18 SEWTAP9 (unmatched) · A5/19 SEWTAP9 (unmatched) · U$35 SEWTAP9 (unmatched) · U$37 SEWTAP9 (unmatched) · U$39 SEWTAP9 (unmatched) · U$4 SEWTAP9 (unmatched) · U$41 SEWTAP9 (unmatched) · U$43 SEWTAP9 (unmatched) · U$45 SEWTAP9 (unmatched) |

<a name="circuit-6"></a>
### Activity · D2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0357](../functional_block_indicator_activity/example/example_0357/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-7"></a>
### Diode · D1 · BAT20JFILM

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0321](../functional_block_analog_diode/example/example_0321/README.md) | D1 BAT20JFILM (unmatched) |

<a name="circuit-8"></a>
### Series resistor · R4 · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Series resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0035](../functional_block_analog_series_resistor/example/example_0035/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-9"></a>
### Charge program · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Charge program · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0019](../functional_block_battery_charge_program/example/example_0019/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Radio · U3 · RFD77101

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Radio · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [rfd77101](../../navigation/functional_block/communication/radio/rfd77101/README.md) / [example_0001](../functional_block_communication_radio_rfd77101/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.80 mm) | U3 RFD77101 (unmatched) |
| [B14 · Local bypass for U3 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-11"></a>
### Enable · S2 · DPDT

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Enable · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0003](../functional_block_configuration_enable/example/example_0003/README.md) | [S2 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-12"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0040](../functional_block_connector_battery/example/example_0040/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 LiPo (unmatched) |

<a name="circuit-13"></a>
### UART header · JP2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00c071&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1323](../functional_block_connector_header/example/example_1323/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 ARDUINO_SERIAL_PROGRAMSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1.2 is V_BATT. D1 anode is V_BATT and cathode is 5V. S2 selects ADP160 EN. U3 ISO_PAD is separate from ground. D4 reaches STAT and D2 reaches P0.13.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 107 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 6 | B14, B3, B4, B5, B10 | 38.97 |
| `5V` | supply | 7 | B1, B7, B2, B13, B11, B3 | 36.05 |
| `GND` | return | 21 | B14, B3, B1, B6, B12, B13, B9, B11, B4, B5, B10 | 41.06 |
| `ISO_PAD` | return | 3 | B10 | 3.52 |
| `Net-(U1-EN)` | control | 2 | B11, B3 | 27.16 |
| `PROG` | control | 2 | B9, B1 | 2.55 |
| `STAT` | control | 2 | B2, B1 | 5.81 |
| `V_BATT` | supply | 4 | B1, B7, B12 | 20.42 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
