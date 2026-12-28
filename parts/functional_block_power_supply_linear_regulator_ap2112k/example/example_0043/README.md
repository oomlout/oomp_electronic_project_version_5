<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 43

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_96da05

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit BNO055 STEMMA QT · 96da05](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_stemma_qt_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96da05&block=B5) | [layout_001](layout_001/README.md) | U2, C7 | proposed |
| [Adafruit LIS3 MDL + LSM6 DSOX · 02dfe8](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_dsox_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02dfe8&block=B5) | [layout_002](layout_002/README.md) | U2, C2 | proposed |
| [LIS3 MDL + LSM6 DS3 · 130393](../../../oomp_project_github_adafruit_adafruit_lsm6_ds3_tr_c_lis3_mdl_pcb_lis3_mdl_lsm6_ds3_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130393&block=B5) | [layout_002](layout_002/README.md) | U2, C2 | proposed |
| [Adafruit LSM6 DS3 · 1a6905](../../../oomp_project_github_adafruit_adafruit_lsm6_ds3_tr_c_pcb_adafruit_lsm6_ds3_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1a6905&block=B5) | [layout_004](layout_004/README.md) | U2, C2 | proposed |
| [Adafruit LSM6 DSOX · f3e8f8](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_pcb_adafruit_lsm6_dsox_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3e8f8&block=B5) | [layout_004](layout_004/README.md) | U2, C2 | proposed |
| [Adafruit MLX90393 QT · bab5bb](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_qt_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bab5bb&block=B5) | [layout_005](layout_005/README.md) | U3, C3 | proposed |
| [Adaruit ICM20649 · 06265c](../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=06265c&block=B5) | [layout_006](layout_006/README.md) | U3, C5 | proposed |
| [Adfruit LSM6 DS33 · bd17f2](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_pcb_adfruit_lsm6_ds33_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd17f2&block=B5) | [layout_007](layout_007/README.md) | U2, C2 | proposed |
| [LIS3DH Breakout · 956f3b](../../../oomp_project_github_adafruit_adafruit_lis3_dh_breakout_pcb_lis3dh_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=956f3b&block=B5) | [layout_008](layout_008/README.md) | U2, C2 | proposed |
| [Adafruit 24 LC32 I2 C EEPROM · 088152](../../../oomp_project_github_adafruit_adafruit_24_lc32_pcb_adafruit_24_lc32_i2_c_eeprom_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=088152&block=B4) | [layout_009](layout_009/README.md) | U2, C2 | proposed |
| [Adafruit CCS811 STEMMA QT · 815252](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_adafruit_ccs811_stemma_qt_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=815252&block=B5) | [layout_010](layout_010/README.md) | U1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 96da05 B5">](circuit.svg)

Diagram from 96da05 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 96da05 | U2 · IN | Input bypass · C7 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96da05&block=B5) |
| 02dfe8 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02dfe8&block=B5) |
| 02dfe8 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND (inferred, 1.49 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02dfe8&block=B13) |
| 02dfe8 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 2.91 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02dfe8&block=B14) |
| 130393 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130393&block=B5) |
| 130393 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND (inferred, 1.49 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130393&block=B13) |
| 130393 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 2.91 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130393&block=B14) |
| 1a6905 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1a6905&block=B5) |
| f3e8f8 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3e8f8&block=B5) |
| f3e8f8 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND (inferred, 2.18 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3e8f8&block=B11) |
| bab5bb | U3 · IN | Input bypass · C3 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bab5bb&block=B5) |
| bab5bb | U3 · OUT | Output bypass · C4 10uF · 3.3V to GND (inferred, 1.63 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bab5bb&block=B13) |
| bab5bb | U3 · OUT | Output bypass · C5 0.1uF · 3.3V to GND (inferred, 3.15 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bab5bb&block=B12) |
| 06265c | U3 · IN | Input bypass · C5 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=06265c&block=B5) |
| 06265c | U3 · OUT | Output bypass · C6 10uF · 3.3V to GND (inferred, 2.64 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=06265c&block=B13) |
| bd17f2 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd17f2&block=B5) |
| bd17f2 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 2.36 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd17f2&block=B12) |
| 956f3b | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=956f3b&block=B5) |
| 956f3b | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND (inferred, 2.32 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=956f3b&block=B11) |
| 088152 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=088152&block=B4) |
| 815252 | U1 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=815252&block=B5) |
| 815252 | U1 · OUT | Output bypass · C5 10uF · 3.3V to GND (inferred, 2.38 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=815252&block=B12) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [96da05 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_96da05`
<!-- block-examples:end -->
