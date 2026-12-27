# menta

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **10 of 31 eligible references (32.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 60 footprints. The last render placed 6 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP1, JP2, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR_SEL0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 10uF/25V | E2,5-6 | Component family was inferred, but package size was not. |
| C4 | 100/6VuF | E2,5-6 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C6 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C7 | 100/6VuF | E2,5-6 | Component family was inferred, but package size was not. |
| D1 | 1N4001 | DO41-10 | Component family was inferred, but package size was not. |
| D2 | LED3MM | LED3MM | Component family was inferred, but package size was not. |
| D3 | Green | LED3MM | Component family was inferred, but package size was not. |
| IC1 | ATMEGA168P | DIL28_3 | No supported OOMP component family could be inferred. |
| IC2 | MCP1700INLINE | TO92-INLINE | No supported OOMP component family could be inferred. |
| IC3 | 78T05 | TO220H | No supported OOMP component family could be inferred. |
| J1 | 2.1MMJACK | PJ-102A | No supported OOMP component family could be inferred. |
| JP3 | PINHD-2X3 | 2X03 | No supported OOMP component family could be inferred. |
| R1 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 1.0 K | 0207_10 | Component family was inferred, but package size was not. |
| S1 | RESET | B3F-10XX | No supported OOMP component family could be inferred. |
| U$2 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |
| X1 | 16.00MHz | CERM_OSC | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **799 DRC violations** (543 errors and 256 warnings) and **21 unconnected items**. 20 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Menta-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/avr/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Menta modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/programming/reset/adafruit/adaf_a8a860/README.md) | S1 RESET (unmatched) · R1 10K (unmatched) · C6 0.1uF (unmatched) |
| [B22 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [adafruit](../../navigation/functional_block/programming/isp/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/programming/isp/adafruit/adaf_a8a860/README.md) | JP3 PINHD-2X3 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/indicator/activity/adafruit/adaf_a8a860/README.md) | D3 Green (unmatched) · R3 1.0 K (unmatched) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/indicator/status/power/adafruit/adaf_a8a860/README.md) | D2 LED3MM (unmatched) · R2 1.0 K (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA168P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega168/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/controller/microcontroller/atmega168/adafruit/adaf_a8a860/README.md) | IC1 ATMEGA168P (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 7805T](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [7805](../../navigation/functional_block/power_supply/linear_regulator/7805/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/7805/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/power_supply/linear_regulator/7805/adafruit/adaf_a8a860/README.md) | IC3 7805T (unmatched) |
| [B6 · MCP1700INLINE](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mcp1700](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/adafruit/adaf_a8a860/README.md) | IC2 MCP1700INLINE (unmatched) · C7 100/6VuF (unmatched) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a8a860/README.md) | C1 0.1uF (unmatched) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a8a860_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a8a860_b17/README.md) | C2 0.1uF (unmatched) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a8a860_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a8a860_b18/README.md) | C5 0.1uF (unmatched) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a8a860_b19](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a8a860_b19/README.md) | C4 100/6VuF (unmatched) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_a8a860_b20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_a8a860_b20/README.md) | C3 10uF/25V (unmatched) |
| [B21 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [adafruit](../../navigation/functional_block/power_supply/rail_selector/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/power_supply/rail_selector/adafruit/adaf_a8a860/README.md) | [PWR_SEL0 PINHD-1X3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/analog/diode/adafruit/adaf_a8a860/README.md) | D1 1N4001 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/clock/resonator/adafruit/adaf_a8a860/README.md) | X1 16.00MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/connector/arduino/adafruit/adaf_a8a860/README.md) | U$2 ARDUINO-NOHOLE (unmatched) |
| [B10 · Analog inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/connector/header/adafruit/adaf_a8a860/README.md) | [JP1 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B11 · Power and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a8a860_b11](../../navigation/functional_block/connector/header/adafruit/adaf_a8a860_b11/README.md) | [JP2 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a8a860_b12](../../navigation/functional_block/connector/header/adafruit/adaf_a8a860_b12/README.md) | [JP4 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B13 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a8a860_b13](../../navigation/functional_block/connector/header/adafruit/adaf_a8a860_b13/README.md) | [JP5 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B14 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/connector/power/adafruit/adaf_a8a860/README.md) | J1 2.1MMJACK (unmatched) |
| [B15 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8a860&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [adafruit](../../navigation/functional_block/connector/uart/adafruit/README.md) / [adaf_a8a860](../../navigation/functional_block/connector/uart/adafruit/adaf_a8a860/README.md) | [JP7 PINHD-1X6CLEAN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 carries analog inputs, JP4 and JP5 bring out digital lines, JP3 takes ISP and JP7 takes UART with RTS reset coupling. JP2 repeats reset and supply contacts. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 141 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Review the 107 copper-only groups in the prototype area before whole-board reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Power and reset | The shield row repeats RST alongside +3V3, +5V, +9V and two returns. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | SPI access | Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B13) | UART serial | Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes GND, RTS#, RXD, TXD, USB_5V · connects to IC1 ATMEGA168P / U$2 ARDUINO-NOHOLE |
| [PWR_SEL0](oomp_normalized/presentation/functional_blocks.html#B21) | 5V source selection | The selector exposes +5V, USB_5V and the 7805 output. Selection is unknown. |
<!-- catalogue-blocks:end -->
