<!-- block-examples:start -->
# Linear regulator · AP2112-3.3V · Example 3

[functional_block_power_supply_linear_regulator_3_3_volt_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / serial_basic / spar_14050

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Serial Basic CH340G · dac161](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B4) | [layout_001](layout_001/README.md) | U1, C1, C2 | pilot |
| [Serial Basic CH340C · d44969](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B4) | [layout_002](layout_002/README.md) | U1, C1, C2 | pilot |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dac161 B4">](circuit.svg)

Diagram from dac161 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dac161 | U1 · IN | Input bypass · C1 1.0uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B4) |
| dac161 | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B4) |
| d44969 | U1 · IN | Input bypass · C1 1.0uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B4) |
| d44969 | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [dac161 analysis](../../../../parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_ap2112k_sparkfun_serial_basic_spar_14050`
<!-- block-examples:end -->
