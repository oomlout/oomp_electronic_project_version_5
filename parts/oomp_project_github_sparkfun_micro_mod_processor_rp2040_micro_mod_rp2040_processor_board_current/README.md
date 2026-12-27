# Hardware/MicroMod-RP2040-ProcessorBoard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **27 of 31 eligible references (87.1%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 47 footprints. The last render placed 26 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C15 | 4 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5, C6, C7, C8, C9, C10, C12, C14, C29 | 10 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C11, C13 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R8, R9, R18 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |
| U1 | W25QXX128MBIT | WSON-8-6X5-SKINNY_CENTERPAD | No supported OOMP component family could be inferred. |
| U2 | FSUSB30MUX_MSOP10 | MSOP10 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | CRYSTAL-SMD-2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Processor-RP2040)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [micromod](../../navigation/board_pattern/mcu_breakout/micromod/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/micromod/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Micro Mod RP2040 Processor Board modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Interface](#interface-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/indicator/activity/sparkfun/spar_73492a/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RP2040](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/rp2040/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/controller/microcontroller/rp2040/sparkfun/spar_73492a/README.md) | [U3 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/analog/capacitor/sparkfun/spar_73492a/README.md) | [C11 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_73492a_b4](../../navigation/functional_block/analog/capacitor/sparkfun/spar_73492a_b4/README.md) | [C13 15pF](https://oom.lt/electronic_capacitor_0402_15_pico_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_73492a_b5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_73492a_b5/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_73492a/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_73492a_b7](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_73492a_b7/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_73492a_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_73492a_b8/README.md) | [R2 200OHM-0402T-1/16W-1%](https://oom.lt/electronic_resistor_0402_200_ohm) |
| [B9 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/analog/resistor/sparkfun/spar_73492a/README.md) | [R18 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B10 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_73492a_b10](../../navigation/functional_block/analog/resistor/sparkfun/spar_73492a_b10/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_73492a_b11](../../navigation/functional_block/analog/resistor/sparkfun/spar_73492a_b11/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B12 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_73492a_b12](../../navigation/functional_block/analog/resistor/sparkfun/spar_73492a_b12/README.md) | [R10 27](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B13 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_73492a_b13](../../navigation/functional_block/analog/resistor/sparkfun/spar_73492a_b13/README.md) | [R11 27](https://oom.lt/electronic_resistor_0402_27_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/clock/crystal/sparkfun/spar_73492a/README.md) | Y1 12MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Card edge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [sparkfun](../../navigation/functional_block/connector/card_edge/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/connector/card_edge/sparkfun/spar_73492a/README.md) | J1 MICROMOD-2222 (unmatched) |

### Interface blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Usb switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [usb_switch](../../navigation/functional_block/interface/usb_switch/README.md) / [sparkfun](../../navigation/functional_block/interface/usb_switch/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/interface/usb_switch/sparkfun/spar_73492a/README.md) | U2 FSUSB30MUX_MSOP10 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [sparkfun](../../navigation/functional_block/memory/flash/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/memory/flash/sparkfun/spar_73492a/README.md) | U1 W25QXX128MBIT (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C29 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a_b25](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a_b25/README.md) | [C15 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73492a&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_73492a_b25](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_73492a_b25/README.md) | [C4 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

USB_MUX_SIG selects the host or device data pair through U2. Check the selected role on the MicroMod edge.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 199 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
