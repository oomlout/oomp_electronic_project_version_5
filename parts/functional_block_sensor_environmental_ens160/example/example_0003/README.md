<!-- block-examples:start -->
# Environmental sensor · ENS-160 · Example 3

[functional_block_sensor_environmental_ens160](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d8e676

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Air Quality ENS160 · d8e676](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8e676&block=B5) | layout_001 | U2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d8e676 B5">](circuit.svg)

Diagram from d8e676 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d8e676 | U2 · VDDIO | Local bypass · C3 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8e676&block=B5) |
| d8e676 | U2 · VDD | Local bypass · C4 10uF · 1.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8e676&block=B5) |

## Components

ENS-160, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [d8e676 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_ens160_sparkfun_spar_d8e676`
<!-- block-examples:end -->
