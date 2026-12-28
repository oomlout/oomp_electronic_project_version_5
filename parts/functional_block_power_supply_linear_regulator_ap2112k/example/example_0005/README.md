<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 5

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_16958c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Macro Pad 2040 · 16958c](../../../oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B10) | layout_001 | U2, C12, C21, C6, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 16958c B10">](circuit.svg)

Diagram from 16958c · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 16958c | U2 · IN | Input bypass · C6 10µF · 5.0V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B10) |
| 16958c | U2 · OUT | Output bypass · C12 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B10) |
| 16958c | U2 · OUT | Output bypass · C21 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B10) |
| 16958c | U2 · OUT | Output bypass · C8 10µF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [16958c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_16958c`
<!-- block-examples:end -->
