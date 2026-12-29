<!-- block-examples:start -->
# MMC5603 · MMC5603 · Example 1

[functional_block_sensor_magnetic_mmc5603](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · core_electronics / core_60647e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PiicoDev MMC5603 · 60647e](../../../oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B1) | layout_001 | U2, R4, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 60647e B1">](circuit.svg)

Diagram from 60647e · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 60647e | U2 · VDD | Local bypass · C1 2.2u · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B1) |
| 60647e | U2 · VDD | Local bypass · C2 100n · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60647e&block=B1) |

## Components

MMC5603, [electronic_resistor_0402_120_ohm](https://oom.lt/electronic_resistor_0402_120_ohm), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [60647e analysis](../../../../parts/oomp_project_github_core_electronics_ce_piico_dev_magnetometer_mmc5603_piico_dev_magnetometer_mmc5603_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_magnetic_mmc5603_core_electronics_core_60647e`
<!-- block-examples:end -->
