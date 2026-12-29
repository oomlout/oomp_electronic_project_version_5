<!-- block-examples:start -->
# RFM9XW radio · RFM9XW · Example 4

[functional_block_radio_transceiver](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_44a427

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LoRa-Bee_v10 · 44a427](../../../oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427&block=B1) | layout_001 | IC1, C1, C2, R1, R2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 44a427 B1">](circuit.svg)

Diagram from 44a427 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 44a427 | IC1 · VCC | Local bypass · C1 100n · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427&block=B1) |
| 44a427 | IC1 · VCC | Local bypass · C2 4u7 · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a427&block=B1) |

## Components

RFM9XW, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm)

First listed board · [44a427 analysis](../../../../parts/oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_radio_transceiver_watterott_watt_44a427`
<!-- block-examples:end -->
