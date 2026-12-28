# Adafruit Crickit FeatherWing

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

OOMP matched **47 of 78 eligible references (60.3%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 81 other references. The PCB contains 95 footprints. Assembly placement coverage is unavailable. The match total includes 8 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C7, C15, C16, C17, C19, C21 | 10 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C13, C14 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C11, C12, C18, C20, C22 | 6 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWERFAIL0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWEROK0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R6, R7, R15, R18 | 6 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_510_ohm`](https://oom.lt/electronic_resistor_0603_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$41, U$42, U$43, U$44, U$49, U$50, U$51, U$52 | 8 | [`mechanical_mounting_hole_3_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 47uF/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| C10 | 47uF+/16v | PANASONIC_C | Component family was inferred, but package size was not. |
| CN1 | 4U#20329 | 4UCONN_20329_V2 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| GPIO0 | 3x8 FEMALE | 3X08 | No supported OOMP component family could be inferred. |
| IC2 | ULN2003AD | SO16 | No supported OOMP component family could be inferred. |
| IC3 | 74AHCT1G125DBV | SOT23-5_1 | No supported OOMP component family could be inferred. |
| IC4 | TPS259573 | WSON8 | No supported OOMP component family could be inferred. |
| JP2 | 3.5mm | TERMBLOC_1X5-3.5MM | No supported OOMP component family could be inferred. |
| JP8 | 5pin 3.5mm | TERMBLOC_1X5-3.5MM | No supported OOMP component family could be inferred. |
| LED1 | WS2812B3535 | LED3535 | Component family was inferred, but package size was not. |
| MS2 | FEATHERWING_SMTDUAL | FEATHERWING_SMT2 | No supported OOMP component family could be inferred. |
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
| U$4 | ATSAMD21G_QFN | TQFN48_7MM | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |
| X2 | 2.1mm DC | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit_Crickit_PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [shield](../../navigation/board_pattern/shield/README.md) / [robotics](../../navigation/board_pattern/shield/robotics/README.md) / [adafruit](../../navigation/board_pattern/shield/robotics/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Crickit Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Lighting](#lighting-blocks) | [Logic](#logic-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0015](../functional_block_connector_sew_tab/example/example_0015/README.md) | TP29 SEWTAPPCB_ALLIGATOR (unmatched) · TP30 SEWTAPPCB_ALLIGATOR (unmatched) · TP31 SEWTAPPCB_ALLIGATOR (unmatched) · TP32 SEWTAPPCB_ALLIGATOR (unmatched) |
| [B38 · Barrel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [barrel](../../navigation/functional_block/connector/barrel/README.md) / [example_0004](../functional_block_connector_barrel/example/example_0004/README.md) | X2 2.1mm DC (unmatched) |
| [B39 · Servo channels](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0895](../functional_block_connector_header/example/example_0895/README.md) | SERVO0 3x4 Male (unmatched) |
| [B40 · Analog I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0896](../functional_block_connector_header/example/example_0896/README.md) | GPIO0 3x8 FEMALE (unmatched) |
| [B41 · Feather power row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0319](../functional_block_connector_header/example/example_0319/README.md) | [JP4 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B42 · Feather signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0320](../functional_block_connector_header/example/example_0320/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B43 · Interrupt tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0482](../functional_block_connector_header/example/example_0482/README.md) | [JP5 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B44 · Audio link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0321](../functional_block_connector_header/example/example_0321/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B45 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0006](../functional_block_connector_header_feather/example/example_0006/README.md) | MS2 FEATHERWING_SMTDUAL (unmatched) |
| [B46 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0104](../functional_block_connector_terminal/example/example_0104/README.md) | JP2 3.5mm (unmatched) |
| [B47 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0038](../functional_block_connector_terminal/example/example_0038/README.md) | NEOPIX0 3.5mm (unmatched) |
| [B48 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0106](../functional_block_connector_terminal/example/example_0106/README.md) | SPKR0 3.5mm (unmatched) |
| [B49 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0039](../functional_block_connector_terminal/example/example_0039/README.md) | JP8 5pin 3.5mm (unmatched) |
| [B50 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0140](../functional_block_connector_usb/example/example_0140/README.md) | CN1 4U#20329 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0026](../functional_block_indicator_status_power/example/example_0026/README.md) | [POWEROK0 green](https://oom.lt/electronic_led_0805_green) · [R2 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0076](../functional_block_indicator_activity/example/example_0076/README.md) | [POWERFAIL0 red](https://oom.lt/electronic_led_0805_red) · [R15 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0077](../functional_block_indicator_activity/example/example_0077/README.md) | [L0 yellow](https://oom.lt/electronic_led_0805_yellow) · [R7 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0063](../functional_block_communication_i2c_pullups/example/example_0063/README.md) | [R5 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R6 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATSAMD21G_QFN](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21gqfn](../../navigation/functional_block/controller/microcontroller/atsamd21gqfn/README.md) / [example_0001](../functional_block_controller_microcontroller_atsamd21gqfn/example/example_0001/README.md) | U$4 ATSAMD21G_QFN (unmatched) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ULN2003AD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [darlington_array](../../navigation/functional_block/drive/darlington_array/README.md) / [example_0001](../functional_block_drive_darlington_array/example/example_0001/README.md) | IC2 ULN2003AD (unmatched) |
| [B8 · DRV8833PWPR](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [drv8833](../../navigation/functional_block/drive/motor/drv8833/README.md) / [example_0001](../functional_block_drive_motor_drv8833/example/example_0001/README.md) | U2 DRV8833PWPR (unmatched) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C17 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · mic5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_mic522533/example/example_0006/README.md) | U1 mic5225-3.3 (unmatched) · [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B55 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0488](../functional_block_power_supply_bypass/example/example_0488/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B56 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0705](../functional_block_power_supply_bypass/example/example_0705/README.md) | [C22 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B57 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0425](../functional_block_power_supply_bypass/example/example_0425/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B58 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0243](../functional_block_power_supply_bypass/example/example_0243/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B59 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0316](../functional_block_power_supply_bypass/example/example_0316/README.md) | [C21 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B60 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B61 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0625](../functional_block_power_supply_bypass/example/example_0625/README.md) | [C1 10µF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B62 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0625](../functional_block_power_supply_bypass/example/example_0625/README.md) | [C4 10µF/16V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B63 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B63)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0626](../functional_block_power_supply_bypass/example/example_0626/README.md) | C10 47uF+/16v (unmatched) |
| [B64 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B64)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0627](../functional_block_power_supply_bypass/example/example_0627/README.md) | C9 47uF/16v (unmatched) |
| [B65 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B65)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0015](../functional_block_power_supply_ferrite/example/example_0015/README.md) | FB1 Ferrite (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0095](../functional_block_analog_capacitor/example/example_0095/README.md) | [C20 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0096](../functional_block_analog_capacitor/example/example_0096/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0097](../functional_block_analog_capacitor/example/example_0097/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0098](../functional_block_analog_capacitor/example/example_0098/README.md) | [C5 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0099](../functional_block_analog_capacitor/example/example_0099/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0100](../functional_block_analog_capacitor/example/example_0100/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0412](../functional_block_analog_capacitor/example/example_0412/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0101](../functional_block_analog_capacitor/example/example_0101/README.md) | C8 DNP (unmatched) |
| [B18 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0078](../functional_block_analog_diode/example/example_0078/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B19 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0079](../functional_block_analog_diode/example/example_0079/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B20 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0001](../functional_block_analog_potentiometer/example/example_0001/README.md) | VR2 10K trim (unmatched) |
| [B21 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0496](../functional_block_analog_rail_bias/example/example_0496/README.md) | [R3 0.2Ω](https://oom.lt/electronic_resistor_1206_0_2_ohm) (candidate) |
| [B22 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0497](../functional_block_analog_rail_bias/example/example_0497/README.md) | [R4 0.2Ω](https://oom.lt/electronic_resistor_1206_0_2_ohm) (candidate) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0171](../functional_block_analog_rail_bias/example/example_0171/README.md) | [R10 1Mohm](https://oom.lt/electronic_resistor_0603_1000000_ohm) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0172](../functional_block_analog_rail_bias/example/example_0172/README.md) | [R9 1Mohm](https://oom.lt/electronic_resistor_0603_1000000_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0500](../functional_block_analog_rail_bias/example/example_0500/README.md) | [R18 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0173](../functional_block_analog_rail_bias/example/example_0173/README.md) | [R1 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B27 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0174](../functional_block_analog_rail_bias/example/example_0174/README.md) | [R11 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B28 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0503](../functional_block_analog_rail_bias/example/example_0503/README.md) | [R16 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B29 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0175](../functional_block_analog_rail_bias/example/example_0175/README.md) | [R14 510](https://oom.lt/electronic_resistor_0603_510_ohm) |
| [B30 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0113](../functional_block_analog_resistor/example/example_0113/README.md) | [R12 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B31 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0114](../functional_block_analog_resistor/example/example_0114/README.md) | [R13 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B32 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0115](../functional_block_analog_resistor/example/example_0115/README.md) | [R8 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |
| [B33 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0064](../functional_block_analog_transistor/example/example_0064/README.md) | Q2 AON7401 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Amplifier](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0007](../functional_block_audio_amplifier/example/example_0007/README.md) | U5 PAM8302AASCR (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0300](../functional_block_configuration_strap/example/example_0300/README.md) | SJ7 ISENSEA (unmatched) |
| [B36 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0301](../functional_block_configuration_strap/example/example_0301/README.md) | SJ8 ISENSEB (unmatched) |
| [B37 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0092](../functional_block_configuration_strap/example/example_0092/README.md) | SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B51 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0117](../functional_block_input_switch/example/example_0117/README.md) | SW1 EVQQ2 (unmatched) |
| [B52 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0118](../functional_block_input_switch/example/example_0118/README.md) | ON/OFF0 MSS-22C01G2 (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B53 · Ws2812](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0071](../functional_block_lighting_addressable_led_ws2812/example/example_0071/README.md) | LED1 WS2812B3535 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B54 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0004](../functional_block_logic_buffer/example/example_0004/README.md) | IC3 74AHCT1G125DBV (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B66 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B66)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0015](../functional_block_programming_reset_bias/example/example_0015/README.md) | [R17 264K](https://oom.lt/electronic_resistor_0603_264000_ohm) (candidate) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B67 · Efuse](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B67)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [efuse](../../navigation/functional_block/protection/efuse/README.md) / [example_0001](../functional_block_protection_efuse/example/example_0001/README.md) | IC4 TPS259573 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B68 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B68)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0403](../functional_block_test_contact/example/example_0403/README.md) | TP1 TPTP15R (unmatched) |
| [B69 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B69)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0259](../functional_block_test_contact/example/example_0259/README.md) | TP2 TPTP15R (unmatched) |
| [B70 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=398290&block=B70)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0294](../functional_block_test_contact/example/example_0294/README.md) | TP3 TPTP15R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MS2 repeats the Feather rows. D2 feeds the regulator path from VBUS. JP3.6 carries SCLK independently. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

70 blocks · 388 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B39) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO0](oomp_normalized/presentation/functional_blocks.html#B40) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B41) | Feather power row | SCL and SDA join IC1 and MS2. Check ENABLE, USB and VBAT on separate contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B42) | Feather signal row | SCLK, MISO, MOSI, RX and TX repeat MS2. AUDIO_OUT reaches JP1. AREF, reset and 3.3V share the row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B43) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B44) | Audio link | The two pads expose AUDIO_OUT from the Feather and AUDIO on the amplifier side. Verify the fitted link. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B45) | Feather host | SCL and SDA reach IC1. SPI and UART repeat on JP3. JP1 exposes AUDIO_OUT. Check VBAT and USB separately. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B53)

Input side · U$4.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
