<!-- block-examples:start -->
# Linear regulator · AP2127K-1.8 · Example 10

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_59069a_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TCS3430 Ambient Tri Stimulus Color Sensor · 59069a](../../../oomp_project_github_adafruit_adafruit_tcs3430_ambient_tri_stimulus_color_sensor_pcb_adafruit_tcs3430_ambient_tri_stimulus_color_sensor_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59069a&block=B5) | layout_001 | U2, C2, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 59069a B5">](circuit.svg)

Diagram from 59069a · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 59069a | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59069a&block=B5) |
| 59069a | U2 · OUT | Output bypass · C3 10uF · 1.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59069a&block=B5) |

## Components

AP2127K-1.8, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [59069a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tcs3430_ambient_tri_stimulus_color_sensor_pcb_adafruit_tcs3430_ambient_tri_stimulus_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_59069a_b5`
<!-- block-examples:end -->
