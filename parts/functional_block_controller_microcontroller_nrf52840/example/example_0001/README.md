<!-- block-examples:start -->
# Microcontroller · NRF52840 · Example 1

[functional_block_controller_microcontroller_nrf52840](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8d11ce

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Circuit Playground Bluefruit · 8d11ce](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B9) | layout_001 | U4, C21, C23, C24 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8d11ce B9">](circuit.svg)

Diagram from 8d11ce · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8d11ce | U4 · VDD | Local bypass · C21 0.1uF X7R 10% · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B9) |
| 8d11ce | U4 · VDD | Local bypass · C23 10uF X5R · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B9) |
| 8d11ce | U4 · VDD | Local bypass · C24 1uF X7R 10% · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d11ce&block=B9) |

## Components

NRF52840, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [8d11ce analysis](../../../../parts/oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_nrf52840_adafruit_adaf_8d11ce`
<!-- block-examples:end -->
