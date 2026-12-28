<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 133

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c0bf4b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Cypress USBUART BOB · c0bf4b](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0bf4b&block=B4) | layout_001 | U2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c0bf4b B4">](circuit.svg)

Diagram from c0bf4b · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c0bf4b | U2 · IN | Input bypass · C3 0.1uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0bf4b&block=B4) |
| c0bf4b | U2 · IN | Input bypass · C4 4.7uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c0bf4b&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_4_7_micro_farad](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad)

First listed board · [c0bf4b analysis](../../../../parts/oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_c0bf4b`
<!-- block-examples:end -->
