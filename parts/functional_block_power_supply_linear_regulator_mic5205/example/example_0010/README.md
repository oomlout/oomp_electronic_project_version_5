<!-- block-examples:start -->
# Linear regulator · 3.3V MIC5205 · Example 10

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6d244f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Photon Weather Shield · 6d244f](../../../oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B5) | layout_001 | U1, C2, C1, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6d244f B5">](circuit.svg)

Diagram from 6d244f · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6d244f | U1 · OUT | Output bypass · C1 1.0uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B5) |
| 6d244f | U1 · OUT | Output bypass · C14 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B5) |
| 6d244f | U1 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d244f&block=B5) |

## Components

3.3V MIC5205, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 10uF

First listed board · [6d244f analysis](../../../../parts/oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_6d244f`
<!-- block-examples:end -->
