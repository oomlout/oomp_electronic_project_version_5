<!-- atlas-category:start -->
# Digital buses

[Atlas](../../atlas/README.md) / [Interface](../../../parts/interface/README.md) / [Digital buses](../../../parts/interface_digital/README.md)

Compare the clock, data and control lines that carry digital information.

**1,357 distinct boards** · interface_digital · [Data](../../../parts/interface_digital/working.yaml) · [AI notes](../../../parts/interface_digital/README_AI.md)

| Group | Boards | What to compare |
|---|---:|---|
| [I²C](../../../parts/interface_digital_i2c/README.md) | 1030 | SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection. |
| [SPI](../../../parts/interface_digital_spi/README.md) | 447 | A clock and one or two data lines move serial data. Check chip select and read or write direction. |
| [UART](../../../parts/interface_digital_uart/README.md) | 533 | TX and RX carry serial data. Check whose perspective the pin names use. |
| [USB data](../../../parts/interface_digital_usb/README.md) | 365 | Look for a differential data pair. A USB-shaped power input alone does not establish a data connection. |

One board can appear in several groups.

[![Digital buses](../../../parts/interface_digital/summary.svg)](../../../parts/interface_digital/summary.svg)
<!-- atlas-category:end -->
