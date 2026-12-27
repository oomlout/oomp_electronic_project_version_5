# Adafruit 50pin to 40pin TFT with AR1100 Adapter

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **14 of 23 eligible references (60.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 30 footprints. The last render placed 8 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6 | 2 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED2 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1 | 1 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$11, U$14, U$15, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | Ferrite | _0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | _0805 | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | _0805 | The component value could not be normalized into an OOMP ID. |
| FB4 | Ferrite | _0805 | The component value could not be normalized into an OOMP ID. |
| IC1 | AR1100_SSOP | TSSOP20-5.3MMBODY | No supported OOMP component family could be inferred. |
| J1 | XF2-40?-RARBT | 4-1734839-0 | No supported OOMP component family could be inferred. |
| J2 | XF2-50?-REV | 5-1734839-0-REV | No supported OOMP component family could be inferred. |
| X1 | USBMINIBLARGE | USB-MINIB_LARGER | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-50pin-to-40pin-TFT-with-AR1100-Adapter-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_adapter](../../navigation/board_pattern/display_adapter/README.md) / [parallel](../../navigation/board_pattern/display_adapter/parallel/README.md) / [adafruit](../../navigation/board_pattern/display_adapter/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 50pin to 40pin TFT with AR1100 Adapter modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Indicator](#indicator-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB touch interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [ar1100](../../navigation/functional_block/input/touch/ar1100/README.md) / [adafruit](../../navigation/functional_block/input/touch/ar1100/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/input/touch/ar1100/adafruit/adaf_9d2db0/README.md) | IC1 AR1100_SSOP (unmatched) · FB1 Ferrite (unmatched) · FB2 Ferrite (unmatched) · FB3 Ferrite (unmatched) · FB4 Ferrite (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · C5 dnp (unmatched) · [C6 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · C7 dnp (unmatched) · [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/indicator/status/power/adafruit/adaf_9d2db0/README.md) | [LED1 Green](https://oom.lt/electronic_led_0805_green) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/indicator/activity/adafruit/adaf_9d2db0/README.md) | [LED2 red](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/clock/resonator/adafruit/adaf_9d2db0/README.md) | Y1 12MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/connector/fpc/adafruit/adaf_9d2db0/README.md) | J1 XF2-40-RARBT (unmatched) |
| [B6 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_9d2db0_b6](../../navigation/functional_block/connector/fpc/adafruit/adaf_9d2db0_b6/README.md) | J2 XF2-50-REV (unmatched) |
| [B7 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/connector/usb/adafruit/adaf_9d2db0/README.md) | X1 USBMINIBLARGE (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9d2db0](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9d2db0/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_9d2db0_b9](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_9d2db0_b9/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J2 share RGB, timing, LEDA and LEDK. Check single-ended panel bias contacts. IC1 uses USB power independently of VDD. Touch lines pass FB1 to FB4. Y1 is a three-contact resonator.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 154 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
