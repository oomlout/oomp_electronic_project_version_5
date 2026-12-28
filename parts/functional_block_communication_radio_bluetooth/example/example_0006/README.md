<!-- block-examples:start -->
# Radio · MBT40 · Example 6

[functional_block_communication_radio_bluetooth](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_df88bd

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather Zero BLE · df88bd](../../../oomp_project_github_adafruit_adafruit_feather_m0_bluefruit_le_pcb_adafruit_feather_zero_ble_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B12) | layout_001 | U1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on df88bd B12">](circuit.svg)

Diagram from df88bd · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| df88bd | U1 · AVDD | Local bypass · C5 10uF · +3V3 to GND (inferred, 2.24 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B17) |
| df88bd | U1 · VDD | Local bypass · C9 10uF · +3V3 to GND (inferred, 2.10 mm) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B18) |

## Components

MBT40

First listed board · [df88bd analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_m0_bluefruit_le_pcb_adafruit_feather_zero_ble_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_radio_bluetooth_adafruit_adaf_df88bd`
<!-- block-examples:end -->
