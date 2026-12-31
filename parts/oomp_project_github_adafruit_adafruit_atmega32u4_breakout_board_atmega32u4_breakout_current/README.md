# atmega32u4bb

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 22 eligible references (72.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 32 footprints. The last render placed 13 component models. Check model coverage for PWR0, L1, IC1, CN1, ISP6, BOOT0, X3, C5, L0.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BOOT0 | 1 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, minimum met geometry. Representative family only. | unmatched |
| C1, C4, C6, C7 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_18_pico_farad`](https://oom.lt/electronic_capacitor_0805_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_15_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 10uF | A_3216-18R | The exact normalized component is not present in the OOMP parts directory. |
| CN1 | MiniB USB | USB-MINIB | Component family was inferred, but package size was not. |
| IC1 | ATMEGA32U4-AU | TQFP44 | No supported OOMP component family could be inferred. |
| ISP6 | PINHD-2X3THM | ISP6 | No supported OOMP component family could be inferred. |
| L1 | 500mA | R1206 | No supported OOMP component family could be inferred. |
| X3 | 16MHz | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **144 DRC violations** (113 errors and 31 warnings) and **28 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Atmega32u4_Breakout_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_atmega32u4_breakout_board_atmega32u4_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0025](../board_pattern_mcu_avr/example/example_0025/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ATmega32u4 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0167/README.md) · [In-system programming](../interface_programming_isp/example/example_0013/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0013/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0334/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Indicator](#circuit-1) | [Activity](#circuit-2) | [Microcontroller](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Crystal](#circuit-6) | [Load capacitor](#circuit-7) | [Strap](#circuit-8) | [GPIO header](#circuit-9) | [ISP header](#circuit-10) | [USB](#circuit-11) | [Switch](#circuit-12) | [+3V3 rail bypass](#circuit-13) | [+5V rail bypass](#circuit-14) | [Inductor](#circuit-15)

<a name="circuit-1"></a>
### Indicator · PWR0 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0044](../functional_block_indicator_status_power/example/example_0044/README.md) | [PWR0 GREEN](https://oom.lt/electronic_led_0805_green) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### Activity · L0 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · L0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0134](../functional_block_indicator_activity/example/example_0134/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Microcontroller · IC1 · ATMEGA32U4-AU

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [example_0003](../functional_block_controller_microcontroller_atmega32u4/example/example_0003/README.md)<br>↳ Local bypass · C6 0.1uF · VCC to GND (inferred, 2.47 mm)<br>↳ Local bypass · C7 0.1uF · VCC to GND (inferred, 2.15 mm) | IC1 ATMEGA32U4-AU (unmatched) |
| [B19 · Local bypass for IC1 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0405](../functional_block_power_supply_bypass/example/example_0405/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B20 · Local bypass for IC1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0406](../functional_block_power_supply_bypass/example/example_0406/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-4"></a>
### Rail bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0263](../functional_block_analog_rail_bias/example/example_0263/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### Resistor · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0156](../functional_block_analog_resistor/example/example_0156/README.md) | [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B6 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0157](../functional_block_analog_resistor/example/example_0157/README.md) | [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

<a name="circuit-6"></a>
### Crystal · X3 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Crystal · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0027](../functional_block_clock_crystal/example/example_0027/README.md) | X3 16MHz (unmatched) |

<a name="circuit-7"></a>
### Load capacitor · 2 × 18pF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Load capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [example_0008](../functional_block_clock_load_capacitor/example/example_0008/README.md) | [C2 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |
| [B9 · Load capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [example_0009](../functional_block_clock_load_capacitor/example/example_0009/README.md) | [C3 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |

<a name="circuit-8"></a>
### Strap · HWB · VCC

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0139](../functional_block_configuration_strap/example/example_0139/README.md) | SJ1 HWB (unmatched) |
| [B11 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0140](../functional_block_configuration_strap/example/example_0140/README.md) | SJ2 VCC (unmatched) |

<a name="circuit-9"></a>
### GPIO header · 2 × 15 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0465](../functional_block_connector_header/example/example_0465/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 Breakout 1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |
| [B13 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0466](../functional_block_connector_header/example/example_0466/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 Breakout 2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_15_pin) |

<a name="circuit-10"></a>
### ISP header · ISP6 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · ISP header · ISP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0467](../functional_block_connector_header/example/example_0467/README.md)<br>ISP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | ISP6 PINHD-2X3THM (unmatched) |

<a name="circuit-11"></a>
### USB · CN1 · MiniB USB

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0064](../functional_block_connector_usb/example/example_0064/README.md) | CN1 MiniB USB (unmatched) |

<a name="circuit-12"></a>
### Switch · BOOT0 · EVQQ2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch · BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0156](../functional_block_input_switch/example/example_0156/README.md) | [BOOT0 EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) |

<a name="circuit-13"></a>
### +3V3 rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · +3V3 rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0403](../functional_block_power_supply_bypass/example/example_0403/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-14"></a>
### +5V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · +5V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0404](../functional_block_power_supply_bypass/example/example_0404/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B21 · +5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0407](../functional_block_power_supply_bypass/example/example_0407/README.md) | C5 10uF (unmatched) |

<a name="circuit-15"></a>
### Inductor · L1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aeb51&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0012](../functional_block_power_supply_inductor/example/example_0012/README.md) | L1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary originals. Converted nets show SJ1 linking HWB to ground and SJ2 linking +5V to VCC. Cut states unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 125 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Port and SPI | IC1 shares MISO, MOSI and SCK with ISP6. PB0, PD0 to PD7 and PE6 are exposed. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | Port and reference | AREF and PF inputs reach IC1 alongside PB4 to PB7, PC6, PC7 and +5V. |
| [ISP6](oomp_normalized/presentation/functional_blocks.html#B14) | AVR programming | MISO, MOSI, SCK and RST reach IC1 with VCC and ground. |
<!-- catalogue-blocks:end -->
