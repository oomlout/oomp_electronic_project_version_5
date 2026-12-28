<!-- block-examples:start -->
# Linear regulator · AP2112-3.3K · Example 26

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_87b53c_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit SGP40 · 87b53c](../../../oomp_project_github_adafruit_adafruit_sgp40_pcb_adafruit_sgp40_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87b53c&block=B5) | layout_001 | U1, C4, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 87b53c B5">](circuit.svg)

Diagram from 87b53c · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 87b53c | U1 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87b53c&block=B5) |
| 87b53c | U1 · OUT | Output bypass · C5 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87b53c&block=B5) |

## Components

AP2112-3.3K, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [87b53c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_sgp40_pcb_adafruit_sgp40_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_87b53c_b5`
<!-- block-examples:end -->
