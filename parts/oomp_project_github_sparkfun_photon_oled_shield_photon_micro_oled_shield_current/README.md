# Hardware/Photon_Micro_OLED_Shield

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

OOMP matched **10 of 12 eligible references (83.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R7 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP3 | SPARK_PHOTONTEMPLATE_WIDE | SPARK_PHOTON_TEMPLATE_WIDE | No supported OOMP component family could be inferred. |
| OLED1 | OLED0.66 | OLED-0.66-64X48 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_OLED_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_oled_shield_photon_micro_oled_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [oled](../../navigation/board_pattern/display_breakout/oled/README.md) / [example_0001](../board_pattern_display_breakout_oled/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Photon Micro OLED Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0766/README.md) · [SPI](../interface_digital_spi/example/example_0335/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0361/README.md) |

[Panel](#circuit-1) | [Pullups · I²C](#circuit-2) | [Mode](#circuit-3) | [Pullup](#circuit-4) | [Signal link](#circuit-5) | [Supply select](#circuit-6) | [Power and data header](#circuit-7) | [Test contacts](#circuit-8)

<a name="circuit-1"></a>
### Panel · OLED1 · OLED0.66

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · OLED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0028](../functional_block_display_panel_oled/example/example_0028/README.md) | OLED1 OLED0.66 (unmatched) · [R1 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 4.7uF](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0289](../functional_block_communication_i2c_pullups/example/example_0289/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Mode · BS1 · BS2 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mode · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0059](../functional_block_configuration_mode/example/example_0059/README.md) | SJ1 BS1 (unmatched) |
| [B4 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0060](../functional_block_configuration_mode/example/example_0060/README.md) | SJ2 BS2 (unmatched) |
| [B5 · Mode · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0061](../functional_block_configuration_mode/example/example_0061/README.md) | SJ4 JUMPER-PAD-3-NOYES_SILK (unmatched) |

<a name="circuit-4"></a>
### Pullup · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pullup · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0049](../functional_block_configuration_pullup/example/example_0049/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Signal link · 2 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL · JUMPER-PAD-2-NOYES_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Signal link · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0030](../functional_block_configuration_signal_link/example/example_0030/README.md) | SJ5 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B8 · Signal link · SJ10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0031](../functional_block_configuration_signal_link/example/example_0031/README.md) | SJ10 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B9 · Signal link · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0032](../functional_block_configuration_signal_link/example/example_0032/README.md) | SJ8 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

<a name="circuit-6"></a>
### Supply select · SJ3 · JUMPER-PAD-2-NC_BY_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Supply select · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0025](../functional_block_configuration_supply_select/example/example_0025/README.md) | SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-7"></a>
### Power and data header · JP3 · 48 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [photon](../../navigation/functional_block/connector/header/photon/README.md) / [example_0003](../functional_block_connector_header_photon/example/example_0003/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | JP3 SPARK_PHOTONTEMPLATE_WIDE (unmatched) |

<a name="circuit-8"></a>
### Test contacts · 2 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0688](../functional_block_test_contact/example/example_0688/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B13 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bccd8e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0688](../functional_block_test_contact/example/example_0688/README.md) | TP2 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

OLED1 is a panel. SJ1 and SJ2 select BS modes, SJ4 straps D6, SJ5 can join D1 and D2. D2/MISO does not directly join host MISO. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | OLED interface | SJ8 and SJ10 choose MOSI and SCK or SDA and SCL. D7 resets the panel. Check BS straps. |
<!-- catalogue-blocks:end -->
