<!-- block-examples:start -->
# Host buffer and straps · 74LVC244 · Example 2

[functional_block_interface_buffer](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_db3c16

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [RedFly-Shield_v11 · db3c16](../../../oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B2) | layout_001 | IC1, R4, R5, R8, R9, TX0, RX0, RST0, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on db3c16 B2">](circuit.svg)

Diagram from db3c16 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| db3c16 | IC1 · VCC | Local bypass · C5 100nF · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B2) |

## Components

74LVC244, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_220_ohm](https://oom.lt/electronic_resistor_0603_220_ohm), [electronic_resistor_0603_220_ohm](https://oom.lt/electronic_resistor_0603_220_ohm), SJ2W, SJ2W, SJ, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [db3c16 analysis](../../../../parts/oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_interface_buffer_watterott_watt_db3c16`
<!-- block-examples:end -->
