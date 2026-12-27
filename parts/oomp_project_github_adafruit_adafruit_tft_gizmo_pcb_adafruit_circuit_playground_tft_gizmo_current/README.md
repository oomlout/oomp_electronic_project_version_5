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

OOMP matched **13 of 34 eligible references (38.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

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
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-TFT-Gizmo-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_tft_gizmo_pcb_adafruit_circuit_playground_tft_gizmo_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [display](../../navigation/board_pattern/host_shield/display/README.md) / [adafruit](../../navigation/board_pattern/host_shield/display/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Circuit Playground TFT Gizmo modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Drive](#drive-blocks) | [Audio](#audio-blocks) | [Protection](#protection-blocks) | [Connector](#connector-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_b2ad74_b1](../../navigation/functional_block/programming/reset/adafruit/adaf_b2ad74_b1/README.md) | IC4 APX803-SAG (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_b2ad74_b2](../../navigation/functional_block/drive/backlight/adafruit/adaf_b2ad74_b2/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R1 33 ohm](https://oom.lt/electronic_resistor_0603_33_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_b2ad74_b3](../../navigation/functional_block/audio/amplifier/adafruit/adaf_b2ad74_b3/README.md) | U5 PAM8302AASCR (unmatched) · VR2 10K trim (unmatched) · [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Clamp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [adafruit](../../navigation/functional_block/protection/clamp/adafruit/README.md) / [adaf_b2ad74_b4](../../navigation/functional_block/protection/clamp/adafruit/adaf_b2ad74_b4/README.md) | [D1 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Clamp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [clamp](../../navigation/functional_block/protection/clamp/README.md) / [adafruit](../../navigation/functional_block/protection/clamp/adafruit/README.md) / [adaf_b2ad74_b5_revision_2](../../navigation/functional_block/protection/clamp/adafruit/adaf_b2ad74_b5_revision_2/README.md) | [D2 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_b2ad74_b6](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_b2ad74_b6/README.md) | TP10 SEWTAP_SMTNUTM3 (unmatched) · TP11 SEWTAP_SMTNUTM3 (unmatched) · TP12 SEWTAP_SMTNUTM3 (unmatched) · TP13 SEWTAP_SMTNUTM3 (unmatched) · TP2 SEWTAP_SMTNUTM3 (unmatched) · TP3 SEWTAP_SMTNUTM3 (unmatched) · TP4 SEWTAP_SMTNUTM3 (unmatched) · TP5 SEWTAP_SMTNUTM3 (unmatched) · TP6 SEWTAP_SMTNUTM3 (unmatched) · TP7 SEWTAP_SMTNUTM3 (unmatched) · TP8 SEWTAP_SMTNUTM3 (unmatched) · TP9 SEWTAP_SMTNUTM3 (unmatched) |
| [B9 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_b2ad74_b9](../../navigation/functional_block/connector/audio/adafruit/adaf_b2ad74_b9/README.md) | U$1 CON_MOLEX_2P (unmatched) |
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_b2ad74_b10](../../navigation/functional_block/connector/contact/adafruit/adaf_b2ad74_b10/README.md) | LEFT0 JST PH 3 (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_b2ad74_b11_revision_2](../../navigation/functional_block/connector/contact/adafruit/adaf_b2ad74_b11_revision_2/README.md) | RIGHT0 JST PH 3 (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · DISP_TFT_1.54IN_240X240_22P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_b2ad74_b7](../../navigation/functional_block/display/panel/adafruit/adaf_b2ad74_b7/README.md) | TFT2 DISP_TFT_1.54IN_240X240_22P (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_b2ad74_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_b2ad74_b8/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b2ad74](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b2ad74/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b2ad74_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b2ad74_b13/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_b2ad74_b14](../../navigation/functional_block/test/contact/adafruit/adaf_b2ad74_b14/README.md) | TP1 TESTPOINTROUND1.5MMNO (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_b2ad74_b15_revision_2](../../navigation/functional_block/test/contact/adafruit/adaf_b2ad74_b15_revision_2/README.md) | TP14 TESTPOINTROUND1.5MMNO (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_b2ad74_b16_revision_2](../../navigation/functional_block/test/contact/adafruit/adaf_b2ad74_b16_revision_2/README.md) | TP15 TESTPOINTROUND1.5MMNO (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_b2ad74_b17_revision_2](../../navigation/functional_block/test/contact/adafruit/adaf_b2ad74_b17_revision_2/README.md) | TP16 TESTPOINTROUND1.5MMNO (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_b2ad74_b18_revision_2](../../navigation/functional_block/test/contact/adafruit/adaf_b2ad74_b18_revision_2/README.md) | TP17 TESTPOINTROUND1.5MMNO (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ad74&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_b2ad74_b19_revision_2](../../navigation/functional_block/test/contact/adafruit/adaf_b2ad74_b19_revision_2/README.md) | TP18 TESTPOINTROUND1.5MMNO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

TP10 through TP13 carry SCK, MOSI, CS and D/C. TP6 controls LEDK. TP9 feeds the trimmer and PAM8302. U$1 presents both speaker outputs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 97 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify IC4 APX803-SAG value against the AXP083-SAG reset supervisor symbol.
<!-- catalogue-blocks:end -->
