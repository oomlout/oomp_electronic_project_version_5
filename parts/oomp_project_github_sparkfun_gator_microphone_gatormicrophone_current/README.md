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

OOMP matched **29 of 39 eligible references (74.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 64 other references. The PCB contains 81 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R10, R13, R16 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R11, R14 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R9, R17, R21, R22, R23 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R15, R18, R19 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R20 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D2 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D4 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D5 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| MIC1 | MIC9.7MM | MIC-9.7MM | No supported OOMP component family could be inferred. |
| Q1 | 2.5A/30V/105mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SP3T-SMD | SWITCH_SP3T_SMD | No supported OOMP component family could be inferred. |
| U1 | ADS1015 | MSOP10 | No supported OOMP component family could be inferred. |
| U2 | LMV324 | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_microphone)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_microphone_gatormicrophone_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="gatormicrophone modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Analog](#analog-blocks) | [Power supply](#power-supply-blocks) | [Protection](#protection-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Test](#test-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microphone input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [sparkfun](../../navigation/functional_block/audio/microphone/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/audio/microphone/sparkfun/spar_bae3f6/README.md) | MIC1 MIC9.7MM (unmatched) · [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Sound detection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [sparkfun](../../navigation/functional_block/audio/amplifier/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/audio/amplifier/sparkfun/spar_bae3f6/README.md) | U2 LMV324 (unmatched) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R19 100](https://oom.lt/electronic_resistor_0603_100_ohm) · S1 SWITCH-SP3T-SMD (unmatched) · [R20 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) |
| [B3 · Envelope detector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [sparkfun](../../navigation/functional_block/audio/filter/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/audio/filter/sparkfun/spar_bae3f6/README.md) | [D1 120mA/40V/370mV](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) · [D2 120mA/40V/370mV](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) · [R7 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Gate reference](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_bae3f6/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R12 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) |
| [B5 · Gate feedback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/analog/resistor/sparkfun/spar_bae3f6/README.md) | [R13 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R14 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B10 · Ads1015](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1015](../../navigation/functional_block/analog/converter/ads1015/README.md) / [sparkfun](../../navigation/functional_block/analog/converter/ads1015/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/analog/converter/ads1015/sparkfun/spar_bae3f6/README.md) | U1 ADS1015 (unmatched) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_bae3f6_b11](../../navigation/functional_block/analog/resistor/sparkfun/spar_bae3f6_b11/README.md) | [R18 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B12 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_bae3f6_b12](../../navigation/functional_block/analog/resistor/sparkfun/spar_bae3f6_b12/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Supply path](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [sparkfun](../../navigation/functional_block/power_supply/mosfet/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/power_supply/mosfet/sparkfun/spar_eb1a4c/README.md) | Q1 2.5A/30V/105mΩ (unmatched) · [D4 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [R21 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bus shunts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [diode](../../navigation/functional_block/protection/diode/README.md) / [sparkfun](../../navigation/functional_block/protection/diode/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/protection/diode/sparkfun/spar_bae3f6/README.md) | [D5 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) · [D6 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_b7dc4d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_b7dc4d/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R16 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_c5865a/README.md) | [R22 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R23 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J1 GATORGATOR_MINI (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b12/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/connector/contact/sparkfun/spar_eb1a4c/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b12/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_eb1a4c](../../navigation/functional_block/connector/contact/sparkfun/spar_eb1a4c/README.md) | J8 GATORGATOR_MINI (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bae3f6&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_bae3f6](../../navigation/functional_block/test/contact/sparkfun/spar_bae3f6/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1 selects feedback. ADS1015 AIN0, AIN2 and AIN3 sample AUDIO, ENVELOPE and GATE. AIN1 reaches TP1. LMV324 A amplifies, C rectifies, D buffers AMPENV, B compares with feedback.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 110 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
