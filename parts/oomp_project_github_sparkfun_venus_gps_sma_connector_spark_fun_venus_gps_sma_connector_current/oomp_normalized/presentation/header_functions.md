# Spark Fun Venus GPS SMA Connector · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I²C access + UART serial

Exposes RX1, SCL, SDA, TX1 · connects to U1 VENUS638FLPX-L

[Highlight B13](functional_blocks.html#B13) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RX1 | U1.52 (RXD1) |
| 3 | SCL | U1.46 (SCL) |
| 4 | SDA | U1.45 (SDA) |
| 2 | TX1 | U1.57 (TXD1) |

## JP1 · UART serial

Connect serial transmit and receive lines · Exposes 3.3V, GND, RX01, TX0 · connects to U1 VENUS638FLPX-L

[Highlight B14](functional_blocks.html#B14) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | 3.3V | C1.1, C2.A (+), C4.1, L1.1, LED1.A, R1.2, SJ1.1, SJ2.1, SJ3.1, U1.2 (VCC), U1.36 (REGEN), U1.58 (VCC) |
| 1 | GND | C1.2, C2.C (-), C3.2, C5.2, C7.-, JP2.2, R7.1, SJ1.3, SJ2.3, U1.10 (GND), U1.11 (GND), U1.15 (GND) and 4 more in the pin evidence |
| 4 | RX01 | R6.2 |
| 3 | TX0 | U1.44 (TXD0) |

## JP2 · Clock output

Access the timing signal · Exposes GND, NAV, PPS, VBAT · connects to U1 VENUS638FLPX-L

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | GND | C1.2, C2.C (-), C3.2, C5.2, C7.-, JP1.1, R7.1, SJ1.3, SJ2.3, U1.10 (GND), U1.11 (GND), U1.15 (GND) and 4 more in the pin evidence |
| 3 | NAV | R4.2, U1.7 (LED/GPIO0) |
| 4 | PPS | U1.40 (PPS) |
| 1 | VBAT | C5.1, C7.+, R3.2, U1.18 (VBAT) |

## JP3 · SPI access

Access the synchronous serial bus · Exposes CLK, CS, MISO, MOSI · connects to U1 VENUS638FLPX-L

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | CLK | U1.41 (CLK) |
| 1 | CS | U1.43 (CSN) |
| 3 | MISO | U1.39 (MISO) |
| 4 | MOSI | U1.38 (MOSI) |
