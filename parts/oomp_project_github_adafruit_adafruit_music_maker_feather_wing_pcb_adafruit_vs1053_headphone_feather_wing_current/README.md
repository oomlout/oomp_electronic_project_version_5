# Adafruit VS1053 Headphone FeatherWing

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

OOMP matched **23 of 33 eligible references (69.7%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C8, C19 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C20 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C21, C22 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C26 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16 | 1 | [`electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 220uF | PANASONIC_C | Component family was inferred, but package size was not. |
| C2 | 220uF | PANASONIC_C | Component family was inferred, but package size was not. |
| CN1 | 2908-05WB-M6 | MICROSD | Component family was inferred, but package size was not. |
| FB1 | FERITTE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| FB2 | FERITTE | 0805-NO | The component value could not be normalized into an OOMP ID. |
| MS1 | FEATHERWING_NODIM | FEATHERWING_NODIM | No supported OOMP component family could be inferred. |
| U1 | VS1053B | LQFP48 | No supported OOMP component family could be inferred. |
| U2 | AP7312-1833W6-7 | SOT23-6 | No supported OOMP component family could be inferred. |
| X1 | AUDIO_3.5MMJACK_4POL | 4UCONN_18510 | No supported OOMP component family could be inferred. |
| Y1 | ABM8G-12.288MHZ-4Y-T3 | CRYSTAL_3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Music-Maker-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0056](../board_pattern_audio/example/example_0056/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit VS1053 Headphone Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0433/README.md) · [UART](../interface_digital_uart/example/example_0507/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0040/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0558/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0882/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0789/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0314/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal](#circuit-1) | [Resistor network](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Codec](#circuit-7) | [Strap](#circuit-8) | [Contact](#circuit-9) | [GPIO header](#circuit-10) | [GPIO header](#circuit-11) | [SPI header](#circuit-12) | [Data only header](#circuit-13) | [Stereo outputs header](#circuit-14) | [Switch](#circuit-15) | [Removable](#circuit-16) | [3.3V rail bypass](#circuit-17) | [Ferrite](#circuit-18)

<a name="circuit-1"></a>
### Crystal · Y1 · ABM8G-12.288MHZ-4Y-T3

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0065](../functional_block_clock_crystal/example/example_0065/README.md) | Y1 ABM8G-12.288MHZ-4Y-T3 (unmatched) · [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C5 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [R1 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) |

<a name="circuit-2"></a>
### Resistor network · R16 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0296](../functional_block_configuration_resistor_network/example/example_0296/README.md) | [R16 100K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100000_ohm_8_pin) |

<a name="circuit-3"></a>
### Linear regulator · U2 · AP7312-1833W6-7

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7312](../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_ap7312/example/example_0006/README.md)<br>↳ Input bypass · C20 10µF · 3.3V to GND | U2 AP7312-1833W6-7 (unmatched) · [C20 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × 10nF · 2 × 220uF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0372](../functional_block_analog_capacitor/example/example_0372/README.md) | [C26 0.1µF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0574](../functional_block_analog_capacitor/example/example_0574/README.md) | [C21 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B6 · Capacitor · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0575](../functional_block_analog_capacitor/example/example_0575/README.md) | [C22 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B7 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0576](../functional_block_analog_capacitor/example/example_0576/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0577](../functional_block_analog_capacitor/example/example_0577/README.md) | C1 220uF (unmatched) |
| [B9 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0578](../functional_block_analog_capacitor/example/example_0578/README.md) | C2 220uF (unmatched) |

<a name="circuit-5"></a>
### Rail bias · R2 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0477](../functional_block_analog_rail_bias/example/example_0477/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 100 · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0339](../functional_block_analog_resistor/example/example_0339/README.md) | [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B12 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0340](../functional_block_analog_resistor/example/example_0340/README.md) | [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B13 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0341](../functional_block_analog_resistor/example/example_0341/README.md) | [R3 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B14 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0342](../functional_block_analog_resistor/example/example_0342/README.md) | [R4 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-7"></a>
### Codec · U1 · VS1053B

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Codec · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [vs1053](../../navigation/functional_block/audio/codec/vs1053/README.md) / [example_0002](../functional_block_audio_codec_vs1053/example/example_0002/README.md)<br>↳ Local bypass · C8 1µF · AVDD to AGND (inferred, 2.88 mm) | U1 VS1053B (unmatched) |
| [B28 · Local bypass for U1 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0788](../functional_block_power_supply_bypass/example/example_0788/README.md) | [C8 1µF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Strap · SOLDERJUMPER · SOLDERJUMPERCLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · MIDI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0264](../functional_block_configuration_strap/example/example_0264/README.md) | MIDI0 SOLDERJUMPER (unmatched) |
| [B17 · Strap · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0399](../functional_block_configuration_strap/example/example_0399/README.md) | RST0 SOLDERJUMPERCLOSED (unmatched) |

<a name="circuit-9"></a>
### Contact · X1 · AUDIO_3.5MMJACK_4POL

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0077](../functional_block_connector_contact/example/example_0077/README.md) | X1 AUDIO_3.5MMJACK_4POL (unmatched) |

<a name="circuit-10"></a>
### GPIO header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0032](../functional_block_connector_feather/example/example_0032/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING_NODIM (unmatched) |

<a name="circuit-11"></a>
### GPIO header · JP1 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1237](../functional_block_connector_header/example/example_1237/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-12"></a>
### SPI header · JP3 · 13 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · SPI header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1238](../functional_block_connector_header/example/example_1238/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP3 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

<a name="circuit-13"></a>
### Data only header · JP5 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0829](../functional_block_connector_header/example/example_0829/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP5 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-14"></a>
### Stereo outputs header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Stereo outputs header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1239](../functional_block_connector_header/example/example_1239/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · Stereo outputs header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1240](../functional_block_connector_header/example/example_1240/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-15"></a>
### Switch · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0407](../functional_block_input_switch/example/example_0407/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-16"></a>
### Removable · CN1 · 2908-05WB-M6

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Removable · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0041](../functional_block_memory_removable/example/example_0041/README.md) | CN1 2908-05WB-M6 (unmatched) |

<a name="circuit-17"></a>
### 3.3V rail bypass · C19 · 1µF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · 3.3V rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0598](../functional_block_power_supply_bypass/example/example_0598/README.md) | [C19 1µF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-18"></a>
### Ferrite · 2 × FERITTE

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0082](../functional_block_power_supply_ferrite/example/example_0082/README.md) | FB1 FERITTE (unmatched) |
| [B30 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6776d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0083](../functional_block_power_supply_ferrite/example/example_0083/README.md) | FB2 FERITTE (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

C1 and C2 couple the filtered stereo signals to R_OUT and L_OUT. SW1 returns RESET to AGND.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

30 blocks · 186 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B19) | Feather codec and card bus | MISO, MOSI and SCLK accompany MP3CS, XDCS, SD_CS and the DREQ handshake. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Codec control | DREQ, MP3CS, XDCS and SD_CS control the codec and card. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | SPI and control | SCLK, MOSI and MISO serve the codec and card. MP3_RX is a separate receive line. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | MP3RST reaches U1 and RST0. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Stereo outputs | JP2 carries R_OUT and JP4 carries L_OUT, each with AGND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B24) | Stereo outputs | JP2 carries R_OUT and JP4 carries L_OUT, each with AGND. |
<!-- catalogue-blocks:end -->
