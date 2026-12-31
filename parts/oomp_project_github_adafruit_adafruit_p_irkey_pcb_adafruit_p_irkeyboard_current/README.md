# Adafruit pIRkeyboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_p_irkey_pcb_adafruit_p_irkeyboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_p_irkey_pcb_adafruit_p_irkeyboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 11 eligible references (63.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 18 footprints. The last render placed 6 component models. Check model coverage for IC2, Q2, IC3, LED2, CN1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | unmatched |
| R4 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | USB_TYPEAPCB | USBA_PCB | Component family was inferred, but package size was not. |
| IC2 | TSOP75XYY | TSOP75XYY | No supported OOMP component family could be inferred. |
| IC3 | ATSAMD21E | QFN32_5MM | Flash size and revision unspecified |
| LED2 | AP102-2020 | APA102_2020 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **232 DRC violations** (1 errors and 231 warnings) and **12 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-pIRKey-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_p_irkey_pcb_adafruit_p_irkeyboard_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [example_0034](../board_pattern_input/example/example_0034/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit p IRkeyboard modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0214/README.md) · [SWD](../interface_programming_swd/example/example_0086/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0166/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0337/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0536/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0360/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0470/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0189/README.md) |

[Optical sensor](#circuit-1) | [Microcontroller](#circuit-2) | [Linear regulator](#circuit-3) | [USB](#circuit-4) | [Addressable LED](#circuit-5) | [Reset](#circuit-6) | [Test contacts](#circuit-7)

<a name="circuit-1"></a>
### Optical sensor · IC2 · TSOP75XYY

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Optical sensor · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [infrared](../../navigation/functional_block/sensor/optical/infrared/README.md) / [example_0001](../functional_block_sensor_optical_infrared/example/example_0001/README.md) | IC2 TSOP75XYY (unmatched) · [R4 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-2"></a>
### Microcontroller · IC3 · ATSAMD21E

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [example_0007](../functional_block_controller_microcontroller_atsamd21e/example/example_0007/README.md)<br>↳ Local bypass · C4 1uF · 3.3V to GND | [IC3 ATSAMD21E](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_32_microchip_atsamd21e18a_mu) (candidate) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0041](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0041/README.md)<br>↳ Input bypass · C3 10uF · VBUS to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### USB · CN1 · USB_TYPEAPCB

| Circuit and taxonomy | Components |
|---|---|
| [B4 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0104](../functional_block_connector_usb/example/example_0104/README.md) | CN1 USB_TYPEAPCB (unmatched) |

<a name="circuit-5"></a>
### Addressable LED · LED2 · AP102-2020

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0032](../functional_block_indicator_addressable_led/example/example_0032/README.md) | LED2 AP102-2020 (unmatched) |

<a name="circuit-6"></a>
### Reset · Q2 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Reset · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0054](../functional_block_programming_reset/example/example_0054/README.md) | [Q2 reset](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-7"></a>
### Test contacts · 2 × TPTP16R · TPTP15R

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Test contacts · SWC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0259](../functional_block_test_contact/example/example_0259/README.md) | SWC0 TPTP15R (unmatched) |
| [B8 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0260](../functional_block_test_contact/example/example_0260/README.md) | RST0 TPTP16R (unmatched) |
| [B9 · Test contacts · SWD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0261](../functional_block_test_contact/example/example_0261/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC2 DATA crosses R4 to PA28. USB goes directly to PA24 and PA25. SWC0 and SWD0 expose debug separately from reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 69 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
