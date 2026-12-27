# hardware/electric-imp-breakout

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

OOMP matched **8 of 16 eligible references (50.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP3 | M02SMD | 1X02_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | M02-JST-2-PTH-NO_SILK | JST-2-PTH-NS | No supported OOMP component family could be inferred. |
| L1 | 2.2uH | VLF4012A | Component family was inferred, but package size was not. |
| Q1 | DMG2307L-7 | SOT23-3 | Component family was inferred, but package size was not. |
| U2 | TPS62172 | WSON-8-PAD | No supported OOMP component family could be inferred. |
| U3 | ATSHA204-TSU | SOT23-3 | No supported OOMP component family could be inferred. |
| U4 | ELECTRIC_IMP | SD_1_1 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Electric_Imp_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_electric_imp_breakout_electric_imp_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [electric_imp](../../navigation/board_pattern/interface/electric_imp/README.md) / [sparkfun](../../navigation/board_pattern/interface/electric_imp/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="electric imp breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Security](#security-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buck supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62172](../../navigation/functional_block/power_supply/switching_converter/buck/tps62172/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/buck/tps62172/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/power_supply/switching_converter/buck/tps62172/sparkfun/spar_424502/README.md) | U2 TPS62172 (unmatched) · L1 2.2uH (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) · [C2 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B2 · Source selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [sparkfun](../../navigation/functional_block/power_supply/source_selection/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/power_supply/source_selection/sparkfun/spar_424502/README.md) | Q1 DMG2307L-7 (unmatched) · [JP5 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Security blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ID device](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [secure_element](../../navigation/functional_block/security/secure_element/README.md) / [atsha204](../../navigation/functional_block/security/secure_element/atsha204/README.md) / [sparkfun](../../navigation/functional_block/security/secure_element/atsha204/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/security/secure_element/atsha204/sparkfun/spar_424502/README.md) | U3 ATSHA204-TSU (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_424502/README.md) | R2 dnp (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/connector/battery/sparkfun/spar_424502/README.md) | JP4 M02-JST-2-PTH-NO_SILK (unmatched) |
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_424502_b6](../../navigation/functional_block/connector/battery/sparkfun/spar_424502_b6/README.md) | JP3 M02SMD (unmatched) |
| [B7 · Electric imp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electric_imp](../../navigation/functional_block/connector/electric_imp/README.md) / [sparkfun](../../navigation/functional_block/connector/electric_imp/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/connector/electric_imp/sparkfun/spar_424502/README.md) | U4 ELECTRIC_IMP (unmatched) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/connector/header/sparkfun/spar_424502/README.md) | [JP2 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_424502_b9](../../navigation/functional_block/connector/header/sparkfun/spar_424502_b9/README.md) | [JP1 M09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=424502&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_424502](../../navigation/functional_block/connector/usb/sparkfun/spar_424502/README.md) | X1 USBSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 VOS senses the 3.3V end of L1 with EN tied to VIN. JP4 pad 2 joins VBAT. JP5 exposes Q1 source, VIN and VUSB separately. U4 is an SD-style module socket.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 64 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | reference_or_sense, supply | 9 | B1, B11, B9, B3, B4, B7 | 43.22 |
| `GND` | feedback, return | 17 | B1, B11, B9, B8, B6, B5, B2, B3, B7, B10 | 5.56 |
| `Net-(L1-1)` | switch_node | 2 | B1 | 2.86 |
| `VBAT` | supply | 3 | B6, B5, B2 | 12.13 |
| `VIN` | control, supply | 5 | B1, B8, B2 | 19.39 |
| `VUSB` | supply | 2 | B2, B10 | 20.76 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
