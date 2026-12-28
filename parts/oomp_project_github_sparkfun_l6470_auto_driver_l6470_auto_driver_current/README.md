# Hardware/L6470 AutoDriver

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_l6470_auto_driver_l6470_auto_driver_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **14 of 32 eligible references (43.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 39 footprints. The last render placed 10 component models. Check model coverage for U1, JP9, C3, SJ3, JP3, C8, JP7, JP6, D1, JP1, C2, JP4, JP2, JP5, SJ2, JP8, SJ1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 100uF | NIC_10X10.5_CAP | Component family was inferred, but package size was not. |
| C8 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| D1 | BAV99 | SOT23-3 | Component family was inferred, but package size was not. |
| JP1 | M05X2SHD | 2X5-SHROUDED | No supported OOMP component family could be inferred. |
| JP2 | M05X2SHD | 2X5-SHROUDED | No supported OOMP component family could be inferred. |
| JP3 | M03X2SHROUD | 2X3-SHROUDED | No supported OOMP component family could be inferred. |
| JP4 | M03X2SHROUD | 2X3-SHROUDED | No supported OOMP component family could be inferred. |
| JP5 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP6 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP7 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP8 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| JP9 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| R4 | 200k | 3362U | Component family was inferred, but package size was not. |
| SJ1 | JUMPER-PAD-3-2OF3_NC_BY_PASTE | PAD-JUMPER-3-2OF3_NC_BY_PASTE_YES_SILK_FULL_BOX | No supported OOMP component family could be inferred. |
| SJ2 | 2PT_GND_TIE | 2PT_GND_TIE | No supported OOMP component family could be inferred. |
| SJ3 | JUMPER-PAD-3-2OF3_NC_BY_PASTE | PAD-JUMPER-3-2OF3_NC_BY_PASTE_YES_SILK_FULL_BOX | No supported OOMP component family could be inferred. |
| U1 | L6470 | HTSSOP28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/L6470-AutoDriver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_l6470_auto_driver_l6470_auto_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [stepper](../../navigation/board_pattern/driver/stepper/README.md) / [example_0002](../board_pattern_driver_stepper/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="L6470 Auto Driver modules">](oomp_normalized/presentation/module_square.svg)

[Charge pump](#circuit-1) | [Voltage divider](#circuit-2) | [Motor](#circuit-3) | [Capacitor](#circuit-4) | [Resistor](#circuit-5) | [Signal link](#circuit-6) | [Strap](#circuit-7) | [Supply select](#circuit-8) | [Data only header](#circuit-9) | [SPI header](#circuit-10) | [Terminal](#circuit-11) | [3.3V rail bypass](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Charge pump · D1 · BAV99

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charge pump · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0018](../functional_block_power_supply_charge_pump/example/example_0018/README.md) | D1 BAV99 (unmatched) · [C5 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C6 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-2"></a>
### Voltage divider · R4 · 200k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Voltage divider · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_divider](../../navigation/functional_block/power_supply/voltage_divider/README.md) / [example_0006](../functional_block_power_supply_voltage_divider/example/example_0006/README.md) | R4 200k (unmatched) · [R5 8.2k](https://oom.lt/electronic_resistor_0603_8200_ohm) · [R6 33k](https://oom.lt/electronic_resistor_0603_33000_ohm) |

<a name="circuit-3"></a>
### Motor · U1 · L6470 

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l6470](../../navigation/functional_block/drive/motor/l6470/README.md) / [example_0001](../functional_block_drive_motor_l6470/example/example_0001/README.md) | U1 L6470  (unmatched) |

<a name="circuit-4"></a>
### Capacitor · 0.1uF · 0.22uF + 3 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0980](../functional_block_analog_capacitor/example/example_0980/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0981](../functional_block_analog_capacitor/example/example_0981/README.md) | [C4 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B6 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0982](../functional_block_analog_capacitor/example/example_0982/README.md) | C3 100uF (unmatched) |
| [B7 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0983](../functional_block_analog_capacitor/example/example_0983/README.md) | [C7 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B8 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0984](../functional_block_analog_capacitor/example/example_0984/README.md) | C2 10uF (unmatched) |

<a name="circuit-5"></a>
### Resistor · 2 × 10k · 100

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0697](../functional_block_analog_resistor/example/example_0697/README.md) | [R3 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B10 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0698](../functional_block_analog_resistor/example/example_0698/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0699](../functional_block_analog_resistor/example/example_0699/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Signal link · SJ3 · JUMPER-PAD-3-2OF3_NC_BY_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Signal link · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0025](../functional_block_configuration_signal_link/example/example_0025/README.md) | SJ3 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

<a name="circuit-7"></a>
### Strap · SJ2 · 2PT_GND_TIE

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0619](../functional_block_configuration_strap/example/example_0619/README.md) | SJ2 2PT_GND_TIE (unmatched) |

<a name="circuit-8"></a>
### Supply select · SJ1 · JUMPER-PAD-3-2OF3_NC_BY_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Supply select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0015](../functional_block_configuration_supply_select/example/example_0015/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

<a name="circuit-9"></a>
### Data only header · 2 × 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1698](../functional_block_connector_header/example/example_1698/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP3 M03X2SHROUD (unmatched) |
| [B16 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1698](../functional_block_connector_header/example/example_1698/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | JP4 M03X2SHROUD (unmatched) |

<a name="circuit-10"></a>
### SPI header · 2 × 2 × 5 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1699](../functional_block_connector_header/example/example_1699/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | JP1 M05X2SHD (unmatched) |
| [B18 · SPI header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1700](../functional_block_connector_header/example/example_1700/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | JP2 M05X2SHD (unmatched) |

<a name="circuit-11"></a>
### Terminal · 5 × M023.5MM

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Terminal · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0176](../functional_block_connector_terminal/example/example_0176/README.md) | JP5 M023.5MM (unmatched) |
| [B20 · Terminal · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0177](../functional_block_connector_terminal/example/example_0177/README.md) | JP6 M023.5MM (unmatched) |
| [B21 · Terminal · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0178](../functional_block_connector_terminal/example/example_0178/README.md) | JP7 M023.5MM (unmatched) |
| [B22 · Terminal · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0179](../functional_block_connector_terminal/example/example_0179/README.md) | JP8 M023.5MM (unmatched) |
| [B23 · Terminal · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0180](../functional_block_connector_terminal/example/example_0180/README.md) | JP9 M023.5MM (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · C8 · 47uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1048](../functional_block_power_supply_bypass/example/example_1048/README.md) | C8 47uF (unmatched) |

<a name="circuit-13"></a>
### Test contacts · TP1 · TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2b60&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0703](../functional_block_test_contact/example/example_0703/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 selects VLOGIC. SJ2 ties PGND to GND. SJ3 selects the SDO return or cascade. JP8 and JP9 group OUT1A with OUT2A and OUT1B with OUT2B. Check winding connections by contact.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 112 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B15) | Stepper status and control | BUSYN and FLAGN reach R1 and R2. RESETN and STCK reach U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B16) | Stepper status and control | BUSYN and FLAGN reach R1 and R2. RESETN and STCK reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Stepper SPI input | SDI, SCK and CSN reach U1 with OSCIN. D_RETURN depends on SJ3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Stepper SPI cascade | SCK, CSN and OSCOUT reach U1. SJ3 routes SDO to SDO_DOWNSTREAM or D_RETURN. |
<!-- catalogue-blocks:end -->
