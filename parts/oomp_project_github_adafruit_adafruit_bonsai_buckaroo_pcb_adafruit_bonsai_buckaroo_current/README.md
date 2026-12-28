# Adafruit Bonsai Buckaroo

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

OOMP matched **8 of 11 eligible references (72.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1, D6 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MB2 | MICROBIT_5PIN | MICROBIT_5SMTNUT | No supported OOMP component family could be inferred. |
| SP1 | SPEAKER_7.5MM | BUZZER_SMT_7.5MM | No supported OOMP component family could be inferred. |
| X1 | 2060-402/998-404 | P-2060-402_998-404 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bonsai-Buckaroo-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bonsai_buckaroo_pcb_adafruit_bonsai_buckaroo_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [mixed](../../navigation/board_pattern/drive/mixed/README.md) / [example_0001](../board_pattern_drive_mixed/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Bonsai Buckaroo modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0413/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0459/README.md) |

[Buzzer](#circuit-1) | [Low side mosfet](#circuit-2) | [Sew tabs](#circuit-3) | [Activity](#circuit-4) | [Microbit](#circuit-5) | [Terminal](#circuit-6)

<a name="circuit-1"></a>
### Buzzer · SP1 · SPEAKER_7.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buzzer · SP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0003](../functional_block_audio_buzzer/example/example_0003/README.md) | SP1 SPEAKER_7.5MM (unmatched) · [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [D6 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-2"></a>
### Low side mosfet · Q2 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Low side mosfet · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0004](../functional_block_drive_low_side_mosfet/example/example_0004/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-3"></a>
### Sew tabs · TP1 · SEWTAPPCB_ALLIGATOR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0009](../functional_block_connector_sew_tab/example/example_0009/README.md) | TP1 SEWTAPPCB_ALLIGATOR (unmatched) · TP2 SEWTAPPCB_ALLIGATOR (unmatched) · TP3 SEWTAPPCB_ALLIGATOR (unmatched) |

<a name="circuit-4"></a>
### Activity · D2 · red

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0176](../functional_block_indicator_activity/example/example_0176/README.md) | [D2 red](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Microbit · MB2 · MICROBIT_5PIN

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microbit · MB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [microbit](../../navigation/functional_block/connector/host/microbit/README.md) / [example_0001](../functional_block_connector_host_microbit/example/example_0001/README.md) | MB2 MICROBIT_5PIN (unmatched) |

<a name="circuit-6"></a>
### Terminal · X1 · 2060-402/998-404

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Terminal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=802a07&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0072](../functional_block_connector_terminal/example/example_0072/README.md) | X1 2060-402/998-404 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

P0 and P2 separately drive low-side switches. P1 goes to TP2. D2/R2 monitors the switched terminal across X1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
