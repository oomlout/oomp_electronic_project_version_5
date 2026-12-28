<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 26

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f98347

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ATtiny1616 Breakout · f98347](../../../oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f98347&block=B4) | layout_001 | U1, C1, C3 | proposed |
| [Adafruit ATtiny816 Breakout · 0d9e63](../../../oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny816_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d9e63&block=B4) | layout_001 | U1, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f98347 B4">](circuit.svg)

Diagram from f98347 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f98347 | U1 · IN | Input bypass · C3 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f98347&block=B4) |
| f98347 | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f98347&block=B4) |
| 0d9e63 | U1 · IN | Input bypass · C3 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d9e63&block=B4) |
| 0d9e63 | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d9e63&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f98347 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_attinyx16_breakouts_pcb_adafruit_attiny1616_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_f98347`
<!-- block-examples:end -->
