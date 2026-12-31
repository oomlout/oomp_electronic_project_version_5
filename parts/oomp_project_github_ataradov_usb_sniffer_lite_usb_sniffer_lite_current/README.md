# usb-sniffer-lite

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 38 eligible references (68.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C10, C11, C15 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C7, C8, C9, C12, C13, C14 | 9 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC2 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_2700_ohm`](https://oom.lt/electronic_resistor_0603_2700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | SC662K | ataradov_ic:SOT-23 | No supported OOMP component family could be inferred. |
| IC3 | SPI-FLASH | ataradov_ic:USON-8-3x2mm | No supported OOMP component family could be inferred. |
| IC4 | 12 MHz | ataradov_ic:CDFN-4-3.2x2.5mm | No supported OOMP component family could be inferred. |
| IC5 | FE8.1 | ataradov_ic:SSOP-16-0.635mm | No supported OOMP component family could be inferred. |
| J1 | USB-C | ataradov_conn:USB-C | Component family was inferred, but package size was not. |
| J2 | USB-A | ataradov_conn:USB-A-Slots | Component family was inferred, but package size was not. |
| SW1 | TactSwitch | ataradov_switch:TactSwitch-6mm-Half-SMD | No supported OOMP component family could be inferred. |
| SW2 | TactSwitch | ataradov_switch:TactSwitch-6mm-Half-SMD | No supported OOMP component family could be inferred. |
| TP1 | SWDIO | ataradov_misc:TestPoint-1.27mm-Small | No supported OOMP component family could be inferred. |
| TP2 | SWCLK | ataradov_misc:TestPoint-1.27mm-Small | No supported OOMP component family could be inferred. |
| TP3 | RESET | ataradov_misc:TestPoint-1.27mm-Small | No supported OOMP component family could be inferred. |
| TP4 | GND | ataradov_misc:TestPoint-1.27mm-Small | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ataradov/usb-sniffer-lite)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [bus_analyzer](../../navigation/board_pattern/interface/bus_analyzer/README.md) / [example_0006](../board_pattern_interface_bus_analyzer/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="usb-sniffer-lite modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0370/README.md) · [SWD](../interface_programming_swd/example/example_0160/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0284/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0849/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0946/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0328/README.md) |

[RP2040 capture controller](#circuit-1) | [FE8.1 USB hub](#circuit-2) | [Host connection](#circuit-3) | [Target connection](#circuit-4) | [3.3 V regulator](#circuit-5) | [12 MHz clock](#circuit-6) | [Boot flash](#circuit-7) | [Debug and boot](#circuit-8) | [Power and activity](#circuit-9)

<a name="circuit-1"></a>
### RP2040 capture controller · IC2 · RP2040

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RP2040 capture controller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0026](../functional_block_controller_microcontroller_rp2040/example/example_0026/README.md) | [IC2 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [R1 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R2 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C3 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C9 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C13 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C14 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C15 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### FE8.1 USB hub · IC5 · FE8.1

| Circuit and taxonomy | Components |
|---|---|
| [B2 · FE8.1 USB hub · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_hub](../../navigation/functional_block/communication/usb_hub/README.md) / [example_0005](../functional_block_communication_usb_hub/example/example_0005/README.md) | IC5 FE8.1 (unmatched) · [R8 2.7K](https://oom.lt/electronic_resistor_0603_2700_ohm) · [C11 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C12 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Host connection · J1 · USB-C

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Host connection · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [example_0011](../functional_block_connector_usb_type_c/example/example_0011/README.md) | J1 USB-C (unmatched) · [R3 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R4 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-4"></a>
### Target connection · J2 · USB-A

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Target connection · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_a](../../navigation/functional_block/connector/usb/type_a/README.md) / [example_0002](../functional_block_connector_usb_type_a/example/example_0002/README.md) | J2 USB-A (unmatched) |

<a name="circuit-5"></a>
### 3.3 V regulator · IC1 · SC662K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3 V regulator · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [regulator](../../navigation/functional_block/power_supply/regulator/README.md) / [example_0008](../functional_block_power_supply_regulator/example/example_0008/README.md) | IC1 SC662K (unmatched) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### 12 MHz clock · IC4 · 12 MHz

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 12 MHz clock · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [example_0013](../functional_block_clock_oscillator/example/example_0013/README.md) | IC4 12 MHz (unmatched) |

<a name="circuit-7"></a>
### Boot flash · IC3 · SPI-FLASH

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Boot flash · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [qspi](../../navigation/functional_block/memory/flash/qspi/README.md) / [example_0007](../functional_block_memory_flash_qspi/example/example_0007/README.md) | IC3 SPI-FLASH (unmatched) |

<a name="circuit-8"></a>
### Debug and boot · SW1 · TactSwitch

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Debug and boot · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debugger](../../navigation/functional_block/programming/debugger/README.md) / [example_0002](../functional_block_programming_debugger/example/example_0002/README.md) | SW1 TactSwitch (unmatched) · SW2 TactSwitch (unmatched) · TP1 SWDIO (unmatched) · TP2 SWCLK (unmatched) · TP3 RESET (unmatched) · TP4 GND (unmatched) |

<a name="circuit-9"></a>
### Power and activity · LED1 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b40781&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0437](../functional_block_indicator_status/example/example_0437/README.md) | [LED1 Green](https://oom.lt/electronic_led_0603_green) · [LED2 Red](https://oom.lt/electronic_led_0603_red) · [LED3 Orange](https://oom.lt/electronic_led_0603) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Circuit diagrams

[RP2040 capture controller](oomp_normalized/presentation/modules/B1.svg) · [FE8.1 USB hub](oomp_normalized/presentation/modules/B2.svg) · [Host connection](oomp_normalized/presentation/modules/B3.svg) · [Target connection](oomp_normalized/presentation/modules/B4.svg) · [3.3 V regulator](oomp_normalized/presentation/modules/B5.svg) · [12 MHz clock](oomp_normalized/presentation/modules/B6.svg) · [Boot flash](oomp_normalized/presentation/modules/B7.svg) · [Debug and boot](oomp_normalized/presentation/modules/B8.svg) · [Power and activity](oomp_normalized/presentation/modules/B9.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

[Source at 10a19d93b9](https://github.com/ataradov/usb-sniffer-lite/tree/10a19d93b9d2d5d894ce6c8912e5f1f9ee627fe7) · [Source manifest](../../config/part_details/oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 26 placements, 0 missing models and 0 placements to review. 12 footprints remain unmatched.

Original design from [ataradov/usb-sniffer-lite](https://github.com/ataradov/usb-sniffer-lite). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The RP2040 is on a separate downstream pair and also sees the target data lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 168 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the USB receptacle orientation and boot straps. No USB traffic was tested.
<!-- catalogue-blocks:end -->
