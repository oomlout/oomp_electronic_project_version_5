<!-- block-examples:start -->
# Linear regulator · 5V Reg. · Example 123

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f478e0_b8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [OBD II UART · f478e0](../../../oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B8) | layout_001 | U3, C10, C9, C15 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f478e0 B8">](circuit.svg)

Diagram from f478e0 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f478e0 | U3 · IN | Input bypass · C10 0.1uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B8) |
| f478e0 | U3 · IN | Input bypass · C9 10uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B8) |
| f478e0 | U3 · OUT | Output bypass · C15 2.2uF · 5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f478e0&block=B8) |

## Components

5V Reg., [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), 10uF, [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [f478e0 analysis](../../../../parts/oomp_project_github_sparkfun_obd_ii_uart_obd_ii_uart_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_f478e0_b8`
<!-- block-examples:end -->
