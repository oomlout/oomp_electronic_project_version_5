# hardware/gatormicrophone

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

OOMP matched **31 of 39 eligible references (79.5%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 64 other references. The PCB contains 81 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R10, R13, R16 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R11, R14 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R9, R17, R21, R22, R23 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R15, R18, R19 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R20 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr`](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D2 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D4 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D5 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| MIC1 | MIC9.7MM | MIC-9.7MM | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SP3T-SMD | SWITCH_SP3T_SMD | No supported OOMP component family could be inferred. |
| U2 | LMV324 | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_microphone)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_microphone_gatormicrophone_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [microphone](../../navigation/board_pattern/audio/microphone/README.md) / [example_0006](../board_pattern_audio_microphone/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="gatormicrophone modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0761/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0360/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0614/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0685/README.md) |

[Microphone](#circuit-1) | [Amplifier](#circuit-2) | [Filter](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [MOSFET](#circuit-6) | [Diode](#circuit-7) | [Indicator](#circuit-8) | [Pullups · I²C](#circuit-9) | [Converter](#circuit-10) | [Contact](#circuit-11) | [3.3V rail bypass](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Microphone · MIC1 · MIC9.7MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microphone · MIC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0030](../functional_block_audio_microphone/example/example_0030/README.md) | MIC1 MIC9.7MM (unmatched) · [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Amplifier · U2 · LMV324

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0052](../functional_block_audio_amplifier/example/example_0052/README.md) | U2 LMV324 (unmatched) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R19 100](https://oom.lt/electronic_resistor_0603_100_ohm) · S1 SWITCH-SP3T-SMD (unmatched) · [R20 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) |

<a name="circuit-3"></a>
### Filter · D1 · 120mA/40V/370mV

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Filter · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [example_0011](../functional_block_audio_filter/example/example_0011/README.md) | D1 120mA/40V/370mV (unmatched) · D2 120mA/40V/370mV (unmatched) · [R7 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · R11 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1793](../functional_block_analog_rail_bias/example/example_1793/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R12 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) |

<a name="circuit-5"></a>
### Resistor · 2 × 1k · 100

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1095](../functional_block_analog_resistor/example/example_1095/README.md) | [R13 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R14 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B11 · Resistor · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1096](../functional_block_analog_resistor/example/example_1096/README.md) | [R18 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B12 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1097](../functional_block_analog_resistor/example/example_1097/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### MOSFET · Q1 · 2.5A/30V/105mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B6 · MOSFET · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [example_0008](../functional_block_power_supply_mosfet/example/example_0008/README.md) | [Q1 2.5A/30V/105mΩ](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · D4 3.6V (unmatched) · [R21 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Diode · D5 · 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [diode](../../navigation/functional_block/protection/diode/README.md) / [example_0001](../functional_block_protection_diode/example/example_0001/README.md) | D5 3.6V (unmatched) · D6 3.6V (unmatched) |

<a name="circuit-8"></a>
### Indicator · D3 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0311](../functional_block_indicator_status_power/example/example_0311/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R16 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-9"></a>
### Pullups · I²C · R22 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pullups · I²C · R22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0299](../functional_block_communication_i2c_pullups/example/example_0299/README.md) | [R22 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R23 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Converter · U1 · ADS1015

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1015](../../navigation/functional_block/analog/converter/ads1015/README.md) / [example_0006](../functional_block_analog_converter_ads1015/example/example_0006/README.md) | [U1 ADS1015](https://oom.lt/electronic_ic_converter_analog_to_digital_12_bit_vssop_10_texas_instruments_ads1015idgsr) |

<a name="circuit-11"></a>
### Contact · 8 × GATORGATOR_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J1 GATORGATOR_MINI (unmatched) |
| [B14 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B15 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B16 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0437](../functional_block_connector_contact/example/example_0437/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B17 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B18 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B19 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B20 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0437](../functional_block_connector_contact/example/example_0437/README.md) | J8 GATORGATOR_MINI (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B22 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-13"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1009](../functional_block_test_contact/example/example_1009/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1 selects feedback. ADS1015 AIN0, AIN2 and AIN3 sample AUDIO, ENVELOPE and GATE. AIN1 reaches TP1. LMV324 A amplifies, C rectifies, D buffers AMPENV, B compares with feedback.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 110 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
