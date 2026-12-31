# PiicoDev MMC5603

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 16 eligible references (43.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_120_ohm`](https://oom.lt/electronic_resistor_0402_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| G4 | Label_PCB_Art | CoreElectronics_Artwork:Axes_and_polarity_X | No supported OOMP component family could be inferred. |
| G5 | Label_PCB_Art | CoreElectronics_Artwork:Axes_and_polarity_Y | No supported OOMP component family could be inferred. |
| G6 | Label_PCB_Art | CoreElectronics_Artwork:Axes_and_polarity_Z | No supported OOMP component family could be inferred. |
| H1 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| H2 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| J1 |   | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J2 |   | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | Conn_PiicoDev_header_01x04_Male | CoreElectronics_Components:PiicoDev_header_4pin | Component family was inferred, but package size was not. |
| U2 | MMC5603 | Magnetometer_MMC5603_Foot:MMC5603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CoreElectronics/CE-PiicoDev-Magnetometer-MMC5603)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [magnetic](../../navigation/board_pattern/sensor/magnetic/README.md) / [compass](../../navigation/board_pattern/sensor/magnetic/compass/README.md) / [example_0007](../board_pattern_sensor_magnetic_compass/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="PiicoDev MMC5603 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1037/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0844/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0941/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0934/README.md) |

[MMC5603](#circuit-1) | [PiicoDev sockets](#circuit-2) | [Bus header](#circuit-3) | [Selectable pull-ups](#circuit-4) | [Power indicator](#circuit-5)

<a name="circuit-1"></a>
### MMC5603 · U2 · MMC5603

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MMC5603 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [magnetic](../../navigation/functional_block/sensor/magnetic/README.md) / [mmc5603](../../navigation/functional_block/sensor/magnetic/mmc5603/README.md) / [example_0001](../functional_block_sensor_magnetic_mmc5603/example/example_0001/README.md)<br>↳ Local bypass · C1 2.2u · +3V3 to GND<br>↳ Local bypass · C2 100n · +3V3 to GND | U2 MMC5603 (unmatched) · [R4 120R](https://oom.lt/electronic_resistor_0402_120_ohm) · [C1 2.2u](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### PiicoDev sockets · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PiicoDev sockets · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [piicodev](../../navigation/functional_block/connector/i2c/piicodev/README.md) / [example_0001](../functional_block_connector_i2c_piicodev/example/example_0001/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | J1   (unmatched) · J2   (unmatched) |

<a name="circuit-3"></a>
### Bus header · J3 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [example_0004](../functional_block_connector_i2c_header/example/example_0004/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J3 Conn_PiicoDev_header_01x04_Male (unmatched) |

<a name="circuit-4"></a>
### Selectable pull-ups · JP2 · I2C PU

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Selectable pull-ups · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0349](../functional_block_communication_i2c_pullups/example/example_0349/README.md) | JP2 I2C PU (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Power indicator · D1 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0381](../functional_block_indicator_status_power/example/example_0381/README.md) | [D1 LED](https://oom.lt/electronic_led_0603) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · JP1 LED (unmatched) |

### Circuit diagrams

[MMC5603](oomp_normalized/presentation/modules/B1.svg) · [PiicoDev sockets](oomp_normalized/presentation/modules/B2.svg) · [Bus header](oomp_normalized/presentation/modules/B3.svg) · [Selectable pull-ups](oomp_normalized/presentation/modules/B4.svg) · [Power indicator](oomp_normalized/presentation/modules/B5.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

[Source at 7d3429f506](https://github.com/CoreElectronics/CE-PiicoDev-Magnetometer-MMC5603/tree/7d3429f506cd83f5a7232c8378fb631ea0f9fe93) · [Source manifest](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 7 placements, 0 missing models and 0 placements to review. 7 footprints remain unmatched.

Original design from [CoreElectronics/CE-PiicoDev-Magnetometer-MMC5603](https://github.com/CoreElectronics/CE-PiicoDev-Magnetometer-MMC5603). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two PiicoDev sockets and a header share a 3.3 V I²C bus. JP2 sets the pull-up connection. JP1 controls the indicator.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 35 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the solder bridges before connecting multiple boards in parallel. The source shows the circuit and does not verify the fitted options.
<!-- catalogue-blocks:end -->
