# Adafruit 50pin to 40pin TFT with AR1100 Adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 23 eligible references (65.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 30 footprints. The last render placed 8 component models. Check model coverage for X1, J2, Y1, LED1, FB4, FB2, IC1, LED2, FB1, FB3, J1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6 | 2 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss`](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) | AR1100 contact map consistent, probable geometry. Representative family only. | unmatched |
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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0028](../board_pattern_display_tft/example/example_0028/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 50pin to 40pin TFT with AR1100 Adapter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0225/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0175/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0508/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0569/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0570/README.md) |

[Touch](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Resonator](#circuit-4) | [Fpc](#circuit-5) | [USB](#circuit-6) | [5.0V rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Touch · IC1 · AR1100_SSOP

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Touch · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [ar1100](../../navigation/functional_block/input/touch/ar1100/README.md) / [example_0005](../functional_block_input_touch_ar1100/example/example_0005/README.md)<br>↳ Local bypass · C3 10uF · Net-(IC1-VUSB) to GND | [IC1 AR1100_SSOP](https://oom.lt/electronic_ic_controller_resistive_touch_screen_ssop_20_microchip_ar1100_i_ss) · FB1 Ferrite (unmatched) · FB2 Ferrite (unmatched) · FB3 Ferrite (unmatched) · FB4 Ferrite (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · C5 dnp (unmatched) · [C6 0.01uF](https://oom.lt/electronic_capacitor_0805_10_nano_farad) · C7 dnp (unmatched) · [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

<a name="circuit-2"></a>
### Indicator · LED1 · Green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0077](../functional_block_indicator_status_power/example/example_0077/README.md) | [LED1 Green](https://oom.lt/electronic_led_0805_green) · [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Activity · LED2 · red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0223](../functional_block_indicator_activity/example/example_0223/README.md) | [LED2 red](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-4"></a>
### Resonator · Y1 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0010](../functional_block_clock_resonator/example/example_0010/README.md) | Y1 12MHz (unmatched) |

<a name="circuit-5"></a>
### Fpc · XF2-40-RARBT · XF2-50-REV

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Fpc · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [example_0016](../functional_block_connector_fpc/example/example_0016/README.md) | J1 XF2-40-RARBT (unmatched) |
| [B6 · Fpc · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [example_0017](../functional_block_connector_fpc/example/example_0017/README.md) | J2 XF2-50-REV (unmatched) |

<a name="circuit-6"></a>
### USB · X1 · USBMINIBLARGE

| Circuit and taxonomy | Components |
|---|---|
| [B7 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0112](../functional_block_connector_usb/example/example_0112/README.md) | X1 USBMINIBLARGE (unmatched) |

<a name="circuit-7"></a>
### 5.0V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · 5.0V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0566](../functional_block_power_supply_bypass/example/example_0566/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B9 · 5.0V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9d2db0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0567](../functional_block_power_supply_bypass/example/example_0567/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J2 share RGB, timing, LEDA and LEDK. Check single-ended panel bias contacts. IC1 uses USB power independently of VDD. Touch lines pass FB1 to FB4. Y1 is a three-contact resonator.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 154 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
