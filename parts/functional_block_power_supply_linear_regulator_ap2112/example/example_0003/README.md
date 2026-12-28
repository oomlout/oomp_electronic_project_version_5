<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 3

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_16be4b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit WINC1500 Breakout · 16be4b](../../../oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B2) | layout_001 | U2, C4, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 16be4b B2">](circuit.svg)

Diagram from 16be4b · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 16be4b | U2 · IN | Input bypass · C1 10uF · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B2) |
| 16be4b | U2 · OUT | Output bypass · C3 10uF · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B2) |
| 16be4b | U2 · OUT | Output bypass · C4 0.1uF · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B2) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [16be4b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_16be4b`
<!-- block-examples:end -->
