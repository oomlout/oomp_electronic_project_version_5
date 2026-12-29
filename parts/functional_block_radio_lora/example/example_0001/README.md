<!-- block-examples:start -->
# RFM9XW radio · RFM9XW · Example 1

[functional_block_radio_lora](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_b15559

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CO2-Ampel-Pro_v12 · b15559](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B11) | layout_001 | IC6, ANT0, R17, C26, C27 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b15559 B11">](circuit.svg)

Diagram from b15559 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b15559 | IC6 · VCC | Local bypass · C26 100n · +3V3 to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B11) |
| b15559 | IC6 · VCC | Local bypass · C27 4u7 · +3V3 to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B11) |

## Components

RFM9XW,  , [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [b15559 analysis](../../../../parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_radio_lora_watterott_watt_b15559`
<!-- block-examples:end -->
