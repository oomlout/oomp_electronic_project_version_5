# Adafruit MIDI FeatherWing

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

OOMP matched **9 of 15 eligible references (60.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_33_ohm`](https://oom.lt/electronic_resistor_0603_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MIDIIN0 | DIN_5 | CP-2350 | No supported OOMP component family could be inferred. |
| MIDIOUT0 | DIN_5 | CP-2350 | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| OK2 | H11LMS1 | DIL6-SMD | No supported OOMP component family could be inferred. |
| X1 | 3.5mm | STX3100 | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | STX3100 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-MIDI-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_midi_feather_wing_pcb_adafruit_midi_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [midi](../../navigation/board_pattern/interface/midi/README.md) / [example_0002](../board_pattern_interface_midi/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit MIDI Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0538/README.md) · [SPI](../interface_digital_spi/example/example_0237/README.md) · [UART](../interface_digital_uart/example/example_0284/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0021/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0431/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0480/README.md) |

[Optocoupler](#circuit-1) | [Midi](#circuit-2) | [Activity](#circuit-3) | [Power and data header](#circuit-4) | [Serial](#circuit-5)

<a name="circuit-1"></a>
### Optocoupler · OK2 · H11L1MS

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optocoupler · OK2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [isolation](../../navigation/functional_block/isolation/README.md) / [optocoupler](../../navigation/functional_block/isolation/optocoupler/README.md) / [example_0001](../functional_block_isolation_optocoupler/example/example_0001/README.md) | OK2 H11L1MS (unmatched) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R2 220](https://oom.lt/electronic_resistor_0603_220_ohm) · [R3 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-2"></a>
### Midi · MIDIOUT0 · DIN_5

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Midi · MIDIOUT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [midi](../../navigation/functional_block/communication/midi/README.md) / [transmitter](../../navigation/functional_block/communication/midi/transmitter/README.md) / [example_0001](../functional_block_communication_midi_transmitter/example/example_0001/README.md) | MIDIOUT0 DIN_5 (unmatched) · X2 3.5mm (unmatched) · [R1 33](https://oom.lt/electronic_resistor_0603_33_ohm) · [R4 10](https://oom.lt/electronic_resistor_0603_10_ohm) |

<a name="circuit-3"></a>
### Activity · 2 × BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0183](../functional_block_indicator_activity/example/example_0183/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0184](../functional_block_indicator_activity/example/example_0184/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R6 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-4"></a>
### Power and data header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0012](../functional_block_connector_header_feather/example/example_0012/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 FEATHERWING_NODIM (unmatched) |

<a name="circuit-5"></a>
### Serial · 3.5mm · DIN_5

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Serial · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [example_0001](../functional_block_connector_serial/example/example_0001/README.md) | X1 3.5mm (unmatched) |
| [B7 · Serial · MIDIIN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85c7ea&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [example_0002](../functional_block_connector_serial/example/example_0002/README.md) | MIDIIN0 DIN_5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MIDIIN and MIDIOUT become MIDIIN0 and MIDIOUT0. Only the output jack has a common ground. D2 and D3 sink through RX and TX. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 79 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B5) | MIDI serial | RX comes from OK2. TX feeds OUT_SINK through R4. SCL and SDA have no peer. |
<!-- catalogue-blocks:end -->
