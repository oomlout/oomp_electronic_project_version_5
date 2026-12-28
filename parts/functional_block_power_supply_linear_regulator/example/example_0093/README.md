<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 93

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_936b9e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Serial Alphanumeric Display Driver · 936b9e](../../../oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B3) | layout_001 | U2, C2, C1 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 936b9e B3">](circuit.svg)

Diagram from 936b9e · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 936b9e | U2 · IN | Input bypass · C1 10uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B3) |
| 936b9e | U2 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=936b9e&block=B3) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [936b9e analysis](../../../../parts/oomp_project_github_sparkfun_serial_alphanumeric_display_driver_serial_alphanumeric_display_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_936b9e`
<!-- block-examples:end -->
