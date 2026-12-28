<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 8

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3449bf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Winc1500 Shield · 3449bf](../../../oomp_project_github_adafruit_adafruit_winc1500_shield_pcb_adafruit_winc1500_shield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3449bf&block=B4) | layout_001 | IC4, C1, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3449bf B4">](circuit.svg)

Diagram from 3449bf · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3449bf | IC4 · VIN | Input bypass · C3 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3449bf&block=B4) |
| 3449bf | IC4 · VOUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3449bf&block=B4) |

## Components

AP2112-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3449bf analysis](../../../../parts/oomp_project_github_adafruit_adafruit_winc1500_shield_pcb_adafruit_winc1500_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_3449bf`
<!-- block-examples:end -->
