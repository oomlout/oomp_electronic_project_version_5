<!-- block-examples:start -->
# Optical sensor · VCNL4040 · Example 2

[functional_block_sensor_optical_vcnl4040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_abdced

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Proximity Sensor VCNL4040 · abdced](../../../oomp_project_github_sparkfun_qwiic_proximity_sensor_qwiic_proximity_sensor_vcnl4040_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abdced&block=B4) | layout_001 | U2, C4, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on abdced B4">](circuit.svg)

Diagram from abdced · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| abdced | U2 · VDD | Local bypass · C1 2.2uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abdced&block=B4) |
| abdced | U2 · VDD | Local bypass · C4 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abdced&block=B4) |

## Components

VCNL4040, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [abdced analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_proximity_sensor_qwiic_proximity_sensor_vcnl4040_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_vcnl4040_sparkfun_spar_abdced`
<!-- block-examples:end -->
