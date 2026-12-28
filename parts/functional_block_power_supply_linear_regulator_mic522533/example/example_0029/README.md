<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 29

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_dda2cc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MAX31865 · dda2cc](../../../oomp_project_github_adafruit_adafruit_max31865_pcb_adafruit_max31865_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dda2cc&block=B5) | layout_001 | U3, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dda2cc B5">](circuit.svg)

Diagram from dda2cc · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dda2cc | U3 · IN | Input bypass · C4 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dda2cc&block=B5) |
| dda2cc | U3 · OUT | Output bypass · C5 10uF · VDD to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dda2cc&block=B5) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [dda2cc analysis](../../../../parts/oomp_project_github_adafruit_adafruit_max31865_pcb_adafruit_max31865_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_dda2cc`
<!-- block-examples:end -->
