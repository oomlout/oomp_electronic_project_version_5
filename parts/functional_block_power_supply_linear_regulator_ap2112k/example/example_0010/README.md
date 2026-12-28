<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 10

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_287d72

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SPI FRAM 2 and 4 Mbit · 287d72](../../../oomp_project_github_adafruit_adafruit_fram_breakout_pcb_spi_fram_2_and_4_mbit_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=287d72&block=B2) | layout_001 | U4, C3, C4 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 287d72 B2">](circuit.svg)

Diagram from 287d72 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 287d72 | U4 · IN | Input bypass · C4 10uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=287d72&block=B2) |
| 287d72 | U4 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=287d72&block=B2) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [287d72 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_fram_breakout_pcb_spi_fram_2_and_4_mbit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_287d72`
<!-- block-examples:end -->
