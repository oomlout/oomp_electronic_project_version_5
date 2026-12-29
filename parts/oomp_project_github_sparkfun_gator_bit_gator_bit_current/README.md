# Hardware/gator-bit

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

OOMP matched **42 of 64 eligible references (65.6%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 92 other references. The PCB contains 128 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C8, C11 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C14 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C15, C16 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C13 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6, D14, D16 | 3 | [`electronic_diode_schottky_sod_323_infineon_bat60a`](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D7, D9, D11 | 3 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10200_ohm`](https://oom.lt/electronic_resistor_0603_10200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_523000_ohm`](https://oom.lt/electronic_resistor_0603_523000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R9, R11, R13, R15, R17, R19 | 8 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R21, R22, R23 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| U3 | 1 | [`electronic_ic_interface_bidirectional_level_translator_4_bit_tssop_14_texas_instruments_txb0104pwr`](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_tssop_14_texas_instruments_txb0104pwr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C12 | 10uF | EIA3216 | Need 16 V, 10% and tantalum evidence beyond case size and capacitance. |
| D1 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D2 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D3 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D4 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D5 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D8 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D12 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D13 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D15 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D17 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D18 | 120mA/40V/370mV | SOD-523 | Component family was inferred, but package size was not. |
| D19 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| J19 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| L1 | 1.5uH | XFL4020 | Component family was inferred, but package size was not. |
| LS1 | BUZZER-SMD | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| S3 | SWITCH-SPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | check pole mapping |
| U1 | TPS63070 | TPS63070RNM | No supported OOMP component family could be inferred. |
| U2 | micro:bit | MICRO_BIT_RA_PTH | Component family was inferred, but package size was not. |
| U4 | ADJ REG 1.5A | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_bit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_bit_gator_bit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [example_0002](../board_pattern_adapter/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="gator bit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0300/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0336/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0220/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0232/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0297/README.md) |

[Linear regulator](#circuit-1) | [Switching converter](#circuit-2) | [Buzzer](#circuit-3) | [Addressable LED](#circuit-4) | [Input](#circuit-5) | [Activity](#circuit-6) | [Indicator](#circuit-7) | [Diode](#circuit-8) | [Barrel](#circuit-9) | [Contact](#circuit-10) | [Microbit](#circuit-11) | [Txb0104](#circuit-12) | [5V rail bypass](#circuit-13) | [Switch](#circuit-14)

<a name="circuit-1"></a>
### Linear regulator · U4 · ADJ REG 1.5A

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm317](../../navigation/functional_block/power_supply/linear_regulator/lm317/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_lm317/example/example_0002/README.md) | U4 ADJ REG 1.5A (unmatched) · [R5 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R12 240](https://oom.lt/electronic_resistor_0603_240_ohm) · [C12 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) (candidate) |

<a name="circuit-2"></a>
### Switching converter · U1 · TPS63070

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck_boost](../../navigation/functional_block/power_supply/switching_converter/buck_boost/README.md) / [tps63070](../../navigation/functional_block/power_supply/switching_converter/buck_boost/tps63070/README.md) / [example_0001](../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0001/README.md)<br>↳ Input bypass · C10 10uF · VIN to GND<br>↳ Input bypass · C13 10uF · VIN to GND<br>↳ Input bypass · C14 10uF · VIN to GND<br>↳ Output bypass · C15 22uF · 5V to GND<br>↳ Output bypass · C16 22uF · 5V to GND<br>↳ Output bypass · C9 22uF · 5V to GND | U1 TPS63070 (unmatched) · L1 1.5uH (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R2 10.2K](https://oom.lt/electronic_resistor_0603_10200_ohm) · [R3 523k](https://oom.lt/electronic_resistor_0603_523000_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C9 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C15 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C16 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-3"></a>
### Buzzer · LS1 · BUZZER-SMD

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Buzzer · LS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0013](../functional_block_audio_buzzer/example/example_0013/README.md) | LS1 BUZZER-SMD (unmatched) · Q1 600mA/40V (unmatched) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [S3 SWITCH-SPDT-SMD-AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-4"></a>
### Addressable LED · D1 · WS2812B

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Addressable LED · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0110](../functional_block_indicator_addressable_led/example/example_0110/README.md) | D1 WS2812B (unmatched) · D2 WS2812B (unmatched) · D3 WS2812B (unmatched) · D4 WS2812B (unmatched) · D5 WS2812B (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Input · 7 × GATOR

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Input · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0001](../functional_block_protection_input/example/example_0001/README.md) | J7 GATOR (unmatched) · [R11 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D12 3.6V (unmatched) |
| [B6 · Input · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0004](../functional_block_protection_input/example/example_0004/README.md) | J8 GATOR (unmatched) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D15 3.6V (unmatched) |
| [B7 · Input · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0005](../functional_block_protection_input/example/example_0005/README.md) | J9 GATOR (unmatched) · [R17 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D17 3.6V (unmatched) |
| [B8 · Input · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0006](../functional_block_protection_input/example/example_0006/README.md) | J10 GATOR (unmatched) · [R19 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D19 3.6V (unmatched) |
| [B9 · Input · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0007](../functional_block_protection_input/example/example_0007/README.md) | J11 GATOR (unmatched) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D8 3.6V (unmatched) |
| [B10 · Input · J15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0002](../functional_block_protection_input/example/example_0002/README.md) | J15 GATOR (unmatched) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D13 3.6V (unmatched) |
| [B11 · Input · J18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [input](../../navigation/functional_block/protection/input/README.md) / [example_0003](../functional_block_protection_input/example/example_0003/README.md) | J18 GATOR (unmatched) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) · D10 3.6V (unmatched) |

<a name="circuit-6"></a>
### Activity · 2 × RED

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Activity · D11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0572](../functional_block_indicator_activity/example/example_0572/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R23 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Activity · D9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0573](../functional_block_indicator_activity/example/example_0573/README.md) | [D9 RED](https://oom.lt/electronic_led_0603_red) · [R22 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-7"></a>
### Indicator · D7 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Indicator · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0232](../functional_block_indicator_status_power/example/example_0232/README.md) | [D7 RED](https://oom.lt/electronic_led_0603_red) · [R21 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-8"></a>
### Diode · 3 × 3A/10V/280mV · 120mA/40V/370mV

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Diode · D18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0419](../functional_block_analog_diode/example/example_0419/README.md) | D18 120mA/40V/370mV (unmatched) |
| [B16 · Diode · D14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0345](../functional_block_analog_diode/example/example_0345/README.md) | [D14 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |
| [B17 · Diode · D16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0420](../functional_block_analog_diode/example/example_0420/README.md) | [D16 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |
| [B18 · Diode · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0421](../functional_block_analog_diode/example/example_0421/README.md) | [D6 3A/10V/280mV](https://oom.lt/electronic_diode_schottky_sod_323_infineon_bat60a) |

<a name="circuit-9"></a>
### Barrel · J19 · POWER_JACKPTH_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Barrel · J19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [example_0007](../functional_block_connector_barrel/example/example_0007/README.md) | J19 POWER_JACKPTH_LOCK (unmatched) |

<a name="circuit-10"></a>
### Contact · 10 × GATOR

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0171](../functional_block_connector_contact/example/example_0171/README.md) | J1 GATOR (unmatched) |
| [B21 · Contact · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0172](../functional_block_connector_contact/example/example_0172/README.md) | J12 GATOR (unmatched) |
| [B22 · Contact · J13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0173](../functional_block_connector_contact/example/example_0173/README.md) | J13 GATOR (unmatched) |
| [B23 · Contact · J14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0174](../functional_block_connector_contact/example/example_0174/README.md) | J14 GATOR (unmatched) |
| [B24 · Contact · J16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0175](../functional_block_connector_contact/example/example_0175/README.md) | J16 GATOR (unmatched) |
| [B25 · Contact · J17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0176](../functional_block_connector_contact/example/example_0176/README.md) | J17 GATOR (unmatched) |
| [B26 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0177](../functional_block_connector_contact/example/example_0177/README.md) | J2 GATOR (unmatched) |
| [B27 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0178](../functional_block_connector_contact/example/example_0178/README.md) | J3 GATOR (unmatched) |
| [B28 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0177](../functional_block_connector_contact/example/example_0177/README.md) | J4 GATOR (unmatched) |
| [B29 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0179](../functional_block_connector_contact/example/example_0179/README.md) | J6 GATOR (unmatched) |

<a name="circuit-11"></a>
### Microbit · U2 · micro:bit

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Microbit · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [microbit](../../navigation/functional_block/connector/host/microbit/README.md) / [example_0003](../functional_block_connector_host_microbit/example/example_0003/README.md) | U2 micro:bit (unmatched) |

<a name="circuit-12"></a>
### Txb0104 · U3 · TXB0104

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Txb0104 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [example_0004](../functional_block_level_translation_integrated_txb0104/example/example_0004/README.md) | [U3 TXB0104](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_tssop_14_texas_instruments_txb0104pwr) |

<a name="circuit-13"></a>
### 5V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B32 · 5V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1421](../functional_block_power_supply_bypass/example/example_1421/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B33 · 5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1001](../functional_block_power_supply_bypass/example/example_1001/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-14"></a>
### Switch · S1 · SWITCH-DPDT-SMD-AYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch](../../navigation/functional_block/power_supply/switch/README.md) / [example_0003](../functional_block_power_supply_switch/example/example_0003/README.md) | [S1 SWITCH-DPDT-SMD-AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 is a micro:bit card-edge socket. Clip pairs retain repeated contacts. P0 switches between the buzzer and PD path. P12LL drives the LED chain through U3. S1 switches the two output rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 236 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D1](oomp_normalized/presentation/functional_blocks.html#B4) → [D2](oomp_normalized/presentation/functional_blocks.html#B4) → [D3](oomp_normalized/presentation/functional_blocks.html#B4) → [D4](oomp_normalized/presentation/functional_blocks.html#B4) → [D5](oomp_normalized/presentation/functional_blocks.html#B4)

Input side · U3.13

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
