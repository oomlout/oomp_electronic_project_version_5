# Adafruit_ADS1115_16Bit_I2C_ADC

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_16_bit_i2_c_adc_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_16_bit_i2_c_adc_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 12 eligible references (75.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 16 footprints. The last render placed 7 component models. Check model coverage for FB2, FB1, U1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$13, U$14 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | MMZ2012Y152B | 0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | MMZ2012Y152B | 0805 | The component value could not be normalized into an OOMP ID. |
| U1 | ADS1115IDGST | MSOP10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **35 DRC violations** (4 errors and 31 warnings) and **1 unconnected items**. 3 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/ADS1X15-Breakout-Board-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1115_16_bit_i2_c_adc_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [analog](../../navigation/board_pattern/analog/README.md) / [adc](../../navigation/board_pattern/analog/adc/README.md) / [example_0010](../board_pattern_analog_adc/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ADS1115 16 Bit I2 C ADC modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0347/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0155/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0305/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Capacitor](#circuit-2) | [Converter](#circuit-3) | [Address bias](#circuit-4) | [Rail bias](#circuit-5) | [I²C header](#circuit-6) | [Ferrite](#circuit-7)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0068](../functional_block_communication_i2c_pullups/example/example_0068/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Capacitor · C2 · 1µF

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0176](../functional_block_analog_capacitor/example/example_0176/README.md) | [C2 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-3"></a>
### Converter · U1 · ADS1115IDGST

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [ads1115](../../navigation/functional_block/analog/converter/ads1115/README.md) / [example_0001](../functional_block_analog_converter_ads1115/example/example_0001/README.md)<br>↳ Local bypass · C1 1µF · VDD to GND (inferred, 3.03 mm) | U1 ADS1115IDGST (unmatched) |
| [B7 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0396](../functional_block_power_supply_bypass/example/example_0396/README.md) | [C1 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-4"></a>
### Address bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0025](../functional_block_configuration_address_bias/example/example_0025/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-5"></a>
### Rail bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0577](../functional_block_analog_rail_bias/example/example_0577/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-6"></a>
### I²C header · JP1 · 10 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1038](../functional_block_connector_header/example/example_1038/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-7"></a>
### Ferrite · 2 × MMZ2012Y152B

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0027](../functional_block_power_supply_ferrite/example/example_0027/README.md) | FB1 MMZ2012Y152B (unmatched) |
| [B9 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53b2a4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0028](../functional_block_power_supply_ferrite/example/example_0028/README.md) | FB2 MMZ2012Y152B (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Board text and schematic value support ADS1115. Library symbol differs. Verify fitted identity.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
