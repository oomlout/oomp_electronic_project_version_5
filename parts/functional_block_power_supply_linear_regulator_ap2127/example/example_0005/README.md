<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 5

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_400ede

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pixel Trinkey · 400ede](../../../oomp_project_github_adafruit_adafruit_pixel_trinkey_pcb_adafruit_pixel_trinkey_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B4) | layout_001 | U1, C3, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 400ede B4">](circuit.svg)

Diagram from 400ede · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 400ede | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B4) |
| 400ede | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=400ede&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [400ede analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pixel_trinkey_pcb_adafruit_pixel_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_400ede`
<!-- block-examples:end -->
