# Adafruit Gemma M0

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gemma_m0_pcb_adafruit_gemma_m0_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gemma_m0_pcb_adafruit_gemma_m0_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 29 footprints. The last render placed 7 component models. Check model coverage for X2, CN1, D2, SW1, D1, Q1, IC1, LED1. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| B0, B1, B2, GND0, UNK3V3, VBAT0 | 6 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | JST-PH | JSTPH2 | Component family was inferred, but package size was not. |
| D1 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| IC1 | ATSAMD21E | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | AP102-2020 | APA102_2020 | Component family was inferred, but package size was not. |
| Q1 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| SW1 | EG1218 | EG1390 | No supported OOMP component family could be inferred. |
| X2 | MicroUSB | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **238 DRC violations** (78 errors and 160 warnings) and **17 unconnected items**. 13 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Gemma-M0-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gemma_m0_pcb_adafruit_gemma_m0_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [samd](../../navigation/board_pattern/wearable/samd/README.md) / [example_0001](../board_pattern_wearable_samd/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Gemma M0 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0915/README.md) · [UART](../interface_digital_uart/example/example_0468/README.md) · [USB data](../interface_digital_usb/example/example_0327/README.md) · [SWD](../interface_programming_swd/example/example_0140/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0246/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0524/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0563/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0736/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0296/README.md) |

[Diode or](#circuit-1) | [Sew tabs](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Power · JST PH](#circuit-6) | [USB](#circuit-7) | [Addressable LED](#circuit-8) | [VDDCORE rail bypass](#circuit-9) | [Input switch](#circuit-10) | [Reset](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Diode or · D1 · SCHOTTKY

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0021](../functional_block_power_supply_diode_or/example/example_0021/README.md) | D1 SCHOTTKY (unmatched) · D2 SCHOTTKY (unmatched) |

<a name="circuit-2"></a>
### Sew tabs · B0 · SEWTAP-ALLIGATOR

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs · B0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0024](../functional_block_connector_sew_tab/example/example_0024/README.md) | [B0 SEWTAP-ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) · [B1 SEWTAP-ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) · [B2 SEWTAP-ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) · [GND0 SEWTAP-ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) · [UNK3V3 SEWTAP-ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) · [VBAT0 SEWTAP-ALLIGATOR](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) |

<a name="circuit-3"></a>
### Activity · PWR0 · red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0314](../functional_block_indicator_activity/example/example_0314/README.md) | [PWR0 red](https://oom.lt/electronic_led_0603_red) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · IC1 · ATSAMD21E

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [example_0013](../functional_block_controller_microcontroller_atsamd21e/example/example_0013/README.md) | IC1 ATSAMD21E (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0062](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0062/README.md)<br>↳ Input bypass · C1 10uF · VOUT to GND<br>↳ Output bypass · C2 1uF · 3.3V to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Power · JST PH · CN1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power · JST PH · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0036](../functional_block_connector_battery/example/example_0036/README.md)<br>CN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN1 JST-PH (unmatched) |

<a name="circuit-7"></a>
### USB · X2 · MicroUSB

| Circuit and taxonomy | Components |
|---|---|
| [B7 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0156](../functional_block_connector_usb/example/example_0156/README.md) | X2 MicroUSB (unmatched) |

<a name="circuit-8"></a>
### Addressable LED · LED1 · AP102-2020

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0082](../functional_block_indicator_addressable_led/example/example_0082/README.md) | LED1 AP102-2020 (unmatched) |

<a name="circuit-9"></a>
### VDDCORE rail bypass · C3 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VDDCORE rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0740](../functional_block_power_supply_bypass/example/example_0740/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-10"></a>
### Input switch · SW1 · EG1218

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Input switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0018](../functional_block_power_supply_input_switch/example/example_0018/README.md) | SW1 EG1218 (unmatched) |

<a name="circuit-11"></a>
### Reset · Q1 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reset · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0054](../functional_block_programming_reset/example/example_0054/README.md) | Q1 reset (unmatched) |

<a name="circuit-12"></a>
### Test contacts · 2 × TPTP15R · TPTP16R

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Test contacts · SWC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0259](../functional_block_test_contact/example/example_0259/README.md) | SWC0 TPTP15R (unmatched) |
| [B13 · Test contacts · SWD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0403](../functional_block_test_contact/example/example_0403/README.md) | SWD0 TPTP15R (unmatched) |
| [B14 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e47843&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0260](../functional_block_test_contact/example/example_0260/README.md) | TP1 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

B0 and B2 expose SDA/TX and SCL/RX. VBAT0 is switched VOUT. TP1 carries reset, SWC0 and SWD0 carry debug. PWR0 is driven by D13.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
