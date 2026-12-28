<!-- block-examples:start -->
# Converter · NAU7802 · Example 2

[functional_block_analog_converter_nau7802](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_53c111

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Scale · 53c111](../../../oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B1) | layout_001 | U1, C9, C10, C12 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 53c111 B1">](circuit.svg)

Diagram from 53c111 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 53c111 | U1 · AVDD | Local bypass · C12 1.0uF · VDDA to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B1) |
| 53c111 | U1 · AVDD | Local bypass · C9 0.1uF · VDDA to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c111&block=B1) |

## Components

NAU7802, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [53c111 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_scale_qwiic_scale_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_nau7802_sparkfun_spar_53c111`
<!-- block-examples:end -->
