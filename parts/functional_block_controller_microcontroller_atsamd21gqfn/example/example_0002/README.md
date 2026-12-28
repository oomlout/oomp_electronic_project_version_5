<!-- block-examples:start -->
# Microcontroller · ATSAMD21G_QFN · Example 2

[functional_block_controller_microcontroller_atsamd21gqfn](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_af2ccb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Crickit for Circuit Playground · af2ccb](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B6) | layout_001 | IC1, C12, C19 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on af2ccb B6">](circuit.svg)

Diagram from af2ccb · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| af2ccb | IC1 · VDDIO | Local bypass · C12 0.1uF · VDD to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B6) |
| af2ccb | IC1 · VDDIO | Local bypass · C19 10uF · VDD to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af2ccb&block=B6) |

## Components

ATSAMD21G_QFN, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [af2ccb analysis](../../../../parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_circuit_playground_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atsamd21gqfn_adafruit_adaf_af2ccb`
<!-- block-examples:end -->
