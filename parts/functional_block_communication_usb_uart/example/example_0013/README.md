<!-- block-examples:start -->
# CP2102N bridge · CP2102N-QFN24 · Example 13

[functional_block_communication_usb_uart](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_550245

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP-WROOM02-Breakout_v10 · 550245](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B4) | layout_001 | IC1, R1, R12, C2, C3, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 550245 B4">](circuit.svg)

Diagram from 550245 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 550245 | IC1 · VCC | Local bypass · C4 100n · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B4) |
| 550245 | IC1 · VCC | Local bypass · C5 4u7 · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B4) |

## Components

CP2102N-QFN24, [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_1000_ohm](https://oom.lt/electronic_resistor_0402_1000_ohm), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [550245 analysis](../../../../parts/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_watterott_watt_550245`
<!-- block-examples:end -->
