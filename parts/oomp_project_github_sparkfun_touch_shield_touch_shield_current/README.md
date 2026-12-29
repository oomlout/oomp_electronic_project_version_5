# Hardware/Touch_Shield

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

OOMP matched **12 of 13 eligible references (92.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_capacitive_touch_controller_12_channel_qfn_20_3x3_mm_nxp_mpr121qr2`](https://oom.lt/electronic_ic_capacitive_touch_controller_12_channel_qfn_20_3x3_mm_nxp_mpr121qr2) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_75000_ohm`](https://oom.lt/electronic_resistor_0603_75000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Touch_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_touch_shield_touch_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [touch](../../navigation/board_pattern/input/touch/README.md) / [example_0012](../board_pattern_input_touch/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Touch Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0551/README.md) · [UART](../interface_digital_uart/example/example_0292/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0017/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0017/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0255/README.md) |

[Address](#circuit-1) | [Bus channel](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Arduino shield](#circuit-5) | [Data only header](#circuit-6) | [Touch](#circuit-7)

<a name="circuit-1"></a>
### Address · SJ1 · SOLDERJUMPER_2WAYPASTE1&amp;2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0208](../functional_block_configuration_address/example/example_0208/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE1&amp;2 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0095](../functional_block_level_translation_mosfet_bus_channel/example/example_0095/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0096](../functional_block_level_translation_mosfet_bus_channel/example/example_0096/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Capacitor · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1407](../functional_block_analog_capacitor/example/example_1407/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1485](../functional_block_analog_capacitor/example/example_1485/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Rail bias · R1 · 75k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1609](../functional_block_analog_rail_bias/example/example_1609/README.md) | [R1 75k](https://oom.lt/electronic_resistor_0603_75000_ohm) |

<a name="circuit-5"></a>
### Arduino shield · U1 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0048](../functional_block_connector_arduino/example/example_0048/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO_R3_SHIELD (unmatched) |

<a name="circuit-6"></a>
### Data only header · JP5 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2252](../functional_block_connector_header/example/example_2252/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP5 extra](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-7"></a>
### Touch · IC1 · MPR121

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=897d5d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [mpr121](../../navigation/functional_block/input/touch/mpr121/README.md) / [example_0006](../functional_block_input_touch_mpr121/example/example_0006/README.md) | [IC1 MPR121](https://oom.lt/electronic_ic_capacitive_touch_controller_12_channel_qfn_20_3x3_mm_nxp_mpr121qr2) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 uses separate VREG and REXT returns. SJ1 selects address bias and JP5 brings out the final three electrodes.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 79 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino touch controller | SCL_H and SDA_H accompany the interrupt line. RX, TX and IOREF have no peers. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Touch electrodes | ELE9 through ELE11 reach IC1. |
<!-- catalogue-blocks:end -->
