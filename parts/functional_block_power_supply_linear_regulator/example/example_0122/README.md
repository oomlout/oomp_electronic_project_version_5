<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 122

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f478e0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [OBD II UART · f478e0](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B7) | layout_001 | U1, C18, C6, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f478e0 B7">](circuit.svg)

Diagram from f478e0 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f478e0 | U1 · IN | Input bypass · C18 10uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B7) |
| f478e0 | U1 · IN | Input bypass · C6 1uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B7) |
| f478e0 | U1 · OUT | Output bypass · C8 4.7uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B7) |

## Components

3.3V, 10uF, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [f478e0 analysis](../../../../parts/oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_f478e0`
<!-- block-examples:end -->
