<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 10

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d1a3bf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [DA16200 Thing Plus · d1a3bf](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B7) | layout_001 | U7, C1, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d1a3bf B7">](circuit.svg)

Diagram from d1a3bf · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d1a3bf | U7 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B7) |
| d1a3bf | U7 · OUT | Output bypass · C9 2.2uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B7) |

## Components

XC6222B331MR-G, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [d1a3bf analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_d1a3bf`
<!-- block-examples:end -->
