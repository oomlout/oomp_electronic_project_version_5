# adafruit flora mainboard

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 47 eligible references (74.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 51 footprints. The last render placed 17 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0805_18_pico_farad`](https://oom.lt/electronic_capacitor_0805_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5, C6, C7, C8, C9 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D6, GND3TAP0, GNDTAP0, GNDTAP2, IO9, IO10, IO12, RX0, SCL0, SDA0, TX0, UNK3.3VTAP0, UNK3V3TAP2, VCC2 | 14 | [`mechanical_mounting_hole_1_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| L0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R9 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0805_150000_ohm`](https://oom.lt/electronic_resistor_0805_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| RXLED0, TXLED0 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | 3-9VDC | JST-PH-2-SMT-RA | No supported OOMP component family could be inferred. |
| BOOT0 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| CN1 | MiniB USB | USB-MINIB_LARGER | Component family was inferred, but package size was not. |
| D1 | SCHOTTKY | SOD-123 | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA32U4-AU | TQFP44 | No supported OOMP component family could be inferred. |
| IC2 | LP2985-3.3v | SOT23-5L | No supported OOMP component family could be inferred. |
| JP1 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| L1 | 500mA | R1206 | No supported OOMP component family could be inferred. |
| ON/OFF0 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| T1 | IRLML2246 | SOT-23 | No supported OOMP component family could be inferred. |
| X3 | 8MHz | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **277 DRC violations** (118 errors and 159 warnings) and **45 unconnected items**. 16 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Flora-Mainboard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wearable](../../navigation/board_pattern/mcu_breakout/wearable/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/wearable/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="adafruit flora mainboard modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal and loads](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/clock/crystal/adafruit/adaf_c3475d/README.md) | X3 8MHz (unmatched) · [C2 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) · [C3 18pF](https://oom.lt/electronic_capacitor_0805_18_pico_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · VCC monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [adafruit](../../navigation/functional_block/power_supply/voltage_sense/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/power_supply/voltage_sense/adafruit/adaf_c3475d/README.md) | [R8 150K](https://oom.lt/electronic_resistor_0805_150000_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Battery switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/input_switch/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/power_supply/input_switch/adafruit/adaf_c3475d/README.md) | T1 IRLML2246 (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D2 SCHOTTKY](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · ON/OFF0 EG1390 (unmatched) |
| [B10 · LP2985-3.3v](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lp298533](../../navigation/functional_block/power_supply/linear_regulator/lp298533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/lp298533/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/power_supply/linear_regulator/lp298533/adafruit/adaf_c3475d/README.md) | IC2 LP2985-3.3v (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_c3475d/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_c3475d/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_c3475d_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_c3475d_b18/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_c3475d/README.md) | D6 SEWTAP-2.0IN (unmatched) · GND3TAP0 SEWTAP-2.0IN (unmatched) · GNDTAP0 SEWTAP-2.0IN (unmatched) · GNDTAP2 SEWTAP-2.0IN (unmatched) · IO10 SEWTAP-2.0IN (unmatched) · IO12 SEWTAP-2.0IN (unmatched) · IO9 SEWTAP-2.0IN (unmatched) · RX0 SEWTAP-2.0IN (unmatched) · SCL0 SEWTAP-2.0IN (unmatched) · SDA0 SEWTAP-2.0IN (unmatched) · TX0 SEWTAP-2.0IN (unmatched) · UNK3.3VTAP0 SEWTAP-2.0IN (unmatched) · UNK3V3TAP2 SEWTAP-2.0IN (unmatched) · VCC2 SEWTAP-2.0IN (unmatched) |
| [B14 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/connector/battery/adafruit/adaf_c3475d/README.md) | BATT0 3-9VDC (unmatched) |
| [B15 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/connector/usb/adafruit/adaf_c3475d/README.md) | CN1 MiniB USB (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/indicator/status/power/adafruit/adaf_c3475d/README.md) | [PWR0 GREEN](https://oom.lt/electronic_led_0805_green) · [R3 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/indicator/activity/adafruit/adaf_c3475d/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_c3475d_b7](../../navigation/functional_block/indicator/activity/adafruit/adaf_c3475d_b7/README.md) | [RXLED0 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R6 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_c3475d_b8](../../navigation/functional_block/indicator/activity/adafruit/adaf_c3475d_b8/README.md) | [TXLED0 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · ATMEGA32U4-AU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega32/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/controller/microcontroller/atmega32/adafruit/adaf_c3475d/README.md) | IC1 ATMEGA32U4-AU (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/analog/diode/adafruit/adaf_c3475d/README.md) | [D1 SCHOTTKY](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series_resistor/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/communication/usb/series_resistor/adafruit/adaf_c3475d/README.md) | [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B13 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series_resistor/adafruit/README.md) / [adaf_c3475d_b13](../../navigation/functional_block/communication/usb/series_resistor/adafruit/adaf_c3475d_b13/README.md) | [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [adafruit](../../navigation/functional_block/programming/isp/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/programming/isp/adafruit/adaf_c3475d/README.md) | JP1 ICSP (unmatched) |
| [B20 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/programming/reset/adafruit/adaf_47254b/README.md) | BOOT0 SPST_TACT-KMR2 (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3475d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [adafruit](../../navigation/functional_block/protection/overcurrent/adafruit/README.md) / [adaf_c3475d](../../navigation/functional_block/protection/overcurrent/adafruit/adaf_c3475d/README.md) | L1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 provides SPI and reset. BOOT0 grounds RST. The tabs expose PD0/PD1 and UART. A5 senses VCC. X3 has two loads and CN1 is Mini-B.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 139 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | SPI programming | Access MISO, MOSI, SCK, reset and ground. Pin 2 has no assigned supply in this CAD. |
<!-- catalogue-blocks:end -->
