<!-- block-examples:start -->
# Linear regulator · AP2112 · Example 50

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_16a614

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP32 S2 Thing Plus · 16a614](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16a614&block=B5) | layout_001 | U3, C10, C7, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 16a614 B5">](circuit.svg)

Diagram from 16a614 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 16a614 | U3 · IN | Input bypass · C7 1.0uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16a614&block=B5) |
| 16a614 | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16a614&block=B5) |
| 16a614 | U3 · OUT | Output bypass · C10 1.0uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16a614&block=B5) |

## Components

AP2112, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [16a614 analysis](../../../../parts/oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_sparkfun_spar_16a614`
<!-- block-examples:end -->
