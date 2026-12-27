# Adafruit NeoPixel Ring 60 Quarter

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_60_quarter_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_60_quarter_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 28 eligible references (57.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 38 footprints. The last render placed 1 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8, LED9, LED10, LED11, LED12, LED13, LED14, LED15 | 15 | [`electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C4 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C5 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C6 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C7 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C9 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C10 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C11 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C13 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C14 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| U$1 | RING_END_CONN_X3 | RING_END_CONN_X3 | No supported OOMP component family could be inferred. |
| U$2 | RING_END_CONN_X3 | RING_END_CONN_X3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **262 DRC violations** (25 errors and 237 warnings) and **88 unconnected items**. 33 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPixel-Ring)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_ring_adafruit_neo_pixel_ring_60_quarter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [adafruit](../../navigation/board_pattern/lighting/addressable_led/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Neo Pixel Ring 60 Quarter modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pixel chain](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_45da63](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_45da63/README.md) | [LED1 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED2 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED3 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED4 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED5 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED6 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED7 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED8 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED9 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED10 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED11 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED12 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED13 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED14 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [LED15 WS2812B5050-NARROW](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_45da63](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_45da63/README.md) | [R1 470 ohm](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_45da63](../../navigation/functional_block/connector/contact/adafruit/adaf_45da63/README.md) | U$1 RING_END_CONN_X3 (unmatched) |
| [B4 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [adafruit](../../navigation/functional_block/connector/contact/adafruit/README.md) / [adaf_45da63_b4](../../navigation/functional_block/connector/contact/adafruit/adaf_45da63_b4/README.md) | U$2 RING_END_CONN_X3 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C10 C-EUC0603 (unmatched) |
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C11 C-EUC0603 (unmatched) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C13 C-EUC0603 (unmatched) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C14 C-EUC0603 (unmatched) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C2 C-EUC0603 (unmatched) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C4 C-EUC0603 (unmatched) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C5 C-EUC0603 (unmatched) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C6 C-EUC0603 (unmatched) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C7 C-EUC0603 (unmatched) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_178a0c](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_178a0c/README.md) | C9 C-EUC0603 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_45da63](../../navigation/functional_block/test/contact/adafruit/adaf_45da63/README.md) | TP1 TPTP20R (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_45da63_b16](../../navigation/functional_block/test/contact/adafruit/adaf_45da63_b16/README.md) | TP2 TPTP20R (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_45da63](../../navigation/functional_block/test/contact/adafruit/adaf_45da63/README.md) | TP3 TPTP20R (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_45da63_b16](../../navigation/functional_block/test/contact/adafruit/adaf_45da63_b16/README.md) | TP4 TPTP20R (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_45da63](../../navigation/functional_block/test/contact/adafruit/adaf_45da63/README.md) | TP5 TPTP20R (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45da63&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_45da63_b16](../../navigation/functional_block/test/contact/adafruit/adaf_45da63_b16/README.md) | TP6 TPTP20R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

15 pixels have successive DO to DI connections. U$1 feeds R1. U$2 carries the last data output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 94 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1) → [LED9](oomp_normalized/presentation/functional_blocks.html#B1) → [LED10](oomp_normalized/presentation/functional_blocks.html#B1) → [LED11](oomp_normalized/presentation/functional_blocks.html#B1) → [LED12](oomp_normalized/presentation/functional_blocks.html#B1) → [LED13](oomp_normalized/presentation/functional_blocks.html#B1) → [LED14](oomp_normalized/presentation/functional_blocks.html#B1) → [LED15](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (470 ohm, other side U$1.2)

Output side · U$2.2
<!-- catalogue-blocks:end -->
