# Adafruit RGB Matrix Bonnet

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

OOMP matched **5 of 15 eligible references (33.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_25_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R13 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC3 | MAX4866T | SOT23-6 | No supported OOMP component family could be inferred. |
| JP15 | HEADER-2X8_SHROUDED | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| MATRIX_PWR0 | PINHEAD | TERMBLOCK508 | No supported OOMP component family could be inferred. |
| Q1 | AON3414 | POWERPAK-1212-8 | Component family was inferred, but package size was not. |
| Q2 | AON7401 | POWERDI3333 | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| U3 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U5 | 74AHCT245 | TSSOP20 | No supported OOMP component family could be inferred. |
| X1 | 2.1mm DC | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-RGB-Matrix-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_rgb_matrix_bonnet_pcb_adafruit_rgb_matrix_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [matrix](../../navigation/board_pattern/display_shield/matrix/README.md) / [adafruit](../../navigation/board_pattern/display_shield/matrix/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit RGB Matrix Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Protection](#protection-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks)

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Matrix supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [power_input](../../navigation/functional_block/protection/power_input/README.md) / [adafruit](../../navigation/functional_block/protection/power_input/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/protection/power_input/adafruit/adaf_cdefc3/README.md) | IC3 MAX4866T (unmatched) · Q1 AON3414 (unmatched) · Q2 AON7401 (unmatched) · [R13 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/indicator/status/power/adafruit/adaf_cdefc3/README.md) | [D2 green](https://oom.lt/electronic_led_0805_green) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/analog/diode/adafruit/adaf_cdefc3/README.md) | [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/configuration/strap/adafruit/adaf_cdefc3/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/connector/contact/adafruit/adaf_cdefc3/README.md) | X1 2.1mm DC (unmatched) |
| [B6 · Pi buses and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f00edd_b15](../../navigation/functional_block/connector/header/adafruit/adaf_f00edd_b15/README.md) | [CONN1 HEADER-1X25](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_25_pin) |
| [B7 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dbeb55_b5](../../navigation/functional_block/connector/header/adafruit/adaf_dbeb55_b5/README.md) | [JP1 HEADER-1X376MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B8 · RGB matrix](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/connector/header/adafruit/adaf_cdefc3/README.md) | JP15 HEADER-2X8_SHROUDED (unmatched) |
| [B9 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_cdefc3/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |
| [B10 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/connector/power/adafruit/adaf_cdefc3/README.md) | MATRIX_PWR0 PINHEAD (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_cdefc3](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_cdefc3/README.md) | U3 74AHCT245 (unmatched) |
| [B12 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cdefc3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_cdefc3_b12](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_cdefc3_b12/README.md) | U5 74AHCT245 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check 74AHCT245 vs 74LCX245. IC3 drives Q1 and Q2. X1 pads align with slots. SJ1 selects address E.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 196 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B6) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Power rails | Shared contacts on +5V, 3.3V, GND. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B8) | RGB matrix | Data and address lines share CLK and LAT. Check the E selection link. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B9) | Pi matrix display I/O | Pi GPIO positions feed the matrix control and parallel data paths alongside power and ground. |
<!-- catalogue-blocks:end -->
