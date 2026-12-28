<!-- block-examples:start -->
# Linear regulator · MIC5219 3.3V · Example 4

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_40d394

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [FTDI Smart Basic · 40d394](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B5) | layout_001 | U2, C2, C5, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 40d394 B5">](circuit.svg)

Diagram from 40d394 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 40d394 | U2 · IN | Input bypass · C1 10uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B5) |
| 40d394 | U2 · IN | Input bypass · C2 0.1uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B5) |
| 40d394 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B5) |
| 40d394 | U2 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394&block=B5) |

## Components

MIC5219 3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, 10uF

First listed board · [40d394 analysis](../../../../parts/oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_40d394`
<!-- block-examples:end -->
