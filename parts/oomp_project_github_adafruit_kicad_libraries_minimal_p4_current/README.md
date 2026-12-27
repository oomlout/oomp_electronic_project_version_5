# design_blocks/Espressif.kicad_blocks/Minimal P4 V3.kicad_block/Minimal P4 V3

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board |
| :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **38 of 45 eligible references (84.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 45 footprints. The last render placed 38 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C42 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5 | 2 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C8, C9, C12, C13, C15, C16, C21, C23, C24, C25, C26, C31, C32, C33, C40 | 17 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C14, C20, C28 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C17, C18, C27, C29, C30 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C41 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R39 | 3 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R28, R200 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | 2.2uH | Inductor_SMD:L_1008_2520Metric | Component family was inferred, but package size was not. |
| R1 | 499k | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 499k | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | TLV62569DBV | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | ~ | Espressif:ESP32-P4 | No supported OOMP component family could be inferred. |
| U3 | W25Q128JVS | Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4.3mm | No supported OOMP component family could be inferred. |
| Y1 | 40MHz(+-10 ppm) C501798 | Crystal:Crystal_SMD_2016-4Pin_2.0x1.6mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/kicad-libraries)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Minimal P4 modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Controller](#controller-blocks) | [Memory](#memory-blocks) | [Clock](#clock-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B2 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b2/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B3 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b3](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b3/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B4 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b4/README.md) | [C17 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b7/README.md) | [C23 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b11](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b11/README.md) | [C3 22uF](https://oom.lt/electronic_capacitor_0603_22_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b12/README.md) | [C32 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_12377b_b16](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_12377b_b16/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · Inductor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [adafruit](../../navigation/functional_block/power_supply/inductor/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/power_supply/inductor/adafruit/adaf_12377b/README.md) | L1 2.2uH (unmatched) |
| [B25 · Switching converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [adafruit](../../navigation/functional_block/power_supply/switching_converter/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/power_supply/switching_converter/adafruit/adaf_12377b/README.md) | U1 TLV62569DBV (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b/README.md) | [C18 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b6/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b8](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b8/README.md) | [C25 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b9](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b9/README.md) | [C26 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b10](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b10/README.md) | [C27 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b13/README.md) | [C33 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b14/README.md) | [C4 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_12377b_b15](../../navigation/functional_block/analog/capacitor/adafruit/adaf_12377b_b15/README.md) | [C5 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_12377b/README.md) | [R1 499k](https://oom.lt/electronic_resistor_0402_499000_ohm) (candidate) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_12377b_b19](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_12377b_b19/README.md) | [R2 499k](https://oom.lt/electronic_resistor_0402_499000_ohm) (candidate) |
| [B20 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_12377b_b20](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_12377b_b20/README.md) | [R200 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_12377b_b21](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_12377b_b21/README.md) | [R28 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B22 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/analog/resistor/adafruit/adaf_12377b/README.md) | [R3 0](https://oom.lt/electronic_resistor_0402_0_ohm) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_12377b_b23](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_12377b_b23/README.md) | [R39 0](https://oom.lt/electronic_resistor_0402_0_ohm) |
| [B24 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_12377b_b24](../../navigation/functional_block/analog/resistor/adafruit/adaf_12377b_b24/README.md) | [R4 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Microcontroller](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/controller/microcontroller/adafruit/adaf_12377b/README.md) | U2 ~ (unmatched) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C16 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C20 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C21 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C24 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C28 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C29 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C40 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C41 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) · [C42 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/memory/flash/adafruit/adaf_12377b/README.md) | U3 W25Q128JVS (unmatched) · [C30 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C31 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_12377b](../../navigation/functional_block/clock/crystal/adafruit/adaf_12377b/README.md) | [Y1 40MHz(+-10 ppm) C501798](https://oom.lt/electronic_crystal_2016_surface_mount_4_pin_40_mhz_20_pf) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Minimal P4 V3 is an isolated library sheet. All 94 local groups agree, including 17 generated unconnected groups. U2 value is empty in source and ~ on PCB. Parent connections remain unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 204 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Keep the block local to its source sheet. Require an actual host design for board boundaries and external wiring.
<!-- catalogue-blocks:end -->
