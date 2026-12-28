<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 5

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2b98c6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CCS811 · 2b98c6](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b98c6&block=B4) | layout_001 | U2, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2b98c6 B4">](circuit.svg)

Diagram from 2b98c6 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2b98c6 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b98c6&block=B4) |
| 2b98c6 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 1.75 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b98c6&block=B10) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [2b98c6 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_2b98c6`
<!-- block-examples:end -->
