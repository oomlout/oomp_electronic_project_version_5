<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 32

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6e5c66

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Metro M4 Express · 6e5c66](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_pcb_adafruit_metro_m4_express_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B5) | layout_001 | U2, C6, C13, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6e5c66 B5">](circuit.svg)

Diagram from 6e5c66 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6e5c66 | U2 · IN | Input bypass · C2 0.1uF · +5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B5) |
| 6e5c66 | U2 · OUT | Output bypass · C13 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B5) |
| 6e5c66 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B5) |
| 6e5c66 | U2 · OUT | Output bypass · C6 .1u · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6e5c66&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [6e5c66 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_m4_express_pcb_adafruit_metro_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_6e5c66`
<!-- block-examples:end -->
