<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 25

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_bd401d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LSM9 DS0 PCB · bd401d](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd401d&block=B3) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bd401d B3">](circuit.svg)

Diagram from bd401d · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bd401d | U2 · IN | Input bypass · C2 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd401d&block=B3) |
| bd401d | U2 · OUT | Output bypass · C1 10µF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd401d&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [bd401d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_bd401d`
<!-- block-examples:end -->
