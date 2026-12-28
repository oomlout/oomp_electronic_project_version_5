<!-- block-examples:start -->
# Linear regulator · LD1117-3.3 · Example 32

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · electrolama / elec_1a3356

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [OSHCamp 2023 Badge · 1a3356](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1a3356&block=B5) | layout_001 | IC2, C1, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1a3356 B5">](circuit.svg)

Diagram from 1a3356 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1a3356 | IC2 · VIN | Input bypass · C1 47u · /VUSB to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1a3356&block=B5) |
| 1a3356 | IC2 · VOUT | Output bypass · C2 47u · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1a3356&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_4_st_ld1117_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_4_st_ld1117_3_3), [electronic_capacitor_1206_47_micro_farad](https://oom.lt/electronic_capacitor_1206_47_micro_farad), [electronic_capacitor_1206_47_micro_farad](https://oom.lt/electronic_capacitor_1206_47_micro_farad)

First listed board · [1a3356 analysis](../../../../parts/oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_electrolama_elec_1a3356`
<!-- block-examples:end -->
