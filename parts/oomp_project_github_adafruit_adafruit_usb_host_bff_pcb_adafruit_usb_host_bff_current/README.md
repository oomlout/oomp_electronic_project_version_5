# Adafruit USB Host BFF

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

OOMP matched **24 of 30 eligible references (80.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C17, C18, C24 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6, C7 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C19, C20 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1, FB2 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7`](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5, R6, R7 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| PTC1 | 500mA | 0805-NO | No supported OOMP component family could be inferred. |
| U1 | MAX3421E | PQFP32_5X5MM | No supported OOMP component family could be inferred. |
| X3 | MicroUSB | SHOU_MICROXNJ073 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz/12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |
| Z3 | PGB1010402 | CT_CN0402 | No supported OOMP component family could be inferred. |
| Z4 | PGB1010402 | CT_CN0402 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Host-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_host](../../navigation/board_pattern/interface/usb_host/README.md) / [example_0003](../board_pattern_interface_usb_host/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit USB Host BFF modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0764/README.md) · [SPI](../interface_digital_spi/example/example_0334/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0688/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0278/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal network](#circuit-1) | [Load switch](#circuit-2) | [USB](#circuit-3) | [Activity](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Usb host](#circuit-8) | [Data only header](#circuit-9) | [Header](#circuit-10) | [USB](#circuit-11) | [3.3V rail bypass](#circuit-12) | [5.0V rail bypass](#circuit-13) | [+5V rail bypass](#circuit-14) | [Ferrite](#circuit-15) | [Reset bias](#circuit-16) | [Fuse](#circuit-17)

<a name="circuit-1"></a>
### Crystal network · Y1 · 12MHz/12pF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0008](../functional_block_clock_crystal_network/example/example_0008/README.md) | Y1 12MHz/12pF (unmatched) · [C19 22 pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C20 22 pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-2"></a>
### Load switch · Q1 · DMG3415UFY

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Load switch · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0012](../functional_block_power_supply_load_switch/example/example_0012/README.md) | [Q1 DMG3415UFY](https://oom.lt/electronic_transistor_x2_dfn2015_3_mosfet_p_channel_enhancement_mode_16_volt_diodes_incorporated_dmg3415ufy4q_7) · [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · SJ1 SOLDERJUMPER (unmatched) · SJ2 SOLDERJUMPER (unmatched) |

<a name="circuit-3"></a>
### USB · Z3 · PGB1010402

| Circuit and taxonomy | Components |
|---|---|
| [B3 · USB · Z3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [usb](../../navigation/functional_block/protection/usb/README.md) / [example_0001](../functional_block_protection_usb/example/example_0001/README.md) | Z3 PGB1010402 (unmatched) · Z4 PGB1010402 (unmatched) · [FB2 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) |

<a name="circuit-4"></a>
### Activity · PWR0 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0271](../functional_block_indicator_activity/example/example_0271/README.md) | [PWR0 Green](https://oom.lt/electronic_led_0603_green) · [R5 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Capacitor · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0435](../functional_block_analog_capacitor/example/example_0435/README.md) | [C17 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B6 · Capacitor · C24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0436](../functional_block_analog_capacitor/example/example_0436/README.md) | [C24 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-6"></a>
### Rail bias · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0551](../functional_block_analog_rail_bias/example/example_0551/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-7"></a>
### Resistor · 2 × 22 ohm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0284](../functional_block_analog_resistor/example/example_0284/README.md) | [R1 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) |
| [B9 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0285](../functional_block_analog_resistor/example/example_0285/README.md) | [R3 22 ohm](https://oom.lt/electronic_resistor_0402_22_ohm) |

<a name="circuit-8"></a>
### Usb host · U1 · MAX3421E

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Usb host · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_host](../../navigation/functional_block/communication/usb_host/README.md) / [max3421e](../../navigation/functional_block/communication/usb_host/max3421e/README.md) / [example_0001](../functional_block_communication_usb_host_max3421e/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 1.54 mm) | U1 MAX3421E (unmatched) |
| [B16 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Data only header · JP2 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0963](../functional_block_connector_header/example/example_0963/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-10"></a>
### Header · 2 × HEADER-1X7_CASTEL

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0964](../functional_block_connector_header/example/example_0964/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · Header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1084](../functional_block_connector_header/example/example_1084/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-11"></a>
### USB · X3 · MicroUSB

| Circuit and taxonomy | Components |
|---|---|
| [B14 · USB · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0134](../functional_block_connector_usb/example/example_0134/README.md) | X3 MicroUSB (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · C18 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 3.3V rail bypass · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0674](../functional_block_power_supply_bypass/example/example_0674/README.md) | [C18 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-13"></a>
### 5.0V rail bypass · 2 × 22uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 5.0V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0675](../functional_block_power_supply_bypass/example/example_0675/README.md) | [C4 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B19 · 5.0V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0675](../functional_block_power_supply_bypass/example/example_0675/README.md) | [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-14"></a>
### +5V rail bypass · C6 · 22uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · +5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0676](../functional_block_power_supply_bypass/example/example_0676/README.md) | [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-15"></a>
### Ferrite · FB1 · Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0088](../functional_block_power_supply_ferrite/example/example_0088/README.md) | [FB1 Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) |

<a name="circuit-16"></a>
### Reset bias · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Reset bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0061](../functional_block_programming_reset_bias/example/example_0061/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-17"></a>
### Fuse · PTC1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Fuse · PTC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [fuse](../../navigation/functional_block/protection/fuse/README.md) / [example_0012](../functional_block_protection_fuse/example/example_0012/README.md) | PTC1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 uses CS and IRQ. R1 and R3 are USB series elements. Z3 and Z4 return via FB2 on a separate net from reset. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 130 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
- FB2 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
- Q2 — SC70 footprint conflicts with SOT-23 BSS138 match
<!-- catalogue-blocks:end -->
