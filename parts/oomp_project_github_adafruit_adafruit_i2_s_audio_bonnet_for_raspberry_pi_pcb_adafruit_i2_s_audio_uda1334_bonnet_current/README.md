# Adafruit I2S Audio UDA1334 Bonnet

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 30 eligible references (66.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 35 footprints. The last render placed 20 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C11, C13, C14 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C7, C8 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3, JP5, JP6 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_23_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5 | 2 | [`electronic_resistor_0603_220000_ohm`](https://oom.lt/electronic_resistor_0603_220000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 47uF | PANASONIC_C | Component family was inferred, but package size was not. |
| C6 | 47uF | PANASONIC_C | Component family was inferred, but package size was not. |
| CONN2 | AUDIO_DUAL_RCA | RCA_DUAL_JACK | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | 0805 | The component value could not be normalized into an OOMP ID. |
| Q1 | DMG2305 | SOT23-WIDE | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | UDA1334ATS | SSOP16_4.4MM | No supported OOMP component family could be inferred. |
| U2 | AP2112-3.3K | SOT23-5 | No supported OOMP component family could be inferred. |
| X2 | 19269 | 4UCONN_19269 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **297 DRC violations** (67 errors and 230 warnings) and **56 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-I2S-Audio-Bonnet-for-Raspberry-Pi-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [dac](../../navigation/board_pattern/audio/dac/README.md) / [adafruit](../../navigation/board_pattern/audio/dac/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit I2 S Audio UDA1334 Bonnet modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · UDA1334 DAC](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [dac](../../navigation/functional_block/audio/dac/README.md) / [uda1334](../../navigation/functional_block/audio/dac/uda1334/README.md) / [adafruit](../../navigation/functional_block/audio/dac/uda1334/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/audio/dac/uda1334/adafruit/adaf_3ac638/README.md) | U1 UDA1334ATS (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · FB1 Ferrite (unmatched) · FB2 Ferrite (unmatched) |
| [B2 · Left output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/audio/output_filter/adafruit/adaf_3ac638/README.md) | C6 47uF (unmatched) · [R3 220k](https://oom.lt/electronic_resistor_0603_220000_ohm) · [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C7 0.01uF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B3 · Right output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [adafruit](../../navigation/functional_block/audio/output_filter/adafruit/README.md) / [adaf_3ac638_b3](../../navigation/functional_block/audio/output_filter/adafruit/adaf_3ac638_b3/README.md) | C4 47uF (unmatched) · [R5 220k](https://oom.lt/electronic_resistor_0603_220000_ohm) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C8 0.01uF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Mute control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/configuration/mode/adafruit/adaf_3ac638/README.md) | Q1  DMG2305 (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AP2112-3.3K](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_3ac638/README.md) | U2 AP2112-3.3K (unmatched) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_702cc9](../../navigation/functional_block/connector/audio/adafruit/adaf_702cc9/README.md) | X2 19269 (unmatched) |
| [B7 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/connector/audio/adafruit/adaf_3ac638/README.md) | CONN2 AUDIO_DUAL_RCA (unmatched) |
| [B8 · GPIO and clocks](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/connector/header/adafruit/adaf_3ac638/README.md) | [JP4 HEADER-1X23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B9 · GND taps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3ac638_b9](../../navigation/functional_block/connector/header/adafruit/adaf_3ac638_b9/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · VDD taps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3ac638_b10](../../navigation/functional_block/connector/header/adafruit/adaf_3ac638_b10/README.md) | [JP3 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B11 · Audio data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3ac638_b11](../../navigation/functional_block/connector/header/adafruit/adaf_3ac638_b11/README.md) | [JP5 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · 5.0V taps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_3ac638_b12](../../navigation/functional_block/connector/header/adafruit/adaf_3ac638_b12/README.md) | [JP6 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/README.md) / [adaf_3ac638](../../navigation/functional_block/connector/header/raspberry_pi/adafruit/adaf_3ac638/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ2 can route GPIO16 to the Q1 mute gate. FB2 separates AGND and GND. Both outputs feed RCA and X2.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 188 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | GPIO and clocks | SCL/SDA, SPI and RXD/TXD fan out from Pi. BITCLK and LRCLK reach U1. DATAIN is on JP5. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | GND taps | All assigned contacts share GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | VDD taps | All assigned contacts share VDD. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | Audio data | Pin 2 reaches U1 DATAIN. Pin 1 shares GPIO20. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B12) | 5.0V taps | All assigned contacts share 5.0V. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi interface | BITCLK, LRCLK and DATAIN reach U1. SPI, I²C and UART also pass to JP4. |
<!-- catalogue-blocks:end -->
