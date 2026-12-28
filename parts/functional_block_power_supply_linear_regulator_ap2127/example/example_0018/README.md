<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 18

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8fbeec

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SPI Flash · 8fbeec](../../../oomp_project_github_adafruit_adafruit_spi_flash_breakout_pcb_spi_flash_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbeec&block=B1) | layout_001 | U4, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8fbeec B1">](circuit.svg)

Diagram from 8fbeec · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8fbeec | U4 · IN | Input bypass · C4 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbeec&block=B1) |
| 8fbeec | U4 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8fbeec&block=B1) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [8fbeec analysis](../../../../parts/oomp_project_github_adafruit_adafruit_spi_flash_breakout_pcb_spi_flash_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_8fbeec`
<!-- block-examples:end -->
