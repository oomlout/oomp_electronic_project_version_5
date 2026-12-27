# Adafruit Trinket 5V microUSB

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 23 eligible references (65.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 31 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| B1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CN3, CN4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0603_68_ohm`](https://oom.lt/electronic_resistor_0603_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$8, U$9 | 2 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | JST-PH2 | JSTPH2 | No supported OOMP component family could be inferred. |
| CN1 | microUSB | 4UCONN_20329 | Component family was inferred, but package size was not. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| D3 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| IC2 | MIC5225-5.0v | SOT23-5L | No supported OOMP component family could be inferred. |
| Q1 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| U1 | ATtiny85-MU | MLF20_4X4MM_0.5MM_ATMEL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **332 DRC violations** (78 errors and 254 warnings) and **13 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Trinket-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/avr/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Trinket 5 V micro USB modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Usb filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [adafruit](../../navigation/functional_block/communication/usb_filter/adafruit/README.md) / [adaf_29a3fd](../../navigation/functional_block/communication/usb_filter/adafruit/adaf_29a3fd/README.md) | CN1 microUSB (unmatched) · [R1 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R2 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R3 1.5K (0603)](https://oom.lt/electronic_resistor_0603_1500_ohm) · [D1 3.6V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D3 3.6V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/indicator/status/power/adafruit/adaf_31f146/README.md) | [PWR0 green](https://oom.lt/electronic_led_0805_green) · [R4 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_41dd64](../../navigation/functional_block/indicator/activity/adafruit/adaf_41dd64/README.md) | [B1 red](https://oom.lt/electronic_led_0805_red) · [R5 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATtiny85-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/attiny85/adafruit/README.md) / [adaf_29a3fd](../../navigation/functional_block/controller/microcontroller/attiny85/adafruit/adaf_29a3fd/README.md) | U1 ATtiny85-MU (unmatched) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5225-5.0v](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522550](../../navigation/functional_block/power_supply/linear_regulator/mic522550/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522550/adafruit/README.md) / [adaf_673278](../../navigation/functional_block/power_supply/linear_regulator/mic522550/adafruit/adaf_673278/README.md) | IC2 MIC5225-5.0v (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/analog/diode/adafruit/adaf_31f146/README.md) | [D2 SCHOTTKY](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_29a3fd](../../navigation/functional_block/connector/battery/adafruit/adaf_29a3fd/README.md) | BAT0 JST-PH2 (unmatched) |
| [B8 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a4d0c8](../../navigation/functional_block/connector/header/adafruit/adaf_a4d0c8/README.md) | [CN3 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · ATtiny85 I/O and supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_673278](../../navigation/functional_block/connector/header/adafruit/adaf_673278/README.md) | [CN4 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Supply input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a4d0c8_b10](../../navigation/functional_block/connector/header/adafruit/adaf_a4d0c8_b10/README.md) | [JP1 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Battery access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a4d0c8_b11](../../navigation/functional_block/connector/header/adafruit/adaf_a4d0c8_b11/README.md) | [JP2 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29a3fd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_a4d0c8](../../navigation/functional_block/programming/reset/adafruit/adaf_a4d0c8/README.md) | Q1 reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CN3 exposes reset, B3 and B4 sharing USB through R1 and R2. CN4 gives B0 to B2 and the local supply. JP1 and JP2 give VBUS and VBAT. D1 and D3 shunt USB data to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN3](oomp_normalized/presentation/functional_blocks.html#B8) | Control and status | Use the control or status pins · Exposes B3, B4, GND, RESET · connects to U1 ATtiny85-MU / Q1 reset |
| [CN4](oomp_normalized/presentation/functional_blocks.html#B9) | ATtiny85 I/O and supply | Access B0, B1 and B2 alongside the logic supply. Check this variant for the rail voltage. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Supply input | Feed the input rail · Exposes VBUS |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Battery access | Access the battery connections · Exposes VBAT |
<!-- catalogue-blocks:end -->
