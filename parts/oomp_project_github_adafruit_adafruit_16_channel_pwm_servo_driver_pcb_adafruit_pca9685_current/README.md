# Adafruit PCA9685

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [3D-printable OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_output_pwm_16_channel_pca9685_16_channel_servo_driver_adafruit_815/)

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

OOMP matched **35 of 42 eligible references (83.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 62 other references. The PCB contains 51 footprints. The last render placed 29 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5, R6, R7, R8, R9 | 9 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26 | 17 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$47, U$48, U$49, U$50 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | CPOL-USE3.5-8 | E3,5-8 | Component family was inferred, but package size was not. |
| JP1 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP2 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP5 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| JP6 | HEADER-3X04 | 3X04 | Component family was inferred, but package size was not. |
| Q1 | IRLML6401 | SOT23-WIDE | Component family was inferred, but package size was not. |
| U1 | PCA9685 | TSSOP28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **293 DRC violations** (6 errors and 287 warnings) and **25 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [pwm](../../navigation/board_pattern/driver/pwm/README.md) / [adafruit](../../navigation/board_pattern/driver/pwm/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit PCA9685 modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Drive](#drive-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Address A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/configuration/address/adafruit/adaf_741595/README.md) | SJ_A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Address A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_741595_b2](../../navigation/functional_block/configuration/address/adafruit/adaf_741595_b2/README.md) | SJ_A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Address A2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_741595_b3](../../navigation/functional_block/configuration/address/adafruit/adaf_741595_b3/README.md) | SJ_A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B4 · Address A3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_741595_b4](../../navigation/functional_block/configuration/address/adafruit/adaf_741595_b4/README.md) | SJ_A3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B5 · Address A4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_741595_b5](../../navigation/functional_block/configuration/address/adafruit/adaf_741595_b5/README.md) | SJ_A4 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Address A5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_741595_b6](../../navigation/functional_block/configuration/address/adafruit/adaf_741595_b6/README.md) | SJ_A5 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B26 · Enable pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pulldown](../../navigation/functional_block/configuration/enable_pulldown/README.md) / [adafruit](../../navigation/functional_block/configuration/enable_pulldown/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/configuration/enable_pulldown/adafruit/adaf_741595/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/indicator/status/power/adafruit/adaf_741595/README.md) | [LED1 VCC](https://oom.lt/electronic_led_0805) · [R10 220](https://oom.lt/electronic_resistor_0805_220_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_741595/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · PCA9685](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [pwm](../../navigation/functional_block/drive/pwm/README.md) / [pca9685](../../navigation/functional_block/drive/pwm/pca9685/README.md) / [adafruit](../../navigation/functional_block/drive/pwm/pca9685/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/drive/pwm/pca9685/adafruit/adaf_741595/README.md) | U1 PCA9685 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595/README.md) | [R11 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B11 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b11](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b11/README.md) | [R12 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B12 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b12](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b12/README.md) | [R13 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B13 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b13](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b13/README.md) | [R14 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B14 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b14](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b14/README.md) | [R15 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B15 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b15](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b15/README.md) | [R16 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B16 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b16](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b16/README.md) | [R17 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B17 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b17](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b17/README.md) | [R18 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B18 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b18](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b18/README.md) | [R19 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B19 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b19](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b19/README.md) | [R20 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B20 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b20](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b20/README.md) | [R21 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B21 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b21](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b21/README.md) | [R22 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B22 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b22](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b22/README.md) | [R23 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B23 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b23](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b23/README.md) | [R24 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B24 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b24](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b24/README.md) | [R25 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B25 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_741595_b25](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_741595_b25/README.md) | [R26 220](https://oom.lt/electronic_resistor_0805_220_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · PWM 7 to 4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/connector/header/adafruit/adaf_741595/README.md) | JP1 HEADER-3X04 (unmatched) |
| [B28 · PWM 3 to 0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_741595_b28](../../navigation/functional_block/connector/header/adafruit/adaf_741595_b28/README.md) | JP2 HEADER-3X04 (unmatched) |
| [B29 · PWM 15 to 12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_741595_b29](../../navigation/functional_block/connector/header/adafruit/adaf_741595_b29/README.md) | JP5 HEADER-3X04 (unmatched) |
| [B30 · PWM 11 to 8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_741595_b30](../../navigation/functional_block/connector/header/adafruit/adaf_741595_b30/README.md) | JP6 HEADER-3X04 (unmatched) |
| [B31 · PWM controller I²C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_741595_b31](../../navigation/functional_block/connector/header/adafruit/adaf_741595_b31/README.md) | [JP3 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B32 · PWM controller I²C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_741595_b31](../../navigation/functional_block/connector/header/adafruit/adaf_741595_b31/README.md) | [JP4 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B33 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/connector/terminal/adafruit/adaf_741595/README.md) | [J1 TERMBLOCK_1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_741595/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_741595_b35](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_741595_b35/README.md) | C2 CPOL-USE3.5-8 (unmatched) |
| [B36 · Mosfet](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=741595&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [mosfet](../../navigation/functional_block/power_supply/mosfet/README.md) / [adafruit](../../navigation/functional_block/power_supply/mosfet/adafruit/README.md) / [adaf_741595](../../navigation/functional_block/power_supply/mosfet/adafruit/adaf_741595/README.md) | Q1 IRLML6401 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 separates PWRIN from the 5.0V servo rail. U1 uses VCC. Six address links oppose individual pulldowns. The sixteen PWM lines have series resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 163 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | PWM 7 to 4 | Series resistors connect PWM7 through PWM4 with separate 5.0V and GND contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B28) | PWM 3 to 0 | Series resistors connect PWM3 through PWM0 with separate 5.0V and GND contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B29) | PWM 15 to 12 | Series resistors connect PWM15 through PWM12 with separate 5.0V and GND contacts. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B30) | PWM 11 to 8 | Series resistors connect PWM11 through PWM8 with separate 5.0V and GND contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B31) | PWM controller I²C | SDA, SCL and OE reach U1. VCC and 5.0V are distinct rails with common GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | PWM controller I²C | SDA, SCL and OE reach U1. VCC and 5.0V are distinct rails with common GND. |
<!-- catalogue-blocks:end -->
