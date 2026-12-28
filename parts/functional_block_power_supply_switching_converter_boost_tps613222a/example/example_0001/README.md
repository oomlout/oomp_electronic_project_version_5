<!-- block-examples:start -->
# Switching converter · TPS613222A · Example 1

[functional_block_power_supply_switching_converter_boost_tps613222a](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_4bd1af

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MQ135 Breakout qwiic · 4bd1af](../../../oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_qwiic_hardware_design_sensor_gas_mq135_qwiic_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd1af&block=B4) | layout_001 | U3, L1, C3, C1, C2 | proposed |
| [MQ135 Breakout easyC · 5aa5b4](../../../oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_with_easy_c_hardware_design_sensor_gas_mq135_easyc_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aa5b4&block=B4) | layout_001 | U3, L1, C3, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4bd1af B4">](circuit.svg)

Diagram from 4bd1af · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4bd1af | U3 · VOUT | Output bypass · C1 CL10A226MPCNUBE · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd1af&block=B4) |
| 4bd1af | U3 · VOUT | Output bypass · C2 CL10A226MPCNUBE · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd1af&block=B4) |
| 5aa5b4 | U3 · VOUT | Output bypass · C1 CL10A226MPCNUBE · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aa5b4&block=B4) |
| 5aa5b4 | U3 · VOUT | Output bypass · C2 CL10A226MPCNUBE · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aa5b4&block=B4) |

## Components

[electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a](https://oom.lt/electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a), [electronic_inductor_0806_2_2_micro_henry](https://oom.lt/electronic_inductor_0806_2_2_micro_henry), C1608X7S1A475K080AC, CL10A226MPCNUBE, CL10A226MPCNUBE

First listed board · [4bd1af analysis](../../../../parts/oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_qwiic_hardware_design_sensor_gas_mq135_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps613222a_soldered_electronics_sold_4bd1af`
<!-- block-examples:end -->
