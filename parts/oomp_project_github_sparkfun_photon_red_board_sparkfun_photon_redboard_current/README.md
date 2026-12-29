# Hardware/sparkfun-photon-redboard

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

OOMP matched **25 of 33 eligible references (75.8%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C2, C4, C6, C8, C9, C12 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C7, C10, C11 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10 | 2 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | USB | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| JP2 | POWER | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP5 | ARDUINO_R3_NOISPLOCKING | ARDUINO_R3_NOISP_LOCKING | No supported OOMP component family could be inferred. |
| LED3 | RGB LED | PLCC-6-LED | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | MODE | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | WM-N-BM-14 | WM-N-BM-14 | No supported OOMP component family could be inferred. |
| U2 | V_REG_LM1117SOT223 | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_RedBoard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [example_0024](../board_pattern_mcu/example/example_0024/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="sparkfun photon redboard modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1020/README.md) · [SPI](../interface_digital_spi/example/example_0447/README.md) · [UART](../interface_digital_uart/example/example_0530/README.md) · [USB data](../interface_digital_usb/example/example_0363/README.md) · [JTAG](../interface_programming_jtag/example/example_0015/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0826/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0923/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0821/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0369/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0325/README.md) |

[Reset](#circuit-1) | [Linear regulator](#circuit-2) | [Rgb led](#circuit-3) | [Activity](#circuit-4) | [Indicator](#circuit-5) | [Module](#circuit-6) | [Diode](#circuit-7) | [USB](#circuit-8) | [Arduino shield](#circuit-9) | [GPIO header](#circuit-10) | [Power header](#circuit-11) | [Power](#circuit-12) | [USB](#circuit-13) | [3.3V rail bypass](#circuit-14) | [VBAT rail bypass](#circuit-15) | [VIN rail bypass](#circuit-16) | [Boot](#circuit-17) | [Debug port](#circuit-18) | [Test contacts](#circuit-19)

<a name="circuit-1"></a>
### Reset · S1 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0226](../functional_block_programming_reset/example/example_0226/README.md) | S1 RESET (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Linear regulator · U2 · V_REG_LM1117SOT223

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm1117](../../navigation/functional_block/power_supply/linear_regulator/lm1117/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_lm1117/example/example_0005/README.md) | U2 V_REG_LM1117SOT223 (unmatched) · [R7 240](https://oom.lt/electronic_resistor_0603_240_ohm) · [R4 390](https://oom.lt/electronic_resistor_0603_390_ohm) |

<a name="circuit-3"></a>
### Rgb led · LED3 · RGB LED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rgb led · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0013](../functional_block_indicator_rgb_led/example/example_0013/README.md) | LED3 RGB LED (unmatched) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R10 300](https://oom.lt/electronic_resistor_0603_300_ohm) |

<a name="circuit-4"></a>
### Activity · LED2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0989](../functional_block_indicator_activity/example/example_0989/README.md) | [LED2 BLUE](https://oom.lt/electronic_led_1206_blue) · [R5 300](https://oom.lt/electronic_resistor_0603_300_ohm) · SJ2 D7-LED (unmatched) |

<a name="circuit-5"></a>
### Indicator · LED1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0370](../functional_block_indicator_status_power/example/example_0370/README.md) | [LED1 RED](https://oom.lt/electronic_led_1206_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ1 PWR-LED (unmatched) |

<a name="circuit-6"></a>
### Module · U1 · WM-N-BM-14

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Module · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [wm_n_bm_14](../../navigation/functional_block/controller/module/wm_n_bm_14/README.md) / [example_0001](../functional_block_controller_module_wm_n_bm_14/example/example_0001/README.md) | U1 WM-N-BM-14 (unmatched) |

<a name="circuit-7"></a>
### Diode · D1 · MBRA140

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0611](../functional_block_analog_diode/example/example_0611/README.md) | [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) |

<a name="circuit-8"></a>
### USB · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B8 · USB · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0035](../functional_block_communication_usb_series_resistor/example/example_0035/README.md) | [R1 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B9 · USB · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0036](../functional_block_communication_usb_series_resistor/example/example_0036/README.md) | [R2 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-9"></a>
### Arduino shield · JP5 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Arduino shield · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0453](../functional_block_connector_contact/example/example_0453/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | JP5 ARDUINO_R3_NOISPLOCKING (unmatched) |

<a name="circuit-10"></a>
### GPIO header · JP3 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3035](../functional_block_connector_header/example/example_3035/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP3 DNP (unmatched) |

<a name="circuit-11"></a>
### Power header · JP4 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3036](../functional_block_connector_header/example/example_3036/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP4 DNP (unmatched) |

<a name="circuit-12"></a>
### Power · JP2 · POWER

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Power · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0037](../functional_block_connector_power/example/example_0037/README.md) | JP2 POWER (unmatched) |

<a name="circuit-13"></a>
### USB · JP1 · USB

| Circuit and taxonomy | Components |
|---|---|
| [B14 · USB · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0392](../functional_block_connector_usb/example/example_0392/README.md) | JP1 USB (unmatched) |

<a name="circuit-14"></a>
### 3.3V rail bypass · 4 × 0.1uF · 3 × 10uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 3.3V rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B19 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B21 · 3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1459](../functional_block_power_supply_bypass/example/example_1459/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B22 · 3.3V rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1459](../functional_block_power_supply_bypass/example/example_1459/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B24 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1459](../functional_block_power_supply_bypass/example/example_1459/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B25 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1461](../functional_block_power_supply_bypass/example/example_1461/README.md) | [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-15"></a>
### VBAT rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · VBAT rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1457](../functional_block_power_supply_bypass/example/example_1457/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B23 · VBAT rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1460](../functional_block_power_supply_bypass/example/example_1460/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-16"></a>
### VIN rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · VIN rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1458](../functional_block_power_supply_bypass/example/example_1458/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-17"></a>
### Boot · S2 · MODE

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Boot · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0028](../functional_block_programming_boot/example/example_0028/README.md) | S2 MODE (unmatched) |

<a name="circuit-18"></a>
### Debug port · JP6 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Debug port · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0062](../functional_block_programming_debug_port/example/example_0062/README.md) | JP6 DNP (unmatched) |

<a name="circuit-19"></a>
### Test contacts · 10 × TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1229](../functional_block_test_contact/example/example_1229/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B29 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1230](../functional_block_test_contact/example/example_1230/README.md) | TP10 TEST-POINTTP_15TH_THRU (unmatched) |
| [B30 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1231](../functional_block_test_contact/example/example_1231/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B31 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1232](../functional_block_test_contact/example/example_1232/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
| [B32 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1233](../functional_block_test_contact/example/example_1233/README.md) | TP4 TEST-POINTTP_15TH_THRU (unmatched) |
| [B33 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1234](../functional_block_test_contact/example/example_1234/README.md) | TP5 TEST-POINTTP_15TH_THRU (unmatched) |
| [B34 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1235](../functional_block_test_contact/example/example_1235/README.md) | TP6 TEST-POINTTP_15TH_THRU (unmatched) |
| [B35 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1236](../functional_block_test_contact/example/example_1236/README.md) | TP7 TEST-POINTTP_15TH_THRU (unmatched) |
| [B36 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1237](../functional_block_test_contact/example/example_1237/README.md) | TP8 TEST-POINTTP_15TH_THRU (unmatched) |
| [B37 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1238](../functional_block_test_contact/example/example_1238/README.md) | TP9 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP5 carries SPI on A3 to A5 and I2C on D0/D1. JP6 repeats JTAG and reset. JP3 takes spare pins. The wireless JTAG test contacts are separate. S2 grounds MODE.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 221 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Spare module pins | SPARE1 through SPARE6 repeat the six corresponding U1 contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Battery access | Access the battery connections · Exposes GND, VBAT |
<!-- catalogue-blocks:end -->
