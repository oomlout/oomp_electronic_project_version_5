<!-- block-examples:start -->
# Linear regulator · AP2127K-1.8 · Example 23

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_d9dc20

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TLV320 DAC3100 I2 S DAC · d9dc20](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B4) | layout_001 | U3, C15, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d9dc20 B4">](circuit.svg)

Diagram from d9dc20 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d9dc20 | U3 · IN | Input bypass · C3 10uF · VIN to AGND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B4) |
| d9dc20 | U3 · OUT | Output bypass · C15 0.1uF · 1.8V to AGND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B4) |
| d9dc20 | U3 · OUT | Output bypass · C4 10uF · 1.8V to AGND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B4) |

## Components

AP2127K-1.8, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [d9dc20 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_d9dc20`
<!-- block-examples:end -->
