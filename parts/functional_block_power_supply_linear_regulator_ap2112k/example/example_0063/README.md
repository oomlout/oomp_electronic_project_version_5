<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 63

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ebf53f_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pi Stemma QT Breakout · ebf53f](../../../oomp_project_github_adafruit_adafruit_pi_stemma_qt_breakout_pcb_adafruit_pi_stemma_qt_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ebf53f&block=B3) | layout_001 | U2, C1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ebf53f B3">](circuit.svg)

Diagram from ebf53f · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ebf53f | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ebf53f&block=B3) |
| ebf53f | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ebf53f&block=B3) |
| ebf53f | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ebf53f&block=B3) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ebf53f analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pi_stemma_qt_breakout_pcb_adafruit_pi_stemma_qt_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_ebf53f_b3`
<!-- block-examples:end -->
