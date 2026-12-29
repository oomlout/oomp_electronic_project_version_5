<!-- block-examples:start -->
# AP2111H supply · VREG-AP2111H-3V3 · Example 1

[functional_block_power_supply_linear_regulator_3_3_volt](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_b15559

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CO2-Ampel-Pro_v12 · b15559](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B3) | layout_001 | IC2, C9, C10, C11, C12 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b15559 B3">](circuit.svg)

Diagram from b15559 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b15559 | IC2 · VIN | Input bypass · C10 100n · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B3) |
| b15559 | IC2 · VIN | Input bypass · C9 22u · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B3) |
| b15559 | IC2 · VOUT | Output bypass · C11 100n · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B3) |
| b15559 | IC2 · VOUT | Output bypass · C12 22u · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B3) |

## Components

VREG-AP2111H-3V3, [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [b15559 analysis](../../../../parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_watterott_watt_b15559`
<!-- block-examples:end -->
