<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 130

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b75af0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun ESP8266 Thinga · b75af0](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b75af0&block=B8) | layout_001 | U4, C7, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b75af0 B8">](circuit.svg)

Diagram from b75af0 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b75af0 | U4 · IN | Input bypass · C7 1.0uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b75af0&block=B8) |
| b75af0 | U4 · OUT | Output bypass · C9 2.2uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b75af0&block=B8) |

## Components

AP2112K-3.3V, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [b75af0 analysis](../../../../parts/oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_b75af0`
<!-- block-examples:end -->
