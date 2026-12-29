# Adafruit USB Host FeatherWing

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

OOMP matched **25 of 37 eligible references (67.6%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C17, C18, C24 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6, C7 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C19, C20 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr`](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R7 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_732000_ohm`](https://oom.lt/electronic_resistor_0603_732000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| L1 | 1uH | INDUCTOR_5045_SMALLTABS | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| PTC1 | 500mA | 0805-NO | No supported OOMP component family could be inferred. |
| U1 | MAX3421E | PQFP32_5X5MM | No supported OOMP component family could be inferred. |
| X2 | USB Type A | USB_HOST-SMT | No supported OOMP component family could be inferred. |
| Y1 | 12MHz/12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |
| Z3 | PGB1010603 | CT_CN0603 | No supported OOMP component family could be inferred. |
| Z4 | PGB1010603 | CT_CN0603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Host-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_host](../../navigation/board_pattern/interface/usb_host/README.md) / [example_0002](../board_pattern_interface_usb_host/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit USB Host Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1004/README.md) · [SPI](../interface_digital_spi/example/example_0441/README.md) · [UART](../interface_digital_uart/example/example_0518/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0042/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0571/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0899/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0620/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0807/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0319/README.md) |

[Usb host](#circuit-1) | [Crystal](#circuit-2) | [Switching converter](#circuit-3) | [Diode or](#circuit-4) | [Filter](#circuit-5) | [Indicator](#circuit-6) | [GPIO header](#circuit-7) | [GPIO header](#circuit-8) | [Power and data header](#circuit-9) | [USB](#circuit-10) | [Ferrite](#circuit-11) | [Reset](#circuit-12) | [Transient suppression](#circuit-13)

<a name="circuit-1"></a>
### Usb host · U1 · MAX3421E

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Usb host · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_host](../../navigation/functional_block/communication/usb_host/README.md) / [max3421e](../../navigation/functional_block/communication/usb_host/max3421e/README.md) / [example_0002](../functional_block_communication_usb_host_max3421e/example/example_0002/README.md)<br>↳ Local bypass · C18 0.1uF · 3.3V to GND<br>↳ Local bypass · C2 0.1uF · 3.3V to GND<br>↳ Local bypass · C3 0.1uF · 3.3V to GND | U1 MAX3421E (unmatched) · [R1 22 ohm](https://oom.lt/electronic_resistor_0603_22_ohm) · [R3 22 ohm](https://oom.lt/electronic_resistor_0603_22_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C24 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Crystal · Y1 · 12MHz/12pF

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0066](../functional_block_clock_crystal/example/example_0066/README.md) | Y1 12MHz/12pF (unmatched) · [C19 22 pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C20 22 pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-3"></a>
### Switching converter · IC1 · TPS61023

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switching converter · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps61023](../../navigation/functional_block/power_supply/switching_converter/boost/tps61023/README.md) / [example_0005](../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0005/README.md)<br>↳ Input bypass · C1 10uF · VIN to GND<br>↳ Input bypass · C5 0.1uF · VIN to GND<br>↳ Input bypass · C6 22uF · VIN to GND<br>↳ Output bypass · C4 22uF · 5.0V to GND<br>↳ Output bypass · C7 22uF · 5.0V to GND | [IC1 TPS61023](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_563_texas_instruments_tps61023drlr) · L1 1uH (unmatched) · [R4 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R6 732K](https://oom.lt/electronic_resistor_0603_732000_ohm) · [R7 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-4"></a>
### Diode or · D1 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode or · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0025](../functional_block_power_supply_diode_or/example/example_0025/README.md) | D1 MBR120 (unmatched) · D2 MBR120 (unmatched) |

<a name="circuit-5"></a>
### Filter · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Filter · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [filter](../../navigation/functional_block/power_supply/filter/README.md) / [example_0007](../functional_block_power_supply_filter/example/example_0007/README.md) | FB1 Ferrite (unmatched) · [C17 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · PTC1 500mA (unmatched) |

<a name="circuit-6"></a>
### Indicator · PWR0 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0134](../functional_block_indicator_status_power/example/example_0134/README.md) | [PWR0 Green](https://oom.lt/electronic_led_0603_green) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### GPIO header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0034](../functional_block_connector_feather/example/example_0034/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING_NODIM (unmatched) |

<a name="circuit-8"></a>
### GPIO header · 2 × 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1253](../functional_block_connector_header/example/example_1253/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B9 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1255](../functional_block_connector_header/example/example_1255/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-9"></a>
### Power and data header · JP4 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1254](../functional_block_connector_header/example/example_1254/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP4 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-10"></a>
### USB · X2 · USB Type A

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0166](../functional_block_connector_usb/example/example_0166/README.md) | X2 USB Type A (unmatched) |

<a name="circuit-11"></a>
### Ferrite · FB2 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0113](../functional_block_power_supply_ferrite/example/example_0113/README.md) | FB2 Ferrite (unmatched) |

<a name="circuit-12"></a>
### Reset · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Reset · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0096](../functional_block_programming_reset/example/example_0096/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-13"></a>
### Transient suppression · 2 × PGB1010603

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Transient suppression · Z3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0007](../functional_block_protection_transient_suppression/example/example_0007/README.md) | Z3 PGB1010603 (unmatched) |
| [B15 · Transient suppression · Z4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0008](../functional_block_protection_transient_suppression/example/example_0008/README.md) | Z4 PGB1010603 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Keep RESET separate from the Z3/Z4 return via FB2. The converted schematic merged these nets. MAX3421E CS and IRQ use Feather GPIO10 and GPIO9. Both bead ratings are unknown. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 162 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B7) | Feather host | Route SCK, MOSI, MISO, IRQ, CS and reset to U1. VBAT/VBUS feed VIN via diodes. RX/TX, SDA/SCL and GPIO continue to JP1/2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Feather control row | Reach host SDA/SCL, EN, VBAT, VBUS and GPIO including CS and IRQ to U1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Feather data row | Host SCK, MOSI and MISO reach U1. RX, TX and A-F pass to MS1. G maps to its NC contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | USB host controls | CS, GPX and IRQ reach U1. 5V_EN controls the boost and can link to GPOUT0 through SJ1. |
<!-- catalogue-blocks:end -->
