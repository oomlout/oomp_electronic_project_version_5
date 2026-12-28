<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 16

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7db4f9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TRRS Trinkey · 7db4f9](../../../oomp_project_github_adafruit_adafruit_trrs_trinkey_pcb_adafruit_trrs_trinkey_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7db4f9&block=B2) | [layout_001](layout_001/README.md) | U1, C3, C8 | proposed |
| [Adafruit SHT4x Trinkey · 31c2ca](../../../oomp_project_github_adafruit_adafruit_sht4x_trinkey_pcb_adafruit_sht4x_trinkey_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B2) | [layout_002](layout_002/README.md) | U1, C3, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7db4f9 B2">](circuit.svg)

Diagram from 7db4f9 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7db4f9 | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7db4f9&block=B2) |
| 7db4f9 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7db4f9&block=B2) |
| 31c2ca | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B2) |
| 31c2ca | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31c2ca&block=B2) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7db4f9 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_trrs_trinkey_pcb_adafruit_trrs_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_7db4f9`
<!-- block-examples:end -->
