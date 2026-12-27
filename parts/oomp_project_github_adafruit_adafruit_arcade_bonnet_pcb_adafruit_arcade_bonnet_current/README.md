# Adafruit Arcade Bonnet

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

OOMP matched **19 of 30 eligible references (63.3%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JOY1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP6, JP7, JP8, JP9, JP10 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B0 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B1 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B2 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B3 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B4 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| B5 | CON_JST_XH_2PIN-SM4 | JST-XH-2-SM4 | No supported OOMP component family could be inferred. |
| IC1 | MCP23017ML | QFN28-ML_6X6MM | No supported OOMP component family could be inferred. |
| IC2 | LM339P | TSSOP14 | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_BPLUS_PHAT | PI_BONNET | PCB pad count or mounting type conflicts with the inferred part. |
| SPKR0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| U1 | MAX98357A | QFN16_3MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Arcade-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [shield](../../navigation/board_pattern/input/shield/README.md) / [arcade](../../navigation/board_pattern/input/shield/arcade/README.md) / [adafruit](../../navigation/board_pattern/input/shield/arcade/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Arcade Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Audio](#audio-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Joystick thresholds](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [comparator](../../navigation/functional_block/analog/comparator/README.md) / [adafruit](../../navigation/functional_block/analog/comparator/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/analog/comparator/adafruit/adaf_2ad0b3/README.md) | IC2 LM339P (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2ad0b3/README.md) | [R4 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_2ad0b3/README.md) | [D1 red](https://oom.lt/electronic_led_0805_red) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/audio/amplifier/adafruit/adaf_2ad0b3/README.md) | U1 MAX98357A (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Mcp23017](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [mcp23017](../../navigation/functional_block/communication/io_expander/mcp23017/README.md) / [adafruit](../../navigation/functional_block/communication/io_expander/mcp23017/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/communication/io_expander/mcp23017/adafruit/adaf_2ad0b3/README.md) | IC1 MCP23017ML (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/configuration/strap/adafruit/adaf_2ad0b3/README.md) | SJ1 ADDR (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_2ad0b3_b7](../../navigation/functional_block/configuration/strap/adafruit/adaf_2ad0b3_b7/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Arcade switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3/README.md) | [JP10 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Arcade switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b9](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b9/README.md) | [JP4 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Arcade switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b10](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b10/README.md) | [JP6 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B11 · Arcade switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b11](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b11/README.md) | [JP7 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · Arcade switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b12](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b12/README.md) | [JP8 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Arcade switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b13](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b13/README.md) | [JP9 HEADER-1X2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Pi signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9e0caa](../../navigation/functional_block/connector/header/adafruit/adaf_9e0caa/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B15 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b15](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b15/README.md) | [JP2 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B16 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b15](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b15/README.md) | [JP3 HEADER-1X3ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B17 · Joystick axes](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b17](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b17/README.md) | [JP1 HEADER-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B18 · Joystick contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2ad0b3_b18](../../navigation/functional_block/connector/header/adafruit/adaf_2ad0b3_b18/README.md) | [JOY1 HEADER-1X5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B19 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_2ad0b3/README.md) | RPI1 RASPBERRYPI_BPLUS_PHAT (unmatched) |
| [B20 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/connector/jst/adafruit/adaf_2ad0b3/README.md) | B0 CON_JST_XH_2PIN-SM4 (unmatched) |
| [B21 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_2ad0b3_b21](../../navigation/functional_block/connector/jst/adafruit/adaf_2ad0b3_b21/README.md) | B1 CON_JST_XH_2PIN-SM4 (unmatched) |
| [B22 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_2ad0b3_b22](../../navigation/functional_block/connector/jst/adafruit/adaf_2ad0b3_b22/README.md) | B2 CON_JST_XH_2PIN-SM4 (unmatched) |
| [B23 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_2ad0b3_b23](../../navigation/functional_block/connector/jst/adafruit/adaf_2ad0b3_b23/README.md) | B3 CON_JST_XH_2PIN-SM4 (unmatched) |
| [B24 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_2ad0b3_b24](../../navigation/functional_block/connector/jst/adafruit/adaf_2ad0b3_b24/README.md) | B4 CON_JST_XH_2PIN-SM4 (unmatched) |
| [B25 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_2ad0b3_b25](../../navigation/functional_block/connector/jst/adafruit/adaf_2ad0b3_b25/README.md) | B5 CON_JST_XH_2PIN-SM4 (unmatched) |
| [B26 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_2ad0b3](../../navigation/functional_block/connector/terminal/adafruit/adaf_2ad0b3/README.md) | SPKR0 3.5mm (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7cf135](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7cf135/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ad0b3&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC2 compares the joystick axes to two divider thresholds. IC1 handles buttons. U1 uses digital audio.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B8) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B11) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B12) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B13) | Arcade switch | Each B1 line reaches the expander with a ground contact. |
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B14) | Pi signal row | BCLK, LRCLK and DIN serve U1. SCL/SDA, SPI, serial and GPIO share the row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Ground access | Shared contacts on GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Ground access | Shared contacts on GND. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Joystick axes | XOUT and YOUT reach IC2. |
| [JOY1](oomp_normalized/presentation/functional_blocks.html#B18) | Joystick contacts | J1_0–3 and ground reach the direction inputs. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B19) | Pi arcade inputs and audio | GPIO lines share the Pi rows with the BCLK, LRCLK and DIN digital audio path. |
<!-- catalogue-blocks:end -->
