<!-- block-examples:start -->
# SAMD21 controller · ATSAMD21G18A-MU · Example 9

[functional_block_controller_microcontroller](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_b15559

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CO2-Ampel-Pro_v12 · b15559](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B1) | layout_001 | IC1, C2, C3, C4, C5, C6, C7, C8, L1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b15559 B1">](circuit.svg)

Diagram from b15559 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b15559 | IC1 · VCCIO | Local bypass · C2 100n · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B1) |
| b15559 | IC1 · VCCIO | Local bypass · C3 100n · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B1) |
| b15559 | IC1 · VCCIO | Local bypass · C4 100n · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B1) |

## Components

ATSAMD21G18A-MU, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), BLM18PG221SH1D

First listed board · [b15559 analysis](../../../../parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_watterott_watt_b15559`
<!-- block-examples:end -->
