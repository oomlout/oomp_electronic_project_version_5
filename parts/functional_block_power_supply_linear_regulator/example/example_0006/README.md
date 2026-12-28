<!-- block-examples:start -->
# Linear regulator · NCP1117ST50T3G · Example 6

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3a104c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro THM+LDO · 3a104c](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c&block=B6) | [layout_001](layout_001/README.md) | U1, C12 | proposed |
| [Metro THM+LDO CP2104 · 472399](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=472399&block=B6) | [layout_002](layout_002/README.md) | U1, C12 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3a104c B6">](circuit.svg)

Diagram from 3a104c · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3a104c | U1 · IN | Input bypass · C12 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c&block=B6) |
| 472399 | U1 · IN | Input bypass · C12 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=472399&block=B6) |

## Components

NCP1117ST50T3G, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [3a104c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_3a104c`
<!-- block-examples:end -->
