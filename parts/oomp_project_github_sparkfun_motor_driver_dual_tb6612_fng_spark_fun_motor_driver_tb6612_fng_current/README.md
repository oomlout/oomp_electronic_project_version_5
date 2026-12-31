# Hardware/SparkFun_Motor_Driver-TB6612FNG_v11

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_motor_driver_dual_tb6612_fng_spark_fun_motor_driver_tb6612_fng_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **5 of 6 eligible references (83.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 14 footprints. The last render placed 4 component models. Check model coverage for C3, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el`](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uF | EIA3528 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Motor_Driver-Dual_TB6612FNG)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69ca77) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_motor_driver_dual_tb6612_fng_spark_fun_motor_driver_tb6612_fng_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [motor](../../navigation/board_pattern/drive/motor/README.md) / [example_0011](../board_pattern_drive_motor/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SparkFun TB6612FNG v11 modules">](oomp_normalized/presentation/module_square.svg)

[Data only header](#circuit-1) | [Motor](#circuit-2) | [Motor header](#circuit-3) | [VCC rail bypass](#circuit-4) | [VM rail bypass](#circuit-5)

<a name="circuit-1"></a>
### Data only header · JP2 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69ca77&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [motor_control](../../navigation/functional_block/connector/header/motor_control/README.md) / [example_0001](../functional_block_connector_header_motor_control/example/example_0001/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 M0875_PERCENT_REDUCED](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-2"></a>
### Motor · U1 · TB6612FNG

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69ca77&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [dual_h_bridge](../../navigation/functional_block/drive/motor/dual_h_bridge/README.md) / [tb6612fng](../../navigation/functional_block/drive/motor/dual_h_bridge/tb6612fng/README.md) / [example_0001](../functional_block_drive_motor_dual_h_bridge_tb6612fng/example/example_0001/README.md) | [U1 TB6612FNG](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) |

<a name="circuit-3"></a>
### Motor header · JP1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motor header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69ca77&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [motor_outputs_power](../../navigation/functional_block/connector/header/motor_outputs_power/README.md) / [example_0001](../functional_block_connector_header_motor_outputs_power/example/example_0001/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 M0875_PERCENT_REDUCED](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-4"></a>
### VCC rail bypass · C2 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69ca77&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [logic](../../navigation/functional_block/power_supply/bypass/logic/README.md) / [example_0001](../functional_block_power_supply_bypass_logic/example/example_0001/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### VM rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · VM rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69ca77&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [motor](../../navigation/functional_block/power_supply/bypass/motor/README.md) / [example_0001](../functional_block_power_supply_bypass_motor/example/example_0001/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · C3 10uF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 carries both PWM channels and STBY. JP1 carries paired outputs and separate VM and VCC rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 46 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check overlapping header holes and pads, U1 fit and C3 polarity. Sheet voltage notes need verification.
<!-- catalogue-blocks:end -->
