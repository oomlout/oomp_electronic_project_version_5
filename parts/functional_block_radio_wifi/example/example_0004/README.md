<!-- block-examples:start -->
# WINC1500 radio · ATWINC1500-MR210PB · Example 4

[functional_block_radio_wifi](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_b15559

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CO2-Ampel-Pro_v12 · b15559](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B10) | layout_001 | IC5, R16, C23, C24, C25 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b15559 B10">](circuit.svg)

Diagram from b15559 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b15559 | IC5 · VCCIO | Local bypass · C23 4u7 · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B10) |
| b15559 | IC5 · VCCIO | Local bypass · C24 4u7 · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B10) |
| b15559 | IC5 · VBAT | Local bypass · C25 100n · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b15559&block=B10) |

## Components

ATWINC1500-MR210PB, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [b15559 analysis](../../../../parts/oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_radio_wifi_watterott_watt_b15559`
<!-- block-examples:end -->
