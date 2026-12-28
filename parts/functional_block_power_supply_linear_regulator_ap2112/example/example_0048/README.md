<!-- block-examples:start -->
# Linear regulator · ap2112 · Example 48

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ee2afd

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ATtiny8x7 Breakout · ee2afd](../../../oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B4) | layout_001 | U1, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ee2afd B4">](circuit.svg)

Diagram from ee2afd · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ee2afd | U1 · IN | Input bypass · C3 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B4) |
| ee2afd | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B4) |

## Components

ap2112, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ee2afd analysis](../../../../parts/oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_ee2afd`
<!-- block-examples:end -->
