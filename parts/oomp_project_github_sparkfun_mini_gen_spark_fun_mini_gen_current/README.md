# Hardware/SparkFun_MiniGen

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **22 of 28 eligible references (78.6%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 34 footprints. The last render placed 19 component models. Check model coverage for U2, J1, U3, R8, C2, C1, U1, U4, R5, SJ1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8, C11, C13, C15 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C10 | 2 | [`electronic_capacitor_0603_18_pico_farad`](https://oom.lt/electronic_capacitor_0603_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C14 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R9, R10 | 3 | [`electronic_resistor_0603_1800_ohm`](https://oom.lt/electronic_resistor_0603_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_2550_ohm`](https://oom.lt/electronic_resistor_0603_2550_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R6, R7 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_787_ohm`](https://oom.lt/electronic_resistor_0603_787_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| C2 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| U1 | 16MHz | CRYSTAL-SMD-7X5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | AD9837 | AD9837 | No supported OOMP component family could be inferred. |
| U4 | ADC8045 | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MiniGen)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [signal_generator](../../navigation/board_pattern/analog/signal_generator/README.md) / [example_0001](../board_pattern_analog_signal_generator/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Mini Gen modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0380/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0425/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0274/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0433/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0289/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0374/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Converter](#circuit-1) | [Amplifier](#circuit-2) | [Indicator](#circuit-3) | [Linear regulator](#circuit-4) | [Oscillator](#circuit-5) | [Strap](#circuit-6) | [Contact](#circuit-7) | [Data only header](#circuit-8) | [Return only header](#circuit-9) | [Power and data header](#circuit-10) | [VCC rail bypass](#circuit-11)

<a name="circuit-1"></a>
### Converter · U3 · AD9837

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Converter · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ad9837](../../navigation/functional_block/analog/converter/ad9837/README.md) / [example_0001](../functional_block_analog_converter_ad9837/example/example_0001/README.md)<br>↳ Local bypass · C8 0.1uF · VCC to DGND (inferred, 2.86 mm) | U3 AD9837 (unmatched) · [C14 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C15 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Local bypass for U3 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1165](../functional_block_power_supply_bypass/example/example_1165/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Amplifier · U4 · ADC8045

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [example_0027](../functional_block_analog_amplifier/example/example_0027/README.md)<br>↳ Local bypass · C11 0.1uF · VCC to DGND (inferred, 3.09 mm) | U4 ADC8045 (unmatched) · [C4 10uF, 6.3V](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C9 18pF](https://oom.lt/electronic_capacitor_0603_18_pico_farad) · [C10 18pF](https://oom.lt/electronic_capacitor_0603_18_pico_farad) · [R4 1.8K](https://oom.lt/electronic_resistor_0603_1800_ohm) · [R5 2.55K](https://oom.lt/electronic_resistor_0603_2550_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 787](https://oom.lt/electronic_resistor_0603_787_ohm) · [R9 1.8K](https://oom.lt/electronic_resistor_0603_1800_ohm) · [R10 1.8K](https://oom.lt/electronic_resistor_0603_1800_ohm) |
| [B11 · Local bypass for U4 (inferred) · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1164](../functional_block_power_supply_bypass/example/example_1164/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Indicator · LED1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0253](../functional_block_indicator_status_power/example/example_0253/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U2 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0011](../functional_block_power_supply_linear_regulator_mic5205/example/example_0011/README.md)<br>↳ Input bypass · C1 10uF · VIN to DGND<br>↳ Output bypass · C2 10uF · VCC to DGND<br>↳ Output bypass · C3 0.1uF · VCC to DGND | U2 3.3V (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C1 10uF (unmatched) · C2 10uF (unmatched) |

<a name="circuit-5"></a>
### Oscillator · U1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Oscillator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [example_0007](../functional_block_clock_oscillator/example/example_0007/README.md) | U1 16MHz (unmatched) |

<a name="circuit-6"></a>
### Strap · SJ1 · SOLDERJUMPER_2WAYT

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0755](../functional_block_configuration_strap/example/example_0755/README.md) | SJ1 SOLDERJUMPER_2WAYT (unmatched) |

<a name="circuit-7"></a>
### Contact · J1 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0274](../functional_block_connector_contact/example/example_0274/README.md) | [J1 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-8"></a>
### Data only header · JP2 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2129](../functional_block_connector_header/example/example_2129/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-9"></a>
### Return only header · JP1 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Return only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2131](../functional_block_connector_header/example/example_2131/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP1 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-10"></a>
### Power and data header · JP3 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2130](../functional_block_connector_header/example/example_2130/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-11"></a>
### VCC rail bypass · C13 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · VCC rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1165](../functional_block_power_supply_bypass/example/example_1165/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 reads ADC8045. Its IN±, FB and OUT support an amplifier role. U1 drives MCLK. Check the VIN to VCC link.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 98 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Waveform output | OUT from U4 with DGND. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Shared contacts on DGND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | SPI and control | SCLK, SDATA and FSYNC reach U3. |
<!-- catalogue-blocks:end -->
