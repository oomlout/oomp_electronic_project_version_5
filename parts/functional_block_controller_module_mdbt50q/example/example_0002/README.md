<!-- block-examples:start -->
# Module · MDBT50Q · Example 2

[functional_block_controller_module_mdbt50q](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a2973c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Processor Board n RF52840 · a2973c](../../../oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B2) | layout_001 | U2, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a2973c B2">](circuit.svg)

Diagram from a2973c · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a2973c | U2 · VDD | Local bypass · C4 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B2) |
| a2973c | U2 · VDD | Local bypass · C5 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B2) |
| a2973c | U2 · VDD | Local bypass · C6 0.1uF · 3.3V to GND (inferred, 2.59 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2973c&block=B13) |

## Components

MDBT50Q, [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [a2973c analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_processor_board_n_rf52840_micro_mod_processor_board_n_rf52840_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_module_mdbt50q_sparkfun_spar_a2973c`
<!-- block-examples:end -->
