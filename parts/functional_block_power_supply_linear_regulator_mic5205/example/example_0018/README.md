<!-- block-examples:start -->
# Linear regulator · MIC5205 · Example 18

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ef4e7d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Red Board · ef4e7d](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B10) | layout_001 | U2, C7, C3, C6 | proposed |
| [Red Board · 28b546](../../../oomp_project_github_sparkfun_red_board_red_board_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B7) | layout_001 | U2, C7, C3, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ef4e7d B10">](circuit.svg)

Diagram from ef4e7d · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ef4e7d | U2 · IN | Input bypass · C3 10uF · 5V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B10) |
| ef4e7d | U2 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B10) |
| ef4e7d | U2 · OUT | Output bypass · C7 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef4e7d&block=B10) |
| 28b546 | U2 · IN | Input bypass · C3 10uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B7) |
| 28b546 | U2 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B7) |
| 28b546 | U2 · OUT | Output bypass · C7 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=28b546&block=B7) |

## Components

MIC5205, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 10uF, 10uF

First listed board · [ef4e7d analysis](../../../../parts/oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_ef4e7d`
<!-- block-examples:end -->
