<!-- block-examples:start -->
# Converter · HX711 · Example 3

[functional_block_analog_converter_hx711](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_6af9ea

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [HX711 Load Cell · 6af9ea](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6af9ea&block=B1) | layout_001 | U1, C3, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6af9ea B1">](circuit.svg)

Diagram from 6af9ea · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6af9ea | U1 · DVDD | Local bypass · C5 100nF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6af9ea&block=B1) |
| 6af9ea | U1 · DVDD | Local bypass · C6 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6af9ea&block=B1) |

## Components

[electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711](https://oom.lt/electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [6af9ea analysis](../../../../parts/oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_hx711_soldered_electronics_sold_6af9ea`
<!-- block-examples:end -->
