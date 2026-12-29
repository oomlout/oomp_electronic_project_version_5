# Adafruit DPI Kippah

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

OOMP matched **25 of 36 eligible references (69.4%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 58 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C8 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C7 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_diode_schottky_sod_123_onsemi_mbr0540`](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| D3 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss`](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) | AR1100 contact map consistent, probable geometry. Representative family only. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R14 | 3 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R7 | 3 | [`electronic_resistor_0805_12_ohm`](https://oom.lt/electronic_resistor_0805_12_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9, R10, R12 | 5 | [`electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R13 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx`](https://oom.lt/electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| X1 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM3Z24VT1G | SMADIODE | Component family was inferred, but package size was not. |
| FB1 | FERRITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB2 | FERRITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB4 | FERITE | _0805MP | The component value could not be normalized into an OOMP ID. |
| J1 | 40PINFPC4-1734839-0M | 4-1734839-0 | No supported OOMP component family could be inferred. |
| L1 | 6.8uH power L CID 2276 | INDUCTOR_5X5MM_NR5040_NOTHERMALS | No supported OOMP component family could be inferred. |
| R2 | 6Ω | 0805-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 33 | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RPI1 | RASPBERRYPI_BPLUS-SMT+SLOTS | PI_HAT_SMT_SLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| Y1 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-DPI-Kippah-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dpi_kippah_pcb_adafruit_dpi_kippah_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [example_0002](../board_pattern_display/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit DPI Kippah modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0028/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0004/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0022/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0055/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0063/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0040/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0064/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0056/README.md) |

**Still to verify** · U3 FAN5333BSX on FAN5331 device requires confirmation before relying on the backlight circuit.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Resistor network](#circuit-1) | [Activity](#circuit-2) | [Capacitor](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Crystal](#circuit-7) | [Strap](#circuit-8) | [Fpc](#circuit-9) | [GPIO header](#circuit-10) | [USB](#circuit-11) | [Touch](#circuit-12) | [VBUS rail bypass](#circuit-13) | [+24V rail bypass](#circuit-14) | [Ferrite](#circuit-15) | [Inductor](#circuit-16) | [Switching converter](#circuit-17) | [Test contacts](#circuit-18)

<a name="circuit-1"></a>
### Resistor network · 6 × 33

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0021](../functional_block_configuration_resistor_network/example/example_0021/README.md) | [R10 33](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) |
| [B2 · Resistor network · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0022](../functional_block_configuration_resistor_network/example/example_0022/README.md) | R11 33 (unmatched) |
| [B3 · Resistor network · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0023](../functional_block_configuration_resistor_network/example/example_0023/README.md) | [R12 33](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) |
| [B4 · Resistor network · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0024](../functional_block_configuration_resistor_network/example/example_0024/README.md) | [R6 33](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) |
| [B5 · Resistor network · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0025](../functional_block_configuration_resistor_network/example/example_0025/README.md) | [R8 33](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) |
| [B6 · Resistor network · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0026](../functional_block_configuration_resistor_network/example/example_0026/README.md) | [R9 33](https://oom.lt/electronic_resistor_array_4_x_0603_convex_33_ohm_8_pin) |

<a name="circuit-2"></a>
### Activity · LED1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0026](../functional_block_indicator_activity/example/example_0026/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R13 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-3"></a>
### Capacitor · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0045](../functional_block_analog_capacitor/example/example_0045/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-4"></a>
### Diode · 1N4148 · MBR0540 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0045](../functional_block_analog_diode/example/example_0045/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B10 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0046](../functional_block_analog_diode/example/example_0046/README.md) | [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123_onsemi_mbr0540) |
| [B11 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0047](../functional_block_analog_diode/example/example_0047/README.md) | D1 MM3Z24VT1G (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 2 × 20K · 12Ω

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0049](../functional_block_analog_rail_bias/example/example_0049/README.md) | [R7 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) |
| [B13 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0050](../functional_block_analog_rail_bias/example/example_0050/README.md) | [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |
| [B14 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0051](../functional_block_analog_rail_bias/example/example_0051/README.md) | [R5 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 12Ω · 20K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0070](../functional_block_analog_resistor/example/example_0070/README.md) | [R3 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) |
| [B16 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0071](../functional_block_analog_resistor/example/example_0071/README.md) | [R4 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) |
| [B17 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0072](../functional_block_analog_resistor/example/example_0072/README.md) | [R14 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |
| [B18 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0073](../functional_block_analog_resistor/example/example_0073/README.md) | R2 6Ω (unmatched) |

<a name="circuit-7"></a>
### Crystal · Y1 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0009](../functional_block_clock_crystal/example/example_0009/README.md) | Y1 12MHz (unmatched) |

<a name="circuit-8"></a>
### Strap · +100mA · +25mA + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0026](../functional_block_configuration_strap/example/example_0026/README.md) | SJ3 +100mA (unmatched) |
| [B21 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0027](../functional_block_configuration_strap/example/example_0027/README.md) | SJ2 +25mA (unmatched) |
| [B22 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0028](../functional_block_configuration_strap/example/example_0028/README.md) | SJ1 +50mA (unmatched) |

<a name="circuit-9"></a>
### Fpc · J1 · 40PINFPCM4-1734839-0

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Fpc · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [example_0001](../functional_block_connector_fpc/example/example_0001/README.md) | J1 40PINFPCM4-1734839-0 (unmatched) |

<a name="circuit-10"></a>
### GPIO header · RPI1 · 2 × 20 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [example_0001](../functional_block_connector_header_raspberry_pi/example/example_0001/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | RPI1 RASPBERRYPI_BPLUS-SMT+SLOTS (unmatched) |

<a name="circuit-11"></a>
### USB · X1 · MicroUSB

| Circuit and taxonomy | Components |
|---|---|
| [B25 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0013](../functional_block_connector_usb/example/example_0013/README.md) | [X1 MicroUSB](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-12"></a>
### Touch · IC1 · AR1100_SSOP

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [ar1100](../../navigation/functional_block/input/touch/ar1100/README.md) / [example_0001](../functional_block_input_touch_ar1100/example/example_0001/README.md)<br>↳ Local bypass · C5 10uF · VUSB to GND (inferred, 2.16 mm) | [IC1 AR1100_SSOP](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) |
| [B29 · Local bypass for IC1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0072](../functional_block_power_supply_bypass/example/example_0072/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-13"></a>
### VBUS rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · VBUS rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0070](../functional_block_power_supply_bypass/example/example_0070/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B28 · VBUS rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0071](../functional_block_power_supply_bypass/example/example_0071/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-14"></a>
### +24V rail bypass · 2 × 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B31 · +24V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0074](../functional_block_power_supply_bypass/example/example_0074/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B32 · +24V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0075](../functional_block_power_supply_bypass/example/example_0075/README.md) | [C8 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-15"></a>
### Ferrite · 2 × FERRITE · FERITE + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Ferrite · FB4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0003](../functional_block_power_supply_ferrite/example/example_0003/README.md) | FB4 FERITE (unmatched) |
| [B34 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0004](../functional_block_power_supply_ferrite/example/example_0004/README.md) | FB1 FERRITE (unmatched) |
| [B35 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0005](../functional_block_power_supply_ferrite/example/example_0005/README.md) | FB2 FERRITE (unmatched) |
| [B36 · Ferrite · FB3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0006](../functional_block_power_supply_ferrite/example/example_0006/README.md) | FB3 Ferrite (unmatched) |

<a name="circuit-16"></a>
### Inductor · L1 · 6.8uH power L CID 2276

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0004](../functional_block_power_supply_inductor/example/example_0004/README.md) | L1 6.8uH power L CID 2276 (unmatched) |

<a name="circuit-17"></a>
### Switching converter · U3 · FAN5333BSX

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Switching converter · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [example_0002](../functional_block_power_supply_switching_converter/example/example_0002/README.md)<br>↳ Input bypass · C7 10uF · 5.0V to GND (inferred, 3.40 mm) | [U3 FAN5333BSX](https://oom.lt/electronic_ic_driver_boost_led_driver_sot_23_5_onsemi_fan5333bsx) |
| [B30 · Local bypass for U3 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0073](../functional_block_power_supply_bypass/example/example_0073/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-18"></a>
### Test contacts · 13 × TPTP15SQ

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0023](../functional_block_test_contact/example/example_0023/README.md) | TP1 TPTP15SQ (unmatched) |
| [B40 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0024](../functional_block_test_contact/example/example_0024/README.md) | TP10 TPTP15SQ (unmatched) |
| [B41 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0025](../functional_block_test_contact/example/example_0025/README.md) | TP11 TPTP15SQ (unmatched) |
| [B42 · Test contacts · TP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0026](../functional_block_test_contact/example/example_0026/README.md) | TP12 TPTP15SQ (unmatched) |
| [B43 · Test contacts · TP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0027](../functional_block_test_contact/example/example_0027/README.md) | TP13 TPTP15SQ (unmatched) |
| [B44 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0028](../functional_block_test_contact/example/example_0028/README.md) | TP2 TPTP15SQ (unmatched) |
| [B45 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0029](../functional_block_test_contact/example/example_0029/README.md) | TP3 TPTP15SQ (unmatched) |
| [B46 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0030](../functional_block_test_contact/example/example_0030/README.md) | TP4 TPTP15SQ (unmatched) |
| [B47 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0031](../functional_block_test_contact/example/example_0031/README.md) | TP5 TPTP15SQ (unmatched) |
| [B48 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0032](../functional_block_test_contact/example/example_0032/README.md) | TP6 TPTP15SQ (unmatched) |
| [B49 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0033](../functional_block_test_contact/example/example_0033/README.md) | TP7 TPTP15SQ (unmatched) |
| [B50 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0034](../functional_block_test_contact/example/example_0034/README.md) | TP8 TPTP15SQ (unmatched) |
| [B51 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=129b85&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0035](../functional_block_test_contact/example/example_0035/README.md) | TP9 TPTP15SQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 value FAN5333BSX uses FAN5331 device. Check LEDK feedback. IC1 handles touch over separate USB from host RGB lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

51 blocks · 234 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U3 FAN5333BSX on FAN5331 device requires confirmation before relying on the backlight circuit.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B24) | Pi host | R2 to R7, G2 to G7 and B2 to B7 share the display path with CLK, DE, HSYNC and VSYNC. |
<!-- catalogue-blocks:end -->
