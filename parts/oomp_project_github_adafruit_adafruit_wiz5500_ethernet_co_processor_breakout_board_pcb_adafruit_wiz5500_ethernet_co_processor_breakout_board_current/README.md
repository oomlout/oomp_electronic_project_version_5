# Adafruit-Wiz5500-Ethernet-Co-Processor-Breakout-Board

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

OOMP matched **38 of 44 eligible references (86.4%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 80 other references. The PCB contains 71 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_6_8_nano_farad`](https://oom.lt/electronic_capacitor_0402_6_8_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8, C9, C10, C13, C15 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C12, C14, C16 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1, FB2 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R7, R8, R15 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9, R10, R11 | 4 | [`electronic_resistor_0402_49_9_ohm`](https://oom.lt/electronic_resistor_0402_49_9_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$48, U$50, U$51, U$52 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 74AHC1G125 | SOT23-5L | No supported OOMP component family could be inferred. |
| R1 | 12.4K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| U1 | 74HC4050PWR | TSSOP16 | No supported OOMP component family could be inferred. |
| U$1 | W5500 | LQFP48 | No supported OOMP component family could be inferred. |
| X1 | RB1-125BAG1A | RJ45_PULSEJACK | Component family was inferred, but package size was not. |
| Y1 | 25MHz 8pF | CRYSTAL_2X1.6 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Wiz5500-Ethernet-Co-Processor-Breakout-Board-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [ethernet](../../navigation/board_pattern/ethernet/README.md) / [spi](../../navigation/board_pattern/ethernet/spi/README.md) / [adafruit](../../navigation/board_pattern/ethernet/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Wiz5500 Ethernet Co Processor Breakout Board modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [adafruit](../../navigation/functional_block/clock/crystal_network/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/clock/crystal_network/adafruit/adaf_e20dae/README.md) | Y1 25MHz 8pF (unmatched) · [C1 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) · [C2 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) · [R2 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Ethernet RX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [rx](../../navigation/functional_block/communication/ethernet/rx/README.md) / [adafruit](../../navigation/functional_block/communication/ethernet/rx/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/communication/ethernet/rx/adafruit/adaf_e20dae/README.md) | [R10 49.9](https://oom.lt/electronic_resistor_0402_49_9_ohm) · [R11 49.9](https://oom.lt/electronic_resistor_0402_49_9_ohm) · [C3 6.8nF](https://oom.lt/electronic_capacitor_0402_6_8_nano_farad) · [C4 6.8nF](https://oom.lt/electronic_capacitor_0402_6_8_nano_farad) · [C5 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B3 · Ethernet TX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [tx](../../navigation/functional_block/communication/ethernet/tx/README.md) / [adafruit](../../navigation/functional_block/communication/ethernet/tx/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/communication/ethernet/tx/adafruit/adaf_e20dae/README.md) | [R4 49.9](https://oom.lt/electronic_resistor_0402_49_9_ohm) · [R9 49.9](https://oom.lt/electronic_resistor_0402_49_9_ohm) · [R12 10](https://oom.lt/electronic_resistor_0402_10_ohm) · [C6 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B16 · 74ahc1g125](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74ahc1g125](../../navigation/functional_block/communication/buffer/74ahc1g125/README.md) / [adafruit](../../navigation/functional_block/communication/buffer/74ahc1g125/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/communication/buffer/74ahc1g125/adafruit/adaf_e20dae/README.md) | IC1 74AHC1G125 (unmatched) |
| [B17 · Ethernet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [ethernet](../../navigation/functional_block/communication/ethernet/README.md) / [adafruit](../../navigation/functional_block/communication/ethernet/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/communication/ethernet/adafruit/adaf_e20dae/README.md) | U$1 W5500 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_e20dae/README.md) | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bb6eef](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bb6eef/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae_b29](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae_b29/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B31 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_db9d54/README.md) | [FB1 ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |
| [B32 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e20dae/README.md) | [FB2 ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e20dae/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e20dae_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e20dae_b6/README.md) | [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae_b8](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae_b8/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae_b9/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae_b10/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae_b11](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae_b11/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae_b12/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e20dae_b13](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e20dae_b13/README.md) | [R1 12.4K](https://oom.lt/electronic_resistor_0402_12400_ohm) (candidate) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/analog/resistor/adafruit/adaf_e20dae/README.md) | [R13 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_e20dae_b15](../../navigation/functional_block/analog/resistor/adafruit/adaf_e20dae_b15/README.md) | [R14 470](https://oom.lt/electronic_resistor_0402_470_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/configuration/strap/adafruit/adaf_e20dae/README.md) | SJ1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B19 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e20dae_b19](../../navigation/functional_block/configuration/strap/adafruit/adaf_e20dae_b19/README.md) | SJ2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B20 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e20dae_b20](../../navigation/functional_block/configuration/strap/adafruit/adaf_e20dae_b20/README.md) | SJ3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Ethernet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ethernet](../../navigation/functional_block/connector/ethernet/README.md) / [adafruit](../../navigation/functional_block/connector/ethernet/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/connector/ethernet/adafruit/adaf_e20dae/README.md) | X1 RB1-125BAG1A (unmatched) |
| [B22 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/connector/header/adafruit/adaf_e20dae/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/README.md) / [adaf_e20dae](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/adaf_e20dae/README.md) | U1 74HC4050PWR (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 drives MOSI, CS, SCK and RST to the 3V domain. IC1 returns MISO to MISO_MCU under CS_3V. R10 and R11 meet at RCT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

32 blocks · 167 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
- FB2 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
<!-- catalogue-blocks:end -->
