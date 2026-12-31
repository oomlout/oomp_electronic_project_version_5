# Adafruit Trellis 4x4 3mm HT16K33

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_trellis_adafruit_trellis_4x4_3mm_ht16_k33_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_trellis_adafruit_trellis_4x4_3mm_ht16_k33_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **20 of 35 eligible references (57.1%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 42 footprints. The last render placed 6 component models. Check model coverage for TP2, TP1, LED1, TP3, TP4, SW1, C2, D4, D12, JP2, D10, D11, U1, D1, D2, D6, C4, JP4, D8, JP1, D5, D13, D9, JP3, D7, C3, C1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D2, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13 | 12 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5 | 3 | [`electronic_resistor_0805_47000_ohm`](https://oom.lt/electronic_resistor_0805_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1, U$2 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CAP_CERAMIC_0805 | _0805 | The component value could not be normalized into an OOMP ID. |
| C2 | CAP_CERAMIC_0805 | _0805 | The component value could not be normalized into an OOMP ID. |
| C3 | CAP_CERAMIC_0805 | _0805 | The component value could not be normalized into an OOMP ID. |
| C4 | CAP_CERAMIC_0805 | _0805 | The component value could not be normalized into an OOMP ID. |
| JP1 | HEADER-1X5EDGESMT | 1X5_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | HEADER-1X5EDGESMT | 1X5_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | HEADER-1X5EDGESMT | 1X5_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | HEADER-1X5EDGESMT | 1X5_SMT | PCB pad count or mounting type conflicts with the inferred part. |
| LED1 | TBD | LED3MM-4X4GRID | Component family was inferred, but package size was not. |
| SW1 | SWITCH-SILICON-4X4GRID-10MM-5.4MM | ELAST_PAD_SQUARE_10MM_5.4MM_4X4GRID | No supported OOMP component family could be inferred. |
| TP1 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP2 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP3 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| TP4 | TESTPOINT | TESTPOINT_SMT | No supported OOMP component family could be inferred. |
| U1 | HT16K33 28SOP | SOP28_300MIL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **493 DRC violations** (280 errors and 213 warnings) and **8 unconnected items**. 15 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_Trellis)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_trellis_adafruit_trellis_4x4_3mm_ht16_k33_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [example_0018](../board_pattern_input/example/example_0018/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Trellis 4x4 3mm HT16 K33 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0572/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0264/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0510/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Led driver](#circuit-2) | [Diode](#circuit-3) | [Resistor](#circuit-4) | [Strap](#circuit-5) | [I²C header](#circuit-6) | [Led matrix](#circuit-7) | [Switch matrix](#circuit-8) | [VCC rail bypass](#circuit-9) | [Test contacts](#circuit-10)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0049](../functional_block_communication_i2c_pullups/example/example_0049/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Led driver · U1 · HT16K33 28SOP

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Led driver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [ht16k33](../../navigation/functional_block/display/led_driver/ht16k33/README.md) / [example_0011](../functional_block_display_led_driver_ht16k33/example/example_0011/README.md)<br>↳ Local bypass · C5 10uF · VCC to GND (inferred, 2.69 mm) | U1 HT16K33 28SOP (unmatched) |
| [B27 · Local bypass for U1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0533](../functional_block_power_supply_bypass/example/example_0533/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Diode · 12 × 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0181](../functional_block_analog_diode/example/example_0181/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B4 · Diode · D10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0187](../functional_block_analog_diode/example/example_0187/README.md) | [D10 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B5 · Diode · D11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0188](../functional_block_analog_diode/example/example_0188/README.md) | [D11 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B6 · Diode · D12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0189](../functional_block_analog_diode/example/example_0189/README.md) | [D12 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B7 · Diode · D13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0190](../functional_block_analog_diode/example/example_0190/README.md) | [D13 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B8 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0191](../functional_block_analog_diode/example/example_0191/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B9 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0192](../functional_block_analog_diode/example/example_0192/README.md) | [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B10 · Diode · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0182](../functional_block_analog_diode/example/example_0182/README.md) | [D5 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B11 · Diode · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0183](../functional_block_analog_diode/example/example_0183/README.md) | [D6 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B12 · Diode · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0184](../functional_block_analog_diode/example/example_0184/README.md) | [D7 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B13 · Diode · D8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0185](../functional_block_analog_diode/example/example_0185/README.md) | [D8 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B14 · Diode · D9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0186](../functional_block_analog_diode/example/example_0186/README.md) | [D9 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-4"></a>
### Resistor · 3 × 47K

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0215](../functional_block_analog_resistor/example/example_0215/README.md) | [R3 47K](https://oom.lt/electronic_resistor_0805_47000_ohm) |
| [B16 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0216](../functional_block_analog_resistor/example/example_0216/README.md) | [R4 47K](https://oom.lt/electronic_resistor_0805_47000_ohm) |
| [B17 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0217](../functional_block_analog_resistor/example/example_0217/README.md) | [R5 47K](https://oom.lt/electronic_resistor_0805_47000_ohm) |

<a name="circuit-5"></a>
### Strap · 3 × SOLDERJUMPERREFLOW_NOPASTE

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Strap · A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0205](../functional_block_configuration_strap/example/example_0205/README.md) | A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B19 · Strap · A1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0206](../functional_block_configuration_strap/example/example_0206/README.md) | A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B20 · Strap · A2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0207](../functional_block_configuration_strap/example/example_0207/README.md) | A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

<a name="circuit-6"></a>
### I²C header · 4 × 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0702](../functional_block_connector_header/example/example_0702/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 HEADER-1X5EDGESMT (unmatched) |
| [B22 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0702](../functional_block_connector_header/example/example_0702/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 HEADER-1X5EDGESMT (unmatched) |
| [B23 · I²C header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0702](../functional_block_connector_header/example/example_0702/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 HEADER-1X5EDGESMT (unmatched) |
| [B24 · I²C header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0702](../functional_block_connector_header/example/example_0702/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP4 HEADER-1X5EDGESMT (unmatched) |

<a name="circuit-7"></a>
### Led matrix · LED1 · TBD

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Led matrix · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [led_matrix](../../navigation/functional_block/indicator/led_matrix/README.md) / [example_0001](../functional_block_indicator_led_matrix/example/example_0001/README.md) | LED1 TBD (unmatched) |

<a name="circuit-8"></a>
### Switch matrix · SW1 · SWITCH-SILICON-4X4GRID-10MM-5.4MM

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Switch matrix · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch_matrix](../../navigation/functional_block/input/switch_matrix/README.md) / [example_0017](../functional_block_input_switch_matrix/example/example_0017/README.md) | SW1 SWITCH-SILICON-4X4GRID-10MM-5.4MM (unmatched) |

<a name="circuit-9"></a>
### VCC rail bypass · 4 × CAP_CERAMIC_0805

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B28 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0534](../functional_block_power_supply_bypass/example/example_0534/README.md) | C1 CAP_CERAMIC_0805 (unmatched) |
| [B29 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0534](../functional_block_power_supply_bypass/example/example_0534/README.md) | C2 CAP_CERAMIC_0805 (unmatched) |
| [B30 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0534](../functional_block_power_supply_bypass/example/example_0534/README.md) | C3 CAP_CERAMIC_0805 (unmatched) |
| [B31 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0534](../functional_block_power_supply_bypass/example/example_0534/README.md) | C4 CAP_CERAMIC_0805 (unmatched) |

<a name="circuit-10"></a>
### Test contacts · 4 × TESTPOINT

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP1 TESTPOINT (unmatched) |
| [B33 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP2 TESTPOINT (unmatched) |
| [B34 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP3 TESTPOINT (unmatched) |
| [B35 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0c24&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0258](../functional_block_test_contact/example/example_0258/README.md) | TP4 TESTPOINT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

35 blocks · 166 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
