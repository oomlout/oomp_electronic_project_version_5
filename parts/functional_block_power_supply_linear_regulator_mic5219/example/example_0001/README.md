<!-- block-examples:start -->
# Linear regulator · MIC5219 3.3V · Example 1

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1ea811

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Purpletooth Jamboree · 1ea811](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ea811&block=B4) | layout_001 | U2, C1, C3, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1ea811 B4">](circuit.svg)

Diagram from 1ea811 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1ea811 | U2 · IN | Input bypass · C3 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ea811&block=B4) |
| 1ea811 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ea811&block=B4) |
| 1ea811 | U2 · OUT | Output bypass · C2 1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ea811&block=B4) |

## Components

MIC5219 3.3V, 10uF, 10uF, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [1ea811 analysis](../../../../parts/oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_1ea811`
<!-- block-examples:end -->
