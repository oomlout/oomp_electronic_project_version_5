# Adafruit HUSB238 USB-C PD Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 20 eligible references (65.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 54 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_49900_ohm`](https://oom.lt/electronic_resistor_0603_49900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0603_18000_ohm`](https://oom.lt/electronic_resistor_0603_18000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | AONR21307 | POWERDI3333 | Component family was inferred, but package size was not. |
| R1 | 6K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 14K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 14K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| X1 | USB Type C | USB_C_CUSB31-CFM2AX-01-X | Component family was inferred, but package size was not. |
| X3 | HUSB238 | DFN10_3X3MM | No supported OOMP component family could be inferred. |
| X4 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **342 DRC violations** (73 errors and 269 warnings) and **22 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-USB-Type-C-Power-Delivery-Dummy-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [usb_pd](../../navigation/board_pattern/power_converter/usb_pd/README.md) / [adafruit](../../navigation/board_pattern/power_converter/usb_pd/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit HUSB238 USB C PD Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Voltage selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [voltage_select](../../navigation/functional_block/configuration/voltage_select/README.md) / [adafruit](../../navigation/functional_block/configuration/voltage_select/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/configuration/voltage_select/adafruit/adaf_fa3245/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) · [R1 6K](https://oom.lt/electronic_resistor_0603_6000_ohm) (candidate) · SJ2 SOLDERJUMPER (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ3 SOLDERJUMPER (unmatched) · [R6 14K](https://oom.lt/electronic_resistor_0603_14000_ohm) (candidate) · SJ4 SOLDERJUMPER (unmatched) · [R7 18K](https://oom.lt/electronic_resistor_0603_18000_ohm) · SJ5 SOLDERJUMPER (unmatched) |
| [B2 · Current selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [current_select](../../navigation/functional_block/configuration/current_select/README.md) / [adafruit](../../navigation/functional_block/configuration/current_select/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/configuration/current_select/adafruit/adaf_fa3245/README.md) | SJ6 SOLDERJUMPERCLOSED (unmatched) · [R8 14K](https://oom.lt/electronic_resistor_0603_14000_ohm) (candidate) · SJ7 SOLDERJUMPER (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Output switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_fa3245/README.md) | Q1 AONR21307 (unmatched) · [R4 5.1K](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R5 49.9K](https://oom.lt/electronic_resistor_0603_49900_ohm) |
| [B4 · Controller supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rc_filter](../../navigation/functional_block/power_supply/rc_filter/README.md) / [adafruit](../../navigation/functional_block/power_supply/rc_filter/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/power_supply/rc_filter/adafruit/adaf_fa3245/README.md) | [R3 10 ohm](https://oom.lt/electronic_resistor_0603_10_ohm) · [C1 1uF/50V](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5be84f/README.md) | [C2 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5be84f/README.md) | [C3 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5be84f](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5be84f/README.md) | [C4 4.7uF](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Husb238](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_pd](../../navigation/functional_block/communication/usb_pd/README.md) / [husb238](../../navigation/functional_block/communication/usb_pd/husb238/README.md) / [adafruit](../../navigation/functional_block/communication/usb_pd/husb238/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/communication/usb_pd/husb238/adafruit/adaf_fa3245/README.md) | X3 HUSB238 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/connector/header/adafruit/adaf_fa3245/README.md) | [JP3 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_fa3245_b7](../../navigation/functional_block/connector/header/adafruit/adaf_fa3245_b7/README.md) | [JP4 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B8 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/connector/terminal/adafruit/adaf_fa3245/README.md) | X4 3.5mm (unmatched) |
| [B9 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa3245&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_53b5b4](../../navigation/functional_block/connector/usb/adafruit/adaf_53b5b4/README.md) | [X1 USB Type C](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X3 takes CC1 and CC2. VSET uses separate links in place of the DIP array on 5be84f. JP3 exposes SCL and SDA. JP4 exposes USB data.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 74 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 16 | B4, B10, B11, B12, B7, B1, B2, B9, B5, B8 | 5.91 |
| `Net-(X3-ISET)` | control | 3 | B2, B5 | 4.71 |
| `Net-(X3-VIN)` | supply | 3 | B4, B5 | 4.02 |
| `Net-(X3-VSET)` | control | 6 | B1, B5 | 29.53 |
| `VBUS` | supply | 7 | B3, B4, B9 | 29.44 |
| `VOUT` | supply | 6 | B10, B11, B12, B6, B3, B8 | 15.20 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
