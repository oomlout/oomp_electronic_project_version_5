<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 125

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a8c1f3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad USB Plus Standalone · a8c1f3](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B12) | layout_001 | U2, C6 | proposed |
| [Lily Pad Proto Snap Plus · 30d43c](../../../oomp_project_github_sparkfun_lily_pad_proto_snap_plus_lily_pad_proto_snap_plus_current/README.md#inside-the-board) | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B23) | layout_001 | U2, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a8c1f3 B12">](circuit.svg)

Diagram from a8c1f3 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a8c1f3 | U2 · OUT | Output bypass · C6 4.7uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B12) |
| 30d43c | U2 · OUT | Output bypass · C6 4.7uF · 3.3V to GND | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B23) |

## Components

3.3V, [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [a8c1f3 analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_a8c1f3`
<!-- block-examples:end -->
