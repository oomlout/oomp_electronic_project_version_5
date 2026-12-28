# Adafruit NeoKey BFF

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

OOMP matched **3 of 5 eligible references (60.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED2 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| SW2 | MX SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoKey-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_key_bff_pcb_adafruit_neo_key_bff_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [i2c](../../navigation/board_pattern/input/i2c/README.md) / [example_0005](../board_pattern_input_i2c/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Neo Key BFF modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0934/README.md) · [SPI](../interface_digital_spi/example/example_0402/README.md) |

[Strap](#circuit-1) | [Header](#circuit-2) | [Addressable LED](#circuit-3) | [Switch](#circuit-4) | [3.3V rail bypass](#circuit-5) | [Test contacts](#circuit-6)

<a name="circuit-1"></a>
### Strap · 2 × SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0368](../functional_block_configuration_strap/example/example_0368/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B2 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0369](../functional_block_configuration_strap/example/example_0369/README.md) | SJ7 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-2"></a>
### Header · 2 × HEADER-1X7_CASTEL

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1177](../functional_block_connector_header/example/example_1177/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B4 · Header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1205](../functional_block_connector_header/example/example_1205/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-3"></a>
### Addressable LED · LED2 · WS2812B_SK6812E

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0084](../functional_block_indicator_addressable_led/example/example_0084/README.md) | LED2 WS2812B_SK6812E (unmatched) |

<a name="circuit-4"></a>
### Switch · SW2 · MX SOCKET

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0387](../functional_block_input_switch/example/example_0387/README.md) | SW2 MX SOCKET (unmatched) |

<a name="circuit-5"></a>
### 3.3V rail bypass · C1 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0752](../functional_block_power_supply_bypass/example/example_0752/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Test contacts · 2 × TESTPOINT1.5X2.0MM_NOCREAM

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0411](../functional_block_test_contact/example/example_0411/README.md) | TP1 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
| [B9 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea3f5a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0412](../functional_block_test_contact/example/example_0412/README.md) | TP2 TESTPOINT1.5X2.0MM_NOCREAM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 42 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
