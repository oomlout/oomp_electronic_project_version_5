# Adafruit Ethernet FeatherWing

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

OOMP matched **33 of 41 eligible references (80.5%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_6_8_nano_farad`](https://oom.lt/electronic_capacitor_0603_6_8_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8, C9, C10, C13, C15 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C12, C14 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_12400_ohm`](https://oom.lt/electronic_resistor_0603_12400_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R7, R8, R15 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9, R10, R11 | 4 | [`electronic_resistor_0603_49_9_ohm`](https://oom.lt/electronic_resistor_0603_49_9_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U$1 | W5500 | LQFP48 | No supported OOMP component family could be inferred. |
| X1 | RB1-125BAG1A | RJ45_PULSEJACK | No supported OOMP component family could be inferred. |
| Y1 | 25MHz | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Ethernet-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ethernet_feather_wing_pcb_adafruit_ethernet_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface_shield](../../navigation/board_pattern/interface_shield/README.md) / [ethernet](../../navigation/board_pattern/interface_shield/ethernet/README.md) / [adafruit](../../navigation/board_pattern/interface_shield/ethernet/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Ethernet Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Communication](#communication-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Ethernet clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/clock/crystal/adafruit/adaf_866b8d/README.md) | Y1 25MHz (unmatched) · [R2 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [C1 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C2 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Ethernet PHY port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [adafruit](../../navigation/functional_block/communication/ethernet/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/communication/ethernet/adafruit/adaf_866b8d/README.md) | X1 RB1-125BAG1A (unmatched) · [R4 49.9](https://oom.lt/electronic_resistor_0603_49_9_ohm) · [R9 49.9](https://oom.lt/electronic_resistor_0603_49_9_ohm) · [R10 49.9](https://oom.lt/electronic_resistor_0603_49_9_ohm) · [R11 49.9](https://oom.lt/electronic_resistor_0603_49_9_ohm) · [R12 10](https://oom.lt/electronic_resistor_0603_10_ohm) · [C3 6.8nF](https://oom.lt/electronic_capacitor_0603_6_8_nano_farad) · [C4 6.8nF](https://oom.lt/electronic_capacitor_0603_6_8_nano_farad) · [C5 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C6 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B13 · Ethernet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [adafruit](../../navigation/functional_block/communication/ethernet/adafruit/README.md) / [adaf_866b8d_b13](../../navigation/functional_block/communication/ethernet/adafruit/adaf_866b8d_b13/README.md) | U$1 W5500 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/analog/capacitor/adafruit/adaf_866b8d/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e20dae_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e20dae_b6/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_866b8d/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_866b8d_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_866b8d_b6/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_866b8d_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_866b8d_b7/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_866b8d_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_866b8d_b8/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_866b8d_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_866b8d_b9/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_866b8d_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_866b8d_b10/README.md) | [R1 12.4K](https://oom.lt/electronic_resistor_0603_12400_ohm) |
| [B11 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_866b8d/README.md) | [R13 470](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B12 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_866b8d_b12](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_866b8d_b12/README.md) | [R14 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/configuration/strap/adafruit/adaf_866b8d/README.md) | SJ4 SOLDERJUMPERCLOSED (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_866b8d_b15](../../navigation/functional_block/configuration/strap/adafruit/adaf_866b8d_b15/README.md) | SJ1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_866b8d_b16](../../navigation/functional_block/configuration/strap/adafruit/adaf_866b8d_b16/README.md) | SJ2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_866b8d_b17](../../navigation/functional_block/configuration/strap/adafruit/adaf_866b8d_b17/README.md) | SJ3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/connector/feather/adafruit/adaf_866b8d/README.md) | MS1 FEATHERWING_NODIM (unmatched) |
| [B19 · SPI and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/connector/header/adafruit/adaf_866b8d/README.md) | [JP2 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |
| [B20 · Ethernet control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_866b8d_b20](../../navigation/functional_block/connector/header/adafruit/adaf_866b8d_b20/README.md) | [JP1 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B21 · Feather supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_866b8d_b21](../../navigation/functional_block/connector/header/adafruit/adaf_866b8d_b21/README.md) | [JP4 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/input/switch/adafruit/adaf_866b8d/README.md) | SW1 KMR2 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/logic/buffer/adafruit/adaf_866b8d/README.md) | IC1 74AHC1G125 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b13/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_aee917](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_aee917/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b13/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b13/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b13/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae_b29](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae_b29/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B31 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_866b8d/README.md) | FB1 ferrite (unmatched) |
| [B32 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_866b8d_b32](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_866b8d_b32/README.md) | FB2 ferrite (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=866b8d&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_866b8d](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_866b8d/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Verify RB1-125BAG1A vs J0026D21BNL. IC1 gates MISO under CS. SJ1–3 set PMODE. SW1 resets the host.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 196 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B18) | Feather Ethernet controller | MISO_MCU, MOSI and SCK carry Ethernet controller traffic alongside power and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | SPI and control | MISO_MCU is gated through IC1. SCK and MOSI go to the W5500. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Ethernet control | CS, IRQ and RESET reach the W5500. SJ4 can connect CS to the host. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | Feather supply | VBAT and USB reach MS1 on separate nets. |
<!-- catalogue-blocks:end -->
