# Hardware/SparkFun_HSTX_to_DVI_Breakout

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

OOMP matched **11 of 16 eligible references (68.8%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x22_FPC_0.5mm_RA | SparkFun-Connector:FPC_0.5mm-22_RA | Component family was inferred, but package size was not. |
| J2 | HDMI | SparkFun-Connector:HDMI_A_19P_SMD | No supported OOMP component family could be inferred. |
| R1 | 10k | SparkFun-Resistor:R_1206_Array_Convex | PCB pad count or mounting type conflicts with the inferred part. |
| R2 | 220 | SparkFun-Resistor:R_0804_Array_Convex | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 220 | SparkFun-Resistor:R_0804_Array_Convex | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_HSTX_to_DVI_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [dvi](../../navigation/board_pattern/display/dvi/README.md) / [example_0007](../board_pattern_display_dvi/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SparkFun HSTX to DVI Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0881/README.md) |
| [Component role](../component_role/README.md) | [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0533/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0700/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charge pump](#circuit-1) | [Divider](#circuit-2) | [I²C level shift](#circuit-3) | [Resistor network](#circuit-4) | [Strap](#circuit-5) | [Flex](#circuit-6) | [Hdmi](#circuit-7) | [3.3V rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Charge pump · U1 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charge pump · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0021](../functional_block_power_supply_charge_pump/example/example_0021/README.md)<br>↳ Output bypass · C3 10uF · 5V to GND (inferred, 2.12 mm) | [U1 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1370](../functional_block_power_supply_bypass/example/example_1370/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-2"></a>
### Divider · R5 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Divider · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [example_0009](../functional_block_level_translation_divider/example/example_0009/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-3"></a>
### I²C level shift · Q1 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C level shift · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0058](../functional_block_level_translation_mosfet_dual_i2c/example/example_0058/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · R1 10k (unmatched) |

<a name="circuit-4"></a>
### Resistor network · 2 × 220

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0373](../functional_block_configuration_resistor_network/example/example_0373/README.md) | R2 220 (unmatched) |
| [B5 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0374](../functional_block_configuration_resistor_network/example/example_0374/README.md) | R3 220 (unmatched) |

<a name="circuit-5"></a>
### Strap · CEC · HPE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1016](../functional_block_configuration_strap/example/example_1016/README.md) | JP1 CEC (unmatched) |
| [B7 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1017](../functional_block_configuration_strap/example/example_1017/README.md) | JP2 HPE (unmatched) |

<a name="circuit-6"></a>
### Flex · J1 · Conn_01x22_FPC_0.5mm_RA

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Flex · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0032](../functional_block_connector_flex/example/example_0032/README.md) | J1 Conn_01x22_FPC_0.5mm_RA (unmatched) |

<a name="circuit-7"></a>
### Hdmi · J2 · HDMI

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Hdmi · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [hdmi](../../navigation/functional_block/connector/hdmi/README.md) / [example_0007](../functional_block_connector_hdmi/example/example_0007/README.md) | J2 HDMI (unmatched) |

<a name="circuit-8"></a>
### 3.3V rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1369](../functional_block_power_supply_bypass/example/example_1369/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R2 and R3 route three data pairs and clock. JP1 and JP2 optionally connect CEC and HOTPLUG to J1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
