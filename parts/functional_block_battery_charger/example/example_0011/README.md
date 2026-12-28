<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 11

[functional_block_battery_charger](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_512806

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather 32u4 Adalogger · 512806](../../../oomp_project_github_adafruit_adafruit_feather_32u4_adalogger_pcb_adafruit_feather_32u4_adalogger_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=512806&block=B3) | [layout_001](layout_001/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather 32u4 Basic · 69c69d](../../../oomp_project_github_adafruit_adafruit_feather_32u4_basic_proto_pcb_adafruit_feather_32u4_basic_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B3) | [layout_002](layout_002/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather 32u4 Bluefruit LE · cfb632](../../../oomp_project_github_adafruit_adafruit_feather_32u4_bluefruit_le_pcb_adafruit_feather_32u4_bluefruit_le_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B3) | [layout_003](layout_003/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather 32u4 RFMxx · d2c3a7](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2c3a7&block=B3) | [layout_004](layout_004/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather M0 Adalogger · 4da17b](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4da17b&block=B3) | [layout_005](layout_005/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather M0 Basic · e2d77b](../../../oomp_project_github_adafruit_adafruit_feather_m0_basic_proto_pcb_adafruit_feather_m0_basic_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d77b&block=B3) | [layout_005](layout_005/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather M0 Express · 137e36](../../../oomp_project_github_adafruit_adafruit_feather_m0_express_pcb_adafruit_feather_m0_express_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=137e36&block=B3) | [layout_006](layout_006/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather M0 RFMxx · 91c64b](../../../oomp_project_github_adafruit_adafruit_feather_m0_rfm_lo_ra_pcb_adafruit_feather_m0_rfmxx_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91c64b&block=B3) | [layout_007](layout_007/README.md) | U3, R8, C3 | proposed |
| [Adafruit Feather Zero BLE · df88bd](../../../oomp_project_github_adafruit_adafruit_feather_m0_bluefruit_le_pcb_adafruit_feather_zero_ble_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B3) | [layout_008](layout_008/README.md) | U3, R8, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 512806 B3">](circuit.svg)

Diagram from 512806 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 512806 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=512806&block=B3) |
| 69c69d | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69c69d&block=B3) |
| cfb632 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfb632&block=B3) |
| d2c3a7 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2c3a7&block=B3) |
| 4da17b | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4da17b&block=B3) |
| e2d77b | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d77b&block=B3) |
| 137e36 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=137e36&block=B3) |
| 91c64b | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91c64b&block=B3) |
| df88bd | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B3) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [512806 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_32u4_adalogger_pcb_adafruit_feather_32u4_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_adafruit_adaf_512806`
<!-- block-examples:end -->
