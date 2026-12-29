# Adafruit Prop Maker FeatherWing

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

OOMP matched **25 of 40 eligible references (62.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C15 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C9, C13 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| EN_PINS0, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC2 | 1 | [`electronic_ic_logic_single_buffer_tri_state_sot_23_5_diodes_incorporated_74ahct1g125w5_7`](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_diodes_incorporated_74ahct1g125w5_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| IC4 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R5, R6, R11 | 5 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |
| U5 | 1 | [`electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr`](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D2 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| NEO0 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |
| Q2 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q3 | DMG3415U-7 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q4 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q5 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q6 | DMG3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| R7 | 3o | _1206 | The component value could not be normalized into an OOMP ID. |
| R8 | 1.75o | _1206 | The component value could not be normalized into an OOMP ID. |
| R9 | 1.75o | _1206 | The component value could not be normalized into an OOMP ID. |
| U$1 | CON_MOLEX_2P | 53398-0271 | No supported OOMP component family could be inferred. |
| VR2 | 10K trim | TRIMPOT_BOURNS_3303W | No supported OOMP component family could be inferred. |
| X6 | CON_JST_PH_2PIN_MTPH2 | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Prop-Maker-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_prop_maker_feather_wing_pcb_adafruit_prop_maker_feather_wing_current/functional_blocks.html)

Pattern awaiting review · [board_pattern](../../navigation/board_pattern/README.md) / [example_0021](../board_pattern/example/example_0021/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Prop Maker Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0521/README.md) · [SPI](../interface_digital_spi/example/example_0226/README.md) · [UART](../interface_digital_uart/example/example_0272/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0243/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0471/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0163/README.md) |

[Load switch](#circuit-1) | [Low side mosfet](#circuit-2) | [Pullups · I²C](#circuit-3) | [Motion sensor](#circuit-4) | [Capacitor](#circuit-5) | [Potentiometer](#circuit-6) | [Resistor](#circuit-7) | [Amplifier](#circuit-8) | [Audio](#circuit-9) | [Data only · JST PH](#circuit-10) | [I²C header](#circuit-11) | [GPIO header](#circuit-12) | [Data only header](#circuit-13) | [RGB output header](#circuit-14) | [Power and data · JST PH](#circuit-15) | [Switch](#circuit-16) | [Buffer](#circuit-17)

<a name="circuit-1"></a>
### Load switch · Q3 · DMG3415U-7

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0008](../functional_block_power_supply_load_switch/example/example_0008/README.md) | Q3 DMG3415U-7 (unmatched) · Q2 DMG3406 (unmatched) · D1 MBR120 (unmatched) · D2 MBR120 (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R11 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-2"></a>
### Low side mosfet · 3 × DMG3406

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Low side mosfet · Q4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0006](../functional_block_drive_low_side_mosfet/example/example_0006/README.md) | Q4 DMG3406 (unmatched) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R9 1.75o (unmatched) |
| [B3 · Low side mosfet · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0007](../functional_block_drive_low_side_mosfet/example/example_0007/README.md) | Q5 DMG3406 (unmatched) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R8 1.75o (unmatched) |
| [B4 · Low side mosfet · Q6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [example_0008](../functional_block_drive_low_side_mosfet/example/example_0008/README.md) | Q6 DMG3406 (unmatched) · [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R7 3o (unmatched) |

<a name="circuit-3"></a>
### Pullups · I²C · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0045](../functional_block_communication_i2c_pullups/example/example_0045/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Motion sensor · IC4 · LIS3DH

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motion sensor · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis3dh](../../navigation/functional_block/sensor/motion/lis3dh/README.md) / [example_0004](../functional_block_sensor_motion_lis3dh/example/example_0004/README.md)<br>↳ Local bypass · C4 1uF · +3V3 to GND | [IC4 LIS3DH](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · 4 × 10uF · 2 × 1uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0255](../functional_block_analog_capacitor/example/example_0255/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B8 · Capacitor · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0255](../functional_block_analog_capacitor/example/example_0255/README.md) | [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B9 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0255](../functional_block_analog_capacitor/example/example_0255/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0255](../functional_block_analog_capacitor/example/example_0255/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0256](../functional_block_analog_capacitor/example/example_0256/README.md) | [C13 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B12 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0257](../functional_block_analog_capacitor/example/example_0257/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Potentiometer · VR2 · 10K trim

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Potentiometer · VR2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [potentiometer](../../navigation/functional_block/analog/potentiometer/README.md) / [example_0003](../functional_block_analog_potentiometer/example/example_0003/README.md) | VR2 10K trim (unmatched) |

<a name="circuit-7"></a>
### Resistor · 2 × 100

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0189](../functional_block_analog_resistor/example/example_0189/README.md) | [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B15 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0190](../functional_block_analog_resistor/example/example_0190/README.md) | [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-8"></a>
### Amplifier · U5 · PAM8302AASCR

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Amplifier · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0018](../functional_block_audio_amplifier/example/example_0018/README.md) | [U5 PAM8302AASCR](https://oom.lt/electronic_ic_amplifier_class_d_mono_msop_8_diodes_incorporated_pam8302aascr) |

<a name="circuit-9"></a>
### Audio · U$1 · CON_MOLEX_2P

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Audio · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0018](../functional_block_connector_audio/example/example_0018/README.md) | U$1 CON_MOLEX_2P (unmatched) |

<a name="circuit-10"></a>
### Data only · JST PH · X6 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Data only · JST PH · X6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0045](../functional_block_connector_contact/example/example_0045/README.md)<br>X6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [ph](../../navigation/functional_block/connector/data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/data/jst/ph/2_mm/README.md) | X6 CON_JST_PH_2PIN_MTPH2 (unmatched) |

<a name="circuit-11"></a>
### I²C header · MS1 · 30 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · I²C header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0013](../functional_block_connector_feather/example/example_0013/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-12"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0644](../functional_block_connector_header/example/example_0644/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B21 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0645](../functional_block_connector_header/example/example_0645/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-13"></a>
### Data only header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Data only header · EN_PINS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0646](../functional_block_connector_header/example/example_0646/README.md)<br>EN_PINS0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [EN_PINS0 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B23 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0647](../functional_block_connector_header/example/example_0647/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-14"></a>
### RGB output header · JP5 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · RGB output header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0648](../functional_block_connector_header/example/example_0648/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 HEADER-1X4ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-15"></a>
### Power and data · JST PH · NEO0 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Power and data · JST PH · NEO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0030](../functional_block_connector_jst/example/example_0030/README.md)<br>NEO0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [ph](../../navigation/functional_block/connector/power_and_data/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | NEO0 JST PH 3 (unmatched) |

<a name="circuit-16"></a>
### Switch · SW1 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0192](../functional_block_input_switch/example/example_0192/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-17"></a>
### Buffer · IC2 · 74AHCT1G125DBV

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Buffer · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80fea2&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0011](../functional_block_logic_buffer/example/example_0011/README.md) | [IC2 74AHCT1G125DBV](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_diodes_incorporated_74ahct1g125w5_7) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q3 switches V+ from the diode-fed VBUS and VBAT node. A0 feeds the audio control. IC2 buffers the pixel branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 168 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B19) | Feather sensor and lighting I/O | SCL and SDA accompany IRQ, SWITCH, NEOPIXEL and separate red, green and blue signals. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Prop controls | SCL/SDA and IRQ serve the accelerometer. RGB, NEOPIXEL and POWER reach switched branches. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B21) | Audio and host I/O | A0 feeds VR2. SPI and RX/TX contacts pass through from MS1. |
| [EN_PINS0](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | ENABLE and ground reach the power switch. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Switch contact | SWITCH and ground reach the host input. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B24) | RGB output | V+ and three switched resistor branches reach the four contacts. |
<!-- catalogue-blocks:end -->
