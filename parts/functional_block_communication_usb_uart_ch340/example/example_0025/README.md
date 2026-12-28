<!-- block-examples:start -->
# Usb uart · CH340C · Example 25

[functional_block_communication_usb_uart_ch340](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8f7450

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun GPS RTK Surveyor · 8f7450](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md#inside-the-board) | [B43](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f7450&block=B43) | [layout_001](layout_001/README.md) | U6 | proposed |
| [Spark Fun RTK Express · e8310f](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/README.md#inside-the-board) | [B51](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B51) | [layout_001](layout_001/README.md) | U6 | proposed |
| [Spark Fun RTK Express Plus · fd6c1b](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/README.md#inside-the-board) | [B54](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B54) | [layout_002](layout_002/README.md) | U6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8f7450 B43">](circuit.svg)

Diagram from 8f7450 · B43. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8f7450 | U6 · VCC | Local bypass · C10 10uF · 3.3V to GND (inferred, 2.56 mm) | [B71](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f7450&block=B71) |
| e8310f | U6 · VCC | Local bypass · C14 10uF · 3.3V to GND (inferred, 2.49 mm) | [B77](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B77) |
| fd6c1b | U6 · VCC | Local bypass · C14 10uF · 3.3V to GND (inferred, 2.49 mm) | [B83](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B83) |

## Components

[electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c)

First listed board · [8f7450 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ch340_sparkfun_spar_8f7450`
<!-- block-examples:end -->
