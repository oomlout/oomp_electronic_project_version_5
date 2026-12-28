<!-- block-examples:start -->
# Environmental sensor · BME688LGA · Example 1

[functional_block_sensor_environmental_bme688](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_acbc76

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic BME688 · acbc76](../../../oomp_project_github_sparkfun_qwiic_environmental_sensor_bme688_qwiic_bme688_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acbc76&block=B5) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on acbc76 B5">](circuit.svg)

Diagram from acbc76 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| acbc76 | U1 · VDDIO | Local bypass · C1 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acbc76&block=B5) |
| acbc76 | U1 · VDD | Local bypass · C2 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acbc76&block=B5) |

## Components

BME688LGA, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [acbc76 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_environmental_sensor_bme688_qwiic_bme688_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme688_sparkfun_spar_acbc76`
<!-- block-examples:end -->
