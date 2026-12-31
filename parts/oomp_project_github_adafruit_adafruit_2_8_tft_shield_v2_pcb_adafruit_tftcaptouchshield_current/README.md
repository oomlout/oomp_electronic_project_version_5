# Adafruit tftcaptouchshield rev C

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **23 of 27 eligible references (85.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 43 footprints. The last render placed 19 component models. Check model coverage for IC4, D1, SW1, U3, IC5, U$3, U$17, U$2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC4 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| Q2, Q3, Q4 | 3 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_68_ohm`](https://oom.lt/electronic_resistor_0805_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R8, R13, R14, R15, R16 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, minimum met geometry. Representative family only. | unmatched |
| U3 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| U$2 | 2.8" TFT + CTP | TFT_2.83IN_240X320_50PIN | No supported OOMP component family could be inferred. |
| U$3 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| U$17 | ARDUINO_R3_ICSPSMT | ARDUINOR3_ICSP_SMT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **284 DRC violations** (146 errors and 138 warnings) and **28 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-2.8-TFT-Shield-v2-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0018](../board_pattern_display_tft/example/example_0018/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit tftcaptouchshield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0362/README.md) · [SPI](../interface_digital_spi/example/example_0161/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0160/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0202/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0216/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0274/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0122/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0115/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Backlight](#circuit-2) | [Panel](#circuit-3) | [Bus channel](#circuit-4) | [Linear regulator](#circuit-5) | [Resistor](#circuit-6) | [Strap](#circuit-7) | [Arduino shield](#circuit-8) | [Switch](#circuit-9) | [74hc4050](#circuit-10) | [Removable](#circuit-11) | [3.3V rail bypass](#circuit-12)

<a name="circuit-1"></a>
### Reset · IC5 · AXP803

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0039](../functional_block_programming_reset/example/example_0039/README.md) | IC5 AXP803 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-2"></a>
### Backlight · Q4 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0015](../functional_block_drive_backlight/example/example_0015/README.md) | [Q4 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R9 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) · D5 SOLDERJUMPER (unmatched) |

<a name="circuit-3"></a>
### Panel · U$2 · 2.8" TFT + CTP

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0016](../functional_block_display_panel/example/example_0016/README.md) | U$2 2.8" TFT + CTP (unmatched) · [R1 68](https://oom.lt/electronic_resistor_0805_68_ohm) · [R2 68 ohm](https://oom.lt/electronic_resistor_0805_68_ohm) · [R3 68 ohm](https://oom.lt/electronic_resistor_0805_68_ohm) · [R4 68 ohm](https://oom.lt/electronic_resistor_0805_68_ohm) |

<a name="circuit-4"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0018](../functional_block_level_translation_mosfet_bus_channel/example/example_0018/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R16 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B5 · Bus channel · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0019](../functional_block_level_translation_mosfet_bus_channel/example/example_0019/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R15 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### Linear regulator · IC4 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0012](../functional_block_power_supply_linear_regulator_mic5225/example/example_0012/README.md)<br>↳ Input bypass · C5 10uF · +5V to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND (inferred, 2.26 mm) | [IC4 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B26 · Local bypass for IC4 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Resistor · 3 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0150](../functional_block_analog_resistor/example/example_0150/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B8 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0151](../functional_block_analog_resistor/example/example_0151/README.md) | [R14 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B9 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0152](../functional_block_analog_resistor/example/example_0152/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-7"></a>
### Strap · 4 × SOLDERJUMPER · 3 × SOLDERJUMPERCLOSED + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0128](../functional_block_configuration_strap/example/example_0128/README.md) | D7 SOLDERJUMPER (unmatched) |
| [B11 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0129](../functional_block_configuration_strap/example/example_0129/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B12 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0130](../functional_block_configuration_strap/example/example_0130/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B13 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0131](../functional_block_configuration_strap/example/example_0131/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B14 · Strap · ICSP_CLK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0132](../functional_block_configuration_strap/example/example_0132/README.md) | ICSP_CLK0 SOLDERJUMPERCLOSED (unmatched) |
| [B15 · Strap · ICSP_SI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0133](../functional_block_configuration_strap/example/example_0133/README.md) | ICSP_SI0 SOLDERJUMPERCLOSED (unmatched) |
| [B16 · Strap · ICSP_SO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0134](../functional_block_configuration_strap/example/example_0134/README.md) | ICSP_SO0 SOLDERJUMPERCLOSED (unmatched) |
| [B17 · Strap · SCL_A5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0135](../functional_block_configuration_strap/example/example_0135/README.md) | SCL_A5 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B18 · Strap · SDA_A4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0136](../functional_block_configuration_strap/example/example_0136/README.md) | SDA_A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B19 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0137](../functional_block_configuration_strap/example/example_0137/README.md) | SJ4 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-8"></a>
### Arduino shield · U$17 · 38 pads

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Arduino shield · U$17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0009](../functional_block_connector_arduino/example/example_0009/README.md)<br>U$17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/multi_bank/README.md) | U$17 ARDUINO_R3_ICSPSMT (unmatched) |

<a name="circuit-9"></a>
### Switch · SW1 · SPST_TACT-EVQQ2

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0152](../functional_block_input_switch/example/example_0152/README.md) | [SW1 SPST_TACT-EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |

<a name="circuit-10"></a>
### 74hc4050 · U3 · 74HC4050

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 74hc4050 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0014](../functional_block_level_translation_integrated_74hc4050/example/example_0014/README.md) | [U3 74HC4050](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) |

<a name="circuit-11"></a>
### Removable · U$3 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Removable · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0024](../functional_block_memory_removable/example/example_0024/README.md) | U$3 MICROSD (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · 2 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0503](../functional_block_power_supply_bypass/example/example_0503/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B25 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0503](../functional_block_power_supply_bypass/example/example_0503/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B27 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

VCCIO is selectable. Q2 and Q3 shift the touch I²C lines. Check D5 and D7 links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 192 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$17](oomp_normalized/presentation/functional_blocks.html#B20) | Arduino display and touch | Check the ICSP routing links for display SPI. SCL and SDA serve the touch path. |
<!-- catalogue-blocks:end -->
