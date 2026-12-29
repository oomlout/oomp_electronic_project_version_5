# Hardware/SparkFun_Mini_FET_Shield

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

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R10, R11, R12, R13, R14, R15, R16 | 8 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_180000_ohm`](https://oom.lt/electronic_resistor_0402_180000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| Q2 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| Q3 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| Q4 | FDMA1024NZ | MICROFET_2X2 | Component family was inferred, but package size was not. |
| U1 | TPS61200 | DRC-S-PVSON-N10 | Numbered PCB contacts differ from catalogue pins. Check tabs and exposed pads. |
| U2 | ARDUINO_MINI | ARDUINO_MINI | No supported OOMP component family could be inferred. |
| UNK2.2UH0 | 2.2uH | VLF4012A | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mini_FET_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mini_fet_shield_spark_fun_mini_fet_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [mosfet](../../navigation/board_pattern/drive/mosfet/README.md) / [example_0002](../board_pattern_drive_mosfet/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Mini FET Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0463/README.md) |

[Switching converter](#circuit-1) | [Low side mosfet](#circuit-2) | [Capacitor](#circuit-3) | [GPIO header](#circuit-4) | [Power header](#circuit-5) | [Data only header](#circuit-6) | [VCC rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U1 · TPS61200

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0013](../functional_block_power_supply_switching_converter_boost/example/example_0013/README.md) | [U1 TPS61200](https://oom.lt/electronic_ic_power_management_adjustable_boost_converter_vson_10_texas_instruments_tps61200drcr) (candidate) · UNK2.2UH0 2.2uH (unmatched) · [R1 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) · [R3 180k](https://oom.lt/electronic_resistor_0402_180000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Low side mosfet · 4 × FDMA1024NZ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Low side mosfet · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0011](../functional_block_drive_low_side_mosfet/example/example_0011/README.md) | Q1 FDMA1024NZ (unmatched) · [R10 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R11 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B3 · Low side mosfet · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0012](../functional_block_drive_low_side_mosfet/example/example_0012/README.md) | Q2 FDMA1024NZ (unmatched) · [R12 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R13 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B4 · Low side mosfet · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0013](../functional_block_drive_low_side_mosfet/example/example_0013/README.md) | Q3 FDMA1024NZ (unmatched) · [R14 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R15 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B5 · Low side mosfet · Q4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0014](../functional_block_drive_low_side_mosfet/example/example_0014/README.md) | Q4 FDMA1024NZ (unmatched) · [R16 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-3"></a>
### Capacitor · C3 · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1394](../functional_block_analog_capacitor/example/example_1394/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### GPIO header · U2 · 24 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0049](../functional_block_connector_arduino/example/example_0049/README.md)<br>U2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | U2 ARDUINO_MINI (unmatched) |

<a name="circuit-5"></a>
### Power header · 2 pads · 2.54 mm · 12 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2363](../functional_block_connector_header/example/example_2363/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP4 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2365](../functional_block_connector_header/example/example_2365/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-6"></a>
### Data only header · JP3 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2364](../functional_block_connector_header/example/example_2364/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-7"></a>
### VCC rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=939aad&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1–4 provide eight gate and drain paths. Gate resistors return to ground. The 2.2UH reference is an inductor.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino Mini gate control | Eight GPIO paths reach the gates of the four dual MOSFETs alongside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Input supply | The C3 positive node and ground reach the boost input. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Power rails | Shared contacts on GND, VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | Switched loads | Separate drain outputs from Q1 through Q4 reach this row. |
<!-- catalogue-blocks:end -->
