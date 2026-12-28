<!-- block-examples:start -->
# Usb uart · CH342F · Example 2

[functional_block_communication_usb_uart_ch342](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d213b9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun 9DoF IMU Breakout - IM19 · d213b9](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md#inside-the-board) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d213b9&block=B17) | layout_001 | U1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d213b9 B17">](circuit.svg)

Diagram from d213b9 · B17. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d213b9 | U1 · VDD5 | Local bypass · C5 1.0uF · VUSB to GND (inferred, 1.98 mm) | [B25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d213b9&block=B25) |
| d213b9 | U1 · VIO | Local bypass · C6 1.0uF · 3.3V to GND (inferred, 3.33 mm) | [B26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d213b9&block=B26) |

## Components

[electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_qfn_24_wch_ch342f)

First listed board · [d213b9 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ch342_sparkfun_spar_d213b9`
<!-- block-examples:end -->
