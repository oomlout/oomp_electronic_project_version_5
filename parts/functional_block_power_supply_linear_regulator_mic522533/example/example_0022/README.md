<!-- block-examples:start -->
# Linear regulator · mic5225-3.3 · Example 22

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_af2ccb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Crickit for Circuit Playground · af2ccb](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B9) | [layout_001](layout_001/README.md) | U1, C16 | proposed |
| [Adafruit Crickit for microbit · c74f2b](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_microbit_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c74f2b&block=B9) | [layout_001](layout_001/README.md) | U1, C16 | proposed |
| [Adafruit Crickit HAT · 5fda2a](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fda2a&block=B8) | [layout_002](layout_002/README.md) | U1, C17 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on af2ccb B9">](circuit.svg)

Diagram from af2ccb · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| af2ccb | U1 · OUT | Output bypass · C16 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B9) |
| c74f2b | U1 · OUT | Output bypass · C16 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c74f2b&block=B9) |
| 5fda2a | U1 · OUT | Output bypass · C17 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fda2a&block=B8) |

## Components

mic5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [af2ccb analysis](../../../../parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_af2ccb`
<!-- block-examples:end -->
