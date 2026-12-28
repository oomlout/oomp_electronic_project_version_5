<!-- block-examples:start -->
# Motion sensor · LSM9DS1 · Example 4

[functional_block_sensor_motion_lsm9ds1](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_713a8d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP32 GPS Motion Shield · 713a8d](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B3) | layout_001 | U1, C4, C5, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 713a8d B3">](circuit.svg)

Diagram from 713a8d · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 713a8d | U1 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B3) |
| 713a8d | U1 · VDD | Local bypass · C5 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B3) |
| 713a8d | U1 · VDD | Local bypass · C8 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B3) |

## Components

LSM9DS1, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [713a8d analysis](../../../../parts/oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm9ds1_sparkfun_spar_713a8d`
<!-- block-examples:end -->
