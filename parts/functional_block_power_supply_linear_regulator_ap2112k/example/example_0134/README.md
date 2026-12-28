<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 134

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c48b8c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP8266 Thing Dev · c48b8c](../../../oomp_project_github_sparkfun_esp8266_thing_dev_esp8266_thing_dev_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c48b8c&block=B7) | layout_001 | U1, C5, C6 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c48b8c B7">](circuit.svg)

Diagram from c48b8c · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c48b8c | U1 · IN | Input bypass · C5 1.0uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c48b8c&block=B7) |
| c48b8c | U1 · OUT | Output bypass · C6 2.2uF · VCC to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c48b8c&block=B7) |

## Components

AP2112K-3.3V, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [c48b8c analysis](../../../../parts/oomp_project_github_sparkfun_esp8266_thing_dev_esp8266_thing_dev_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_c48b8c`
<!-- block-examples:end -->
