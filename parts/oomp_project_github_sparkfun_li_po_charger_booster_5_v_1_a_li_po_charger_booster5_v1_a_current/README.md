# Hardware/LiPoChargerBooster5V1A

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

OOMP matched **24 of 28 eligible references (85.7%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f`](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3, J5, J7 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0603_750000_ohm`](https://oom.lt/electronic_resistor_0603_750000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RPROG0 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_boost_converter_msop_8_diodes_incorporated_pam2401scadj`](https://oom.lt/electronic_ic_power_management_boost_converter_msop_8_diodes_incorporated_pam2401scadj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | AMP FCI 10103594-0001LF | USB-MICROB-PTH | No supported OOMP component family could be inferred. |
| J4 | JST | JST-2-SMD | Component family was inferred, but package size was not. |
| L1 | 2.2UH3A | INDUCTOR_4X4MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LiPo_Charger_Booster_5V_1A)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [charger](../../navigation/board_pattern/power/battery/charger/README.md) / [example_0008](../board_pattern_power_battery_charger/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Li Po Charger Booster5 V1 A modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0240/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0275/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0188/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0282/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0198/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0252/README.md) |

[Charger](#circuit-1) | [Switching converter](#circuit-2) | [Feedback](#circuit-3) | [Charge status](#circuit-4) | [Shunt diode](#circuit-5) | [Indicator](#circuit-6) | [Charge program](#circuit-7) | [Resistor network](#circuit-8) | [Power · JST](#circuit-9) | [Data only header](#circuit-10) | [Power header](#circuit-11) | [Header](#circuit-12) | [USB](#circuit-13) | [Enable](#circuit-14) | [Load switch](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0046](../functional_block_battery_charger_mcp73831/example/example_0046/README.md)<br>↳ Local bypass · C10 4.7uF · VBATT to GND | U1 MCP73831 (unmatched) · [C9 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-2"></a>
### Switching converter · U2 · PAM2401

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switching converter · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [pam2401](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) / [example_0001](../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0001/README.md)<br>↳ Input bypass · C3 22uF · VBATT to GND<br>↳ Output bypass · C1 22uF · VCC to GND<br>↳ Output bypass · C2 22uF · VCC to GND | [U2 PAM2401](https://oom.lt/electronic_ic_power_management_boost_converter_msop_8_diodes_incorporated_pam2401scadj) · L1 2.2UH3A (unmatched) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C1 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-3"></a>
### Feedback · R4 · 750K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Feedback · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [example_0011](../functional_block_power_supply_feedback_divider/example/example_0011/README.md) | [R4 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-4"></a>
### Charge status · D4 · BLUE

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charge status · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [example_0017](../functional_block_indicator_status_charge/example/example_0017/README.md) | [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Shunt diode · D1 · 3A/40V/500mV

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Shunt diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [shunt_diode](../../navigation/functional_block/protection/shunt_diode/README.md) / [example_0001](../functional_block_protection_shunt_diode/example/example_0001/README.md) | [D1 3A/40V/500mV](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) · [D2 3A/40V/500mV](https://oom.lt/electronic_diode_schottky_sma_diodes_incorporated_b340a_13_f) |

<a name="circuit-6"></a>
### Indicator · D3 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0212](../functional_block_indicator_status_power/example/example_0212/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-7"></a>
### Charge program · RPROG0 · 2.0k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Charge program · RPROG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [example_0023](../functional_block_battery_charge_program/example/example_0023/README.md) | [RPROG0 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

<a name="circuit-8"></a>
### Resistor network · R3 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0352](../functional_block_configuration_resistor_network/example/example_0352/README.md) | R3 DNP (unmatched) |

<a name="circuit-9"></a>
### Power · JST · J4 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power · JST · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0051](../functional_block_connector_battery/example/example_0051/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 JST (unmatched) |

<a name="circuit-10"></a>
### Data only header · J6 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1812](../functional_block_connector_header/example/example_1812/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J6 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### Power header · 3 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1813](../functional_block_connector_header/example/example_1813/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J5 CONN_02](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · Power header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1814](../functional_block_connector_header/example/example_1814/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J2 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Power header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1815](../functional_block_connector_header/example/example_1815/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Header · J7 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1816](../functional_block_connector_header/example/example_1816/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J7 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-13"></a>
### USB · J1 · AMP FCI 10103594-0001LF

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0249](../functional_block_connector_usb/example/example_0249/README.md) | J1 AMP FCI 10103594-0001LF (unmatched) |

<a name="circuit-14"></a>
### Enable · R2 · 750K

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Enable · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0022](../functional_block_power_supply_enable/example/example_0022/README.md) | [R2 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) |

<a name="circuit-15"></a>
### Load switch · S2 · SWITCH-DPDT-SMD-AYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Load switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0018](../functional_block_power_supply_load_switch/example/example_0018/README.md) | [S2 SWITCH-DPDT-SMD-AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-16"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0718](../functional_block_test_contact/example/example_0718/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J4.2 reaches S2 and J4.1 ground. J7 spans the switch. D1 and D2 each have anodes at ground and cathodes at VCC. R3 on RSET is marked DNP. TP1 shares STAT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5VIN` | supply | 5 | B1, B15, B12, B4 | 11.38 |
| `EN` | control | 3 | B10, B16, B2 | 16.28 |
| `GND` | return | 19 | B2, B1, B5, B15, B12, B13, B9, B11, B3, B8, B6, B7 | 3.78 |
| `Net-(L1-2)` | switch_node | 2 | B2 | 3.79 |
| `Net-(TP1-1)` | control | 3 | B4, B18, B1 | 13.46 |
| `Net-(U1-PROG)` | control | 2 | B7, B1 | 3.57 |
| `Net-(U2-FB)` | feedback | 3 | B3, B2 | 4.54 |
| `VBATT` | supply | 9 | B2, B1, B14, B16, B17 | 46.73 |
| `VCC` | supply | 8 | B2, B5, B6, B11, B3 | 19.12 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
