<!-- block-examples:start -->
# Linear regulator · MIC5225_2.8V · Example 2

[functional_block_power_supply_linear_regulator_mic522528](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e4bd50

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VL53 L0 X · e4bd50](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl53_l0_x_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4bd50&block=B3) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e4bd50 B3">](circuit.svg)

Diagram from e4bd50 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e4bd50 | U2 · IN | Input bypass · C1 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4bd50&block=B3) |
| e4bd50 | U2 · OUT | Output bypass · C2 10µF · 2.8V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4bd50&block=B3) |

## Components

MIC5225_2.8V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e4bd50 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl53_l0_x_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522528_adafruit_adaf_e4bd50`
<!-- block-examples:end -->
