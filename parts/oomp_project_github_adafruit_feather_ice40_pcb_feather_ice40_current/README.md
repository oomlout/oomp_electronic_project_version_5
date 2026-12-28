# feather_ice40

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

OOMP matched **22 of 43 eligible references (51.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C8 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C14, C16, C19, C20 | 5 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C18 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R8, R10 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | Diodes_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | Yellow | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D3 | Red | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | Neopixel_THT | LEDs:LED_WS2812B-PLCC4 | Component family was inferred, but package size was not. |
| J1 | USB_OTG | fci:Mini-USB-B-OshPark | No supported OOMP component family could be inferred. |
| J2 | CONN_01X02 | Connectors_JST:JST_PH_S2B-PH-SM4-TB_02x2.00mm_Angled | Component family was inferred, but package size was not. |
| J3 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J4 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J5 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J6 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J7 | CONN_02X05 | Pin_Headers:Pin_Header_Straight_2x05_Pitch1.27mm_SMD | Component family was inferred, but package size was not. |
| J8 | Conn_01x04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J9 | FeatherBottom | Pin_Headers:Pin_Header_Straight_1x16_Pitch2.54mm | Component family was inferred, but package size was not. |
| J10 | FeatherTop | Pin_Headers:Pin_Header_Straight_1x12_Pitch2.54mm | Component family was inferred, but package size was not. |
| SW1 | SW_SPST | Buttons_Switches_SMD:SW_SPST_KMR2 | No supported OOMP component family could be inferred. |
| U1 | ICE40UP5K-SG48 | Housings_DFN_QFN:QFN-48-1EP_7x7mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U2 | IS25LPXXX | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U3 | SPX3819M5-L-3-3/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | SPX3819M5-L-1-2/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U5 | SAMD21E | Housings_DFN_QFN:QFN-32-1EP_5x5mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U6 | MCP73831 | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Feather-ICE40-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_feather_ice40_pcb_feather_ice40_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0009](../board_pattern_unclassified_pcb_only/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="feather ice40 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0056/README.md) · [SWD](../interface_programming_swd/example/example_0023/README.md) |
| [Form factor](../form_factor/README.md) | [Feather controller](../form_factor_feather_controller/example/example_0008/README.md) |
| [Connector standard](../connector_standard/README.md) | [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0008/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0045/README.md) |

**Still to verify** · Recover provenance-backed library definitions for the missing symbols before export.

[+3V3 rail bypass](#circuit-1) | [+1V2 rail bypass](#circuit-2) | [+5V rail bypass](#circuit-3) | [Capacitor](#circuit-4) | [Diode](#circuit-5) | [Status](#circuit-6) | [USB](#circuit-7) | [GPIO header](#circuit-8) | [SWD header](#circuit-9) | [SPI header](#circuit-10) | [Power and data header](#circuit-11) | [Rail bias](#circuit-12) | [Resistor](#circuit-13) | [I2c pullup](#circuit-14) | [Switch](#circuit-15) | [Programmable logic](#circuit-16) | [Device](#circuit-17) | [Charger](#circuit-18)

<a name="circuit-1"></a>
### +3V3 rail bypass · 2 × 0.1uF · 10uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · +3V3 rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0163](../functional_block_power_supply_bypass/example/example_0163/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · +3V3 rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0165](../functional_block_power_supply_bypass/example/example_0165/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B4 · +3V3 rail bypass · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0167](../functional_block_power_supply_bypass/example/example_0167/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · +3V3 rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0169](../functional_block_power_supply_bypass/example/example_0169/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### +1V2 rail bypass · 2 × 10uF · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · +1V2 rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0166](../functional_block_power_supply_bypass/example/example_0166/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B8 · +1V2 rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0170](../functional_block_power_supply_bypass/example/example_0170/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · +1V2 rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0171](../functional_block_power_supply_bypass/example/example_0171/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B10 · +1V2 rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0164](../functional_block_power_supply_bypass/example/example_0164/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### +5V rail bypass · C19 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · +5V rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0168](../functional_block_power_supply_bypass/example/example_0168/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C20 · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0069](../functional_block_analog_capacitor/example/example_0069/README.md) | [C20 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-5"></a>
### Diode · MBR120 · Yellow + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0064](../functional_block_analog_diode/example/example_0064/README.md) | D1 MBR120 (unmatched) |
| [B12 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0065](../functional_block_analog_diode/example/example_0065/README.md) | D2 Yellow (unmatched) |
| [B13 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0066](../functional_block_analog_diode/example/example_0066/README.md) | D3 Red (unmatched) |

<a name="circuit-6"></a>
### Status · Neopixel_THT · CONN_01X02

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Status · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0124](../functional_block_indicator_status/example/example_0124/README.md) | D4 Neopixel_THT (unmatched) |
| [B17 · Status · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0125](../functional_block_indicator_status/example/example_0125/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [ph](../../navigation/functional_block/connector/data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | J2 CONN_01X02 (unmatched) |

<a name="circuit-7"></a>
### USB · J1 · USB_OTG

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0022](../functional_block_connector_usb/example/example_0022/README.md) | J1 USB_OTG (unmatched) |

<a name="circuit-8"></a>
### GPIO header · J10 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · GPIO header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0195](../functional_block_connector_header/example/example_0195/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J10 FeatherTop (unmatched) |

<a name="circuit-9"></a>
### SWD header · J7 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · SWD header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0196](../functional_block_connector_header/example/example_0196/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/swd/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J7 CONN_02X05 (unmatched) |

<a name="circuit-10"></a>
### SPI header · J8 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · SPI header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0197](../functional_block_connector_header/example/example_0197/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J8 Conn_01x04 (unmatched) |

<a name="circuit-11"></a>
### Power and data header · J9 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power and data header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0198](../functional_block_connector_header/example/example_0198/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J9 FeatherBottom (unmatched) |

<a name="circuit-12"></a>
### Rail bias · 3 × 10k · 2 × 1k + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0113](../functional_block_analog_rail_bias/example/example_0113/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B22 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0114](../functional_block_analog_rail_bias/example/example_0114/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B23 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0115](../functional_block_analog_rail_bias/example/example_0115/README.md) | [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B24 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0116](../functional_block_analog_rail_bias/example/example_0116/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B25 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0117](../functional_block_analog_rail_bias/example/example_0117/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B29 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0118](../functional_block_analog_rail_bias/example/example_0118/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B30 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0119](../functional_block_analog_rail_bias/example/example_0119/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-13"></a>
### Resistor · R5 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0101](../functional_block_analog_resistor/example/example_0101/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-14"></a>
### I2c pullup · 2 × 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B27 · I2c pullup · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [example_0005](../functional_block_communication_i2c_pullup/example/example_0005/README.md) | [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B28 · I2c pullup · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [example_0006](../functional_block_communication_i2c_pullup/example/example_0006/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-15"></a>
### Switch · SW1 · SW_SPST

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0078](../functional_block_input_switch/example/example_0078/README.md) | SW1 SW_SPST (unmatched) |

<a name="circuit-16"></a>
### Programmable logic · U1 · ICE40UP5K-SG48

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Programmable logic · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [programmable_logic](../../navigation/functional_block/controller/programmable_logic/README.md) / [example_0001](../functional_block_controller_programmable_logic/example/example_0001/README.md) | U1 ICE40UP5K-SG48 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-17"></a>
### Device · IS25LPXXX · SPX3819M5-L-3-3/TR + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Device · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0009](../functional_block_unresolved_device/example/example_0009/README.md) | U2 IS25LPXXX (unmatched) |
| [B34 · Device · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0010](../functional_block_unresolved_device/example/example_0010/README.md) | U3 SPX3819M5-L-3-3/TR (unmatched) |
| [B35 · Device · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0011](../functional_block_unresolved_device/example/example_0011/README.md) | U4 SPX3819M5-L-1-2/TR (unmatched) |
| [B36 · Device · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0012](../functional_block_unresolved_device/example/example_0012/README.md) | U5 SAMD21E (unmatched) |

<a name="circuit-18"></a>
### Charger · U6 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Charger · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0006](../functional_block_battery_charger/example/example_0006/README.md) | U6 MCP73831 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The original root has no child links to fpga.sch. Preserve the latter separately. Candidate libraries lack project provenance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 211 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->
