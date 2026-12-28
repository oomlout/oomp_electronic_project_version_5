<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 59

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e20dae

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Wiz5500 Ethernet Co Processor Breakout Board · e20dae](../../../oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B4) | layout_001 | U2, C16 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e20dae B4">](circuit.svg)

Diagram from e20dae · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e20dae | U2 · IN | Input bypass · C16 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B4) |
| e20dae | U2 · OUT | Output bypass · C14 10uF · 3.3V to GND (inferred, 2.27 mm) | [B30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20dae&block=B30) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e20dae analysis](../../../../parts/oomp_project_github_adafruit_adafruit_wiz5500_ethernet_co_processor_breakout_board_pcb_adafruit_wiz5500_ethernet_co_processor_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_e20dae`
<!-- block-examples:end -->
