# feather_five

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

OOMP matched **28 of 50 eligible references (56.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_12_pico_farad`](https://oom.lt/electronic_capacitor_0603_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C14, C16, C19, C20 | 5 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C8, C9, C10, C11, C12, C13 | 9 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R11 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R8, R10 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | Diodes_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | Yellow | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D3 | Red | Diodes_SMD:D_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D4 | D_Small | Diodes_SMD:D_SOT-23_ANK | Component family was inferred, but package size was not. |
| J1 | USB_OTG | fci:Mini-USB-B-OshPark | No supported OOMP component family could be inferred. |
| J2 | CONN_01X02 | Connectors_JST:JST_PH_S2B-PH-SM4-TB_02x2.00mm_Angled | Component family was inferred, but package size was not. |
| J3 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J4 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J5 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J6 | CONN_01X01 | Mounting_Holes:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J7 | CONN_02X05 | Pin_Headers:Pin_Header_Straight_2x05_Pitch1.27mm_SMD | Component family was inferred, but package size was not. |
| J8 | CONN_02X05 | Pin_Headers:Pin_Header_Straight_2x05_Pitch1.27mm_SMD | Component family was inferred, but package size was not. |
| J9 | FeatherBottom | Pin_Headers:Pin_Header_Straight_1x16_Pitch2.54mm | Component family was inferred, but package size was not. |
| J10 | FeatherTop | Pin_Headers:Pin_Header_Straight_1x12_Pitch2.54mm | Component family was inferred, but package size was not. |
| SW1 | SW_Push | Buttons_Switches_SMD:SW_SPST_KMR2 | No supported OOMP component family could be inferred. |
| U1 | E310-G000 | Housings_DFN_QFN:QFN-48-1EP_7x7mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U2 | IS25LPXXX | flash:SOIC-8 | No supported OOMP component family could be inferred. |
| U3 | SPX3819M5-L-3-3/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | SPX3819M5-L-1-8/TR | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U5 | SAMD21E | Housings_DFN_QFN:QFN-32-1EP_5x5mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U6 | MCP73831 | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| Y1 | Crystal_GND24_Small | Crystals:Crystal_SMD_TXC_7M-4pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Feather-RISC-V-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0002](../board_pattern_unclassified_pcb_only/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="feather five modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0007/README.md) · [JTAG](../interface_programming_jtag/example/example_0001/README.md) · [SWD](../interface_programming_swd/example/example_0004/README.md) |
| [Connector standard](../connector_standard/README.md) | [Cortex debug](../connector_standard_programming_cortex_debug/example/example_0001/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0005/README.md) |

**Still to verify** · Recover provenance-backed library definitions for the missing symbols before export.

[+1V8 rail bypass](#circuit-1) | [+3V3 rail bypass](#circuit-2) | [+5V rail bypass](#circuit-3) | [Capacitor](#circuit-4) | [Diode](#circuit-5) | [USB](#circuit-6) | [GPIO header](#circuit-7) | [Status](#circuit-8) | [SWD header](#circuit-9) | [JTAG header](#circuit-10) | [Power and data header](#circuit-11) | [Rail bias](#circuit-12) | [Resistor](#circuit-13) | [I2c pullup](#circuit-14) | [Switch](#circuit-15) | [Device](#circuit-16) | [Charger](#circuit-17) | [Crystal](#circuit-18)

<a name="circuit-1"></a>
### +1V8 rail bypass · 3 × .1uF · 2 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · +1V8 rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0009](../functional_block_power_supply_bypass/example/example_0009/README.md) | [C10 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B3 · +1V8 rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0015](../functional_block_power_supply_bypass/example/example_0015/README.md) | [C12 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · +1V8 rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0018](../functional_block_power_supply_bypass/example/example_0018/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B12 · +1V8 rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0010](../functional_block_power_supply_bypass/example/example_0010/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B17 · +1V8 rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0013](../functional_block_power_supply_bypass/example/example_0013/README.md) | [C9 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### +3V3 rail bypass · 4 × .1uF · 10uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · +3V3 rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0014](../functional_block_power_supply_bypass/example/example_0014/README.md) | [C11 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · +3V3 rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0016](../functional_block_power_supply_bypass/example/example_0016/README.md) | [C13 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · +3V3 rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0017](../functional_block_power_supply_bypass/example/example_0017/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B7 · +3V3 rail bypass · C18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0019](../functional_block_power_supply_bypass/example/example_0019/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · +3V3 rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0011](../functional_block_power_supply_bypass/example/example_0011/README.md) | [C6 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · +3V3 rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0012](../functional_block_power_supply_bypass/example/example_0012/README.md) | [C8 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### +5V rail bypass · C19 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · +5V rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0020](../functional_block_power_supply_bypass/example/example_0020/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × 12pF · 2 × .1uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0008](../functional_block_analog_capacitor/example/example_0008/README.md) | [C2 12pF](https://oom.lt/electronic_capacitor_0603_12_pico_farad) |
| [B10 · Capacitor · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0009](../functional_block_analog_capacitor/example/example_0009/README.md) | [C20 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0010](../functional_block_analog_capacitor/example/example_0010/README.md) | [C3 12pF](https://oom.lt/electronic_capacitor_0603_12_pico_farad) |
| [B13 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0011](../functional_block_analog_capacitor/example/example_0011/README.md) | [C5 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0012](../functional_block_analog_capacitor/example/example_0012/README.md) | [C7 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Diode · MBR120 · Yellow + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0005](../functional_block_analog_diode/example/example_0005/README.md) | D1 MBR120 (unmatched) |
| [B19 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0006](../functional_block_analog_diode/example/example_0006/README.md) | D2 Yellow (unmatched) |
| [B20 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0007](../functional_block_analog_diode/example/example_0007/README.md) | D3 Red (unmatched) |
| [B21 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0008](../functional_block_analog_diode/example/example_0008/README.md) | D4 D_Small (unmatched) |

<a name="circuit-6"></a>
### USB · J1 · USB_OTG

| Circuit and taxonomy | Components |
|---|---|
| [B22 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0002](../functional_block_connector_usb/example/example_0002/README.md) | J1 USB_OTG (unmatched) |

<a name="circuit-7"></a>
### GPIO header · J10 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · GPIO header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0016](../functional_block_connector_header/example/example_0016/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J10 FeatherTop (unmatched) |

<a name="circuit-8"></a>
### Status · J2 · CONN_01X02

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Status · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0002](../functional_block_indicator_status/example/example_0002/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [ph](../../navigation/functional_block/connector/data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | J2 CONN_01X02 (unmatched) |

<a name="circuit-9"></a>
### SWD header · J7 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · SWD header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0017](../functional_block_connector_header/example/example_0017/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/swd/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J7 CONN_02X05 (unmatched) |

<a name="circuit-10"></a>
### JTAG header · J8 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B26 · JTAG header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0018](../functional_block_connector_header/example/example_0018/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jtag](../../navigation/functional_block/connector/jtag/README.md) / [header](../../navigation/functional_block/connector/jtag/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/jtag/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | J8 CONN_02X05 (unmatched) |

<a name="circuit-11"></a>
### Power and data header · J9 · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Power and data header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0019](../functional_block_connector_header/example/example_0019/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J9 FeatherBottom (unmatched) |

<a name="circuit-12"></a>
### Rail bias · 4 × 100k · 2 × 1k + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0011](../functional_block_analog_rail_bias/example/example_0011/README.md) | [R1 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B29 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0012](../functional_block_analog_rail_bias/example/example_0012/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B30 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0013](../functional_block_analog_rail_bias/example/example_0013/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B31 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0014](../functional_block_analog_rail_bias/example/example_0014/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B32 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0015](../functional_block_analog_rail_bias/example/example_0015/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B33 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0016](../functional_block_analog_rail_bias/example/example_0016/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B37 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0017](../functional_block_analog_rail_bias/example/example_0017/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B38 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0018](../functional_block_analog_rail_bias/example/example_0018/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-13"></a>
### Resistor · R5 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0008](../functional_block_analog_resistor/example/example_0008/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-14"></a>
### I2c pullup · 2 × 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B35 · I2c pullup · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [example_0001](../functional_block_communication_i2c_pullup/example/example_0001/README.md) | [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B36 · I2c pullup · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [example_0002](../functional_block_communication_i2c_pullup/example/example_0002/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-15"></a>
### Switch · SW1 · SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0006](../functional_block_input_switch/example/example_0006/README.md) | SW1 SW_Push (unmatched) |

<a name="circuit-16"></a>
### Device · E310-G000 · IS25LPXXX + 3 more

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Device · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0002](../functional_block_unresolved_device/example/example_0002/README.md) | U1 E310-G000 (unmatched) |
| [B41 · Device · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0003](../functional_block_unresolved_device/example/example_0003/README.md) | U2 IS25LPXXX (unmatched) |
| [B42 · Device · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0004](../functional_block_unresolved_device/example/example_0004/README.md) | U3 SPX3819M5-L-3-3/TR (unmatched) |
| [B43 · Device · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0005](../functional_block_unresolved_device/example/example_0005/README.md) | U4 SPX3819M5-L-1-8/TR (unmatched) |
| [B44 · Device · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0006](../functional_block_unresolved_device/example/example_0006/README.md) | U5 SAMD21E (unmatched) |

<a name="circuit-17"></a>
### Charger · U6 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B45 · Charger · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0001](../functional_block_battery_charger/example/example_0001/README.md) | U6 MCP73831 (unmatched) |

<a name="circuit-18"></a>
### Crystal · Y1 · Crystal_GND24_Small

| Circuit and taxonomy | Components |
|---|---|
| [B46 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03505a&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0003](../functional_block_clock_crystal/example/example_0003/README.md) | Y1 Crystal_GND24_Small (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

No pinned symbol libraries. The scratch FE310 candidate lacks project provenance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

46 blocks · 231 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->
