# Adafruit EZ-SFX with Headphone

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

OOMP matched **29 of 37 eligible references (78.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6, C7, C8, C9 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C10 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C12 | 2 | [`electronic_capacitor_0805_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONTROL0, GPIO1 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| GREEN0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R9, R10, R11, R12 | 5 | [`electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R3, R6, R7, R8 | 4 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$6, U$7, U$8 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| U1 | MX25L1606 | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| U2 | VS1000 | LQFP48 | No supported OOMP component family could be inferred. |
| X1 | Micro B | 4UCONN_20329 | No supported OOMP component family could be inferred. |
| X2 | JST_PH_2 | JSTPH2 | No supported OOMP component family could be inferred. |
| X3 | 19621 | 4UCONN_18510 | No supported OOMP component family could be inferred. |
| Y2 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Audio-FX-Sound-Board-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_headphone_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [adafruit](../../navigation/board_pattern/audio/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit EZ SFX with Headphone modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Clock](#clock-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · VS1000 player](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [playback](../../navigation/functional_block/audio/playback/README.md) / [adafruit](../../navigation/functional_block/audio/playback/adafruit/README.md) / [adaf_a451b6](../../navigation/functional_block/audio/playback/adafruit/adaf_a451b6/README.md) | U2 VS1000 (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C10 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B2 · Stereo coupling](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [adafruit](../../navigation/functional_block/audio/filter/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/audio/filter/adafruit/adaf_ed33ff/README.md) | [R3 470](https://oom.lt/electronic_resistor_0805_470_ohm) · [C11 4.7nF](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [R6 470](https://oom.lt/electronic_resistor_0805_470_ohm) · [C12 4.7nF](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Player clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [three_pad](../../navigation/functional_block/clock/resonator/three_pad/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/three_pad/adafruit/README.md) / [adaf_a451b6](../../navigation/functional_block/clock/resonator/three_pad/adafruit/adaf_a451b6/README.md) | Y2 12MHz (unmatched) · [R1 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_ed33ff/README.md) | [D3 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D4 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_ed33ff/README.md) | [R10 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B6 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_a451b6](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_a451b6/README.md) | [R11 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B7 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_a451b6_b7](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_a451b6_b7/README.md) | [R12 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B8 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_ed33ff_b7](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_ed33ff_b7/README.md) | [R2 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B9 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_ed33ff_b8](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_ed33ff_b8/README.md) | [R9 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/indicator/activity/adafruit/adaf_ed33ff/README.md) | [LED4 Green](https://oom.lt/electronic_led_0805_green) · [R7 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B11 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_ed33ff_b10](../../navigation/functional_block/indicator/activity/adafruit/adaf_ed33ff_b10/README.md) | [GREEN0 RED](https://oom.lt/electronic_led_0805_red) · [R8 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_e029f8](../../navigation/functional_block/analog/diode/adafruit/adaf_e029f8/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [adafruit](../../navigation/functional_block/connector/audio/adafruit/README.md) / [adaf_a451b6](../../navigation/functional_block/connector/audio/adafruit/adaf_a451b6/README.md) | X3 19621 (unmatched) |
| [B14 · Playback and audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a451b6](../../navigation/functional_block/connector/header/adafruit/adaf_a451b6/README.md) | [CONTROL0 Control Breakout](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B15 · Playback GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a451b6_b15](../../navigation/functional_block/connector/header/adafruit/adaf_a451b6_b15/README.md) | [GPIO1 GPIO breakout](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B16 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/connector/jst/adafruit/adaf_ed33ff/README.md) | X2 JST_PH_2 (unmatched) |
| [B17 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_a451b6](../../navigation/functional_block/connector/usb/adafruit/adaf_a451b6/README.md) | X1 Micro B (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Spi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [spi](../../navigation/functional_block/memory/flash/spi/README.md) / [adafruit](../../navigation/functional_block/memory/flash/spi/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/memory/flash/spi/adafruit/adaf_ed33ff/README.md) | U1  MX25L1606 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_ed33ff](../../navigation/functional_block/test/contact/adafruit/adaf_ed33ff/README.md) | TP1 TPB1,27 (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_ed33ff_b18](../../navigation/functional_block/test/contact/adafruit/adaf_ed33ff_b18/README.md) | TP2 TPB1,27 (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a451b6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_ed33ff_b19](../../navigation/functional_block/test/contact/adafruit/adaf_ed33ff_b19/README.md) | TP3 TPB1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X3 symbol TIP and RING1 are GND. RING3 and RING2 are L_AC and R_AC. Jack value and footprint differ. VS1000 with MX25L1606. GREEN0 has RED value. X1 support pads and X2 NC centres overlap mounting slots. D2 suffix unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 187 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONTROL0](oomp_normalized/presentation/functional_blocks.html#B14) | Playback and audio | L_AC/R_AC via C1/C2. TX direct, RX via D2. CS reaches flash. GPIO 11/13/14, PWRBUTTON, VIN, VBUS. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B15) | Playback GPIO | GPIO0_12 reaches R8 and GREEN0. RST reaches XRESET. Other GPIO contacts expose 0–10. |
<!-- catalogue-blocks:end -->
