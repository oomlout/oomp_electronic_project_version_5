# Adafruit Gemma

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gemma_pcb_adafruit_gemma_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gemma_pcb_adafruit_gemma_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 22 eligible references (68.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 27 footprints. The last render placed 7 component models. Check model coverage for Q1, BOOT0, D3, CN1, IC2, PWR0, D2, X2, IC3. The match total includes 6 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| B0, B1, B2, GND0, UNK3V3, VBAT0 | 6 | [`mechanical_mounting_hole_1_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| BOOT0 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0603_68_ohm`](https://oom.lt/electronic_resistor_0603_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | JST-PH | JST-PH-2-SMT-RA | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| D3 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| IC2 | MIC5225-3.3v | SOT23-5L | No supported OOMP component family could be inferred. |
| IC3 | ATTINY85 | SOIC8 | No supported OOMP component family could be inferred. |
| Q1 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| X2 | MiniB | USB-MINI_MEDIUM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **189 DRC violations** (75 errors and 114 warnings) and **20 unconnected items**. 10 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Gemma-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gemma_pcb_adafruit_gemma_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [avr](../../navigation/board_pattern/wearable/avr/README.md) / [example_0002](../board_pattern_wearable_avr/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Gemma modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0158/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0164/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0213/README.md) |

[Diode or](#circuit-1) | [Usb filter](#circuit-2) | [Sew tabs](#circuit-3) | [Indicator](#circuit-4) | [Activity](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Power · JST PH](#circuit-8) | [Reset](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### Diode or · D2 · SCHOTTKY

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0006](../functional_block_power_supply_diode_or/example/example_0006/README.md) | D2 SCHOTTKY (unmatched) · D3 SCHOTTKY (unmatched) |

<a name="circuit-2"></a>
### Usb filter · X2 · MiniB

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [example_0005](../functional_block_communication_usb_filter/example/example_0005/README.md) | X2 MiniB (unmatched) · [R1 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R2 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R3 1.5K (0603)](https://oom.lt/electronic_resistor_0603_1500_ohm) |

<a name="circuit-3"></a>
### Sew tabs · B0 · SEWTAP-2.0IN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Sew tabs · B0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0005](../functional_block_connector_sew_tab/example/example_0005/README.md) | [B0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [B1 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [B2 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [GND0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [UNK3V3 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) · [VBAT0 SEWTAP-2.0IN](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_plated) |

<a name="circuit-4"></a>
### Indicator · PWR0 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0033](../functional_block_indicator_status_power/example/example_0033/README.md) | [PWR0 green](https://oom.lt/electronic_led_0805_green) · [R5 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-5"></a>
### Activity · BOOT0 · red

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0095](../functional_block_indicator_activity/example/example_0095/README.md) | [BOOT0 red](https://oom.lt/electronic_led_0805_red) · [R4 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-6"></a>
### Microcontroller · IC3 · ATTINY85

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [example_0002](../functional_block_controller_microcontroller_attiny85/example/example_0002/README.md) | IC3 ATTINY85 (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · IC2 · MIC5225-3.3v

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0009](../functional_block_power_supply_linear_regulator_mic522533/example/example_0009/README.md)<br>↳ Input bypass · C1 10uF · Net-(IC2-EN) to GND<br>↳ Output bypass · C8 10uF · +3V3 to GND | IC2 MIC5225-3.3v (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-8"></a>
### Power · JST PH · CN1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power · JST PH · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0012](../functional_block_connector_battery/example/example_0012/README.md)<br>CN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [ph](../../navigation/functional_block/connector/power/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN1 JST-PH (unmatched) |

<a name="circuit-9"></a>
### Reset · Q1 · reset

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0027](../functional_block_programming_reset/example/example_0027/README.md) | Q1 reset (unmatched) |

<a name="circuit-10"></a>
### Test contacts · TP1 · TPB2,54

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0122](../functional_block_test_contact/example/example_0122/README.md) | TP1 TPB2,54 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

B0 to B2 are sew contacts. VBAT0 reaches the joined diode outputs at IC2 EN. TP1 shares reset with Q1. R3 biases one of the two USB data branches.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 57 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
