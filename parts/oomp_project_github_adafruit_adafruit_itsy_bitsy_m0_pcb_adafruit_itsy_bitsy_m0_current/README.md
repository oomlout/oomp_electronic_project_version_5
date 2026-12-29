# Adafruit ItsyBitsy M0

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

OOMP matched **17 of 23 eligible references (73.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C7, C14 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$4 | 1 | [`electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_48_microchip_atsamd21g18a_mf`](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_48_microchip_atsamd21g18a_mf) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| X3 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123FL | Component family was inferred, but package size was not. |
| D2 | MBR120 | SOD-123FL | Component family was inferred, but package size was not. |
| IC1 | 74HCT1G125 | SOT23-5 | Check HCT versus AHC input thresholds |
| L2 | AP102-2020 | APA102_2020 | No supported OOMP component family could be inferred. |
| U1 | flash | USON8 | No supported OOMP component family could be inferred. |
| X1 | CON_JST_PH_2PIN | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-ItsyBitsy-M0-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_m0_pcb_adafruit_itsy_bitsy_m0_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [samd](../../navigation/board_pattern/mcu/samd/README.md) / [example_0027](../board_pattern_mcu_samd/example/example_0027/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Itsy Bitsy M0 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0978/README.md) · [SPI](../interface_digital_spi/example/example_0429/README.md) · [USB data](../interface_digital_usb/example/example_0345/README.md) · [SWD](../interface_programming_swd/example/example_0149/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0261/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0553/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0877/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0784/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0311/README.md) |

**Still to verify** · Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Diode or](#circuit-1) | [Flash](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Capacitor](#circuit-6) | [Buffer](#circuit-7) | [Power · JST PH](#circuit-8) | [I²C header](#circuit-9) | [SPI header](#circuit-10) | [SWD header](#circuit-11) | [USB](#circuit-12) | [Addressable LED](#circuit-13) | [+3V3 rail bypass](#circuit-14) | [Enable](#circuit-15) | [Reset](#circuit-16)

<a name="circuit-1"></a>
### Diode or · D1 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0024](../functional_block_power_supply_diode_or/example/example_0024/README.md) | D1 MBR120 (unmatched) · D2 MBR120 (unmatched) |

<a name="circuit-2"></a>
### Flash · U1 · flash

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0033](../functional_block_memory_flash/example/example_0033/README.md)<br>↳ Local bypass · C7 1uF · +3V3 to GND (inferred, 2.76 mm) | U1 flash (unmatched) · [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B15 · Local bypass for U1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0785](../functional_block_power_supply_bypass/example/example_0785/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Activity · L0 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0339](../functional_block_indicator_activity/example/example_0339/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U$4 · ATSAMD21G18

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U$4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21g18](../../navigation/functional_block/controller/microcontroller/atsamd21g18/README.md) / [example_0001](../functional_block_controller_microcontroller_atsamd21g18/example/example_0001/README.md) | [U$4 ATSAMD21G18](https://oom.lt/electronic_ic_microcontroller_arm_cortex_m0_plus_qfn_48_microchip_atsamd21g18a_mf) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0066](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0066/README.md)<br>↳ Input bypass · C6 10µF · VHI to GND | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Capacitor · C14 · 1uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0571](../functional_block_analog_capacitor/example/example_0571/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-7"></a>
### Buffer · IC1 · 74HCT1G125

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Buffer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [example_0010](../functional_block_communication_buffer/example/example_0010/README.md) | [IC1 74HCT1G125](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74hct1g125gv_q100h) (candidate) |

<a name="circuit-8"></a>
### Power · JST PH · X1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0039](../functional_block_connector_battery/example/example_0039/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 CON_JST_PH_2PIN (unmatched) |

<a name="circuit-9"></a>
### I²C header · JP2 · 14 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1226](../functional_block_connector_header/example/example_1226/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-10"></a>
### SPI header · JP4 · 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · SPI header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1224](../functional_block_connector_header/example/example_1224/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP4 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-11"></a>
### SWD header · JP1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · SWD header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1225](../functional_block_connector_header/example/example_1225/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-12"></a>
### USB · X3 · microUSB

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0163](../functional_block_connector_usb/example/example_0163/README.md) | [X3 microUSB](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-13"></a>
### Addressable LED · L2 · AP102-2020

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Addressable LED · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0087](../functional_block_indicator_addressable_led/example/example_0087/README.md) | L2 AP102-2020 (unmatched) |

<a name="circuit-14"></a>
### +3V3 rail bypass · C8 · 10µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · +3V3 rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0784](../functional_block_power_supply_bypass/example/example_0784/README.md) | [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-15"></a>
### Enable · R1 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Enable · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [example_0021](../functional_block_power_supply_enable/example/example_0021/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-16"></a>
### Reset · SW1 · SPST_TACT-KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f501be&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0093](../functional_block_programming_reset/example/example_0093/README.md) | [SW1 SPST_TACT-KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 exposes SWD and EN. JP2 brings out buffered D5_5V. JP4 carries SPI independently of U1 flash. SW1 grounds reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 147 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify IC1 74HCT1G125 against the AHC device before relying on logic compatibility.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | I²C access | Connect a controller to the clock and data pair · Exposes D0, D1, D5_5V, D7, D9, D10, D11 and more · connects to U$4 ATSAMD21G18 / IC1 74HCT1G125 |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | SPI access | Access the synchronous serial bus · Exposes +3V3, A0, A1, A2, A3, A4, A5 and more · connects to U$4 ATSAMD21G18 / SW1 SPST_TACT-KMR2 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | SWD debug | Connect a debugger to clock and data · Exposes D3, D4, EN, SWCLK, SWDIO · connects to U$4 ATSAMD21G18 / R1 100k |
<!-- catalogue-blocks:end -->
