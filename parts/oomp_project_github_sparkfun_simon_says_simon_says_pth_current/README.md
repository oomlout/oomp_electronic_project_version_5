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

OOMP matched **2 of 13 eligible references (15.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 23 footprints. The last render placed 2 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [game](../../navigation/board_pattern/input/game/README.md) / [sparkfun](../../navigation/board_pattern/input/game/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Simon Says PTH modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Audio](#audio-blocks) | [Programming](#programming-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · AA pair](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/battery/holder/sparkfun/spar_7658cb/README.md) | BAT1 AA (unmatched) · BAT2 AA (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buzzer switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/audio/buzzer/sparkfun/spar_7658cb/README.md) | SG1 BUZZER (unmatched) · S2 SWITCH-SPSTKIT (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Serial reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [dtr](../../navigation/functional_block/programming/reset/dtr/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/dtr/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/programming/reset/dtr/sparkfun/spar_7658cb/README.md) | C2 0.1uF (unmatched) · R1 10K (unmatched) |
| [B18 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/programming/isp/sparkfun/spar_7658cb/README.md) | JP3 AVR_SPI_PRG_6NS (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AVR-MEGA8-P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega8](../../navigation/functional_block/controller/microcontroller/atmega8/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega8/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/controller/microcontroller/atmega8/sparkfun/spar_7658cb/README.md) | IC1 AVR-MEGA8-P (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb/README.md) | JP10 JUMPER-2NOSILK (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b6](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b6/README.md) | JP11 JUMPER-2NOSILK (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b7](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b7/README.md) | JP2 JUMPER-2NOSILK (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b8](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b8/README.md) | JP5 JUMPER-2NOSILK (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b9](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b9/README.md) | JP6 JUMPER-2NOSILK (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b10](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b10/README.md) | JP7 JUMPER-2NOSILK (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b11](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b11/README.md) | JP8 JUMPER-2NOSILK (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_7658cb_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_7658cb_b12/README.md) | JP9 JUMPER-2NOSILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · AVR inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/connector/header/sparkfun/spar_7658cb/README.md) | [JP4 M08NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B14 · AVR serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7658cb_b14](../../navigation/functional_block/connector/header/sparkfun/spar_7658cb_b14/README.md) | [JP1 Serial](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [sparkfun](../../navigation/functional_block/input/illuminated_switch/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/input/illuminated_switch/sparkfun/spar_7658cb/README.md) | P1-0 BUTTONPAD-2X2SINGLEKIT (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7658cb/README.md) | C1 0.1uF (unmatched) |
| [B17 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7658cb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_7658cb](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_7658cb/README.md) | S1 Power (unmatched) |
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
