# sparkfun samd21 mini breakout · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP4 · I2C pair

SCL and SDA reach U1. Check external pull-ups and return.

[Highlight B15](functional_blocks.html#B15) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | SCL | U1.32 (PA23(I2C/SER3:0+)) |
| 1 | SDA | U1.31 (PA22(I2C/SER3:0+)) |

## JP1 · SAMD serial I/O

D0/RXI and D1/TXO reach U1 alongside D2 to D9 and reset.

[Highlight B16](functional_blocks.html#B16) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 11 | D0/RXI | U1.16 (PA11(AIN19/SER0:3+)) |
| 12 | D1/TXO | U1.15 (PA10(AIN18/SER0:2+)) |
| 8 | D2 | U1.23 (PA14(XIN/SER2:2+)) |
| 7 | D3 | U1.14 (PA09(I2C/AIN17/SER0:1+)) |
| 6 | D4 | U1.13 (PA08(I2C/AIN16/SER0:0+)) |
| 5 | D5 | U1.24 (PA15(XOUT/SER2:3+)) |
| 4 | D6 | U1.29 (PA20(SER5:2+)) |
| 3 | D7 | U1.30 (PA21(SER5:3+)) |
| 2 | D8 | U1.11 (PA06(AIN6/SER0:2/TC1:0)) |
| 1 | D9 | U1.12 (PA07(AIN7/SER0:3/TC1:1)) |
| 9 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.2, C8.2, JP2.2, JP3.GND1 (GND), JP3.SHIELD1 (SHIELD), JP3.SHIELD2 (SHIELD) and 13 more in the pin evidence |
| 10 | ~{RESET} | JP5.10 (NRESET), R1.1, S1.3 (2), S1.4 (2), U1.40 (~{RESET}) |

## JP2 · SAMD SPI and ADC

D10 to D13 are labelled SS, MOSI, MISO and SCK. A0 through A3 and AREF also reach U1.

[Highlight B17](functional_blocks.html#B17) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 4 | 3.3V | C1.1, C4.1, C8.1, JP5.1 (VCC), L1.1, R1.2, R2.2, R3.2, R6.2, R8.2, U1.17 (VDDIO), U1.36 (VDDIO) and 2 more in the pin evidence |
| 8 | A0 | U1.3 (PA02(AIN0/DAC)) |
| 7 | A1 | U1.7 (PB08(AIN2/SER4:0/TC4:0)) |
| 6 | A2 | U1.8 (PB09(AIN3/SER4:1/TC4:1)) |
| 5 | A3 | U1.9 (PA04(AIN4/REFB/SER0:0/TC0:0)) |
| 3 | AREF | U1.4 (PA03(AIN1/REFA)) |
| 12 | D10/SS | U1.27 (PA18(SER1:2+)) |
| 11 | D11/MOSI | U1.25 (PA16(I2C/SER1:0+)) |
| 10 | D12/MISO | U1.28 (PA19(SER1:3+)) |
| 9 | D13/SCK | Q1.1 (G), U1.26 (PA17(I2C/SER1:1+)) |
| 2 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.2, C8.2, JP1.9, JP3.GND1 (GND), JP3.SHIELD1 (SHIELD), JP3.SHIELD2 (SHIELD) and 13 more in the pin evidence |
| 1 | VIN | C7.1, Q2.2 (S), R4.2, R7.2, U2.1 (IN), U2.3 (EN), U3.5 (VCC) |

## JP5 · SWD debug

SWDIO and SWCLK reach the controller. Check reset and target supply before attaching a probe.

[Highlight B18](functional_blocks.html#B18) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C1.1, C4.1, C8.1, JP2.4, L1.1, R1.2, R2.2, R3.2, R6.2, R8.2, U1.17 (VDDIO), U1.36 (VDDIO) and 2 more in the pin evidence |
| 3 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.2, C8.2, JP1.9, JP2.2, JP3.GND1 (GND), JP3.SHIELD1 (SHIELD) and 12 more in the pin evidence |
| 5 | GND | C1.2, C2.2, C3.2, C4.2, C5.1, C6.2, C7.2, C8.2, JP1.9, JP2.2, JP3.GND1 (GND), JP3.SHIELD1 (SHIELD) and 12 more in the pin evidence |
| 4 | SWCLK | U1.45 (PA30(SWCLK/SER1:2+)) |
| 2 | SWDIO | U1.46 (PA31(SWDIO/SER1:3+)) |
| 9 | unconnected-(JP5-GNDDTCT-Pad9) | — |
| 7 | unconnected-(JP5-KEY-Pad7) | — |
| 8 | unconnected-(JP5-NC/TDI-Pad8) | — |
| 6 | unconnected-(JP5-SWO/TDO-Pad6) | — |
| 10 | ~{RESET} | JP1.10, R1.1, S1.3 (2), S1.4 (2), U1.40 (~{RESET}) |
