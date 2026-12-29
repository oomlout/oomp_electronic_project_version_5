# Hardware/SparkFun_Qwiic_Speaker_Amp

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

OOMP matched **23 of 33 eligible references (69.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 88 other references. The PCB contains 92 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0402_47_nano_farad`](https://oom.lt/electronic_capacitor_0402_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C14, C16 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C8, C13, C15 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10, C11, C12 | 4 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J2 | TRS_INPUT | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |
| J4 | CONN_023.5MM | SCREWTERMINAL-3.5MM-2 | Component family was inferred, but package size was not. |
| J5 | CONN_04SCREW | SCREWTERMINAL-3.5MM-4 | Component family was inferred, but package size was not. |
| J6 | SCREW | SCREWTERMINAL-3.5MM-4 | Component family was inferred, but package size was not. |
| L1 | 220Ω | 0805 | The component value could not be normalized into an OOMP ID. |
| L2 | 220Ω | 0805 | The component value could not be normalized into an OOMP ID. |
| L3 | 220Ω | 0805 | The component value could not be normalized into an OOMP ID. |
| L4 | 220Ω | 0805 | The component value could not be normalized into an OOMP ID. |
| U6 | TPA2016D2 | QFN-20-0.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Speaker_Amp)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_speaker_amp_spark_fun_qwiic_speaker_amp_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0006](../board_pattern_audio_amplifier/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Qwiic Speaker Amp modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0251/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0062/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0110/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0188/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0219/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0218/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Amplifier](#circuit-1) | [Input](#circuit-2) | [Output filter](#circuit-3) | [I²C · JST](#circuit-4) | [Pullups · I²C](#circuit-5) | [Indicator](#circuit-6) | [Signal link](#circuit-7) | [Audio](#circuit-8) | [Terminal](#circuit-9) | [VCC rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Amplifier · U6 · TPA2016D2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0042](../functional_block_audio_amplifier/example/example_0042/README.md)<br>↳ Local bypass · C15 1.0uF · VCC to GND (inferred, 2.74 mm)<br>↳ Local bypass · C16 0.1uF · VCC to GND (inferred, 1.76 mm)<br>↳ Local bypass · C2 10uF · VCC to GND | U6 TPA2016D2 (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Local bypass for U6 (inferred) · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1041](../functional_block_power_supply_bypass/example/example_1041/README.md) | [C15 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B15 · Local bypass for U6 (inferred) · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1040](../functional_block_power_supply_bypass/example/example_1040/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Input · 2 × 100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Input · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0006](../functional_block_audio_input/example/example_0006/README.md) | [R4 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [C3 47nF](https://oom.lt/electronic_capacitor_0402_47_nano_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B4 · Input · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0007](../functional_block_audio_input/example/example_0007/README.md) | [R6 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [C1 47nF](https://oom.lt/electronic_capacitor_0402_47_nano_farad) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-3"></a>
### Output filter · 2 × 220Ω

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Output filter · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0023](../functional_block_audio_output_filter/example/example_0023/README.md) | L1 220Ω (unmatched) · L2 220Ω (unmatched) · [C9 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) · [C10 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) |
| [B5 · Output filter · L3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0024](../functional_block_audio_output_filter/example/example_0024/README.md) | L3 220Ω (unmatched) · L4 220Ω (unmatched) · [C11 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) · [C12 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) |

<a name="circuit-4"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0059](../functional_block_connector_i2c_qwiic/example/example_0059/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 QWIIC (unmatched) |

<a name="circuit-5"></a>
### Pullups · I²C · R2 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0155](../functional_block_communication_i2c_pullups/example/example_0155/README.md) | [R2 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0203](../functional_block_indicator_status_power/example/example_0203/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R5 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-7"></a>
### Signal link · JP1 · JP1

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Signal link · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0024](../functional_block_configuration_signal_link/example/example_0024/README.md) | JP1 JP1 (unmatched) |

<a name="circuit-8"></a>
### Audio · J2 · TRS_INPUT

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Audio · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0034](../functional_block_connector_audio/example/example_0034/README.md) | J2 TRS_INPUT (unmatched) |

<a name="circuit-9"></a>
### Terminal · CONN_023.5MM · CONN_04SCREW + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Terminal · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0171](../functional_block_connector_terminal/example/example_0171/README.md) | J4 CONN_023.5MM (unmatched) |
| [B12 · Terminal · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0172](../functional_block_connector_terminal/example/example_0172/README.md) | J5 CONN_04SCREW (unmatched) |
| [B13 · Terminal · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0173](../functional_block_connector_terminal/example/example_0173/README.md) | J6 SCREW (unmatched) |

<a name="circuit-10"></a>
### VCC rail bypass · 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · VCC rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1040](../functional_block_power_supply_bypass/example/example_1040/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · VCC rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1041](../functional_block_power_supply_bypass/example/example_1041/README.md) | [C13 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · 2 × TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0663](../functional_block_test_contact/example/example_0663/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B19 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0664](../functional_block_test_contact/example/example_0664/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 tip and ring feed INL and INR. J6 uses the jack switches. J5 order L+, L-, R-, R+. JP1 links 3.3V and VCC only if bridged. Jack and link states unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
