# F9 P Carrier Board · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

**Partial CAD evidence.** Confirm J4 antenna connector. Its U.FL value conflicts with the SMA edge package.

## J10 · Mode select I/O

RXI/SDI, TXO/SDO, SCL/SCK and SDA/CS share J6. Check SAFEBOOT, ZED_RESET, PPS and mode.

[Highlight B3](functional_blocks.html#B3) · Physical role `connector/i2c/qwiic`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 9 | 3.3V | C3.1, C4.1, C5.1, C6.1, C7.1, D2.A, D7.A, D11.A, J5.2, J6.2 (3.3V), J6.74 (3.3V), J8.1 (VCC) and 7 more in the pin evidence |
| 10 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 103 more in the pin evidence |
| 2 | INT | J6.16 (I2C_~{INT}), R11.P8 (2) |
| 1 | PPS | D8.A, E1.SIG (SIGNAL), U1.53 (TIMEPULSE) |
| 11 | RXI/SDI | J6.17 (TX1), J6.59 (SPI_SDO), R12.P6 (2) |
| 7 | SCL/SCK | J5.4, J6.14 (I2C_SCL), J6.57 (SPI_SCK), R12.P8 (2) |
| 8 | SDA/!CS! | J5.3, J6.12 (I2C_SDA), J6.55 (SPI_~{CS}), R12.P7 (2) |
| 12 | TXO/SDO | J6.19 (RX1), J6.61 (SPI_SDI), R12.P5 (2) |
| 5 | TX_READY | J6.10 (D0), R11.P5 (2) |
| 6 | V_USB_2 | D4.5, D12.A, J3.VBUS1 (VBUS), J3.VBUS2 (VBUS) |
| 3 | !SAFEBOOT! | R11.P7 (2) |
| 4 | !ZED_RESET! | R11.P6 (2) |

## J7 · Processor I/O

A0, A1, D1 and G0/D2 reach processor socket J6.

[Highlight B39](functional_blocks.html#B39) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 2 | A0 | J6.34 (A0) |
| 3 | A1 | J6.38 (A1) |
| 4 | D1 | J6.18 (D1/CAM_TRIG) |
| 5 | G0/D2 | J6.40 (G0/BUS0) |
| 1 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 102 more in the pin evidence |
| 6 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 102 more in the pin evidence |

## J9 · Second UART

3.3V to MEAS0. GND to U1. RXI2 to J6. TXO2 to J6.

[Highlight B40](functional_blocks.html#B40) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 3 | 3.3V | C3.1, C4.1, C5.1, C6.1, C7.1, D2.A, D7.A, D11.A, J5.2, J6.2 (3.3V), J6.74 (3.3V), J8.1 (VCC) and 7 more in the pin evidence |
| 1 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 103 more in the pin evidence |
| 4 | RXI2 | J6.22 (TX2), R13.P7 (2) |
| 5 | TXO2 | J6.20 (RX2), R13.P8 (2) |
| 2 | unconnected-(J9-Pad2) | — |
| 6 | unconnected-(J9-Pad6) | — |

## J8 · SWD debug

SWDCK and SWDIO reach the MicroMod processor with reset, 3.3V and ground.

[Highlight B41](functional_blocks.html#B41) · Physical role `connector/header/swd`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | 3.3V | C3.1, C4.1, C5.1, C6.1, C7.1, D2.A, D7.A, D11.A, J5.2, J6.2 (3.3V), J6.74 (3.3V), J9.3 and 7 more in the pin evidence |
| 3 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 101 more in the pin evidence |
| 5 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 101 more in the pin evidence |
| 9 | GND | BT1.-, BT2.-, C1.2, C2.-, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C13.2, D1.A and 101 more in the pin evidence |
| 4 | SWDCK | J6.21 (SWDCK) |
| 2 | SWDIO | J6.23 (SWDIO), TP2.1 |
| 6 | unconnected-(J8-SWO-Pad6) | — |
| 10 | !RESET! | J6.6 (~{RESET}), S1.3 (2), S1.4 (2) |
