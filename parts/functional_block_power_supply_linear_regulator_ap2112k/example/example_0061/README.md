<!-- block-examples:start -->
# Linear regulator · AP2112K · Example 61

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e43d58

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Itsy Bitsy 32u4 3 V · e43d58](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_3_v_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43d58&block=B4) | layout_001 | U2, C9, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e43d58 B4">](circuit.svg)

Diagram from e43d58 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e43d58 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43d58&block=B4) |
| e43d58 | U2 · OUT | Output bypass · C9 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43d58&block=B4) |

## Components

AP2112K, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e43d58 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_3_v_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_e43d58`
<!-- block-examples:end -->
