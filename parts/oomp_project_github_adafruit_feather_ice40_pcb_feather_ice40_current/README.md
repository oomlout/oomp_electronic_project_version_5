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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="feather ice40 modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Input](#input-blocks) | [Controller](#controller-blocks) | [Unresolved](#unresolved-blocks) | [Battery](#battery-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b2/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B3 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b3](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b3/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B4 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b4/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b5](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b5/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b6/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b8](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b8/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b9](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b9/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_26a310_b10](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_26a310_b10/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/analog/capacitor/adafruit/adaf_26a310/README.md) | [C20 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/analog/diode/adafruit/adaf_26a310/README.md) | [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B12 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_26a310_b12](../../navigation/functional_block/analog/diode/adafruit/adaf_26a310_b12/README.md) | [D2 Yellow](https://oom.lt/electronic_diode_schottky_0603) (candidate) |
| [B13 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_26a310_b13](../../navigation/functional_block/analog/diode/adafruit/adaf_26a310_b13/README.md) | [D3 Red](https://oom.lt/electronic_diode_schottky_0603) (candidate) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310_b22](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310_b22/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310_b23](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310_b23/README.md) | [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310_b24](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310_b24/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310_b25](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310_b25/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B26 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/analog/resistor/adafruit/adaf_26a310/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B29 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310_b29](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310_b29/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B30 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_26a310_b30](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_26a310_b30/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/indicator/status/adafruit/adaf_26a310/README.md) | D4 Neopixel_THT (unmatched) |
| [B17 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_26a310_b17](../../navigation/functional_block/indicator/status/adafruit/adaf_26a310_b17/README.md) | J2 CONN_01X02 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/connector/usb/adafruit/adaf_26a310/README.md) | J1 USB_OTG (unmatched) |
| [B16 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/connector/header/adafruit/adaf_26a310/README.md) | J10 FeatherTop (unmatched) |
| [B18 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_26a310_b18](../../navigation/functional_block/connector/header/adafruit/adaf_26a310_b18/README.md) | J7 CONN_02X05 (unmatched) |
| [B19 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_26a310_b19](../../navigation/functional_block/connector/header/adafruit/adaf_26a310_b19/README.md) | J8 Conn_01x04 (unmatched) |
| [B20 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_26a310_b20](../../navigation/functional_block/connector/header/adafruit/adaf_26a310_b20/README.md) | J9 FeatherBottom (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · I2c pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [adafruit](../../navigation/functional_block/communication/i2c_pullup/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/communication/i2c_pullup/adafruit/adaf_26a310/README.md) | [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B28 · I2c pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c_pullup](../../navigation/functional_block/communication/i2c_pullup/README.md) / [adafruit](../../navigation/functional_block/communication/i2c_pullup/adafruit/README.md) / [adaf_26a310_b28](../../navigation/functional_block/communication/i2c_pullup/adafruit/adaf_26a310_b28/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/input/switch/adafruit/adaf_26a310/README.md) | SW1 SW_SPST (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Programmable logic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [programmable_logic](../../navigation/functional_block/controller/programmable_logic/README.md) / [adafruit](../../navigation/functional_block/controller/programmable_logic/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/controller/programmable_logic/adafruit/adaf_26a310/README.md) | U1 ICE40UP5K-SG48 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Unresolved blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/unresolved/device/adafruit/adaf_26a310/README.md) | U2 IS25LPXXX (unmatched) |
| [B34 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_26a310_b34](../../navigation/functional_block/unresolved/device/adafruit/adaf_26a310_b34/README.md) | U3 SPX3819M5-L-3-3/TR (unmatched) |
| [B35 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_26a310_b35](../../navigation/functional_block/unresolved/device/adafruit/adaf_26a310_b35/README.md) | U4 SPX3819M5-L-1-2/TR (unmatched) |
| [B36 · Device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [adafruit](../../navigation/functional_block/unresolved/device/adafruit/README.md) / [adaf_26a310_b36](../../navigation/functional_block/unresolved/device/adafruit/adaf_26a310_b36/README.md) | U5 SAMD21E (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26a310&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [adafruit](../../navigation/functional_block/battery/charger/adafruit/README.md) / [adaf_26a310](../../navigation/functional_block/battery/charger/adafruit/adaf_26a310/README.md) | U6 MCP73831 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The original root has no child links to fpga.sch. Preserve the latter separately. Candidate libraries lack project provenance.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 211 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Recover provenance-backed library definitions for the missing symbols before export.
<!-- catalogue-blocks:end -->
