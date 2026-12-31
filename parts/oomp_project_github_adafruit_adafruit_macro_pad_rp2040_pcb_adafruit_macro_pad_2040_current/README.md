# Adafruit MacroPad 2040

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **47 of 85 eligible references (55.3%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 80 other references. The PCB contains 94 footprints. The last render placed 44 component models. Check model coverage for X1, SW2, R14, U1, IC3, IC2, Y1, R1, IC1, SP2, D3, U$5, U$42, LED12, LED4, LED5, LED9, LED11, U$13, U$3, U$43, LED3, LED8, U$4, LED6, U$40, LED1, U$6, U$1, LED7, LED10, X2, LED2, U$12, U$41, U$2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C11, C15, C17 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C5, C10, C12, C13, C16, C18, C21, C26, C27, C28, C29, C31 | 14 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C8, C9, C14, C22, C23, C24, C25 | 9 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19, C20 | 2 | [`electronic_capacitor_0603_12_pico_farad`](https://oom.lt/electronic_capacitor_0603_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C30 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IC2 | 1 | [`electronic_ic_audio_mono_class_d_amplifier_sot_23_6_diodes_incorporated_pam8301aaf`](https://oom.lt/electronic_ic_audio_mono_class_d_amplifier_sot_23_6_diodes_incorporated_pam8301aaf) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| IC3 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| L0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R7, R10 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R8, R11 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 74HCT1G125DBV | SOT23-5 | Check HCT versus AHC input thresholds |
| LED1 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED2 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED3 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED4 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED5 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED6 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED7 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED8 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED9 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED10 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED11 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED12 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| R1 | 5.1K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R14 | 5.1K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| SP2 | 7.5mm SPK | BUZZER_SMT_7.5MM | No supported OOMP component family could be inferred. |
| SW1 | PEC11 | PEC11+SWITCH | No supported OOMP component family could be inferred. |
| SW2 | RA SW | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| TP1 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP2 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP3 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| TP4 | SEWTAP_SMTNUTM3 | SMT_NUT_3MM | Component family was inferred, but package size was not. |
| U1 | GD25x16 | USON8_4X4 | No supported OOMP component family could be inferred. |
| U$1 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$2 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$3 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$4 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$5 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$6 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$12 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$13 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$40 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$41 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$42 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| U$43 | SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| X1 | TYPE C | USB_C_CUSB31-CFM2AX-01-X | Confirm the C165948 supplier code and shield contacts. |
| X2 | ZJY130-2864KSWLG22 | ZJY130-2864KSWLG22 | No supported OOMP component family could be inferred. |
| Y1 | 12MHZ | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **957 DRC violations** (304 errors and 653 warnings) and **113 unconnected items**. 36 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-MacroPad-RP2040-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [keypad](../../navigation/board_pattern/input/keypad/README.md) / [example_0001](../board_pattern_input_keypad/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Macro Pad 2040 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0105/README.md) · [SPI](../interface_digital_spi/example/example_0037/README.md) · [USB data](../interface_digital_usb/example/example_0038/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0032/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0030/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0055/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0088/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0061/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0077/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0028/README.md) |

**Still to verify** · IC1 selects AHC technology but both CAD values say 74HCT1G125DBV. Verify fitted logic family before reuse.

[Amplifier](#circuit-1) | [Panel](#circuit-2) | [Addressable LED](#circuit-3) | [Flash](#circuit-4) | [Crystal](#circuit-5) | [I²C · JST SH](#circuit-6) | [Resistor network](#circuit-7) | [Microcontroller](#circuit-8) | [Linear regulator](#circuit-9) | [Rail bias](#circuit-10) | [Resistor](#circuit-11) | [USB](#circuit-12) | [Status](#circuit-13) | [Encoder](#circuit-14) | [Switch](#circuit-15) | [Buffer](#circuit-16) | [Mounting](#circuit-17) | [3.3V rail bypass](#circuit-18) | [5.0V rail bypass](#circuit-19) | [Test contacts](#circuit-20)

<a name="circuit-1"></a>
### Amplifier · IC2 · PAM8301

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [pam8301](../../navigation/functional_block/audio/amplifier/pam8301/README.md) / [example_0001](../functional_block_audio_amplifier_pam8301/example/example_0001/README.md) | [IC2 PAM8301](https://oom.lt/electronic_ic_audio_mono_class_d_amplifier_sot_23_6_diodes_incorporated_pam8301aaf) · SP2 7.5mm SPK (unmatched) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · R9 DNP (unmatched) · [C30 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R5 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Panel · X2 · ZJY130-2864KSWLG22

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Panel · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0002](../functional_block_display_panel_oled/example/example_0002/README.md) | X2 ZJY130-2864KSWLG22 (unmatched) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C15 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C17 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R12 680K](https://oom.lt/electronic_resistor_0603_680000_ohm) |

<a name="circuit-3"></a>
### Addressable LED · LED1 · WS2812B_SK6812E

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0004](../functional_block_indicator_addressable_led/example/example_0004/README.md) | LED1 WS2812B_SK6812E (unmatched) · LED2 WS2812B_SK6812E (unmatched) · LED3 WS2812B_SK6812E (unmatched) · LED4 WS2812B_SK6812E (unmatched) · LED5 WS2812B_SK6812E (unmatched) · LED6 WS2812B_SK6812E (unmatched) · LED7 WS2812B_SK6812E (unmatched) · LED8 WS2812B_SK6812E (unmatched) · LED9 WS2812B_SK6812E (unmatched) · LED10 WS2812B_SK6812E (unmatched) · LED11 WS2812B_SK6812E (unmatched) · LED12 WS2812B_SK6812E (unmatched) |

<a name="circuit-4"></a>
### Flash · U1 · GD25x16

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0004](../functional_block_memory_flash/example/example_0004/README.md) | U1 GD25x16 (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Crystal · Y1 · 12MHZ

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0011](../functional_block_clock_crystal/example/example_0011/README.md) | Y1 12MHZ (unmatched) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [C19 12pF](https://oom.lt/electronic_capacitor_0603_12_pico_farad) · [C20 12pF](https://oom.lt/electronic_capacitor_0603_12_pico_farad) |

<a name="circuit-6"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0022](../functional_block_connector_i2c_stemma_qt/example/example_0022/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-7"></a>
### Resistor network · 2 × 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0029](../functional_block_configuration_resistor_network/example/example_0029/README.md) | R1 5.1K (unmatched) |
| [B8 · Resistor network · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0030](../functional_block_configuration_resistor_network/example/example_0030/README.md) | R14 5.1K (unmatched) |

<a name="circuit-8"></a>
### Microcontroller · IC3 · RP2040_QFN56

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0004](../functional_block_controller_microcontroller_rp2040/example/example_0004/README.md)<br>↳ Local bypass · C11 1uF · 1.2V to GND<br>↳ Local bypass · C3 0.1uF · 1.2V to GND<br>↳ Local bypass · C4 0.1uF · 1.2V to GND | [IC3 RP2040_QFN56](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C11 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-9"></a>
### Linear regulator · U2 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0005/README.md)<br>↳ Input bypass · C6 10µF · 5.0V to GND<br>↳ Output bypass · C12 0.1uF · 3.3V to GND<br>↳ Output bypass · C21 0.1uF · 3.3V to GND<br>↳ Output bypass · C8 10µF · 3.3V to GND | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C21 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-10"></a>
### Rail bias · R7 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0061](../functional_block_analog_rail_bias/example/example_0061/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-11"></a>
### Resistor · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0079](../functional_block_analog_resistor/example/example_0079/README.md) | [R3 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B13 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0080](../functional_block_analog_resistor/example/example_0080/README.md) | [R4 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-12"></a>
### USB · X1 · TYPE C

| Circuit and taxonomy | Components |
|---|---|
| [B14 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0015](../functional_block_connector_usb/example/example_0015/README.md) | [X1 TYPE C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) (candidate) |

<a name="circuit-13"></a>
### Status · L0 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Status · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0111](../functional_block_indicator_status/example/example_0111/README.md) | [L0 RED](https://oom.lt/electronic_led_0603_red) |

<a name="circuit-14"></a>
### Encoder · SW1 · PEC11

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Encoder · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [encoder](../../navigation/functional_block/input/encoder/README.md) / [example_0001](../functional_block_input_encoder/example/example_0001/README.md) | SW1 PEC11 (unmatched) |

<a name="circuit-15"></a>
### Switch · 12 × SOCKET · RA SW

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0052](../functional_block_input_switch/example/example_0052/README.md) | SW2 RA SW (unmatched) |
| [B18 · Switch · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0053](../functional_block_input_switch/example/example_0053/README.md) | U$1 SOCKET (unmatched) |
| [B19 · Switch · U$12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0054](../functional_block_input_switch/example/example_0054/README.md) | U$12 SOCKET (unmatched) |
| [B20 · Switch · U$13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0055](../functional_block_input_switch/example/example_0055/README.md) | U$13 SOCKET (unmatched) |
| [B21 · Switch · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0056](../functional_block_input_switch/example/example_0056/README.md) | U$2 SOCKET (unmatched) |
| [B22 · Switch · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0057](../functional_block_input_switch/example/example_0057/README.md) | U$3 SOCKET (unmatched) |
| [B23 · Switch · U$4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0058](../functional_block_input_switch/example/example_0058/README.md) | U$4 SOCKET (unmatched) |
| [B24 · Switch · U$40](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0059](../functional_block_input_switch/example/example_0059/README.md) | U$40 SOCKET (unmatched) |
| [B25 · Switch · U$41](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0060](../functional_block_input_switch/example/example_0060/README.md) | U$41 SOCKET (unmatched) |
| [B26 · Switch · U$42](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0061](../functional_block_input_switch/example/example_0061/README.md) | U$42 SOCKET (unmatched) |
| [B27 · Switch · U$43](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0062](../functional_block_input_switch/example/example_0062/README.md) | U$43 SOCKET (unmatched) |
| [B28 · Switch · U$5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0063](../functional_block_input_switch/example/example_0063/README.md) | U$5 SOCKET (unmatched) |
| [B29 · Switch · U$6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0064](../functional_block_input_switch/example/example_0064/README.md) | U$6 SOCKET (unmatched) |

<a name="circuit-16"></a>
### Buffer · IC1 · 74HCT1G125DBV

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Buffer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0002](../functional_block_logic_buffer/example/example_0002/README.md) | [IC1 74HCT1G125DBV](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74hct1g125gv_q100h) (candidate) |

<a name="circuit-17"></a>
### Mounting · 4 × SEWTAP_SMTNUTM3

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Mounting · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [mounting](../../navigation/functional_block/mechanical/mounting/README.md) / [example_0001](../functional_block_mechanical_mounting/example/example_0001/README.md) | TP1 SEWTAP_SMTNUTM3 (unmatched) |
| [B32 · Mounting · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [mounting](../../navigation/functional_block/mechanical/mounting/README.md) / [example_0002](../functional_block_mechanical_mounting/example/example_0002/README.md) | TP2 SEWTAP_SMTNUTM3 (unmatched) |
| [B33 · Mounting · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [mounting](../../navigation/functional_block/mechanical/mounting/README.md) / [example_0003](../functional_block_mechanical_mounting/example/example_0003/README.md) | TP3 SEWTAP_SMTNUTM3 (unmatched) |
| [B34 · Mounting · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [mechanical](../../navigation/functional_block/mechanical/README.md) / [mounting](../../navigation/functional_block/mechanical/mounting/README.md) / [example_0004](../functional_block_mechanical_mounting/example/example_0004/README.md) | TP4 SEWTAP_SMTNUTM3 (unmatched) |

<a name="circuit-18"></a>
### 3.3V rail bypass · 4 × 0.1uF · 2 × 1uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B35 · 3.3V rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0082](../functional_block_power_supply_bypass/example/example_0082/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B36 · 3.3V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0083](../functional_block_power_supply_bypass/example/example_0083/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B41 · 3.3V rail bypass · C31](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0088](../functional_block_power_supply_bypass/example/example_0088/README.md) | [C31 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B42 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0089](../functional_block_power_supply_bypass/example/example_0089/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B47 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0094](../functional_block_power_supply_bypass/example/example_0094/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B48 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0095](../functional_block_power_supply_bypass/example/example_0095/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B49 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0096](../functional_block_power_supply_bypass/example/example_0096/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-19"></a>
### 5.0V rail bypass · 4 × 0.1uF · 4 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B37 · 5.0V rail bypass · C26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0084](../functional_block_power_supply_bypass/example/example_0084/README.md) | [C26 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B38 · 5.0V rail bypass · C27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0085](../functional_block_power_supply_bypass/example/example_0085/README.md) | [C27 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B39 · 5.0V rail bypass · C28](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0086](../functional_block_power_supply_bypass/example/example_0086/README.md) | [C28 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B40 · 5.0V rail bypass · C29](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0087](../functional_block_power_supply_bypass/example/example_0087/README.md) | [C29 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B43 · 5.0V rail bypass · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0090](../functional_block_power_supply_bypass/example/example_0090/README.md) | [C22 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B44 · 5.0V rail bypass · C23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0091](../functional_block_power_supply_bypass/example/example_0091/README.md) | [C23 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B45 · 5.0V rail bypass · C24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0092](../functional_block_power_supply_bypass/example/example_0092/README.md) | [C24 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B46 · 5.0V rail bypass · C25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0093](../functional_block_power_supply_bypass/example/example_0093/README.md) | [C25 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-20"></a>
### Test contacts · 2 × TESTPOINTROUND1.5MMNO

| Circuit and taxonomy | Components |
|---|---|
| [B50 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0043](../functional_block_test_contact/example/example_0043/README.md) | TP5 TESTPOINTROUND1.5MMNO (unmatched) |
| [B51 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0044](../functional_block_test_contact/example/example_0044/README.md) | TP6 TESTPOINTROUND1.5MMNO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 AHC technology conflicts with 74HCT1G125DBV value. RP2040 drives twelve switch sockets, OLED and LED chain. R14 is split across pages. TP1-4 are unconnected SMT nuts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

51 blocks · 315 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

IC1 selects AHC technology but both CAD values say 74HCT1G125DBV. Verify fitted logic family before reuse.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B3) → [LED2](oomp_normalized/presentation/functional_blocks.html#B3) → [LED3](oomp_normalized/presentation/functional_blocks.html#B3) → [LED4](oomp_normalized/presentation/functional_blocks.html#B3) → [LED5](oomp_normalized/presentation/functional_blocks.html#B3) → [LED6](oomp_normalized/presentation/functional_blocks.html#B3) → [LED7](oomp_normalized/presentation/functional_blocks.html#B3) → [LED8](oomp_normalized/presentation/functional_blocks.html#B3) → [LED9](oomp_normalized/presentation/functional_blocks.html#B3) → [LED10](oomp_normalized/presentation/functional_blocks.html#B3) → [LED11](oomp_normalized/presentation/functional_blocks.html#B3) → [LED12](oomp_normalized/presentation/functional_blocks.html#B3)

Input side · IC1.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
