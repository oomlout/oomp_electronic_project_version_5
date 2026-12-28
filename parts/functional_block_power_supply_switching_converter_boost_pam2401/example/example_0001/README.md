<!-- block-examples:start -->
# Switching converter · PAM2401 · Example 1

[functional_block_power_supply_switching_converter_boost_pam2401](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_4dc58d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Li Po Charger Booster5 V1 A · 4dc58d](../../../oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B2) | layout_001 | U2, L1, C3, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4dc58d B2">](circuit.svg)

Diagram from 4dc58d · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4dc58d | U2 · VIN | Input bypass · C3 22uF · VBATT to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B2) |
| 4dc58d | U2 · OUT | Output bypass · C1 22uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B2) |
| 4dc58d | U2 · OUT | Output bypass · C2 22uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4dc58d&block=B2) |

## Components

PAM2401, 2.2UH3A, [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [4dc58d analysis](../../../../parts/oomp_project_github_sparkfun_li_po_charger_booster_5_v_1_a_li_po_charger_booster5_v1_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_pam2401_sparkfun_spar_4dc58d`
<!-- block-examples:end -->
