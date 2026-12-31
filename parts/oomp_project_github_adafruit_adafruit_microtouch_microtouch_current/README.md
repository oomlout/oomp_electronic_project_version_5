# PCB/microtouch

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 38 eligible references (63.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 42 footprints. The last render placed 23 component models. Check model coverage for C4, U$1, ISP0, X2, U1, X1, LIPO0, LED1, Q1, ACCELEROMERTER0, JP1, U2, RESET/BOOT0, LDO0, U$2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_18_pico_farad`](https://oom.lt/electronic_capacitor_0805_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C5, C6, C8 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R8, R9, R10, R11 | 6 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R14, R15, R16 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R12, R13 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R17 | 1 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ACCELEROMERTER0 | MMA7455 | LGA | No supported OOMP component family could be inferred. |
| C4 | 10uF | A_3216-18R | The exact normalized component is not present in the OOMP parts directory. |
| ISP0 | ISP | MA03-2 | No supported OOMP component family could be inferred. |
| JP1 | BATT | JSTPH2 | No supported OOMP component family could be inferred. |
| LDO0 | LP298XS | SOT23-5L | No supported OOMP component family could be inferred. |
| LIPO0 | MCP73811/2 | SOT23-5L | No supported OOMP component family could be inferred. |
| Q1 | PN2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| RESET/BOOT0 | EVQQ2 | EVQ-Q2 | open contact |
| U1 | MICROSD | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | KSSMINISWITCH | KSSMINI | No supported OOMP component family could be inferred. |
| U$1 | ATMEGA32U4 | TQFP44 | No supported OOMP component family could be inferred. |
| U$2 | LCD37 | LCD371MM | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| X2 | 16Mhz | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **118 DRC violations** (63 errors and 55 warnings) and **31 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Microtouch)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_microtouch_microtouch_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [touchscreen](../../navigation/board_pattern/controller/touchscreen/README.md) / [example_0001](../board_pattern_controller_touchscreen/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Microtouch modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0403/README.md) · [In-system programming](../interface_programming_isp/example/example_0036/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0036/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0762/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0844/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0330/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

[Charger](#circuit-1) | [Crystal](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Panel](#circuit-5) | [Linear regulator](#circuit-6) | [Motion sensor](#circuit-7) | [Capacitor](#circuit-8) | [Rail bias](#circuit-9) | [Resistor](#circuit-10) | [Transistor](#circuit-11) | [Data only · JST PH](#circuit-12) | [ISP header](#circuit-13) | [USB](#circuit-14) | [Switch](#circuit-15) | [Removable](#circuit-16) | [5V rail bypass](#circuit-17) | [Reset bias](#circuit-18)

<a name="circuit-1"></a>
### Charger · LIPO0 · MCP73811/2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · LIPO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0023](../functional_block_battery_charger/example/example_0023/README.md) | LIPO0 MCP73811/2 (unmatched) · [R17 4.7K](https://oom.lt/electronic_resistor_0805_4700_ohm) |

<a name="circuit-2"></a>
### Crystal · X2 · 16Mhz

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0059](../functional_block_clock_crystal/example/example_0059/README.md) | X2 16Mhz (unmatched) · [C1 18pf](https://oom.lt/electronic_capacitor_0805_18_pico_farad) · [C2 18pf](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |

<a name="circuit-3"></a>
### Activity · LED1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0317](../functional_block_indicator_activity/example/example_0317/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R5 1k](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U$1 · ATMEGA32U4

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [example_0009](../functional_block_controller_microcontroller_atmega32u4/example/example_0009/README.md) | U$1 ATMEGA32U4 (unmatched) |

<a name="circuit-5"></a>
### Panel · U$2 · LCD37

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Panel · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0046](../functional_block_display_panel/example/example_0046/README.md) | U$2 LCD37 (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · LDO0 · LP298XS

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · LDO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lp298](../../navigation/functional_block/power_supply/linear_regulator/lp298/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_lp298/example/example_0003/README.md) | LDO0 LP298XS (unmatched) · C4 10uF (unmatched) · [C3 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-7"></a>
### Motion sensor · ACCELEROMERTER0 · MMA7455

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Motion sensor · ACCELEROMERTER0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [mma7455](../../navigation/functional_block/sensor/motion/mma7455/README.md) / [example_0001](../functional_block_sensor_motion_mma7455/example/example_0001/README.md) | ACCELEROMERTER0 MMA7455 (unmatched) · [C5 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-8"></a>
### Capacitor · C8 · 1uf

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0536](../functional_block_analog_capacitor/example/example_0536/README.md) | [C8 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-9"></a>
### Rail bias · 4 × 10k · 100K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0647](../functional_block_analog_rail_bias/example/example_0647/README.md) | [R13 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B10 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0648](../functional_block_analog_rail_bias/example/example_0648/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B11 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0649](../functional_block_analog_rail_bias/example/example_0649/README.md) | [R14 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B12 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0650](../functional_block_analog_rail_bias/example/example_0650/README.md) | [R16 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B13 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0651](../functional_block_analog_rail_bias/example/example_0651/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B14 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0652](../functional_block_analog_rail_bias/example/example_0652/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-10"></a>
### Resistor · 6 × 22 · 100K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0316](../functional_block_analog_resistor/example/example_0316/README.md) | [R12 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B16 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0317](../functional_block_analog_resistor/example/example_0317/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B17 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0318](../functional_block_analog_resistor/example/example_0318/README.md) | [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B18 · Resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0319](../functional_block_analog_resistor/example/example_0319/README.md) | [R10 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B19 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0320](../functional_block_analog_resistor/example/example_0320/README.md) | [R11 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B20 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0321](../functional_block_analog_resistor/example/example_0321/README.md) | [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B21 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0322](../functional_block_analog_resistor/example/example_0322/README.md) | [R8 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B22 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0323](../functional_block_analog_resistor/example/example_0323/README.md) | [R9 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

<a name="circuit-11"></a>
### Transistor · Q1 · PN2222

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0078](../functional_block_analog_transistor/example/example_0078/README.md) | Q1 PN2222 (unmatched) |

<a name="circuit-12"></a>
### Data only · JST PH · JP1 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Data only · JST PH · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0073](../functional_block_connector_contact/example/example_0073/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [ph](../../navigation/functional_block/connector/data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | JP1 BATT (unmatched) |

<a name="circuit-13"></a>
### ISP header · ISP0 · 3 × 2 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · ISP header · ISP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0001](../functional_block_connector_header_isp/example/example_0001/README.md)<br>ISP0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [triple_row](../../navigation/functional_block/connector/isp/header/2_54_mm/triple_row/README.md) | ISP0 ISP (unmatched) |

<a name="circuit-14"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B26 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0157](../functional_block_connector_usb/example/example_0157/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-15"></a>
### Switch · EVQQ2 · KSSMINISWITCH

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Switch · RESET/BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0388](../functional_block_input_switch/example/example_0388/README.md) | [RESET/BOOT0 EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) (candidate) |
| [B28 · Switch · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0389](../functional_block_input_switch/example/example_0389/README.md) | U2 KSSMINISWITCH (unmatched) |

<a name="circuit-16"></a>
### Removable · U1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Removable · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0052](../functional_block_memory_removable/example/example_0052/README.md) | U1 MICROSD (unmatched) |

<a name="circuit-17"></a>
### 5V rail bypass · C6 · 1uf

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · 5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0753](../functional_block_power_supply_bypass/example/example_0753/README.md) | [C6 1uf](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-18"></a>
### Reset bias · R15 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Reset bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea755f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0071](../functional_block_programming_reset_bias/example/example_0071/README.md) | [R15 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. Converted USB, display, accelerometer and card paths are visible. Verify original pin and jumper assignments.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 191 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ISP0](oomp_normalized/presentation/functional_blocks.html#B25) | AVR programming | MISO, MOSI, SCLK and RESET accompany VCC and ground in the converted netlist. |
<!-- catalogue-blocks:end -->
