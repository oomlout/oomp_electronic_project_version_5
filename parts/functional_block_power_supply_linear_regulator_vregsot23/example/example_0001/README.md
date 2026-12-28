<!-- block-examples:start -->
# Linear regulator · VREG_SOT23-5 · Example 1

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_10c146_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [APDS 9960 · 10c146](../../../oomp_project_github_adafruit_adafruit_apds9960_breakout_pcb_apds_9960_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10c146&block=B3) | layout_001 | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 10c146 B3">](circuit.svg)

Diagram from 10c146 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 10c146 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10c146&block=B3) |
| 10c146 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10c146&block=B3) |

## Components

VREG_SOT23-5, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [10c146 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_apds9960_breakout_pcb_apds_9960_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_10c146_b3`
<!-- block-examples:end -->
