# mini-motor-controller

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **26 of 38 eligible references (68.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C12 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C6, C7, C8, C9, C13 | 8 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0402_22_nano_farad`](https://oom.lt/electronic_capacitor_0402_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R5, R6, R8, R9, R10, R12 | 9 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | IN | Connector_Molex:Molex_PicoBlade_53261-0471_1x04-1MP_P1.25mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | ADC | Connector_Molex:Molex_PicoBlade_53261-0371_1x03-1MP_P1.25mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | FPC | Connector_FFC-FPC:TE_84953-4_1x04-1MP_P1.0mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | MOT | Connector_Molex:Molex_PicoBlade_53261-0471_1x04-1MP_P1.25mm_Horizontal | Component family was inferred, but package size was not. |
| P1 | TC2030 | otter:TC2030 | No supported OOMP component family could be inferred. |
| R3 | 22.1k | otter:R_0402 | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 22.1k | otter:R_0402 | The exact normalized component is not present in the OOMP parts directory. |
| R14 | R250 | otter:R_0805 | The component value could not be normalized into an OOMP ID. |
| R15 | R250 | otter:R_0805 | The component value could not be normalized into an OOMP ID. |
| U1 | AP2204R-3.3 | Package_TO_SOT_SMD:SOT-89-3 | No supported OOMP component family could be inferred. |
| U2 | STM32F030F4Px | Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | STSPIN220 | Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.8x1.8mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Jana-Marie/mini-motor-controller)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [stepper](../../navigation/board_pattern/drive/stepper/README.md) / [example_0011](../board_pattern_drive_stepper/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="mini-motor-controller modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1040/README.md) · [SWD](../interface_programming_swd/example/example_0159/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0482/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0846/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0943/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0936/README.md) |

[STM32F030 control](#circuit-1) | [STSPIN220 power stage](#circuit-2) | [Power and I2C input](#circuit-3) | [AP2204 regulator](#circuit-4) | [Motor connections](#circuit-5) | [ADC and supply measurement](#circuit-6) | [SWD access](#circuit-7) | [Red and green indicators](#circuit-8)

<a name="circuit-1"></a>
### STM32F030 control · U2 · STM32F030F4Px

| Circuit and taxonomy | Components |
|---|---|
| [B1 · STM32F030 control · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [stm32](../../navigation/functional_block/controller/microcontroller/stm32/README.md) / [example_0004](../functional_block_controller_microcontroller_stm32/example/example_0004/README.md)<br>↳ Local bypass · C5 100n · +3V3 to GND | U2 STM32F030F4Px (unmatched) · R7 DNP (unmatched) · [R8 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### STSPIN220 power stage · U3 · STSPIN220

| Circuit and taxonomy | Components |
|---|---|
| [B2 · STSPIN220 power stage · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [stepper](../../navigation/functional_block/drive/stepper/README.md) / [example_0001](../functional_block_drive_stepper/example/example_0001/README.md) | U3 STSPIN220 (unmatched) · [R9 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R10 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R11 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R12 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · R13 22.1k (unmatched) · R14 R250 (unmatched) · R15 R250 (unmatched) · [C8 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C10 22n](https://oom.lt/electronic_capacitor_0402_22_nano_farad) · [C11 10u](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C12 1u](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Power and I2C input · J1 · IN

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and I2C input · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [example_0014](../functional_block_connector_i2c_header/example/example_0014/README.md) | J1 IN (unmatched) · [R1 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R2 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-4"></a>
### AP2204 regulator · U1 · AP2204R-3.3

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2204 regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [regulator](../../navigation/functional_block/power_supply/regulator/README.md) / [example_0016](../functional_block_power_supply_regulator/example/example_0016/README.md) | U1 AP2204R-3.3 (unmatched) · [C1 1u](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 1u](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [FB1 FERRET](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C13 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Motor connections · J3 · 4 pads · 1 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Motor connections · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0015](../functional_block_connector_header_power_data/example/example_0015/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [1_mm](../../navigation/functional_block/connector/unclassified/header/1_mm/README.md) | J3 FPC (unmatched) · J4 MOT (unmatched) |

<a name="circuit-6"></a>
### ADC and supply measurement · J2 · ADC

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ADC and supply measurement · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [input](../../navigation/functional_block/analog/input/README.md) / [example_0001](../functional_block_analog_input/example/example_0001/README.md) | J2 ADC (unmatched) · R3 22.1k (unmatched) · [R4 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### SWD access · P1 · TC2030

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SWD access · P1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debugger](../../navigation/functional_block/programming/debugger/README.md) / [example_0009](../functional_block_programming_debugger/example/example_0009/README.md) | P1 TC2030 (unmatched) |

<a name="circuit-8"></a>
### Red and green indicators · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Red and green indicators · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0440](../functional_block_indicator_status/example/example_0440/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R5 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) · [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 5k1](https://oom.lt/electronic_resistor_0402_5100_ohm) |

### Circuit diagrams

[STM32F030 control](oomp_normalized/presentation/modules/B1.svg) · [STSPIN220 power stage](oomp_normalized/presentation/modules/B2.svg) · [Power and I2C input](oomp_normalized/presentation/modules/B3.svg) · [AP2204 regulator](oomp_normalized/presentation/modules/B4.svg) · [Motor connections](oomp_normalized/presentation/modules/B5.svg) · [ADC and supply measurement](oomp_normalized/presentation/modules/B6.svg) · [SWD access](oomp_normalized/presentation/modules/B7.svg) · [Red and green indicators](oomp_normalized/presentation/modules/B8.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

[Source at d8c1c29622](https://github.com/Jana-Marie/mini-motor-controller/tree/d8c1c296229caca3bbeba733bde94d9f0f1e931e) · [Source manifest](../../config/part_details/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 26 placements, 0 missing models and 0 placements to review. 12 footprints remain unmatched.

Original design from [Jana-Marie/mini-motor-controller](https://github.com/Jana-Marie/mini-motor-controller). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An I2C-controlled STM32 drives the STSPIN220, with two alternative connectors for the same motor phases.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 127 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the sense resistance, current setting, mode straps and connector orientation against the selected motor. No motor tests were run.
<!-- catalogue-blocks:end -->
