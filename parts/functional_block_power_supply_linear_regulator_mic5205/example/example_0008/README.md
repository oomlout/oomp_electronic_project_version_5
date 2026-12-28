<!-- block-examples:start -->
# Linear regulator · 3.3V/150mA · Example 8

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_59aae8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Weather Shield · 59aae8](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B9) | layout_001 | U6, C13, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 59aae8 B9">](circuit.svg)

Diagram from 59aae8 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 59aae8 | U6 · IN | Input bypass · C13 10uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B9) |
| 59aae8 | U6 · OUT | Output bypass · C14 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B9) |

## Components

3.3V/150mA, 10uF, 10uF

First listed board · [59aae8 analysis](../../../../parts/oomp_project_github_sparkfun_weather_shield_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_59aae8`
<!-- block-examples:end -->
