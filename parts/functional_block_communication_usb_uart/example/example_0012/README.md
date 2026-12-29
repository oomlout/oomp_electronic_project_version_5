<!-- block-examples:start -->
# CP2102N bridge · CP2102N-QFN24 · Example 12

[functional_block_communication_usb_uart](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_dc450d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CP2102N-Breakout_v10 · dc450d](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B2) | layout_001 | IC1, R1, C2, C3, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dc450d B2">](circuit.svg)

Diagram from dc450d · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dc450d | IC1 · VCC | Local bypass · C4 100n · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B2) |
| dc450d | IC1 · VCC | Local bypass · C5 4u7 · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B2) |

## Components

CP2102N-QFN24, [electronic_resistor_0402_1000_ohm](https://oom.lt/electronic_resistor_0402_1000_ohm), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [dc450d analysis](../../../../parts/oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_watterott_watt_dc450d`
<!-- block-examples:end -->
