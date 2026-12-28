<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 66

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_510205

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Logomatic · 510205](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510205&block=B9) | layout_001 | U2, C12, C6 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 510205 B9">](circuit.svg)

Diagram from 510205 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 510205 | U2 · OUT | Output bypass · C12 0.1uF · VCC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510205&block=B9) |
| 510205 | U2 · OUT | Output bypass · C6 10uF · VCC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=510205&block=B9) |

## Components

3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF

First listed board · [510205 analysis](../../../../parts/oomp_project_github_sparkfun_logomatic_logomatic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_510205`
<!-- block-examples:end -->
