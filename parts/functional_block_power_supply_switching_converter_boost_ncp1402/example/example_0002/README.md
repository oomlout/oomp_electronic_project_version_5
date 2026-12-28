<!-- block-examples:start -->
# Switching converter · NCP1402-5V · Example 2

[functional_block_power_supply_switching_converter_boost_ncp1402](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f4f58b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lilypad Power Supply · f4f58b](../../../oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B1) | layout_001 | U1, L1, D2, C11, C10, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f4f58b B1">](circuit.svg)

Diagram from f4f58b · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f4f58b | U1 · OUT | Output bypass · C10 68uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B1) |
| f4f58b | U1 · OUT | Output bypass · C2 0.1uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B1) |

## Components

NCP1402-5V, 47uH, MBRA140, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), 68uF, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [f4f58b analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_ncp1402_sparkfun_spar_f4f58b`
<!-- block-examples:end -->
