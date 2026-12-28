<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 54

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c07e74

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro Mini 328 STEMMA QT · c07e74](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B7) | layout_001 | U4, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c07e74 B7">](circuit.svg)

Diagram from c07e74 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c07e74 | U4 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 2.22 mm) | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B23) |
| c07e74 | U4 · OUT | Output bypass · C8 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [c07e74 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_c07e74`
<!-- block-examples:end -->
