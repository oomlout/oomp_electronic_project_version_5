<!-- block-examples:start -->
# Debug controller · MKL02Z32VFG4 · Example 1

[functional_block_programming_debug_controller](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_3339c7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Teensy · 3339c7](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_current/README.md#inside-the-board) | [B30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3339c7&block=B30) | [layout_001](layout_001/README.md) | U3 | proposed |
| [Micro Mod Teensy Lockable · 521f34](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md#inside-the-board) | [B30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=521f34&block=B30) | [layout_002](layout_002/README.md) | U3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3339c7 B30">](circuit.svg)

Diagram from 3339c7 · B30. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3339c7 | U3 · VDD | Local bypass · C28 0.22uF · 3.3V_CONTROLLED to GND (inferred, 3.01 mm) | [B24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3339c7&block=B24) |
| 521f34 | U3 · VDD | Local bypass · C28 0.22uF · 3.3V_CONTROLLED to GND (inferred, 3.01 mm) | [B24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=521f34&block=B24) |

## Components

MKL02Z32VFG4

First listed board · [3339c7 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_programming_debug_controller_sparkfun_spar_3339c7`
<!-- block-examples:end -->
