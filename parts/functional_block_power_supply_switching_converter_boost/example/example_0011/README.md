<!-- block-examples:start -->
# Switching converter · XC9140 · Example 11

[functional_block_power_supply_switching_converter_boost](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_32cc1e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Alphanumeric Display · 32cc1e](../../../oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B1) | layout_001 | U2, L1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 32cc1e B1">](circuit.svg)

Diagram from 32cc1e · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 32cc1e | U2 · VBAT | Local bypass · C3 4.7uF · 3.3V to GND (inferred, 1.88 mm) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B9) |
| 32cc1e | U2 · VOUT | Output bypass · C4 10uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32cc1e&block=B1) |

## Components

XC9140, 4.7µH, [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [32cc1e analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_alphanumeric_display_breakout_qwiic_alphanumeric_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_sparkfun_spar_32cc1e`
<!-- block-examples:end -->
