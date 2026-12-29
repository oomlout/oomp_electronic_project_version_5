# Adafruit AirLift Breakout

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

OOMP matched **16 of 18 eligible references (88.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125`](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R6 | 1 | [`electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$15, U$16 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | 74AHC4050 | TSSOP16 | No supported OOMP component family could be inferred. |
| X1 | ESP32_WROOM32 | WROOM32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AirLift-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_air_lift_breakout_pcb_adafruit_air_lift_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [example_0022](../board_pattern_radio/example/example_0022/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Air Lift Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0438/README.md) · [UART](../interface_digital_uart/example/example_0513/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0902/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0567/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0895/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0615/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0802/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Rgb](#circuit-1) | [Resistor network](#circuit-2) | [Microcontroller](#circuit-3) | [Linear regulator](#circuit-4) | [Buffer](#circuit-5) | [GPIO header](#circuit-6) | [74ahc4050](#circuit-7) | [Transistor](#circuit-8)

<a name="circuit-1"></a>
### Rgb · D1 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rgb · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb](../../navigation/functional_block/indicator/rgb/README.md) / [example_0003](../functional_block_indicator_rgb/example/example_0003/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [D3 RED](https://oom.lt/electronic_led_0603_red) · [R6 1K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin) |

<a name="circuit-2"></a>
### Resistor network · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0299](../functional_block_configuration_resistor_network/example/example_0299/README.md) | [R2 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### Microcontroller · X1 · ESP32_WROOM32

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0033](../functional_block_controller_microcontroller_esp32/example/example_0033/README.md) | X1 ESP32_WROOM32 (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U1 · AP2112-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [example_0049](../functional_block_power_supply_linear_regulator_ap2112/example/example_0049/README.md)<br>↳ Input bypass · C2 10uF · VIN to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C3 10uF · 3.3V to GND<br>↳ Output bypass · C4 10uF · 3.3V to GND | [U1 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Buffer · IC1 · 74AHC1G125

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Buffer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [example_0011](../functional_block_communication_buffer/example/example_0011/README.md)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND (inferred, 1.63 mm) | [IC1 74AHC1G125](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125) |
| [B9 · Local bypass for IC1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### GPIO header · JP1 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1247](../functional_block_connector_header/example/example_1247/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-7"></a>
### 74ahc4050 · U2 · 74AHC4050

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 74ahc4050 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74ahc4050](../../navigation/functional_block/level_translation/integrated/74ahc4050/README.md) / [example_0001](../functional_block_level_translation_integrated_74ahc4050/example/example_0001/README.md) | U2 74AHC4050 (unmatched) |

<a name="circuit-8"></a>
### Transistor · Q3 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Transistor · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f923a1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [transistor](../../navigation/functional_block/level_translation/transistor/README.md) / [example_0001](../functional_block_level_translation_transistor/example/example_0001/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries SPI, UART, reset, GPIO0 and ESP_BUSY. U2 buffers five host inputs while IC1 gates ESP_MISO with CS_3V. Q3 spans GPIO0 and GPIO0_3V.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 109 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | SPI access + UART serial | Exposes 3.3V, CS, ESP_BUSY, ESP_TX, GND, GPIO0, MISO and more · connects to U2 74AHC4050 / X1 ESP32_WROOM32 |
<!-- catalogue-blocks:end -->
