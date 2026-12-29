<!-- block-examples:start -->
# 74LVC244 bus buffer · 74LVC244 · Example 1

[functional_block_interface_buffer](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_61900a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MI0283QT_v10 · 61900a](../../../oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B3) | layout_001 | IC2, R6, R7, R8, R9, R10, R11, C6, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 61900a B3">](circuit.svg)

Diagram from 61900a · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 61900a | IC2 · VCC | Local bypass · C6 100nF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B3) |
| 61900a | IC2 · VCC | Local bypass · C7 100nF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61900a&block=B3) |

## Components

74LVC244, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [61900a analysis](../../../../parts/oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_interface_buffer_watterott_watt_61900a`
<!-- block-examples:end -->
