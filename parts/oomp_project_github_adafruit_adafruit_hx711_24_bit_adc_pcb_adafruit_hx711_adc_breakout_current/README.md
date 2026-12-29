# Adafruit HX711 ADC Breakout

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

OOMP matched **23 of 25 eligible references (92.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C7, C8, C9 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R5 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SW1 | 1 | [`electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101`](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$1, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| X3 | 1 | [`electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711`](https://oom.lt/electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | 3.3uH  MLF1608A3R3JT000 | 0603-NO | No supported OOMP component family could be inferred. |
| Q1 | S8550 | SOT23-WIDE | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-HX711-24-bit-ADC-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_hx711_24_bit_adc_pcb_adafruit_hx711_adc_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [load_cell](../../navigation/board_pattern/sensor/load_cell/README.md) / [example_0006](../board_pattern_sensor_load_cell/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit HX711 ADC Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Converter](#circuit-1) | [Filter](#circuit-2) | [RC filter](#circuit-3) | [Mode](#circuit-4) | [Supply select](#circuit-5) | [Power and data header](#circuit-6) | [Terminal](#circuit-7)

<a name="circuit-1"></a>
### Converter · X3 · HX711

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Converter · X3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [hx711](../../navigation/functional_block/analog/converter/hx711/README.md) / [example_0001](../functional_block_analog_converter_hx711/example/example_0001/README.md) | [X3 HX711](https://oom.lt/electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711) · Q1 S8550 (unmatched) · [R6 8.2K](https://oom.lt/electronic_resistor_0603_8200_ohm) · [R7 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Filter · L1 · 3.3uH  MLF1608A3R3JT000

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Filter · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [filter](../../navigation/functional_block/power_supply/filter/README.md) / [example_0003](../functional_block_power_supply_filter/example/example_0003/README.md) | L1 3.3uH  MLF1608A3R3JT000 (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### RC filter · 2 × 100

| Circuit and taxonomy | Components |
|---|---|
| [B3 · RC filter · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [example_0001](../functional_block_analog_rc_filter_differential/example/example_0001/README.md) | [R1 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · RC filter · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [differential](../../navigation/functional_block/analog/rc_filter/differential/README.md) / [example_0002](../functional_block_analog_rc_filter_differential/example/example_0002/README.md) | [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Mode · SW1 · SPDT

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Mode · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0014](../functional_block_configuration_mode/example/example_0014/README.md) | [SW1 SPDT](https://oom.lt/electronic_switch_slide_surface_mount_spdt_alps_alpine_ssss811101) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Supply select · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Supply select · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0001](../functional_block_configuration_supply_select/example/example_0001/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-6"></a>
### Power and data header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0517](../functional_block_connector_header/example/example_0517/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### Terminal · JP2 · 6pin 2.54mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63ac24&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0056](../functional_block_connector_terminal/example/example_0056/README.md) | [JP2 6pin 2.54mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

HX711 SCLK and DATAOUT are a dedicated interface. SW1 selects RATE. SJ1 may join V+ and VDDIO. VPP is filtered excitation.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 68 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | HX711 control | SCLK and DATAOUT reach X3. RATE also reaches R8. Check SJ1 before feeding both rails. |
<!-- catalogue-blocks:end -->
