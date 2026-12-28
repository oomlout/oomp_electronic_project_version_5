# Adafruit_NeoParticle24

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

OOMP matched **48 of 52 eligible references (92.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C7, C8, C10, C12, C14, C16, C17, C19, C20, C21, C22 | 15 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8, LED9, LED10, LED11, LED12, LED13, LED14, LED15, LED16, LED17, LED18, LED19, LED20, LED21, LED22, LED23, LED24 | 24 | [`electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$3, U$4, U$5, U$6, U$9, U$10 | 6 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | 741G125DBVAHC | SOT23-5 | No supported OOMP component family could be inferred. |
| U$2 | PHOTON | SPARK_CORE_STACKABLE | No supported OOMP component family could be inferred. |
| X1 | JST-2PH | JSTPH2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Particle-Spark-Neopixel-Ring-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_particle_spark_neopixel_ring_pcb_adafruit_neo_particle24_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [example_0009](../board_pattern_lighting_addressable_led/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Neo Particle24 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0357/README.md) |

[Addressable LED](#circuit-1) | [Module](#circuit-2) | [Series resistor](#circuit-3) | [Buffer](#circuit-4) | [Strap](#circuit-5) | [Contact](#circuit-6) | [Data only header](#circuit-7) | [VDD rail bypass](#circuit-8) | [Series diode](#circuit-9)

<a name="circuit-1"></a>
### Addressable LED · LED1 · WS2812B5050

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0067](../functional_block_indicator_addressable_led/example/example_0067/README.md) | [LED1 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED2 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED3 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED4 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED5 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED6 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED7 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED8 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED9 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED10 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED11 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED12 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED13 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED14 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED15 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED16 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED17 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED18 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED19 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED20 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED21 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED22 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED23 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED24 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) |

<a name="circuit-2"></a>
### Module · U$2 · PHOTON

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Module · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [photon](../../navigation/functional_block/controller/module/photon/README.md) / [example_0001](../functional_block_controller_module_photon/example/example_0001/README.md) | U$2 PHOTON (unmatched) |

<a name="circuit-3"></a>
### Series resistor · R1 · 470 ohm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Series resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0030](../functional_block_analog_series_resistor/example/example_0030/README.md) | [R1 470 ohm](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-4"></a>
### Buffer · IC1 · 74AHC1G125DBV

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Buffer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74ahc1g125](../../navigation/functional_block/communication/buffer/74ahc1g125/README.md) / [example_0001](../functional_block_communication_buffer_74ahc1g125/example/example_0001/README.md) | IC1 74AHC1G125DBV (unmatched) |

<a name="circuit-5"></a>
### Strap · SJ2 · SOLDERJUMPER_CLOSED

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0272](../functional_block_configuration_strap/example/example_0272/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-6"></a>
### Contact · X1 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Contact · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0058](../functional_block_connector_contact/example/example_0058/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [ph](../../navigation/functional_block/connector/unclassified/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/unclassified/jst/ph/2_mm/README.md) | X1 JST-2PH (unmatched) |

<a name="circuit-7"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0845](../functional_block_connector_header/example/example_0845/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0846](../functional_block_connector_header/example/example_0846/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 PINHD-1X1CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### VDD rail bypass · 15 × 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VDD rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · VDD rail bypass · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C12 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · VDD rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C14 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B12 · VDD rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C16 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B13 · VDD rail bypass · C17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C17 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · VDD rail bypass · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C19 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · VDD rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B16 · VDD rail bypass · C20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C20 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B17 · VDD rail bypass · C21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C21 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B18 · VDD rail bypass · C22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C22 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B19 · VDD rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · VDD rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B21 · VDD rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B22 · VDD rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B23 · VDD rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0699](../functional_block_power_supply_bypass/example/example_0699/README.md) | [C8 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-9"></a>
### Series diode · D1 · MBR120

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Series diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8e67b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [example_0002](../functional_block_protection_series_diode/example/example_0002/README.md) | D1 MBR120 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

24 pixels have successive DO to DI connections. SJ2 can join host D6 to DIN. IC1 feeds R1. D1 links the external supply to VDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 213 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Pixel data input | DIN enters IC1 and R1 before LED1. Check SJ2 for D6. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Pixel data output | LED24 DO reaches this contact for cascading. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1) → [LED16](oomp_normalized/presentation/functional_blocks.html#B1) → [LED17](oomp_normalized/presentation/functional_blocks.html#B1) → [LED18](oomp_normalized/presentation/functional_blocks.html#B1) → [LED19](oomp_normalized/presentation/functional_blocks.html#B1) → [LED20](oomp_normalized/presentation/functional_blocks.html#B1) → [LED21](oomp_normalized/presentation/functional_blocks.html#B1) → [LED22](oomp_normalized/presentation/functional_blocks.html#B1) → [LED23](oomp_normalized/presentation/functional_blocks.html#B1) → [LED24](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (470 ohm, other side IC1.4)

Output side · JP2.1
<!-- catalogue-blocks:end -->
