# Hardware/nRF2401A-Chip-v11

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

OOMP matched **13 of 17 eligible references (76.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5 | 3 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_33_nano_farad`](https://oom.lt/electronic_capacitor_0402_33_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0402_1_pico_farad`](https://oom.lt/electronic_capacitor_0402_1_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1 | 1 | [`electronic_inductor_0402_3_3_nano_henry`](https://oom.lt/electronic_inductor_0402_3_3_nano_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L2 | 33nH | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| Q1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| U1 | NRF2401A | MLP-24 | No supported OOMP component family could be inferred. |
| Y1 | ANTENNA2SMD5 | ANTENNA-CHIP5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/nRF2401A_Transceiver-Chip_Antenna)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_n_rf2401_a_transceiver_chip_antenna_n_rf2401_a_chip_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [example_0015](../board_pattern_radio/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="n RF2401 A Chip modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0763/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal network](#circuit-1) | [Radio](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Radio](#circuit-5) | [Radio](#circuit-6) | [Power and data header](#circuit-7) | [VCC rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Crystal network · Q1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0025](../functional_block_clock_crystal_network/example/example_0025/README.md) | Q1 16MHz (unmatched) · [C1 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C2 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [R1 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

<a name="circuit-2"></a>
### Radio · L1 · 3.3nH

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Radio · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [matching](../../navigation/functional_block/communication/radio/matching/README.md) / [example_0009](../functional_block_communication_radio_matching/example/example_0009/README.md) | [L1 3.3nH](https://oom.lt/electronic_inductor_0402_3_3_nano_henry) · L2 33nH (unmatched) · [C6 1.0pF](https://oom.lt/electronic_capacitor_0402_1_pico_farad) · [C7 1.0pF](https://oom.lt/electronic_capacitor_0402_1_pico_farad) · [C4 2.2nF](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) · [C5 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

<a name="circuit-3"></a>
### Capacitor · C3 · 33nF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1618](../functional_block_analog_capacitor/example/example_1618/README.md) | [C3 33nF](https://oom.lt/electronic_capacitor_0402_33_nano_farad) |

<a name="circuit-4"></a>
### Rail bias · R2 · 22K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1899](../functional_block_analog_rail_bias/example/example_1899/README.md) | [R2 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |

<a name="circuit-5"></a>
### Radio · U1 · NRF2401A

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [example_0021](../functional_block_communication_radio/example/example_0021/README.md)<br>↳ Local bypass · C8 10nF · VCC to GND (inferred, 1.81 mm) | U1 NRF2401A (unmatched) |
| [B8 · Local bypass for U1 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1355](../functional_block_power_supply_bypass/example/example_1355/README.md) | [C8 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |

<a name="circuit-6"></a>
### Radio · Y1 · ANTENNA2SMD5

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Radio · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [example_0007](../functional_block_communication_radio_antenna/example/example_0007/README.md) | Y1 ANTENNA2SMD5 (unmatched) |

<a name="circuit-7"></a>
### Power and data header · JP1 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1988](../functional_block_connector_header/example/example_1988/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-8"></a>
### VCC rail bypass · C9 · 1nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4c7f6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1356](../functional_block_power_supply_bypass/example/example_1356/README.md) | [C9 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries CLK1, DATA and DR1. L1 bridges ANT1 and ANT2. C6 couples ANT1 to Y1. Q1 spans XC1 and XC2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
