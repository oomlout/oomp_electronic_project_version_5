# BLM Badge rev B

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 36 eligible references (63.9%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 70 other references. The PCB contains 47 footprints. The last render placed 19 component models. Check model coverage for IC3, R3, BATT1, LED2, LED3, LED5, LED6, X6, LED4, LED7, SW1, Q2, IC1, L1, IC2, U2. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6, C7, C8, C9 | 8 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr`](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| L0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | unmatched |
| R2, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| SW1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) | EG1390 contact map consistent, nominal geometry. Representative family only. | unmatched |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$33 | 1 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT1 | BATTERYHOLDER_2XAAA | 2XAAA | No supported OOMP component family could be inferred. |
| IC2 | MIC_PDM | SPK0415HM4H | No supported OOMP component family could be inferred. |
| IC3 | ATSAMD21E | QFN32_5MM | Flash size and revision unspecified |
| L1 | 1uH | INDUCTOR_5X5MM_TDK_VLC5045 | Component family was inferred, but package size was not. |
| LED2 | WS2812B_4020 | WS2812B_4020 | Component family was inferred, but package size was not. |
| LED3 | WS2812B_4020 | WS2812B_4020 | Component family was inferred, but package size was not. |
| LED4 | WS2812B_4020 | WS2812B_4020 | Component family was inferred, but package size was not. |
| LED5 | WS2812B_4020 | WS2812B_4020 | Component family was inferred, but package size was not. |
| LED6 | WS2812B_4020 | WS2812B_4020 | Component family was inferred, but package size was not. |
| LED7 | WS2812B_4020 | WS2812B_4020 | Component family was inferred, but package size was not. |
| R3 | 450K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| U2 | ALS-PT26-21C | ALS-PT26-21C | Component family was inferred, but package size was not. |
| X6 | USB C | USB_C_CUSB31-CFM2AX-01-X | Confirm the C165948 supplier code and shield contacts. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **299 DRC violations** (149 errors and 150 warnings) and **54 unconnected items**. 22 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/BLM-Badge-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [badge](../../navigation/board_pattern/controller/badge/README.md) / [example_0003](../board_pattern_controller_badge/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="BLM Badge modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0902/README.md) · [USB data](../interface_digital_usb/example/example_0321/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0232/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0078/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0242/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0514/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0552/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0723/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0290/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Light sensor](#circuit-1) | [Switching converter](#circuit-2) | [Addressable LED](#circuit-3) | [USB](#circuit-4) | [I²C · JST SH](#circuit-5) | [Sew tabs](#circuit-6) | [Resistor network](#circuit-7) | [Indicator](#circuit-8) | [Microcontroller](#circuit-9) | [Linear regulator](#circuit-10) | [Microphone](#circuit-11) | [Battery](#circuit-12) | [USB](#circuit-13) | [Status](#circuit-14) | [Switch](#circuit-15) | [3.3V rail bypass](#circuit-16) | [Reset](#circuit-17) | [Test contacts](#circuit-18)

<a name="circuit-1"></a>
### Light sensor · U2 · ALS-PT26-21C

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Light sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [light](../../navigation/functional_block/sensor/light/README.md) / [phototransistor](../../navigation/functional_block/sensor/light/phototransistor/README.md) / [example_0001](../functional_block_sensor_light_phototransistor/example/example_0001/README.md) | U2 ALS-PT26-21C (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Switching converter · IC1 · TPS61023

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Switching converter · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps61023](../../navigation/functional_block/power_supply/switching_converter/boost/tps61023/README.md) / [example_0004](../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0004/README.md)<br>↳ Input bypass · C5 10uF · VBAT to GND (inferred, 1.91 mm)<br>↳ Input bypass · C7 10uF · VBAT to GND (inferred, 2.74 mm)<br>↳ Output bypass · C6 10uF · 3.3V to GND (inferred, 1.79 mm) | [IC1 TPS61023](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr) · L1 1uH (unmatched) · R3 450K (unmatched) · [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B18 · Local bypass for IC1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0240](../functional_block_power_supply_bypass/example/example_0240/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Local bypass for IC1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0240](../functional_block_power_supply_bypass/example/example_0240/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Local bypass for IC1 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Addressable LED · LED2 · WS2812B_4020

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0080](../functional_block_indicator_addressable_led/example/example_0080/README.md) | LED2 WS2812B_4020 (unmatched) · LED3 WS2812B_4020 (unmatched) · LED4 WS2812B_4020 (unmatched) · LED5 WS2812B_4020 (unmatched) · LED6 WS2812B_4020 (unmatched) · LED7 WS2812B_4020 (unmatched) |

<a name="circuit-4"></a>
### USB · R6 · 5.1K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · USB · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0011](../functional_block_communication_usb_cc_pulldown/example/example_0011/README.md) | [R6 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R5 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-5"></a>
### I²C · JST SH · CONN1 · 4 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0188](../functional_block_connector_i2c_stemma_qt/example/example_0188/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-6"></a>
### Sew tabs · TP1 · SEWTAPPCB_ALLIGATOR

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Sew tabs · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0023](../functional_block_connector_sew_tab/example/example_0023/README.md) | TP1 SEWTAPPCB_ALLIGATOR (unmatched) · TP2 SEWTAPPCB_ALLIGATOR (unmatched) · TP3 SEWTAPPCB_ALLIGATOR (unmatched) · TP4 SEWTAPPCB_ALLIGATOR (unmatched) |

<a name="circuit-7"></a>
### Resistor network · R9 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor network · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0275](../functional_block_configuration_resistor_network/example/example_0275/README.md) | [R9 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-8"></a>
### Indicator · PWR0 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0123](../functional_block_indicator_status_power/example/example_0123/README.md) | [PWR0 green](https://oom.lt/electronic_led_0603_green) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Microcontroller · IC3 · ATSAMD21E

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e](../../navigation/functional_block/controller/microcontroller/atsamd21e/README.md) / [example_0012](../functional_block_controller_microcontroller_atsamd21e/example/example_0012/README.md) | [IC3 ATSAMD21E](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_32_microchip_atsamd21e18a_mu) (candidate) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-10"></a>
### Linear regulator · U1 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0060](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0060/README.md)<br>↳ Input bypass · C1 10uF · VBUS to GND<br>↳ Output bypass · C4 10uF · 3.3V to GND (inferred, 1.59 mm) | [U1 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-11"></a>
### Microphone · IC2 · MIC_PDM

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Microphone · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0016](../functional_block_audio_microphone/example/example_0016/README.md) | IC2 MIC_PDM (unmatched) |

<a name="circuit-12"></a>
### Battery · BATT1 · BATTERYHOLDER_2XAAA

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Battery · BATT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0035](../functional_block_connector_battery/example/example_0035/README.md) | BATT1 BATTERYHOLDER_2XAAA (unmatched) |

<a name="circuit-13"></a>
### USB · X6 · USB C

| Circuit and taxonomy | Components |
|---|---|
| [B13 · USB · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0154](../functional_block_connector_usb/example/example_0154/README.md) | [X6 USB C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_korean_hroparts_elec_typec31m12) (candidate) |

<a name="circuit-14"></a>
### Status · L0 · red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Status · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0341](../functional_block_indicator_status/example/example_0341/README.md) | [L0 red](https://oom.lt/electronic_led_0603_red) |

<a name="circuit-15"></a>
### Switch · SW1 · SWITCH_DPDTEG1390

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0378](../functional_block_input_switch/example/example_0378/README.md) | [SW1 SWITCH_DPDTEG1390](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) |

<a name="circuit-16"></a>
### 3.3V rail bypass · 3 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B21 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B22 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-17"></a>
### Reset · Q2 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Reset · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0054](../functional_block_programming_reset/example/example_0054/README.md) | [Q2 reset](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-18"></a>
### Test contacts · 3 × TPTP17R

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Test contacts · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0396](../functional_block_test_contact/example/example_0396/README.md) | RST0 TPTP17R (unmatched) |
| [B25 · Test contacts · SWC0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0397](../functional_block_test_contact/example/example_0397/README.md) | SWC0 TPTP17R (unmatched) |
| [B26 · Test contacts · SWD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2dc2f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0398](../functional_block_test_contact/example/example_0398/README.md) | SWD0 TPTP17R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW1 switches AP_EN and TPS_EN separately. R9 spans I2C, SWC and the LED. CT1 to CT4 reach the tabs and CONN1 exposes SCL and SDA. SWC0, SWD0 and RST0 provide debug access.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
