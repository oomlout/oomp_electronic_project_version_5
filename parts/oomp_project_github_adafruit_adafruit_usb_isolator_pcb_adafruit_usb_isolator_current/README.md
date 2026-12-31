# Adafruit USB Isolator

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 25 eligible references (84.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 30 footprints. The last render placed 11 component models. Check model coverage for X2, D1, U2, R3, R4, R1, U1, R2, SW1, X3. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C7, C8, C10 | 8 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C9 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_24_ohm`](https://oom.lt/electronic_resistor_0805_24_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R5 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) | EG1390 contact map consistent, nominal geometry. Representative family only. | unmatched |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | ADuM4160 | SOIC16WIDE | No supported OOMP component family could be inferred. |
| U2 | ADuM5000 | SOIC16WIDE | No supported OOMP component family could be inferred. |
| X2 | 05241 | USB_HOST-PTH | No supported OOMP component family could be inferred. |
| X3 | 06564 | USB-MINIB_LARGER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **61 DRC violations** (4 errors and 57 warnings) and **44 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Isolator-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_isolator_pcb_adafruit_usb_isolator_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_isolator](../../navigation/board_pattern/interface/usb_isolator/README.md) / [example_0001](../board_pattern_interface_usb_isolator/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit USB Isolator modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0289/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0325/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0336/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [USB](#circuit-2) | [Usb isolator](#circuit-3) | [USB](#circuit-4) | [Switch](#circuit-5) | [VCC rail bypass](#circuit-6) | [AVCC rail bypass](#circuit-7) | [Isolated converter](#circuit-8)

<a name="circuit-1"></a>
### Activity · D1 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0135](../functional_block_indicator_activity/example/example_0135/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0805_green) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-2"></a>
### USB · 4 × 24

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [example_0001](../functional_block_communication_usb_series/example/example_0001/README.md) | [R1 24](https://oom.lt/electronic_resistor_0805_24_ohm) |
| [B3 · USB · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [example_0002](../functional_block_communication_usb_series/example/example_0002/README.md) | [R2 24](https://oom.lt/electronic_resistor_0805_24_ohm) |
| [B4 · USB · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [example_0003](../functional_block_communication_usb_series/example/example_0003/README.md) | [R3 24](https://oom.lt/electronic_resistor_0805_24_ohm) |
| [B5 · USB · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [example_0004](../functional_block_communication_usb_series/example/example_0004/README.md) | [R4 24](https://oom.lt/electronic_resistor_0805_24_ohm) |

<a name="circuit-3"></a>
### Usb isolator · U1 · ADuM4160

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Usb isolator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_isolator](../../navigation/functional_block/communication/usb_isolator/README.md) / [adum4160](../../navigation/functional_block/communication/usb_isolator/adum4160/README.md) / [example_0001](../functional_block_communication_usb_isolator_adum4160/example/example_0001/README.md)<br>↳ Local bypass · C2 0.1uF · VDD1 to GND (inferred, 3.48 mm)<br>↳ Local bypass · C4 0.1uF · VDD2 to AGND (inferred, 3.48 mm) | U1 ADuM4160 (unmatched) |
| [B12 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0410](../functional_block_power_supply_bypass/example/example_0410/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B14 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0412](../functional_block_power_supply_bypass/example/example_0412/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-4"></a>
### USB · 05241 · 06564

| Circuit and taxonomy | Components |
|---|---|
| [B7 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0065](../functional_block_connector_usb/example/example_0065/README.md) | X2 05241 (unmatched) |
| [B8 · USB · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0066](../functional_block_connector_usb/example/example_0066/README.md) | X3 06564 (unmatched) |

<a name="circuit-5"></a>
### Switch · SW1 · SWITCH_DPDTEG1390

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0157](../functional_block_input_switch/example/example_0157/README.md) | [SW1 SWITCH_DPDTEG1390](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_e_switch_eg1390b) |

<a name="circuit-6"></a>
### VCC rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0154](../functional_block_power_supply_bypass/example/example_0154/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B19 · VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### AVCC rail bypass · 3 × 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · AVCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0411](../functional_block_power_supply_bypass/example/example_0411/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B15 · AVCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0413](../functional_block_power_supply_bypass/example/example_0413/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B16 · AVCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0411](../functional_block_power_supply_bypass/example/example_0411/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B18 · AVCC rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0414](../functional_block_power_supply_bypass/example/example_0414/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Isolated converter · U2 · ADuM5000

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Isolated converter · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [isolated_converter](../../navigation/functional_block/power_supply/isolated_converter/README.md) / [example_0001](../functional_block_power_supply_isolated_converter/example/example_0001/README.md)<br>↳ Local bypass · C10 0.1uF · VCC to GND (inferred, 2.72 mm)<br>↳ Local bypass · C8 0.1uF · VCC to GND (inferred, 2.63 mm) | U2 ADuM5000 (unmatched) |
| [B11 · Local bypass for U2 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0409](../functional_block_power_supply_bypass/example/example_0409/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B17 · Local bypass for U2 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5b8893&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0154](../functional_block_power_supply_bypass/example/example_0154/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 UD pair faces X3 and DD pair faces X2. SW1 selects SPU and SPD on separate returns. U2 links VCC and AVCC domains. Isolation performance unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 83 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
