# Adafruit Crickit for Circuit Playground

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

OOMP matched **44 of 76 eligible references (57.9%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 82 other references. The PCB contains 94 footprints. Assembly placement coverage is unavailable. The match total includes 8 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C7, C15, C16, C17, C19, C21 | 10 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C13, C14 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C11, C18, C20, C22 | 5 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWERFAIL0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWEROK0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R6, R7, R15, R18 | 6 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_510_ohm`](https://oom.lt/electronic_resistor_0603_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$41, U$42, U$43, U$44, U$49, U$50, U$51, U$52 | 8 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 47uF/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| C10 | 47uF+/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| CN1 | 4U#20329 | 4UCONN_20329_V2 | Component family was inferred, but package size was not. |
| CPX2 | CPX_CRICKIT | CPX_CRICKIT | Component family was inferred, but package size was not. |
| D1 | MBA120 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | FERRITE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| GPIO1 | 3x8 FEMALE | 3X08 | No supported OOMP component family could be inferred. |
| IC1 | ATSAMD21G_QFN | TQFN48_7MM | No supported OOMP component family could be inferred. |
| IC2 | ULN2003AD | SO16 | No supported OOMP component family could be inferred. |
| IC3 | 74AHCT1G125DBV | SOT23-5_1 | No supported OOMP component family could be inferred. |
| IC4 | TPS259573 | WSON8 | No supported OOMP component family could be inferred. |
| JP2 | 3.5mm | TERMBLOCK_1X5-3.5MM | No supported OOMP component family could be inferred. |
| JP8 | 5pin 3.5mm | TERMBLOCK_1X5-3.5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| NEOPIX0 | 3.5mm | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| ON/OFF0 | MSS-22C01G2 | EG1390 | No supported OOMP component family could be inferred. |
| Q2 | AON7401 | POWERDI3333 | Component family was inferred, but package size was not. |
| R1 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 0.2Ω | _1206 | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R17 | 264K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| SERVO0 | 3x4 Male | 3X04 | No supported OOMP component family could be inferred. |
| SPKR0 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| SW1 | EVQQ2 | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| U1 | mic5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | DRV8833PWPR | HTSSOP16 | No supported OOMP component family could be inferred. |
| U5 | PAM8302AASCR | MSOP8_0.65MM | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |
| X2 | 2.1mm DC | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Crickit_PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [robotics](../../navigation/board_pattern/shield/robotics/README.md) / [adafruit](../../navigation/board_pattern/shield/robotics/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Crickit for Circuit Playground modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Lighting](#lighting-blocks) | [Logic](#logic-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [adafruit](../../navigation/functional_block/connector/sew_tab/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/connector/sew_tab/adafruit/adaf_af2ccb/README.md) | TP29 SEWTAPPCB_ALLIGATOR (unmatched) · TP30 SEWTAPPCB_ALLIGATOR (unmatched) · TP31 SEWTAPPCB_ALLIGATOR (unmatched) · TP32 SEWTAPPCB_ALLIGATOR (unmatched) |
| [B40 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [adafruit](../../navigation/functional_block/connector/barrel/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/connector/barrel/adafruit/adaf_af2ccb/README.md) | X2 2.1mm DC (unmatched) |
| [B41 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [adafruit](../../navigation/functional_block/connector/electrical_standoff/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/connector/electrical_standoff/adafruit/adaf_af2ccb/README.md) | CPX2 CPX_CRICKIT (unmatched) |
| [B42 · Servo channels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/connector/header/adafruit/adaf_af2ccb/README.md) | SERVO0 3x4 Male (unmatched) |
| [B43 · Analog I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_af2ccb_b42](../../navigation/functional_block/connector/header/adafruit/adaf_af2ccb_b42/README.md) | GPIO1 3x8 FEMALE (unmatched) |
| [B44 · Interrupt tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5f9cc6_b20](../../navigation/functional_block/connector/header/adafruit/adaf_5f9cc6_b20/README.md) | [JP5 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B45 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/connector/terminal/adafruit/adaf_af2ccb/README.md) | JP2 3.5mm (unmatched) |
| [B46 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_af2ccb_b46](../../navigation/functional_block/connector/terminal/adafruit/adaf_af2ccb_b46/README.md) | NEOPIX0 3.5mm (unmatched) |
| [B47 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_af2ccb_b47](../../navigation/functional_block/connector/terminal/adafruit/adaf_af2ccb_b47/README.md) | SPKR0 3.5mm (unmatched) |
| [B48 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_af2ccb_b48](../../navigation/functional_block/connector/terminal/adafruit/adaf_af2ccb_b48/README.md) | JP8 5pin 3.5mm (unmatched) |
| [B49 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_c201c3](../../navigation/functional_block/connector/usb/adafruit/adaf_c201c3/README.md) | CN1 4U#20329 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/indicator/status/power/adafruit/adaf_af2ccb/README.md) | [POWEROK0 green](https://oom.lt/electronic_led_0805_green) · [R2 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/indicator/activity/adafruit/adaf_af2ccb/README.md) | [POWERFAIL0 red](https://oom.lt/electronic_led_0805_red) · [R15 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_af2ccb_b4](../../navigation/functional_block/indicator/activity/adafruit/adaf_af2ccb_b4/README.md) | [L0 yellow](https://oom.lt/electronic_led_0805_yellow) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_af2ccb/README.md) | [R5 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R6 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATSAMD21G_QFN](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21gqfn](../../navigation/functional_block/controller/microcontroller/atsamd21gqfn/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd21gqfn/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/controller/microcontroller/atsamd21gqfn/adafruit/adaf_af2ccb/README.md) | IC1 ATSAMD21G_QFN (unmatched) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C19 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ULN2003AD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [darlington_array](../../navigation/functional_block/drive/darlington_array/README.md) / [adafruit](../../navigation/functional_block/drive/darlington_array/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/drive/darlington_array/adafruit/adaf_af2ccb/README.md) | IC2 ULN2003AD (unmatched) |
| [B8 · DRV8833PWPR](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8833](../../navigation/functional_block/drive/motor/drv8833/README.md) / [adafruit](../../navigation/functional_block/drive/motor/drv8833/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/drive/motor/drv8833/adafruit/adaf_af2ccb/README.md) | U2 DRV8833PWPR (unmatched) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C17 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · mic5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_af2ccb/README.md) | U1 mic5225-3.3 (unmatched) · [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B54 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7f0f0e/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B55 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_cd5469](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_cd5469/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B56 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6609c1](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6609c1/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B57 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_42048c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_42048c/README.md) | [C21 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B58 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B59 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_af2ccb/README.md) | [C1 10µF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B60 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_af2ccb/README.md) | [C4 10µF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B61 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_af2ccb_b61](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_af2ccb_b61/README.md) | C10 47uF+/16v (unmatched) |
| [B62 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_af2ccb_b62](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_af2ccb_b62/README.md) | C9 47uF/16v (unmatched) |
| [B63 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_af2ccb/README.md) | FB1 FERRITE (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb/README.md) | [C20 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb_b11/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e5aa26](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e5aa26/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb_b13/README.md) | [C5 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb_b14/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb_b15](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb_b15/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb_b16](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb_b16/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_af2ccb_b17](../../navigation/functional_block/analog/capacitor/adafruit/adaf_af2ccb_b17/README.md) | C8 DNP (unmatched) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/analog/diode/adafruit/adaf_af2ccb/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B19 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_af2ccb_b19](../../navigation/functional_block/analog/diode/adafruit/adaf_af2ccb_b19/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B20 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_af2ccb_b20](../../navigation/functional_block/analog/diode/adafruit/adaf_af2ccb_b20/README.md) | [D1 MBA120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B21 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [adafruit](../../navigation/functional_block/analog/potentiometer/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/analog/potentiometer/adafruit/adaf_af2ccb/README.md) | VR2 10K trim (unmatched) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb/README.md) | [R3 0.2Ω](https://oom.lt/electronic_resistor_1206_0_2_ohm) (candidate) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b23](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b23/README.md) | [R4 0.2Ω](https://oom.lt/electronic_resistor_1206_0_2_ohm) (candidate) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b24](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b24/README.md) | [R10 1Mohm](https://oom.lt/electronic_resistor_0603_1000000_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b25](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b25/README.md) | [R9 1mohm](https://oom.lt/electronic_resistor_0603_1000000_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b26](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b26/README.md) | [R18 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B27 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b27](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b27/README.md) | [R1 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B28 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b28](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b28/README.md) | [R11 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B29 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b29](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b29/README.md) | [R16 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B30 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_af2ccb_b30](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_af2ccb_b30/README.md) | [R14 510](https://oom.lt/electronic_resistor_0603_510_ohm) |
| [B31 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/analog/resistor/adafruit/adaf_af2ccb/README.md) | [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B32 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_af2ccb_b32](../../navigation/functional_block/analog/resistor/adafruit/adaf_af2ccb_b32/README.md) | [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B33 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_af2ccb_b33](../../navigation/functional_block/analog/resistor/adafruit/adaf_af2ccb_b33/README.md) | [R8 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B34 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [adafruit](../../navigation/functional_block/analog/transistor/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/analog/transistor/adafruit/adaf_af2ccb/README.md) | Q2 AON7401 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [adafruit](../../navigation/functional_block/audio/amplifier/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/audio/amplifier/adafruit/adaf_af2ccb/README.md) | U5 PAM8302AASCR (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/configuration/strap/adafruit/adaf_af2ccb/README.md) | SJ7 ISENSEA (unmatched) |
| [B37 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_af2ccb_b37](../../navigation/functional_block/configuration/strap/adafruit/adaf_af2ccb_b37/README.md) | SJ8 ISENSEB (unmatched) |
| [B38 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_af2ccb_b38](../../navigation/functional_block/configuration/strap/adafruit/adaf_af2ccb_b38/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |
| [B39 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/configuration/address/adafruit/adaf_af2ccb/README.md) | SJ2 SOLDERJUMPER_2WAY (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B50 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a67888](../../navigation/functional_block/input/switch/adafruit/adaf_a67888/README.md) | SW1 EVQQ2 (unmatched) |
| [B51 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/input/switch/adafruit/adaf_af2ccb/README.md) | ON/OFF0 MSS-22C01G2 (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B52 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [adafruit](../../navigation/functional_block/lighting/addressable_led/ws2812/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/lighting/addressable_led/ws2812/adafruit/adaf_af2ccb/README.md) | LED1 WS2812B3535 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B53 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/logic/buffer/adafruit/adaf_af2ccb/README.md) | IC3 74AHCT1G125DBV (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B64 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_af2ccb/README.md) | [R17 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B65 · Efuse](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [efuse](../../navigation/functional_block/protection/efuse/README.md) / [adafruit](../../navigation/functional_block/protection/efuse/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/protection/efuse/adafruit/adaf_af2ccb/README.md) | IC4 TPS259573 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B66 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_e56f1b_b12](../../navigation/functional_block/test/contact/adafruit/adaf_e56f1b_b12/README.md) | TP1 TPTP15R (unmatched) |
| [B67 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B67)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_94dc81](../../navigation/functional_block/test/contact/adafruit/adaf_94dc81/README.md) | TP2 TPTP15R (unmatched) |
| [B68 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B68)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_af2ccb](../../navigation/functional_block/test/contact/adafruit/adaf_af2ccb/README.md) | TP3 TPTP15R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CPX2 exposes Circuit Playground I2C and power. CPX_A0 feeds VR2 and SJ2 selects NeoPixel control.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

68 blocks · 313 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B42) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B43) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B44) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B52)

Input side · IC1.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
