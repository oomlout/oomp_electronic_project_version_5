<!-- block-examples:start -->
# Linear regulator · VREG_SOT223 · Example 8

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7179e5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit CC3000 Breakout · 7179e5](../../../oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7179e5&block=B3) | layout_001 | U2, C7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7179e5 B3">](circuit.svg)

Diagram from 7179e5 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7179e5 | U2 · OUT | Output bypass · C7 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7179e5&block=B3) |
| 7179e5 | U2 · OUT | Output bypass · C8 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7179e5&block=B3) |

## Components

VREG_SOT223, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7179e5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_cc3000_breakout_pcb_adafruit_cc3000_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_7179e5`
<!-- block-examples:end -->
