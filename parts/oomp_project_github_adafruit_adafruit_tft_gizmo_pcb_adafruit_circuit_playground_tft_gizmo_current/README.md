# Adafruit Circuit Playground TFT Gizmo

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

OOMP matched **14 of 34 eligible references (41.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C15 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C13 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_33_ohm`](https://oom.lt/electronic_resistor_0603_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr`](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| LEFT0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| RIGHT0 | JST PH 3 | JSTPH3 | PCB pad count or mounting type conflicts with the inferred part. |
| TFT2 | DISP_TFT_1.54IN_240X240_22P | TFT_1.54IN_240X240_22PIN | No supported OOMP component family could be inferred. |
| TP2 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP3 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP4 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP5 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP6 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP7 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP8 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP9 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP10 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP11 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP12 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP13 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TFT-Gizmo-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tft_gizmo_pcb_adafruit_circuit_playground_tft_gizmo_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0033](../board_pattern_display_tft/example/example_0033/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Circuit Playground TFT Gizmo modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0315/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0260/README.md) |

**Still to verify** · Verify IC4 APX803-SAG value against the AXP083-SAG reset supervisor symbol.

[Reset](#circuit-1) | [Backlight](#circuit-2) | [Amplifier](#circuit-3) | [Clamp](#circuit-4) | [Sew tabs](#circuit-5) | [Panel](#circuit-6) | [Rail bias](#circuit-7) | [Audio](#circuit-8) | [Power and data · JST PH](#circuit-9) | [V+ rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Reset · IC4 · APX803-SAG

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0069](../functional_block_programming_reset/example/example_0069/README.md) | IC4 APX803-SAG (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Backlight · Q1 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0029](../functional_block_drive_backlight/example/example_0029/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R1 33 ohm](https://oom.lt/electronic_resistor_0603_33_ohm) |

<a name="circuit-3"></a>
### Amplifier · U5 · PAM8302AASCR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplifier · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0029](../functional_block_audio_amplifier/example/example_0029/README.md) | [U5 PAM8302AASCR](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) · VR2 10K trim (unmatched) · [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-4"></a>
### Clamp · 2 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Clamp · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [example_0003](../functional_block_protection_clamp/example/example_0003/README.md) | D1 3.6V (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Clamp · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [example_0004](../functional_block_protection_clamp/example/example_0004/README.md) | D2 3.6V (unmatched) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Sew tabs · TP10 · SEWTAP_SMTNUTM3

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Sew tabs · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0017](../functional_block_connector_sew_tab/example/example_0017/README.md) | TP10 SEWTAP_SMTNUTM3 (unmatched) · TP11 SEWTAP_SMTNUTM3 (unmatched) · TP12 SEWTAP_SMTNUTM3 (unmatched) · TP13 SEWTAP_SMTNUTM3 (unmatched) · TP2 SEWTAP_SMTNUTM3 (unmatched) · TP3 SEWTAP_SMTNUTM3 (unmatched) · TP4 SEWTAP_SMTNUTM3 (unmatched) · TP5 SEWTAP_SMTNUTM3 (unmatched) · TP6 SEWTAP_SMTNUTM3 (unmatched) · TP7 SEWTAP_SMTNUTM3 (unmatched) · TP8 SEWTAP_SMTNUTM3 (unmatched) · TP9 SEWTAP_SMTNUTM3 (unmatched) |

<a name="circuit-6"></a>
### Panel · TFT2 · DISP_TFT_1.54IN_240X240_22P

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Panel · TFT2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0034](../functional_block_display_panel/example/example_0034/README.md) | TFT2 DISP_TFT_1.54IN_240X240_22P (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Rail bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0530](../functional_block_analog_rail_bias/example/example_0530/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-8"></a>
### Audio · U$1 · CON_MOLEX_2P

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Audio · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0019](../functional_block_connector_audio/example/example_0019/README.md) | U$1 CON_MOLEX_2P (unmatched) |

<a name="circuit-9"></a>
### Power and data · JST PH · 2 × 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data · JST PH · LEFT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0062](../functional_block_connector_contact/example/example_0062/README.md)<br>LEFT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | LEFT0 JST PH 3 (unmatched) |
| [B11 · Power and data · JST PH · RIGHT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0063](../functional_block_connector_contact/example/example_0063/README.md)<br>RIGHT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | RIGHT0 JST PH 3 (unmatched) |

<a name="circuit-10"></a>
### V+ rail bypass · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · V+ rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0657](../functional_block_power_supply_bypass/example/example_0657/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · V+ rail bypass · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0658](../functional_block_power_supply_bypass/example/example_0658/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · 6 × TESTPOINTROUND1.5MMNO

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0304](../functional_block_test_contact/example/example_0304/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B15 · Test contacts · TP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0305](../functional_block_test_contact/example/example_0305/README.md) | TP14 TESTPOINTROUND1.5MMNO (unmatched) |
| [B16 · Test contacts · TP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0306](../functional_block_test_contact/example/example_0306/README.md) | TP15 TESTPOINTROUND1.5MMNO (unmatched) |
| [B17 · Test contacts · TP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0307](../functional_block_test_contact/example/example_0307/README.md) | TP16 TESTPOINTROUND1.5MMNO (unmatched) |
| [B18 · Test contacts · TP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0308](../functional_block_test_contact/example/example_0308/README.md) | TP17 TESTPOINTROUND1.5MMNO (unmatched) |
| [B19 · Test contacts · TP18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0309](../functional_block_test_contact/example/example_0309/README.md) | TP18 TESTPOINTROUND1.5MMNO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

TP10 through TP13 carry SCK, MOSI, CS and D/C. TP6 controls LEDK. TP9 feeds the trimmer and PAM8302. U$1 presents both speaker outputs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 97 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify IC4 APX803-SAG value against the AXP083-SAG reset supervisor symbol.
<!-- catalogue-blocks:end -->
