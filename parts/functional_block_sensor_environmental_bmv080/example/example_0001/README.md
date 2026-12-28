<!-- block-examples:start -->
# Environmental sensor · BMV080 · Example 1

[functional_block_sensor_environmental_bmv080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_eb536c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Particulate Matter Sensor BMV080 · eb536c](../../../oomp_project_github_sparkfun_spark_fun_particulate_matter_sensor_breakout_bmv080_particulate_matter_bmv080_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb536c&block=B3) | layout_001 | U1, C5, C1, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on eb536c B3">](circuit.svg)

Diagram from eb536c · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| eb536c | U1 · VDDIO | Local bypass · C1 2.2uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb536c&block=B3) |
| eb536c | U1 · VDDD | Local bypass · C2 2.2uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb536c&block=B3) |
| eb536c | U1 · VDDA | Local bypass · C3 2.2uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb536c&block=B3) |
| eb536c | U1 · VDDA | Local bypass · C4 2.2uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb536c&block=B3) |
| eb536c | U1 · VDDA | Local bypass · C5 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb536c&block=B3) |

## Components

[electronic_sensor_particulate_matter_module_bosch_bmv080](https://oom.lt/electronic_sensor_particulate_matter_module_bosch_bmv080), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [eb536c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_particulate_matter_sensor_breakout_bmv080_particulate_matter_bmv080_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bmv080_sparkfun_spar_eb536c`
<!-- block-examples:end -->
