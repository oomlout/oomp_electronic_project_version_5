# Hardware/BusPirate-v3.6a

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 38 eligible references (63.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 48 footprints. The last render placed 23 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C10, C11 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C7, C8, C9 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED3, LED5, LED7 | 4 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PCB1 | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R4, R6, R7, R9 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP1 | M05X2SHD_SMD | 2X5-SHROUDED_SMD | No supported OOMP component family could be inferred. |
| R1 | 0.27 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | 0.27 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 0.27 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MIC5205 3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | PIC24FJ64GA002 | SSOP28 | No supported OOMP component family could be inferred. |
| U4 | MIC5205 5V0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U6 | 4066 | TSSOP14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Bus_Pirate)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [bus_adapter](../../navigation/board_pattern/interface/bus_adapter/README.md) / [sparkfun](../../navigation/board_pattern/interface/bus_adapter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Bus Piratea modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_347e59/README.md) | R12 10k (unmatched) |
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_347e59_b2](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_347e59_b2/README.md) | R2 10k (unmatched) |
| [B3 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [sparkfun](../../navigation/functional_block/configuration/resistor_network/sparkfun/README.md) / [spar_347e59_b3](../../navigation/functional_block/configuration/resistor_network/sparkfun/spar_347e59_b3/README.md) | R3 10k (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · PIC24FJ64GA002](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [pic24](../../navigation/functional_block/controller/microcontroller/pic24/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/pic24/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/controller/microcontroller/pic24/sparkfun/spar_347e59/README.md) | U3 PIC24FJ64GA002 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5205 3V3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_347e59/README.md) | U1 MIC5205 3V3 (unmatched) |
| [B6 · MIC5205 3V3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_347e59_b6](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_347e59_b6/README.md) | U2 MIC5205 3V3 (unmatched) |
| [B7 · MIC5205 5V0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_347e59_b7](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_347e59_b7/README.md) | U4 MIC5205 5V0 (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B38 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [sparkfun](../../navigation/functional_block/power_supply/ferrite/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/power_supply/ferrite/sparkfun/spar_347e59/README.md) | [L1 1A Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/analog/capacitor/sparkfun/spar_347e59/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_347e59_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_347e59_b9/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_347e59_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_347e59_b10/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_347e59_b11](../../navigation/functional_block/analog/capacitor/sparkfun/spar_347e59_b11/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_347e59_b12](../../navigation/functional_block/analog/capacitor/sparkfun/spar_347e59_b12/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_347e59/README.md) | [R1 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) (candidate) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_347e59_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_347e59_b14/README.md) | [R5 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) (candidate) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_347e59_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_347e59_b15/README.md) | [R8 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) (candidate) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_347e59_b16](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_347e59_b16/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_347e59_b17](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_347e59_b17/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_347e59_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_347e59_b18/README.md) | [R10 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/analog/resistor/sparkfun/spar_347e59/README.md) | [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_347e59_b20](../../navigation/functional_block/analog/resistor/sparkfun/spar_347e59_b20/README.md) | [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B21 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_347e59_b21](../../navigation/functional_block/analog/resistor/sparkfun/spar_347e59_b21/README.md) | [R11 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [sparkfun](../../navigation/functional_block/analog/switch/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/analog/switch/sparkfun/spar_347e59/README.md) | U6 4066 (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_347e59/README.md) | U5 FT232RL-BASICSSOP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · PIC programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/connector/header/sparkfun/spar_347e59/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B25 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/connector/header/io/sparkfun/spar_347e59/README.md) | JP1 M05X2SHD_SMD (unmatched) |
| [B26 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/connector/usb/sparkfun/spar_347e59/README.md) | J1 USB-MINIB-5PIN (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59/README.md) | LED2 DNP (unmatched) |
| [B28 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b28](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b28/README.md) | LED4 DNP (unmatched) |
| [B29 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b29](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b29/README.md) | LED6 DNP (unmatched) |
| [B30 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b30](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b30/README.md) | LED8 DNP (unmatched) |
| [B31 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b31](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b31/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) |
| [B32 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b32](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b32/README.md) | [LED3 RED](https://oom.lt/electronic_led_0603_red) |
| [B33 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b33](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b33/README.md) | [LED5 RED](https://oom.lt/electronic_led_0603_red) |
| [B34 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_347e59_b34](../../navigation/functional_block/indicator/status/sparkfun/spar_347e59_b34/README.md) | [LED7 RED](https://oom.lt/electronic_led_0603_red) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U5 handles USB serial for U3. U6 switches VEXTERN pull-ups. SW3V3 and SW5V0 have separate regulators.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

38 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | PIC programming | PGC, PGD and MCLR reach U3 with target VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Probe bus | MOSI, MISO, CLK and CS are shared probe lines. Check ADC, VEXTERN and switched supply selection. |
<!-- catalogue-blocks:end -->
