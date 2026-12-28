# Hardware/Simon-PTH

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_simon_says_simon_says_pth_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **2 of 13 eligible references (15.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 23 footprints. The last render placed 2 component models. Check model coverage for S1, BAT1, P1-0, S2, BAT2, SG1, C2, IC1, JP3, C1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| BAT2 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| IC1 | AVR-MEGA8-P | DIL28-3-SIMON-KIT | No supported OOMP component family could be inferred. |
| JP3 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| P1-0 | BUTTONPAD-2X2SINGLEKIT | BUTTONPAD-2X2SINGLE-KIT | No supported OOMP component family could be inferred. |
| R1 | 10K | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S1 | Power | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPSTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| SG1 | BUZZER | BUZZER-12MM-KIT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Simon-Says)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_simon_says_simon_says_pth_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [game](../../navigation/board_pattern/input/game/README.md) / [example_0001](../board_pattern_input_game/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Simon Says PTH modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0212/README.md) · [UART](../interface_digital_uart/example/example_0250/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0173/README.md) |

**Still to verify** · Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

[Holder](#circuit-1) | [Buzzer](#circuit-2) | [Reset](#circuit-3) | [Microcontroller](#circuit-4) | [Strap](#circuit-5) | [GPIO header](#circuit-6) | [UART header](#circuit-7) | [Illuminated switch](#circuit-8) | [3.3V rail bypass](#circuit-9) | [Input switch](#circuit-10) | [Isp](#circuit-11)

<a name="circuit-1"></a>
### Holder · BAT1 · AA

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Holder · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [example_0003](../functional_block_battery_holder/example/example_0003/README.md) | BAT1 AA (unmatched) · BAT2 AA (unmatched) |

<a name="circuit-2"></a>
### Buzzer · SG1 · BUZZER

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buzzer · SG1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0016](../functional_block_audio_buzzer/example/example_0016/README.md) | SG1 BUZZER (unmatched) · S2 SWITCH-SPSTKIT (unmatched) |

<a name="circuit-3"></a>
### Reset · C2 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reset · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [dtr](../../navigation/functional_block/programming/reset/dtr/README.md) / [example_0004](../functional_block_programming_reset_dtr/example/example_0004/README.md) | C2 0.1uF (unmatched) · R1 10K (unmatched) |

<a name="circuit-4"></a>
### Microcontroller · IC1 · AVR-MEGA8-P

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega8](../../navigation/functional_block/controller/microcontroller/atmega8/README.md) / [example_0001](../functional_block_controller_microcontroller_atmega8/example/example_0001/README.md) | IC1 AVR-MEGA8-P (unmatched) |

<a name="circuit-5"></a>
### Strap · 8 × JUMPER-2NOSILK

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0747](../functional_block_configuration_strap/example/example_0747/README.md) | JP10 JUMPER-2NOSILK (unmatched) |
| [B6 · Strap · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0751](../functional_block_configuration_strap/example/example_0751/README.md) | JP11 JUMPER-2NOSILK (unmatched) |
| [B7 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0752](../functional_block_configuration_strap/example/example_0752/README.md) | JP2 JUMPER-2NOSILK (unmatched) |
| [B8 · Strap · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0753](../functional_block_configuration_strap/example/example_0753/README.md) | JP5 JUMPER-2NOSILK (unmatched) |
| [B9 · Strap · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0754](../functional_block_configuration_strap/example/example_0754/README.md) | JP6 JUMPER-2NOSILK (unmatched) |
| [B10 · Strap · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0748](../functional_block_configuration_strap/example/example_0748/README.md) | JP7 JUMPER-2NOSILK (unmatched) |
| [B11 · Strap · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0749](../functional_block_configuration_strap/example/example_0749/README.md) | JP8 JUMPER-2NOSILK (unmatched) |
| [B12 · Strap · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0750](../functional_block_configuration_strap/example/example_0750/README.md) | JP9 JUMPER-2NOSILK (unmatched) |

<a name="circuit-6"></a>
### GPIO header · JP4 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2127](../functional_block_connector_header/example/example_2127/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 M08NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-7"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2128](../functional_block_connector_header/example/example_2128/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 Serial](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### Illuminated switch · P1-0 · BUTTONPAD-2X2SINGLEKIT

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Illuminated switch · P1-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0005](../functional_block_input_illuminated_switch/example/example_0005/README.md) | P1-0 BUTTONPAD-2X2SINGLEKIT (unmatched) |

<a name="circuit-9"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1163](../functional_block_power_supply_bypass/example/example_1163/README.md) | C1 0.1uF (unmatched) |

<a name="circuit-10"></a>
### Input switch · S1 · Power

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0030](../functional_block_power_supply_input_switch/example/example_0030/README.md) | S1 Power (unmatched) |

<a name="circuit-11"></a>
### Isp · JP3 · AVR_SPI_PRG_6NS

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Isp · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0020](../functional_block_programming_isp/example/example_0020/README.md) | JP3 AVR_SPI_PRG_6NS (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary Eagle. Converted MISO shares BUTTON_BLUE and SCK shares LED_BLUE. Eight jumper positions could ground LED signals. Verify assembly.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 98 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | AVR inputs | A0 to A5 reach IC1 PC0 to PC5. No wired I²C peers. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | AVR serial | RX-I and TX-O reach IC1. DTR couples to RESET via C2. |
<!-- catalogue-blocks:end -->
