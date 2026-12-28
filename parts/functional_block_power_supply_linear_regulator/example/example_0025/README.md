<!-- block-examples:start -->
# Linear regulator · RT9080/AP2112K-3.3 · Example 25

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_de6f60

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit QT 5 3 V Shifter · de6f60](../../../oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=de6f60&block=B6) | layout_001 | U2, C1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on de6f60 B6">](circuit.svg)

Diagram from de6f60 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| de6f60 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=de6f60&block=B6) |
| de6f60 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=de6f60&block=B6) |
| de6f60 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=de6f60&block=B6) |

## Components

RT9080/AP2112K-3.3, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [de6f60 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_qt_5_3_v_shifter_pcb_adafruit_qt_5_3_v_shifter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_de6f60`
<!-- block-examples:end -->
