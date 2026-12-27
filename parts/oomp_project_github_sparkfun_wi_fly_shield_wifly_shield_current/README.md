# Hardware/SparkFun_WiFly_Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 24 eligible references (70.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 33 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C3, C4 | 2 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED4 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8, R10 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 14.7456MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| R3 | 49k | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U2 | WIFLY_GSX | WIFLY_GSX | No supported OOMP component family could be inferred. |
| U3 | SC16IS750 | QFN-24 | No supported OOMP component family could be inferred. |
| U4 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/WiFly-Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio_shield](../../navigation/board_pattern/radio_shield/README.md) / [uart](../../navigation/board_pattern/radio_shield/uart/README.md) / [sparkfun](../../navigation/board_pattern/radio_shield/uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="WiFly Shield modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bridge clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/clock/crystal/sparkfun/spar_9b7230/README.md) | Q1 14.7456MHz (unmatched) · [C3 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [C4 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [R9 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/indicator/activity/sparkfun/spar_9b7230/README.md) | [LED1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 220](https://oom.lt/electronic_resistor_0402_220_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9b7230_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_9b7230_b3/README.md) | [LED4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 220](https://oom.lt/electronic_resistor_0402_220_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9b7230_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_9b7230_b4/README.md) | [LED3 RED](https://oom.lt/electronic_led_0603_red) · [R6 220](https://oom.lt/electronic_resistor_0402_220_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9b7230_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_9b7230_b5/README.md) | [LED2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R5 220](https://oom.lt/electronic_resistor_0402_220_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_9b7230/README.md) | U4 3.3V (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_9b7230/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_9b7230_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_9b7230_b8/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_9b7230_b9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_9b7230_b9/README.md) | [R3 49k](https://oom.lt/electronic_resistor_0402_49000_ohm) (candidate) |
| [B10 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/analog/resistor/sparkfun/spar_9b7230/README.md) | [R1 22k](https://oom.lt/electronic_resistor_0402_22000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Wifly](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [wifly](../../navigation/functional_block/communication/radio/wifly/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/wifly/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/communication/radio/wifly/sparkfun/spar_9b7230/README.md) | U2 WIFLY_GSX (unmatched) |
| [B12 · Sc16is750](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [sc16is750](../../navigation/functional_block/communication/uart/sc16is750/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/sc16is750/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/communication/uart/sc16is750/sparkfun/spar_9b7230/README.md) | U3 SC16IS750 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/configuration/strap/sparkfun/spar_9b7230/README.md) | JP1 JUMPER-2SMD-NO (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9b7230_b14](../../navigation/functional_block/configuration/strap/sparkfun/spar_9b7230_b14/README.md) | JP2 JUMPER-2SMD-NO (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9b7230_b15](../../navigation/functional_block/configuration/strap/sparkfun/spar_9b7230_b15/README.md) | JP3 JUMPER-2SMD-NO (unmatched) |
| [B16 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9b7230_b16](../../navigation/functional_block/configuration/strap/sparkfun/spar_9b7230_b16/README.md) | JP4 JUMPER-2SMD-NO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/connector/arduino/sparkfun/spar_9b7230/README.md) | U1 ARDUINO_SHIELD (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/input/switch/sparkfun/spar_9b7230/README.md) | S1 TAC_SWITCHSMD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_9b7230](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_9b7230/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary originals. The SC16IS750 bridges to the WiFly module. Check the four sensor and PIO links before use.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 151 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B17) | Arduino radio interface | SPI clock and data accompany CS. RX and TX have no peers. Verify D7 and D8 separately. |
<!-- catalogue-blocks:end -->
