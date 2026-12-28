<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3V · Example 24

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b879c5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit HMC5883 L Compass · b879c5](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b879c5&block=B3) | layout_001 | U2, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b879c5 B3">](circuit.svg)

Diagram from b879c5 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b879c5 | U2 · IN | Input bypass · C5 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b879c5&block=B3) |
| b879c5 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b879c5&block=B3) |

## Components

MIC5225-3.3V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b879c5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_b879c5`
<!-- block-examples:end -->
