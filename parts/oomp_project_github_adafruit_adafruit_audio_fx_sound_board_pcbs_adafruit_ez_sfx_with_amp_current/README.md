# Adafruit EZ-SFX with Amp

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

OOMP matched **38 of 49 eligible references (77.6%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C6, C7, C8, C9 | 7 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C10, C15, C18 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C13, C14 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C12 | 2 | [`electronic_capacitor_0805_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONTROL0, GPIO1 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| GREEN0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R9, R10, R11, R12 | 5 | [`electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R3, R6, R7, R8 | 4 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$6, U$7, U$8 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| X1 | 1 | [`electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329`](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) | 4UCONN-20329 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| FB1 | ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| FB2 | ferrite | _0805MP | The component value could not be normalized into an OOMP ID. |
| J1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| J2 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| U1 | MX25L1606 | SOIC8_208MIL | No supported OOMP component family could be inferred. |
| U2 | VS1000 | LQFP48 | No supported OOMP component family could be inferred. |
| U3 | TS2012 | WQFN20 | No supported OOMP component family could be inferred. |
| X2 | JST-PH | JSTPH2 | No supported OOMP component family could be inferred. |
| Y2 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Audio-FX-Sound-Board-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_audio_fx_sound_board_pcbs_adafruit_ez_sfx_with_amp_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0007](../board_pattern_audio_amplifier/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit EZ SFX with Amp modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0262/README.md) · [UART](../interface_digital_uart/example/example_0322/README.md) · [USB data](../interface_digital_usb/example/example_0217/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0169/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0485/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0543/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0544/README.md) |

**Still to verify** · U3 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.

[Decoder](#circuit-1) | [Resonator](#circuit-2) | [Amplifier](#circuit-3) | [Output filter](#circuit-4) | [Resistor network](#circuit-5) | [Activity](#circuit-6) | [Capacitor](#circuit-7) | [Diode](#circuit-8) | [GPIO header](#circuit-9) | [Power · JST PH](#circuit-10) | [Terminal](#circuit-11) | [USB](#circuit-12) | [Diode](#circuit-13) | [Flash](#circuit-14) | [Ferrite](#circuit-15) | [Test contacts](#circuit-16)

<a name="circuit-1"></a>
### Decoder · U2 · VS1000

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Decoder · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [decoder](../../navigation/functional_block/audio/decoder/README.md) / [vs1000](../../navigation/functional_block/audio/decoder/vs1000/README.md) / [example_0001](../functional_block_audio_decoder_vs1000/example/example_0001/README.md)<br>↳ Local bypass · C8 10uF · AVDD to GND | U2 VS1000 (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C10 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-2"></a>
### Resonator · Y2 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resonator · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0008](../functional_block_clock_resonator/example/example_0008/README.md) | Y2 12MHz (unmatched) · [R1 1M](https://oom.lt/electronic_resistor_0805_1000000_ohm) |

<a name="circuit-3"></a>
### Amplifier · U3 · TS2012

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Amplifier · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0024](../functional_block_audio_amplifier/example/example_0024/README.md) | U3 TS2012 (unmatched) · [R4 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · [R5 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) · SJ1 SOLDERJUMPER (unmatched) · SJ2 SOLDERJUMPERCLOSED (unmatched) · [C15 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C18 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-4"></a>
### Output filter · 2 × 470

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Output filter · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0011](../functional_block_audio_output_filter/example/example_0011/README.md) | [R3 470](https://oom.lt/electronic_resistor_0805_470_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C11 4.7nF](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) |
| [B5 · Output filter · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [example_0012](../functional_block_audio_output_filter/example/example_0012/README.md) | [R6 470](https://oom.lt/electronic_resistor_0805_470_ohm) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C12 4.7nF](https://oom.lt/electronic_capacitor_0805_4_7_nano_farad) |

<a name="circuit-5"></a>
### Resistor network · 5 × 100K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor network · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0174](../functional_block_configuration_resistor_network/example/example_0174/README.md) | [R10 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B7 · Resistor network · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0176](../functional_block_configuration_resistor_network/example/example_0176/README.md) | [R11 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B8 · Resistor network · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0177](../functional_block_configuration_resistor_network/example/example_0177/README.md) | [R12 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B9 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0178](../functional_block_configuration_resistor_network/example/example_0178/README.md) | [R2 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |
| [B10 · Resistor network · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0175](../functional_block_configuration_resistor_network/example/example_0175/README.md) | [R9 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |

<a name="circuit-6"></a>
### Activity · Green · RED

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0217](../functional_block_indicator_activity/example/example_0217/README.md) | [LED4 Green](https://oom.lt/electronic_led_0805_green) · [R7 470](https://oom.lt/electronic_resistor_0805_470_ohm) |
| [B12 · Activity · GREEN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0218](../functional_block_indicator_activity/example/example_0218/README.md) | [GREEN0 RED](https://oom.lt/electronic_led_0805_red) · [R8 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

<a name="circuit-7"></a>
### Capacitor · 3 × 0.1µF · 10uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0340](../functional_block_analog_capacitor/example/example_0340/README.md) | [C13 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B14 · Capacitor · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0341](../functional_block_analog_capacitor/example/example_0341/README.md) | [C14 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B15 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0342](../functional_block_analog_capacitor/example/example_0342/README.md) | [C5 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B16 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0343](../functional_block_analog_capacitor/example/example_0343/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0344](../functional_block_analog_capacitor/example/example_0344/README.md) | [C4 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Diode · 2 × MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0196](../functional_block_analog_diode/example/example_0196/README.md) | D3 MBR120 (unmatched) |
| [B19 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0197](../functional_block_analog_diode/example/example_0197/README.md) | D4 MBR120 (unmatched) |

<a name="circuit-9"></a>
### GPIO header · 2 × 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · GPIO header · CONTROL0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0736](../functional_block_connector_header/example/example_0736/README.md)<br>CONTROL0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [CONTROL0 Control Breakout](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B21 · GPIO header · GPIO1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0737](../functional_block_connector_header/example/example_0737/README.md)<br>GPIO1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [GPIO1 GPIO breakout](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-10"></a>
### Power · JST PH · X2 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Power · JST PH · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0042](../functional_block_connector_jst/example/example_0042/README.md)<br>X2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X2 JST-PH (unmatched) |

<a name="circuit-11"></a>
### Terminal · 2 × 3.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0083](../functional_block_connector_terminal/example/example_0083/README.md) | J1 3.5mm (unmatched) |
| [B24 · Terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0084](../functional_block_connector_terminal/example/example_0084/README.md) | J2 3.5mm (unmatched) |

<a name="circuit-12"></a>
### USB · X1 · Micro B

| Circuit and taxonomy | Components |
|---|---|
| [B25 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0106](../functional_block_connector_usb/example/example_0106/README.md) | [X1 Micro B](https://oom.lt/electronic_connector_micro_usb_surface_mount_5_pin_right_angle_4ucon_20329) |

<a name="circuit-13"></a>
### Diode · D2 · 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0012](../functional_block_level_translation_diode/example/example_0012/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-14"></a>
### Flash · U1 ·  MX25L1606

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [spi](../../navigation/functional_block/memory/flash/spi/README.md) / [example_0002](../functional_block_memory_flash_spi/example/example_0002/README.md) | U1  MX25L1606 (unmatched) |

<a name="circuit-15"></a>
### Ferrite · 2 × ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0075](../functional_block_power_supply_ferrite/example/example_0075/README.md) | FB1 ferrite (unmatched) |
| [B29 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0076](../functional_block_power_supply_ferrite/example/example_0076/README.md) | FB2 ferrite (unmatched) |

<a name="circuit-16"></a>
### Test contacts · 3 × PTR1B1,27

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0262](../functional_block_test_contact/example/example_0262/README.md) | TP1 PTR1B1,27 (unmatched) |
| [B31 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0263](../functional_block_test_contact/example/example_0263/README.md) | TP2 PTR1B1,27 (unmatched) |
| [B32 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95f0d6&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0264](../functional_block_test_contact/example/example_0264/README.md) | TP3 PTR1B1,27 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

TS2012 value on a TPA2012D2 symbol. VIN and VBUS feed VHIGH through separate diodes. R2 spans USB, reset and power control.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

32 blocks · 232 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U3 specifies TS2012 on an AUDIOAMP_TPA2012D2 symbol. Confirm the fitted WQFN20 variant and pinout.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONTROL0](oomp_normalized/presentation/functional_blocks.html#B20) | Serial and audio | RX_5V reaches RX via D2. TX is direct. L_AC and R_AC also feed U3. CS selects flash. GPIO, PWRBUTTON and rails share this row. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B21) | Trigger inputs | GPIO0_0 through GPIO0_10 reach U2 and R9 to R11. GPIO0_12 drives the LED branch. RST also reaches R2. |
<!-- catalogue-blocks:end -->
