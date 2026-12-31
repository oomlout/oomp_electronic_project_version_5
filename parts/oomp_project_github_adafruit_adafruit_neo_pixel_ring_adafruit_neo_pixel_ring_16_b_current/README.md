# Adafruit NeoPixel Ring 16 B

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_b_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_b_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 28 eligible references (78.6%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 32 footprints. The last render placed 0 component models. Check model coverage for LED10, LED5, JP1, JP4, LED16, C8, C6, LED6, LED3, C4, LED13, LED8, R1, JP6, C2, LED4, JP2, LED14, C5, LED2, LED7, LED1, JP3, LED12, LED9, LED15, JP5, LED11.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8, LED9, LED10, LED11, LED12, LED13, LED14, LED15, LED16 | 16 | [`electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C4 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C5 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C6 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| C8 | C-USC0603K | C0603K | The component value could not be normalized into an OOMP ID. |
| R1 | RESISTOR_0603_NOOUT | 0603-NO | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **247 DRC violations** (16 errors and 231 warnings) and **36 unconnected items**. 22 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPixel-Ring)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_16_b_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [example_0030](../board_pattern_lighting_addressable_led/example/example_0030/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Neo Pixel Ring 16 B modules">](oomp_normalized/presentation/module_square.svg)

[Addressable LED](#circuit-1) | [Return only header](#circuit-2) | [Data only header](#circuit-3) | [Power header](#circuit-4) | [+5V rail bypass](#circuit-5)

<a name="circuit-1"></a>
### Addressable LED · LED1 · WS2812B5050

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0079](../functional_block_indicator_addressable_led/example/example_0079/README.md) | [LED1 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED2 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED3 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED4 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED5 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED6 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED7 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED8 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED9 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED10 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED11 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED12 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED13 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED14 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED15 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED16 WS2812B5050](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · R1 RESISTOR_0603_NOOUT (unmatched) |

<a name="circuit-2"></a>
### Return only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Return only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1075](../functional_block_connector_header/example/example_1075/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP4 GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B3 · Return only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1075](../functional_block_connector_header/example/example_1075/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP6 GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-3"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1076](../functional_block_connector_header/example/example_1076/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP1 IN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B5 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1077](../functional_block_connector_header/example/example_1077/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-4"></a>
### Power header · 2 × 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1078](../functional_block_connector_header/example/example_1078/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP3 VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Power header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1078](../functional_block_connector_header/example/example_1078/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP5 VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### +5V rail bypass · 5 × C-USC0603K

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0712](../functional_block_power_supply_bypass/example/example_0712/README.md) | C2 C-USC0603K (unmatched) |
| [B9 · +5V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0712](../functional_block_power_supply_bypass/example/example_0712/README.md) | C4 C-USC0603K (unmatched) |
| [B10 · +5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0712](../functional_block_power_supply_bypass/example/example_0712/README.md) | C5 C-USC0603K (unmatched) |
| [B11 · +5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0712](../functional_block_power_supply_bypass/example/example_0712/README.md) | C6 C-USC0603K (unmatched) |
| [B12 · +5V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d31c0e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0712](../functional_block_power_supply_bypass/example/example_0712/README.md) | C8 C-USC0603K (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Sixteen WS2812B symbols share five shunts and two pairs of rail contacts. Resistance and capacitances unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B2) | Ring ground | Both contacts share the ring GND and bypass returns. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B3) | Ring ground | Both contacts share the ring GND and bypass returns. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Ring input | IN feeds LED1 DI through R1, value unspecified. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Ring output | OUT comes directly from LED16 DO. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Ring supply | Both contacts share +5V with all 16 pixel VDD pins. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | Ring supply | Both contacts share +5V with all 16 pixel VDD pins. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1) → [LED16](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (RESISTOR_0603_NOOUT, other side JP1.1)

Output side · JP2.1
<!-- catalogue-blocks:end -->
