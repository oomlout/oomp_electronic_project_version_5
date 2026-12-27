# Hardware/Gator_Environment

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

OOMP matched **13 of 19 eligible references (68.4%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R6 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R13, R14 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| Q1 | 2.5A/30V/105mΩ | SOT23-3 | Component family was inferred, but package size was not. |
| U2 | CCS811 | LGA10 | No supported OOMP component family could be inferred. |
| U3 | BME280 | LGA-8-2.5X2.5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_environment)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_environment_gator_environment_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Gator Environment modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_abdced](../../navigation/functional_block/indicator/status/power/sparkfun/spar_abdced/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_c5865a/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R14 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · BME280](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/bme280/sparkfun/README.md) / [spar_b0e3c4](../../navigation/functional_block/sensor/environmental/bme280/sparkfun/spar_b0e3c4/README.md) | U3 BME280 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · CCS811](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ccs811](../../navigation/functional_block/sensor/environmental/ccs811/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/ccs811/sparkfun/README.md) / [spar_b0e3c4](../../navigation/functional_block/sensor/environmental/ccs811/sparkfun/spar_b0e3c4/README.md) | U2 CCS811 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_c5865a_b6](../../navigation/functional_block/analog/diode/sparkfun/spar_c5865a_b6/README.md) | [D1 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_c5865a_b5](../../navigation/functional_block/analog/diode/sparkfun/spar_c5865a_b5/README.md) | [D2 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_b0e3c4](../../navigation/functional_block/analog/diode/sparkfun/spar_b0e3c4/README.md) | [D3 3.6V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_14f250](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_14f250/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c5865a/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_14f250_b6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_14f250_b6/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B13 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/analog/transistor/sparkfun/spar_c5865a/README.md) | Q1 2.5A/30V/105mΩ (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_b0e3c4](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_b0e3c4/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B10 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_14f250](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_14f250/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a/README.md) | J1 GATORGATOR_MINI (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b12/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b13](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b13/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B18 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b14](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b14/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b13](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b13/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a_b12](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a_b12/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_c5865a](../../navigation/functional_block/connector/contact/sparkfun/spar_c5865a/README.md) | J8 GATORGATOR_MINI (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
