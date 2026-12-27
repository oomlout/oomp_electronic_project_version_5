# Adafruit Voice Bonnet

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 61 eligible references (57.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 69 footprints. The last render placed 35 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C9, C10, C11, C13, C23, C24, C32, C34 | 11 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C7, C8, C12, C14, C16, C18, C25 | 8 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C19, C20, C21, C22 | 4 | [`electronic_capacitor_0603_33_pico_farad`](https://oom.lt/electronic_capacitor_0603_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C26, C27 | 2 | [`electronic_capacitor_0603_220_pico_farad`](https://oom.lt/electronic_capacitor_0603_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C28, C29, C30, C31 | 4 | [`electronic_capacitor_0603_100_pico_farad`](https://oom.lt/electronic_capacitor_0603_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C33 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4, R6 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| C6 | 100uF | PANASONIC_C | Component family was inferred, but package size was not. |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB4 | FERRITE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB7 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB8 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB9 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB10 | 120o | 0805-NO | The component value could not be normalized into an OOMP ID. |
| IC3 | WM8960 | QFN32_5MM | No supported OOMP component family could be inferred. |
| LED1 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LED2 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LED3 | SK6822 | APA102 | Component family was inferred, but package size was not. |
| LEFTMIC0 | SPW2430HR5H-B | SPW2430HR5H-B | No supported OOMP component family could be inferred. |
| NEOPIX0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| OSC1 | ECS-3225MV | OSC_3.2X2.5MM | No supported OOMP component family could be inferred. |
| RIGHTMIC0 | SPW2430HR5H-B | SPW2430HR5H-B | PCB pad count or mounting type conflicts with the inferred part. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | EVQQ | EVQ-Q2_SMALLER | No supported OOMP component family could be inferred. |
| SW6 | EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| U3 | AP2112-3.3K | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH 2P | JSTPH2 | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | 4UCONN_19269 | No supported OOMP component family could be inferred. |
| X5 | JSTPH 2P | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **347 DRC violations** (52 errors and 295 warnings) and **74 unconnected items**. 26 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Voice-Bonnet-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [codec](../../navigation/board_pattern/audio/codec/README.md) / [adafruit](../../navigation/board_pattern/audio/codec/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Voice Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Input](#input-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_e2dc2f](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_e2dc2f/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B33 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/connector/audio/adafruit/adaf_e32465/README.md) | X2 3.5mm (unmatched) |
| [B34 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/adaf_e32465/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |
| [B35 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/connector/jst/adafruit/adaf_e32465/README.md) | NEOPIX0 JST PH 3 (unmatched) |
| [B36 · Speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [speaker](../../navigation/functional_block/connector/speaker/README.md) / [adafruit](../../navigation/functional_block/connector/speaker/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/connector/speaker/adafruit/adaf_e32465/README.md) | X1 JSTPH 2P (unmatched) |
| [B37 · Speaker](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [speaker](../../navigation/functional_block/connector/speaker/README.md) / [adafruit](../../navigation/functional_block/connector/speaker/adafruit/README.md) / [adaf_e32465_b37](../../navigation/functional_block/connector/speaker/adafruit/adaf_e32465_b37/README.md) | X5 JSTPH 2P (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · AP2112-3.3K](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_e32465/README.md) | U3 AP2112-3.3K (unmatched) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B43 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_aee917](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_aee917/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B44 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_362da6_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_362da6_b12/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B45 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_362da6_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_362da6_b12/README.md) | [C18 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B46 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_362da6_b12](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_362da6_b12/README.md) | [C25 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B47 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16b84b_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16b84b_b13/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B48 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6609c1](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6609c1/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B49 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6609c1](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6609c1/README.md) | [C32 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B50 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C34 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B51 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e20dae_b29](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e20dae_b29/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B52 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6609c1](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6609c1/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B53 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e32465/README.md) | [C33 2.2uF+](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B54 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465/README.md) | FB10 120o (unmatched) |
| [B55 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465_b55](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465_b55/README.md) | FB7 120o (unmatched) |
| [B56 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465_b56](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465_b56/README.md) | FB8 120o (unmatched) |
| [B57 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465_b57](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465_b57/README.md) | FB9 120o (unmatched) |
| [B58 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465_b58](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465_b58/README.md) | FB4 FERRITE (unmatched) |
| [B59 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465_b59](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465_b59/README.md) | FB1 Ferrite (unmatched) |
| [B60 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_702cc9_b10](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_702cc9_b10/README.md) | FB2 Ferrite (unmatched) |
| [B61 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_e32465_b61](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_e32465_b61/README.md) | FB3 Ferrite (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b4](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b4/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b5](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b5/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b6](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b6/README.md) | [C28 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b7](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b7/README.md) | [C29 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b8](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b8/README.md) | [C30 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b9](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b9/README.md) | [C31 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b10](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b10/README.md) | C4 100uF (unmatched) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b11](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b11/README.md) | C6 100uF (unmatched) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b12](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b12/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b13](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b13/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b14](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b14/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b15](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b15/README.md) | [C23 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b16](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b16/README.md) | [C24 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b17](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b17/README.md) | [C26 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |
| [B18 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b18](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b18/README.md) | [C27 220pF](https://oom.lt/electronic_capacitor_0603_220_pico_farad) |
| [B19 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b19](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b19/README.md) | [C19 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |
| [B20 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b20](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b20/README.md) | [C20 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |
| [B21 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b21](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b21/README.md) | [C21 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |
| [B22 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_e32465_b22](../../navigation/functional_block/analog/capacitor/adafruit/adaf_e32465_b22/README.md) | [C22 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) |
| [B23 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/analog/diode/adafruit/adaf_e32465/README.md) | [D1 3.6V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e32465/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e32465_b25](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e32465_b25/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e32465_b26](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e32465_b26/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B27 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/analog/resistor/adafruit/adaf_e32465/README.md) | [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Wm8960](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [wm8960](../../navigation/functional_block/audio/codec/wm8960/README.md) / [adafruit](../../navigation/functional_block/audio/codec/wm8960/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/audio/codec/wm8960/adafruit/adaf_e32465/README.md) | IC3 WM8960 (unmatched) |
| [B29 · Microphone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [adafruit](../../navigation/functional_block/audio/microphone/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/audio/microphone/adafruit/adaf_e32465/README.md) | LEFTMIC0 SPW2430HR5H-B (unmatched) |
| [B30 · Microphone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [adafruit](../../navigation/functional_block/audio/microphone/adafruit/README.md) / [adaf_e32465_b30](../../navigation/functional_block/audio/microphone/adafruit/adaf_e32465_b30/README.md) | RIGHTMIC0 SPW2430HR5H-B (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Oscillator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [adafruit](../../navigation/functional_block/clock/oscillator/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/clock/oscillator/adafruit/adaf_e32465/README.md) | OSC1 ECS-3225MV (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/configuration/strap/adafruit/adaf_e32465/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/indicator/status/adafruit/adaf_e32465/README.md) | LED1 SK6822 (unmatched) |
| [B39 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_e32465_b39](../../navigation/functional_block/indicator/status/adafruit/adaf_e32465_b39/README.md) | LED2 SK6822 (unmatched) |
| [B40 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_e32465_b40](../../navigation/functional_block/indicator/status/adafruit/adaf_e32465_b40/README.md) | LED3 SK6822 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_e32465](../../navigation/functional_block/input/switch/adafruit/adaf_e32465/README.md) | SW6 EG1390 (unmatched) |
| [B42 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e32465&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_e32465_b42](../../navigation/functional_block/input/switch/adafruit/adaf_e32465_b42/README.md) | SW1 EVQQ (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

OSC1 feeds MCLK. The WM8960 drives left and right JST speaker pairs through FB7 to FB10. X2 carries the separate stereo jack path.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

61 blocks · 271 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B34) | Pi audio host | I2S clock, frame and both data lines reach IC3. SCL and SDA share CONN3. PWM0 reaches NEOPIX0 via R7. Paired lands repeat access. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B38) → [LED2](oomp_normalized/presentation/functional_blocks.html#B39) → [LED3](oomp_normalized/presentation/functional_blocks.html#B40)

Input side · RPI1.29, RPI1.S29

Output side · no further contact on this net
<!-- catalogue-blocks:end -->
