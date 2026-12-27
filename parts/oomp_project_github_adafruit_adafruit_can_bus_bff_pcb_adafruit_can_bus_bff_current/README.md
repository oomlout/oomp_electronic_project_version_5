# Adafruit CAN Bus BFF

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

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C22, C23 | 2 | [`electronic_capacitor_0402_47_pico_farad`](https://oom.lt/electronic_capacitor_0402_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C24, C25 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0402_120_ohm`](https://oom.lt/electronic_resistor_0402_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16, R17, R18 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | PESD1CAN_SOT23R | SOT23-R | Component family was inferred, but package size was not. |
| IC4 | MCP25625 | QFN28-ML_6X6MM | No supported OOMP component family could be inferred. |
| NEO0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Y2 | 16MHz 12pF | CRYSTAL_2.5X2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-CAN-Bus-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [can_bus](../../navigation/board_pattern/can_bus/README.md) / [spi](../../navigation/board_pattern/can_bus/spi/README.md) / [adafruit](../../navigation/board_pattern/can_bus/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit CAN Bus BFF modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Communication](#communication-blocks) | [Protection](#protection-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [adafruit](../../navigation/functional_block/clock/crystal_network/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/clock/crystal_network/adafruit/adaf_d66458/README.md) | Y2 16MHz 12pF (unmatched) · [C24 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C25 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CAN termination](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [termination](../../navigation/functional_block/communication/can/termination/README.md) / [adafruit](../../navigation/functional_block/communication/can/termination/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/communication/can/termination/adafruit/adaf_d66458/README.md) | [R14 120](https://oom.lt/electronic_resistor_0402_120_ohm) · SJ3 SOLDERJUMPER_CLOSED (unmatched) |
| [B6 · Mcp25625](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can](../../navigation/functional_block/communication/can/README.md) / [mcp25625](../../navigation/functional_block/communication/can/mcp25625/README.md) / [adafruit](../../navigation/functional_block/communication/can/mcp25625/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/communication/can/mcp25625/adafruit/adaf_d66458/README.md) | IC4 MCP25625 (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · CAN protection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [can](../../navigation/functional_block/protection/can/README.md) / [adafruit](../../navigation/functional_block/protection/can/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/protection/can/adafruit/adaf_d66458/README.md) | D1 PESD1CAN_SOT23R (unmatched) · [C22 47pF](https://oom.lt/electronic_capacitor_0402_47_pico_farad) · [C23 47pF](https://oom.lt/electronic_capacitor_0402_47_pico_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_d66458/README.md) | [R16 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_d66458_b5](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_d66458_b5/README.md) | [R18 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_d66458/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B8 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_d66458_b8](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_d66458_b8/README.md) | SJ5 SOLDERJUMPER (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/configuration/strap/adafruit/adaf_d66458/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_d66458_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_d66458_b10/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Can](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [can](../../navigation/functional_block/connector/can/README.md) / [adafruit](../../navigation/functional_block/connector/can/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/connector/can/adafruit/adaf_d66458/README.md) | NEO0 JST PH 3 (unmatched) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/connector/header/adafruit/adaf_d66458/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d66458_b13](../../navigation/functional_block/connector/header/adafruit/adaf_d66458_b13/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_00ebb6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_00ebb6/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66458&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_d66458](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_d66458/README.md) | [R17 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC4 joins TXCAN to TXD and RXCAN to RXD. SJ3 gates the 120 ohm R14 path. SJ4 and SJ5 link standby and interrupt.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 95 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
