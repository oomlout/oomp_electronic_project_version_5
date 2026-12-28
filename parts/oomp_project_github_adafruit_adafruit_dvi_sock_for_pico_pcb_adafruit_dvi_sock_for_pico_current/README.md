# Adafruit DVI Sock for Pico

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

OOMP matched **10 of 12 eligible references (83.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C19 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C21 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15 | 2 | [`electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U$5, U$6 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E$1 | — | PCBFEAT-REV-040 | No supported OOMP component family could be inferred. |
| X2 | 47151-0001 | HDMI_MOLEX_47151-0001 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-DVI-Sock-for-Pico-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dvi_sock_for_pico_pcb_adafruit_dvi_sock_for_pico_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [dvi](../../navigation/board_pattern/interface/dvi/README.md) / [example_0001](../board_pattern_interface_dvi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit DVI Sock for Pico modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0005/README.md) |

[Dvi](#circuit-1) | [Data only header](#circuit-2) | [Power and data header](#circuit-3) | [+5V rail bypass](#circuit-4) | [Test contacts](#circuit-5)

<a name="circuit-1"></a>
### Dvi · X2 · 47151-0001

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Dvi · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [dvi](../../navigation/functional_block/communication/dvi/README.md) / [series_network](../../navigation/functional_block/communication/dvi/series_network/README.md) / [example_0001](../functional_block_communication_dvi_series_network/example/example_0001/README.md) | X2 47151-0001 (unmatched) · [R14 220 Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) · [R15 220 Pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_220_ohm_8_pin) |

<a name="circuit-2"></a>
### Data only header · 2 × 5 pads · 2.54 mm · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0003](../functional_block_connector_header/example/example_0003/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B4 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0005](../functional_block_connector_header/example/example_0005/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B5 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0006](../functional_block_connector_header/example/example_0006/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 HEADER-1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-3"></a>
### Power and data header · JP5 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0004](../functional_block_connector_header/example/example_0004/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP5 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-4"></a>
### +5V rail bypass · 10uF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · +5V rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · +5V rail bypass · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0003](../functional_block_power_supply_bypass/example/example_0003/README.md) | [C21 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Test contacts · 10 × TESTPOINT_1X3

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0003](../functional_block_test_contact/example/example_0003/README.md) | TP1 TESTPOINT_1X3 (unmatched) |
| [B9 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0011](../functional_block_test_contact/example/example_0011/README.md) | TP10 TESTPOINT_1X3 (unmatched) |
| [B10 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0004](../functional_block_test_contact/example/example_0004/README.md) | TP2 TESTPOINT_1X3 (unmatched) |
| [B11 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0011](../functional_block_test_contact/example/example_0011/README.md) | TP3 TESTPOINT_1X3 (unmatched) |
| [B12 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0005](../functional_block_test_contact/example/example_0005/README.md) | TP4 TESTPOINT_1X3 (unmatched) |
| [B13 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0006](../functional_block_test_contact/example/example_0006/README.md) | TP5 TESTPOINT_1X3 (unmatched) |
| [B14 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0007](../functional_block_test_contact/example/example_0007/README.md) | TP6 TESTPOINT_1X3 (unmatched) |
| [B15 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0008](../functional_block_test_contact/example/example_0008/README.md) | TP7 TESTPOINT_1X3 (unmatched) |
| [B16 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0009](../functional_block_test_contact/example/example_0009/README.md) | TP8 TESTPOINT_1X3 (unmatched) |
| [B17 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=00ebb6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0010](../functional_block_test_contact/example/example_0010/README.md) | TP9 TESTPOINT_1X3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The SHELL gate maps four GND power pins to P$1 through P$4. JP2 and JP3 carry clock and data pairs. DDC stops at X2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 68 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
