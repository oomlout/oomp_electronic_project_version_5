# Metro Mini Rev B

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 28 eligible references (71.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 41 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| AD0, AD1 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C1, C2, C3, C12 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5, C6, C8, C10 | 5 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4, D5 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| IOL0, POWER1 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| ON0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2 | 1 | [`electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R8 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| RESET0 | KMR2 | BTN_KMR2_4.6X2.8 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MIC5225-5.0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328P | MLF32-TH | No supported OOMP component family could be inferred. |
| U3 | CP2104 | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| U4 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | 20329 | 4UCONN_20329_V2 | No supported OOMP component family could be inferred. |
| Y2 | CSTCE16M0V53-R0 16MHZ | RESONATOR | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **189 DRC violations** (62 errors and 127 warnings) and **28 unconnected items**. 12 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-METRO-328-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/avr/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Metro Mini modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Configuration](#configuration-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/programming/reset/adafruit/adaf_ab207e/README.md) | RESET0 KMR2 (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_ab207e/README.md) | [R2 1K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega328/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/controller/microcontroller/atmega328/adafruit/adaf_ab207e/README.md) | U2 ATMEGA328P (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_ab207e/README.md) | U4 MIC5225-3.3 (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B5 · MIC5225-5.0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522550](../../navigation/functional_block/power_supply/linear_regulator/mic522550/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522550/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/power_supply/linear_regulator/mic522550/adafruit/adaf_ab207e/README.md) | U1 MIC5225-5.0 (unmatched) · [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ab207e/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B22 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [adafruit](../../navigation/functional_block/power_supply/rail_selector/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/power_supply/rail_selector/adafruit/adaf_ab207e/README.md) | VSELECT0 SOLDERJUMPER_2WAY (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/analog/capacitor/adafruit/adaf_ab207e/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_0bd6e5](../../navigation/functional_block/analog/diode/adafruit/adaf_0bd6e5/README.md) | [D3 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B8 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [adafruit](../../navigation/functional_block/analog/reference_filter/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/analog/reference_filter/adafruit/adaf_ab207e/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B9 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_ab207e/README.md) | [R11 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/clock/resonator/adafruit/adaf_ab207e/README.md) | Y2 CSTCE16M0V53-R0 16MHZ (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Cp2104](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2104](../../navigation/functional_block/communication/usb_uart/cp2104/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/cp2104/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/communication/usb_uart/cp2104/adafruit/adaf_ab207e/README.md) | U3 CP2104 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/connector/header/adafruit/adaf_ab207e/README.md) | [AD0 20609](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab207e_b13](../../navigation/functional_block/connector/header/adafruit/adaf_ab207e_b13/README.md) | [AD1 20609](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · Digital I/O and serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab207e_b14](../../navigation/functional_block/connector/header/adafruit/adaf_ab207e_b14/README.md) | [IOL0 20610](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B15 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ab207e_b15](../../navigation/functional_block/connector/header/adafruit/adaf_ab207e_b15/README.md) | [POWER1 20610](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B16 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/connector/usb/adafruit/adaf_ab207e/README.md) | X1 20329 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_ab207e](../../navigation/functional_block/indicator/status/adafruit/adaf_ab207e/README.md) | [ON0 GREEN](https://oom.lt/electronic_led_0805_green) |
| [B18 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_ab207e_b18](../../navigation/functional_block/indicator/status/adafruit/adaf_ab207e_b18/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) |
| [B19 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_ab207e_b19](../../navigation/functional_block/indicator/status/adafruit/adaf_ab207e_b19/README.md) | [D4 YELLOW](https://oom.lt/electronic_led_0805_yellow) |
| [B20 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_ab207e_b20](../../navigation/functional_block/indicator/status/adafruit/adaf_ab207e_b20/README.md) | [D5 YELLOW](https://oom.lt/electronic_led_0805_yellow) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

AD0 carries analog inputs including AD4/SDA and AD5/SCL. AD1 exposes SPI and IOL0 has the UART. POWER1 exposes reset and supply rails. VSELECT0 sets VCCIO. R2 serves the TX, RX, power and SCK LEDs. The USB bridge uses DTR to pulse reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 155 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AD0](oomp_normalized/presentation/functional_blocks.html#B12) | I²C access | Connect a controller to the clock and data pair · Exposes AD0, AD1, AD2, AD3, AD4/SDA, AD5/SCL · connects to U2 ATMEGA328P |
| [AD1](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes IO8, IO9, MISO, MOSI, SCK, SS · connects to U2 ATMEGA328P |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O and serial | IO0 reaches RXD through R11. TXD and IO2 to IO7 are also exposed. |
| [POWER1](oomp_normalized/presentation/functional_blocks.html#B15) | Control and status | Use the control or status pins · Exposes +5V, 3.3V, AREF, GND, RESET, VBUS, VIN · connects to U2 ATMEGA328P / RESET0 KMR2 |
<!-- catalogue-blocks:end -->
