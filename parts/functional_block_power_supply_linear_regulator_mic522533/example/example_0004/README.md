<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 4

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_27a5af

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Bluefruit LE UART Friend · 27a5af](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B6) | layout_001 | U2, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 27a5af B6">](circuit.svg)

Diagram from 27a5af · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 27a5af | U2 · OUT | Output bypass · C2 1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B6) |
| 27a5af | U2 · OUT | Output bypass · C4 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af&block=B6) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [27a5af analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_27a5af`
<!-- block-examples:end -->
