<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 1

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_16b84b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit PCM510x I2 S DAC · 16b84b](../../../oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16b84b&block=B3) | [layout_001](layout_001/README.md) | U2, C11, C12 | proposed |
| [Adafruit PCM5122 I2 S DAC · 416d50](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B6) | [layout_002](layout_002/README.md) | U2, C11, C12 | proposed |
| [Adafruit TLV320 DAC3100 I2 S DAC · d9dc20](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B5) | [layout_003](layout_003/README.md) | U2, C11, C12 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 16b84b B3">](circuit.svg)

Diagram from 16b84b · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 16b84b | U2 · IN | Input bypass · C11 10uF · VIN to AGND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16b84b&block=B3) |
| 16b84b | U2 · OUT | Output bypass · C12 10uF · 3.3V to AGND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16b84b&block=B3) |
| 416d50 | U2 · IN | Input bypass · C11 10uF · VIN to AGND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B6) |
| 416d50 | U2 · OUT | Output bypass · C12 10uF · 3.3V to AGND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B6) |
| d9dc20 | U2 · IN | Input bypass · C11 10uF · VIN to AGND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B5) |
| d9dc20 | U2 · OUT | Output bypass · C12 10uF · 3.3V to AGND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [16b84b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pcm510x_i2_s_dac_pcb_adafruit_pcm510x_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_16b84b`
<!-- block-examples:end -->
