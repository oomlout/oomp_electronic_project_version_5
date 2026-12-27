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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x22_FPC_0.5mm_RA | SparkFun-Connector:FPC_0.5mm-22_RA | Component family was inferred, but package size was not. |
| J2 | HDMI | SparkFun-Connector:HDMI_A_19P_SMD | No supported OOMP component family could be inferred. |
| R1 | 10k | SparkFun-Resistor:R_1206_Array_Convex | PCB pad count or mounting type conflicts with the inferred part. |
| R2 | 220 | SparkFun-Resistor:R_0804_Array_Convex | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 220 | SparkFun-Resistor:R_0804_Array_Convex | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | AP3602 | SparkFun-Semiconductor-Standard:SOT23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_HSTX_to_DVI_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [dvi](../../navigation/board_pattern/interface/dvi/README.md) / [sparkfun](../../navigation/board_pattern/interface/dvi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun HSTX to DVI Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Level translation](#level-translation-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 5V supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [sparkfun](../../navigation/functional_block/power_supply/charge_pump/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/power_supply/charge_pump/sparkfun/spar_dcd7eb/README.md) | U1 AP3602 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_dcd7eb/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_dcd7eb_b11](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_dcd7eb_b11/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Hotplug divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [sparkfun](../../navigation/functional_block/level_translation/divider/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/level_translation/divider/sparkfun/spar_dcd7eb/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B3 · DDC translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/dual_i2c/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/level_translation/mosfet/dual_i2c/sparkfun/spar_dcd7eb/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) (candidate) · R1 10k (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_dcd7eb/README.md) | R2 220 (unmatched) |
| [B5 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_dcd7eb_b5](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_dcd7eb_b5/README.md) | R3 220 (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/configuration/strap/sparkfun/spar_dcd7eb/README.md) | JP1 CEC (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_dcd7eb_b7](../../navigation/functional_block/configuration/strap/sparkfun/spar_dcd7eb_b7/README.md) | JP2 HPE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [sparkfun](../../navigation/functional_block/connector/flex/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/connector/flex/sparkfun/spar_dcd7eb/README.md) | J1 Conn_01x22_FPC_0.5mm_RA (unmatched) |
| [B9 · Hdmi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcd7eb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [hdmi](../../navigation/functional_block/connector/hdmi/README.md) / [sparkfun](../../navigation/functional_block/connector/hdmi/sparkfun/README.md) / [spar_dcd7eb](../../navigation/functional_block/connector/hdmi/sparkfun/spar_dcd7eb/README.md) | J2 HDMI (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R2 and R3 route three data pairs and clock. JP1 and JP2 optionally connect CEC and HOTPLUG to J1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
