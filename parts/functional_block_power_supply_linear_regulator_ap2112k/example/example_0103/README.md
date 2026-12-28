<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 103

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_73e883

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Blynk Board ESP8266 · 73e883](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73e883&block=B8) | layout_001 | U3, C7, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 73e883 B8">](circuit.svg)

Diagram from 73e883 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 73e883 | U3 · IN | Input bypass · C7 1.0uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73e883&block=B8) |
| 73e883 | U3 · OUT | Output bypass · C10 2.2uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73e883&block=B8) |

## Components

AP2112K-3.3V, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [73e883 analysis](../../../../parts/oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_73e883`
<!-- block-examples:end -->
