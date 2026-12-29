# Adafruit Pixel Trinkey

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | USB_A-UGO4DD | USB_A-UGO4DD | Component family was inferred, but package size was not. |
| IC2 | 74HCT2G34 | SC70-6L | No supported OOMP component family could be inferred. |
| IC3 | ATSAMD21E | QFN32_5MM | Flash size and revision unspecified |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| RESET0 | RKB | BTN_RKB2_4.6X2.8 | PCB pad count or mounting type conflicts with the inferred part. |
| X1 | JST_SH_V | JST_SH3_RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Pixel-Trinkey-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pixel_trinkey_pcb_adafruit_pixel_trinkey_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0018](../board_pattern_lighting/example/example_0018/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Pixel Trinkey modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0098/README.md) · [SWD](../interface_programming_swd/example/example_0037/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0080/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0152/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0233/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0156/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0204/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0086/README.md) |

**Still to verify** · Verify IC2 74HCT2G34 against the 74LVC2G34 symbol before relying on logic compatibility.

[74hct2g34](#circuit-1) | [Voltage sense](#circuit-2) | [Microcontroller](#circuit-3) | [Linear regulator](#circuit-4) | [Contact](#circuit-5) | [Terminal](#circuit-6) | [USB](#circuit-7) | [Addressable LED](#circuit-8) | [Reset](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### 74hct2g34 · IC2 · 74HCT2G34

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 74hct2g34 · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hct2g34](../../navigation/functional_block/level_translation/integrated/74hct2g34/README.md) / [example_0001](../functional_block_level_translation_integrated_74hct2g34/example/example_0001/README.md) | IC2 74HCT2G34 (unmatched) · [R1 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0402_100_ohm) |

<a name="circuit-2"></a>
### Voltage sense · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Voltage sense · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [example_0003](../functional_block_power_supply_voltage_sense/example/example_0003/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-3"></a>
### Microcontroller · IC3 · ATSAMD21E

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [example_0003](../functional_block_controller_microcontroller_atsamd21e/example/example_0003/README.md)<br>↳ Local bypass · C4 1uF · 3.3V to GND | [IC3 ATSAMD21E](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_32_microchip_atsamd21e18a_mu) (candidate) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U1 · AP2127K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_ap2127/example/example_0005/README.md)<br>↳ Input bypass · C3 10uF · VBUS to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | [U1 AP2127K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Contact · X1 · 3 pads · 1 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0019](../functional_block_connector_contact/example/example_0019/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [sh](../../navigation/functional_block/connector/unclassified/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/unclassified/jst/sh/1_mm/README.md) | X1 JST_SH_V (unmatched) |

<a name="circuit-6"></a>
### Terminal · JP1 · 4p 2.54mm TERM

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0047](../functional_block_connector_terminal/example/example_0047/README.md) | [JP1 4p 2.54mm TERM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-7"></a>
### USB · CN1 · USB_A-UGO4DD

| Circuit and taxonomy | Components |
|---|---|
| [B7 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0048](../functional_block_connector_usb/example/example_0048/README.md) | CN1 USB_A-UGO4DD (unmatched) |

<a name="circuit-8"></a>
### Addressable LED · LED1 · WS2812B_SK6805_1515

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0013](../functional_block_indicator_addressable_led/example/example_0013/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-9"></a>
### Reset · RESET0 · RKB

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0026](../functional_block_programming_reset/example/example_0026/README.md) | RESET0 RKB (unmatched) |

<a name="circuit-10"></a>
### Test contacts · 2 × TPTP16R · TPTP15R

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · SWC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0110](../functional_block_test_contact/example/example_0110/README.md) | SWC0 TPTP15R (unmatched) |
| [B11 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0111](../functional_block_test_contact/example/example_0111/README.md) | RST0 TPTP16R (unmatched) |
| [B12 · Test contacts · SWD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0112](../functional_block_test_contact/example/example_0112/README.md) | SWD0 TPTP16R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries CLK_5V and DAT_5V via 100 ohm branches from IC2. A0 taps VBUS through R3 and R4. X1 accesses PA06 independently of SWD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 84 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify IC2 74HCT2G34 against the 74LVC2G34 symbol before relying on logic compatibility.
<!-- catalogue-blocks:end -->
