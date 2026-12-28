<!-- block-examples:start -->
# Usb uart · FT232RL-BASICSSOP · Example 8

[functional_block_communication_usb_uart_ft232](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_4ed183

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Polar Heart Rate · 4ed183](../../../oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B4) | layout_001 | U3, C11, C14, SJ1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4ed183 B4">](circuit.svg)

Diagram from 4ed183 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4ed183 | U3 · VCCIO | Local bypass · C11 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B4) |
| 4ed183 | U3 · VCC | Local bypass · C14 0.1uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4ed183&block=B4) |

## Components

FT232RL-BASICSSOP, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), SOLDERJUMPERNC2

First listed board · [4ed183 analysis](../../../../parts/oomp_project_github_sparkfun_polar_heart_rate_monitor_interface_spark_fun_polar_heart_rate_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ft232_sparkfun_spar_4ed183`
<!-- block-examples:end -->
