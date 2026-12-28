<!-- block-examples:start -->
# Switching converter · TPS613222A · Example 1

[functional_block_power_supply_switching_converter_tps613222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_2e25e9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PMS7003 Adapter · 2e25e9](../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e25e9&block=B1) | layout_001 | U1, L1, C3, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2e25e9 B1">](circuit.svg)

Diagram from 2e25e9 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2e25e9 | U1 · VOUT | Output bypass · C1 CL10A226MPCNUBE · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e25e9&block=B1) |
| 2e25e9 | U1 · VOUT | Output bypass · C2 CL10A226MPCNUBE · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e25e9&block=B1) |

## Components

[electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a](https://oom.lt/electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a), [electronic_inductor_0806_2_2_micro_henry](https://oom.lt/electronic_inductor_0806_2_2_micro_henry), C1608X7S1A475K080AC, CL10A226MPCNUBE, CL10A226MPCNUBE

First listed board · [2e25e9 analysis](../../../../parts/oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_tps613222_soldered_electronics_sold_2e25e9`
<!-- block-examples:end -->
