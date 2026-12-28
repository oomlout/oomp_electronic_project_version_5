<!-- block-examples:start -->
# Linear regulator · 1.8V/100mA · Example 6

[functional_block_power_supply_linear_regulator_sp6214](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7adc1c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MAX30105 Breakout · 7adc1c](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B4) | layout_001 | U1, C1, C3, C5, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7adc1c B4">](circuit.svg)

Diagram from 7adc1c · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7adc1c | U1 · IN | Input bypass · C1 0.1uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B4) |
| 7adc1c | U1 · IN | Input bypass · C5 10uF/10V · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B4) |
| 7adc1c | U1 · OUT | Output bypass · C3 0.1uF · 1.8V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B4) |
| 7adc1c | U1 · OUT | Output bypass · C4 4.7uF · 1.8V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B4) |

## Components

1.8V/100mA, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [7adc1c analysis](../../../../parts/oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sp6214_sparkfun_spar_7adc1c`
<!-- block-examples:end -->
