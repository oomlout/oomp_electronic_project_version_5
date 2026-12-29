# Adafruit Airlift Bitsy Add-On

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

OOMP matched **12 of 15 eligible references (80.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC3 | 1 | [`electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125`](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| R2 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| SW2 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D7 | LED_RGB_PLCC63535 | RGBLED_3535_PLCC6 | Component family was inferred, but package size was not. |
| IC4 | ATECCX08 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U5 | NINA-W102 | ARDUINO-UCS&SOCS_NINA-W1X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Airlift-Bitsy-Add-On-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_airlift_bitsy_add_on_pcb_adafruit_airlift_bitsy_add_on_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [example_0020](../board_pattern_radio/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Airlift Bitsy Add On modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0960/README.md) · [SPI](../interface_digital_spi/example/example_0414/README.md) · [UART](../interface_digital_uart/example/example_0492/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0856/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0303/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Rgb](#circuit-1) | [Resistor network](#circuit-2) | [Radio](#circuit-3) | [Strap](#circuit-4) | [GPIO header](#circuit-5) | [Switch](#circuit-6) | [Buffer](#circuit-7) | [3.3V rail bypass](#circuit-8) | [Authentication](#circuit-9)

<a name="circuit-1"></a>
### Rgb · D7 · LED_RGB_PLCC63535

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rgb · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb](../../navigation/functional_block/indicator/rgb/README.md) / [example_0002](../functional_block_indicator_rgb/example/example_0002/README.md) | D7 LED_RGB_PLCC63535 (unmatched) · [R1 1K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_1000_ohm_8_pin) |

<a name="circuit-2"></a>
### Resistor network · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0289](../functional_block_configuration_resistor_network/example/example_0289/README.md) | [R2 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### Radio · U5 · NINA-W102

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Radio · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [nina_w102](../../navigation/functional_block/communication/radio/nina_w102/README.md) / [example_0001](../functional_block_communication_radio_nina_w102/example/example_0001/README.md)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 1.90 mm) | U5 NINA-W102 (unmatched) |
| [B11 · Local bypass for U5 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0624](../functional_block_power_supply_bypass/example/example_0624/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Strap · 3 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0374](../functional_block_configuration_strap/example/example_0374/README.md) | SJ6 SOLDERJUMPER (unmatched) |
| [B5 · Strap · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0375](../functional_block_configuration_strap/example/example_0375/README.md) | SJ7 SOLDERJUMPER (unmatched) |
| [B6 · Strap · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0376](../functional_block_configuration_strap/example/example_0376/README.md) | SJ8 SOLDERJUMPER (unmatched) |

<a name="circuit-5"></a>
### GPIO header · 2 × 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1197](../functional_block_connector_header/example/example_1197/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B8 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1198](../functional_block_connector_header/example/example_1198/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 HEADER-1X14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-6"></a>
### Switch · SW2 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0119](../functional_block_input_switch/example/example_0119/README.md) | [SW2 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-7"></a>
### Buffer · IC3 · 74AHC1G125

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Buffer · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0024](../functional_block_logic_buffer/example/example_0024/README.md)<br>↳ Local bypass · C5 10uF · 3.3V to GND (inferred, 3.25 mm) | [IC3 74AHC1G125](https://oom.lt/electronic_ic_logic_single_buffer_tri_state_sot_23_5_nexperia_74ahc1g125gv_125) |
| [B16 · Local bypass for IC3 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### 3.3V rail bypass · 4 × 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0671](../functional_block_power_supply_bypass/example/example_0671/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-9"></a>
### Authentication · IC4 · ATECCX08

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Authentication · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=efe82f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [authentication](../../navigation/functional_block/security/authentication/README.md) / [ateccx08](../../navigation/functional_block/security/authentication/ateccx08/README.md) / [example_0002](../functional_block_security_authentication_ateccx08/example/example_0002/README.md) | IC4 ATECCX08 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U5 drives RGB through R1 and returns SPI data via IC3. IC4 shares I²C. Check SJ6–8 before serial use.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 126 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Module controls | SCL/SDA reach IC4. ESP_CS controls IC3. Check SJ6–8 for ETX, ERX and GPIO0. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Radio SPI | MOSI and SCK reach U5. MISO returns via IC3 alongside host GPIO. |
<!-- catalogue-blocks:end -->
