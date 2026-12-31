# hardware/mini_board/picodvi

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **29 of 36 eligible references (80.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 37 footprints. The last render placed 28 component models. Check model coverage for J5, J1, U1, SW2, Y1, U2, SW1, U3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C7, C11 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C5, C6, C8, C9, C13 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C12 | 2 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R6 | 3 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R12, R13, R14, R15, R16, R17, R18, R19 | 9 | [`electronic_resistor_0402_270_ohm`](https://oom.lt/electronic_resistor_0402_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB_A | picodvi:USB_A_PLUG_PCB | No supported OOMP component family could be inferred. |
| J5 | NOT_HDMI_A | picodvi:HDMI-SS-53000 | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| U2 | NCP115ASN330 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U3 | W25Q16JV | Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4mm | No supported OOMP component family could be inferred. |
| Y1 | 12 M | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **39 DRC violations** (3 errors and 36 warnings) and **99 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/PicoDVI)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [dvi](../../navigation/board_pattern/display/dvi/README.md) / [example_0006](../board_pattern_display_dvi/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="picodvi modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0294/README.md) · [SWD](../interface_programming_swd/example/example_0125/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0667/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0745/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0462/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0739/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0493/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0648/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0294/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0261/README.md) |

**Still to verify** · missing pad J1.5 &#124; split or absent net GND at J1.5 &#124; terminal difference GND &#91;('J1', '5')&#93; &#124; J1 pin 5 is grounded in the schematic but has no numbered board pad. Verify the USB footprint.

[Crystal](#circuit-1) | [Reset](#circuit-2) | [Boot](#circuit-3) | [Dvi](#circuit-4) | [Activity](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [USB](#circuit-8) | [USB](#circuit-9) | [Flash](#circuit-10) | [+3V3 rail bypass](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Crystal · Y1 · 12 M

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0055](../functional_block_clock_crystal/example/example_0055/README.md) | Y1 12 M (unmatched) · [C12 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) · [C10 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) |

<a name="circuit-2"></a>
### Reset · SW1 · SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0078](../functional_block_programming_reset/example/example_0078/README.md) | SW1 SW_Push (unmatched) · [R1 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-3"></a>
### Boot · SW2 · SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Boot · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0016](../functional_block_programming_boot/example/example_0016/README.md) | SW2 SW_Push (unmatched) · [R2 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R3 270](https://oom.lt/electronic_resistor_0402_270_ohm) |

<a name="circuit-4"></a>
### Dvi · J5 · NOT_HDMI_A

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Dvi · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [dvi](../../navigation/functional_block/communication/dvi/README.md) / [example_0001](../functional_block_communication_dvi/example/example_0001/README.md) | J5 NOT_HDMI_A (unmatched) · [R12 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R16 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R13 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R17 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R14 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R18 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R15 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R19 270](https://oom.lt/electronic_resistor_0402_270_ohm) |

<a name="circuit-5"></a>
### Activity · D1 · LED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0286](../functional_block_indicator_activity/example/example_0286/README.md) | [D1 LED](https://oom.lt/electronic_led_0805) · [R6 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-6"></a>
### Microcontroller · U1 · RP2040

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0014](../functional_block_controller_microcontroller_rp2040/example/example_0014/README.md)<br>↳ Local bypass · C3 1u · +1V1 to GND<br>↳ Local bypass · C5 100n · +1V1 to GND<br>↳ Local bypass · C8 100n · +1V1 to GND | [U1 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C13 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-7"></a>
### Linear regulator · U2 · NCP115ASN330

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ncp115](../../navigation/functional_block/power_supply/linear_regulator/ncp115/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_ncp115/example/example_0001/README.md)<br>↳ Input bypass · C7 1u · VBUS to GND<br>↳ Output bypass · C1 1u · +3V3 to GND | U2 NCP115ASN330 (unmatched) · [C1 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C7 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-8"></a>
### USB · 2 × 27R

| Circuit and taxonomy | Components |
|---|---|
| [B8 · USB · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0009](../functional_block_communication_usb_series_resistor/example/example_0009/README.md) | [R4 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B9 · USB · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0010](../functional_block_communication_usb_series_resistor/example/example_0010/README.md) | [R5 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |

<a name="circuit-9"></a>
### USB · J1 · USB_A

| Circuit and taxonomy | Components |
|---|---|
| [B10 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0148](../functional_block_connector_usb/example/example_0148/README.md) | J1 USB_A (unmatched) |

<a name="circuit-10"></a>
### Flash · U3 · W25Q16JV

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flash · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0029](../functional_block_memory_flash/example/example_0029/README.md) | U3 W25Q16JV (unmatched) |

<a name="circuit-11"></a>
### +3V3 rail bypass · 2 × 100n · 1u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · +3V3 rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0701](../functional_block_power_supply_bypass/example/example_0701/README.md) | [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · +3V3 rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0702](../functional_block_power_supply_bypass/example/example_0702/README.md) | [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · +3V3 rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0703](../functional_block_power_supply_bypass/example/example_0703/README.md) | [C11 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-12"></a>
### Test contacts · TP1 · TestPoint

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0334](../functional_block_test_contact/example/example_0334/README.md) | TP1 TestPoint (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J5 takes four differential pairs through eight series resistors. SW2 connects to FLASH_CS via R3. SW1 controls RUN_RST. TP1 reaches SPARE_IO.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 159 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

missing pad J1.5 | split or absent net GND at J1.5 | terminal difference GND [('J1', '5')] | J1 pin 5 is grounded in the schematic but has no numbered board pad. Verify the USB footprint.
<!-- catalogue-blocks:end -->
