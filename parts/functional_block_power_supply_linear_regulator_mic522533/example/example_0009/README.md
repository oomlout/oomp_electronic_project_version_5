<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3v · Example 9

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_41dd64

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Gemma · 41dd64](../../../oomp_project_github_adafruit_adafruit_gemma_pcb_adafruit_gemma_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B7) | layout_001 | IC2, C1, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 41dd64 B7">](circuit.svg)

Diagram from 41dd64 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 41dd64 | IC2 · VIN | Input bypass · C1 10uF · Net-(IC2-EN) to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B7) |
| 41dd64 | IC2 · VOUT | Output bypass · C8 10uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41dd64&block=B7) |

## Components

MIC5225-3.3v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [41dd64 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_gemma_pcb_adafruit_gemma_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_41dd64`
<!-- block-examples:end -->
