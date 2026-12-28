<!-- block-examples:start -->
# Usb uart · CH340C · Example 32

[functional_block_communication_usb_uart_ch340](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_feec75

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Thing Plus ESP32 WROOM C · feec75](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md#inside-the-board) | [B20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=feec75&block=B20) | [layout_001](layout_001/README.md) | U7 | proposed |
| [Spark Fun Data Logger Io T · 1fc599](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/README.md#inside-the-board) | [B32](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B32) | [layout_002](layout_002/README.md) | U4 | proposed |
| [Reference Station · b441a6](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md#inside-the-board) | [B98](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B98) | [layout_002](layout_002/README.md) | U2 | proposed |
| [Spark Fun Data Logger Io T 9 DOF · b4395f](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/README.md#inside-the-board) | [B36](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B36) | [layout_002](layout_002/README.md) | U2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on feec75 B20">](circuit.svg)

Diagram from feec75 · B20. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| feec75 | U7 · VCC | Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.65 mm) | [B27](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=feec75&block=B27) |
| feec75 | U7 · VCC | Local bypass · C4 10uF · 3.3V to GND (inferred, 2.46 mm) | [B29](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=feec75&block=B29) |
| 1fc599 | U4 · VCC | Local bypass · C11 2.2uF · 3.3V to GND (inferred, 2.68 mm) | [B46](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B46) |
| 1fc599 | U4 · VCC | Local bypass · C12 10nF · 3.3V to GND (inferred, 1.67 mm) | [B45](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B45) |
| b441a6 | U2 · VCC | Local bypass · C3 2.2uF · 3.3V to GND (inferred, 2.77 mm) | [B154](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B154) |
| b4395f | U2 · VCC | Local bypass · C3 2.2uF · 3.3V to GND (inferred, 2.68 mm) | [B59](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B59) |
| b4395f | U2 · VCC | Local bypass · C4 10nF · 3.3V to GND (inferred, 1.67 mm) | [B51](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B51) |

## Components

[electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c)

First listed board · [feec75 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ch340_sparkfun_spar_feec75`
<!-- block-examples:end -->
