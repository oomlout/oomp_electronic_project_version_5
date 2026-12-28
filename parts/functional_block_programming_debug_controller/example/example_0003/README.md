<!-- block-examples:start -->
# Debug controller · MK22FN128VLH10 · Example 3

[functional_block_programming_debug_controller](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a80b4f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Red VThing Plus · a80b4f](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a80b4f&block=B2) | [layout_001](layout_001/README.md) | U4, R20 | proposed |
| [Red Five · f86e88](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B2) | [layout_002](layout_002/README.md) | U6, R20 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a80b4f B2">](circuit.svg)

Diagram from a80b4f · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a80b4f | U4 · VDD | Local bypass · C30 10uF · 3.3V to GND (inferred, 1.33 mm) | [B42](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a80b4f&block=B42) |
| a80b4f | U4 · VDD | Local bypass · C7 470nF · 3.3V to GND (inferred, 2.37 mm) | [B43](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a80b4f&block=B43) |
| f86e88 | U6 · VDD | Local bypass · C27 0.1uF · 3.3V to GND (inferred, 1.96 mm) | [B45](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B45) |
| f86e88 | U6 · VDD | Local bypass · C29 0.1uF · 3.3V to GND (inferred, 3.05 mm) | [B47](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f86e88&block=B47) |

## Components

MK22FN128VLH10, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm)

First listed board · [a80b4f analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_programming_debug_controller_sparkfun_spar_a80b4f`
<!-- block-examples:end -->
