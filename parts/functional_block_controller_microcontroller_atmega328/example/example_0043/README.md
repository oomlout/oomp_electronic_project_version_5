<!-- block-examples:start -->
# Microcontroller · ATMEGA328P · Example 43

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_eb0a75

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Open Log · eb0a75](../../../oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B6) | layout_001 | U2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on eb0a75 B6">](circuit.svg)

Diagram from eb0a75 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| eb0a75 | U2 · VCC | Local bypass · C1 4.7uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B6) |
| eb0a75 | U2 · AVCC | Local bypass · C3 0.1uF · 3.3V to GND (inferred, 1.93 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B12) |

## Components

ATMEGA328P, [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [eb0a75 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_sparkfun_spar_eb0a75`
<!-- block-examples:end -->
