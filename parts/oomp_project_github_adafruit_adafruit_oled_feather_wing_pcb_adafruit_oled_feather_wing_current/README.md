# Adafruit OLED FeatherWing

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

OOMP matched **16 of 19 eligible references (84.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_390000_ohm`](https://oom.lt/electronic_resistor_0805_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R7 | 2 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1, SW2, SW3, SW4 | 4 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC5 | APX803 | SOT23 | No supported OOMP component family could be inferred. |
| LCD1 | OLED 128x32 | UG-2832HSWEG02_WRAPUNDER | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-OLED-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_oled_feather_wing_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [oled](../../navigation/board_pattern/display/oled/README.md) / [example_0006](../board_pattern_display_oled/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit OLED Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0242/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0009/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0109/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0077/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0075/README.md) |

[Panel](#circuit-1) | [Reset](#circuit-2) | [Pullups · I²C](#circuit-3) | [Rail bias](#circuit-4) | [GPIO header](#circuit-5) | [GPIO header](#circuit-6) | [Switch](#circuit-7) | [3.3V rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Panel · LCD1 · OLED 128x32

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · LCD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0005](../functional_block_display_panel_oled/example/example_0005/README.md) | LCD1 OLED 128x32 (unmatched) · [R3 390K](https://oom.lt/electronic_resistor_0805_390000_ohm) · [C1 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Reset · IC5 · APX803

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0022](../functional_block_programming_reset/example/example_0022/README.md) | IC5 APX803 (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-3"></a>
### Pullups · I²C · R4 · 2.2K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0018](../functional_block_communication_i2c_pullups/example/example_0018/README.md) | [R4 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) · [R7 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |

<a name="circuit-4"></a>
### Rail bias · R1 · 100K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0176](../functional_block_analog_rail_bias/example/example_0176/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

<a name="circuit-5"></a>
### GPIO header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B5 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [example_0005](../functional_block_connector_feather/example/example_0005/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING (unmatched) |

<a name="circuit-6"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0322](../functional_block_connector_header/example/example_0322/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B7 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0323](../functional_block_connector_header/example/example_0323/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-7"></a>
### Switch · 4 × KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0119](../functional_block_input_switch/example/example_0119/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
| [B9 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0301](../functional_block_input_switch/example/example_0301/README.md) | [SW2 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
| [B10 · Switch · SW3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0302](../functional_block_input_switch/example/example_0302/README.md) | [SW3 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |
| [B11 · Switch · SW4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0303](../functional_block_input_switch/example/example_0303/README.md) | [SW4 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-8"></a>
### 3.3V rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39d4fe&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0748](../functional_block_power_supply_bypass/example/example_0748/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Contours disagree on a 5.08 mm recess. Both clear the pads. SJ1 links OLED_RST and RESET.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 111 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B5) | Feather OLED control | SCL and SDA serve the OLED. H, I and J carry switch signals alongside reset. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | OLED and buttons | SCL/SDA reach LCD1. H, I and J reach buttons and Feather GPIO. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Feather signal row | Host SCK, MOSI, MISO, RX, TX and A0–A5 pass to JP1. The OLED uses the opposite row. |
<!-- catalogue-blocks:end -->
