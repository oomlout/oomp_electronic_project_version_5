<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 9

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f46aa4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2350 · f46aa4](../../../oomp_project_github_adafruit_adafruit_feather_rp2350_pcb_adafruit_feather_rp2350_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f46aa4&block=B7) | layout_001 | U2, C14, C4, C15 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f46aa4 B7">](circuit.svg)

Diagram from f46aa4 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f46aa4 | U2 · OUT | Output bypass · C14 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f46aa4&block=B7) |
| f46aa4 | U2 · OUT | Output bypass · C15 1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f46aa4&block=B7) |
| f46aa4 | U2 · OUT | Output bypass · C4 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f46aa4&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [f46aa4 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2350_pcb_adafruit_feather_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_adafruit_adaf_f46aa4`
<!-- block-examples:end -->
