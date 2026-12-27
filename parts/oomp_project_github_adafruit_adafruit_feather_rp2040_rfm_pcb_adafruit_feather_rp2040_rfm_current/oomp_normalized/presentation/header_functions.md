# Adafruit Feather RP2040 RFM · header functions

[Board](../../README.md) · [Pin evidence](../analysis/header_functions.yaml) · [Functional diagram](functional_blocks.html)

Types describe the signals available here. The package and circuit design retain their original IDs. A connection in CAD does not confirm assembly or a working interface.

## JP3 · Feather bus

SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS.

[Highlight B2](functional_blocks.html#B2) · Physical role `connector/i2c/stemma_qt`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 10 | D5 | IC1.7 (GPIO5) |
| 9 | D6 | IC1.8 (GPIO6) |
| 8 | D9 | IC1.12 (GPIO9) |
| 7 | D10 | IC1.13 (GPIO10) |
| 6 | D11 | IC1.14 (GPIO11) |
| 5 | D12 | IC1.15 (GPIO12) |
| 4 | D13 | IC1.16 (GPIO13), R7.1 |
| 2 | EN | R3.1, U2.3 (EN) |
| 11 | SCL | CONN1.4 (SCL), IC1.5 (GPIO3) |
| 12 | SDA | CONN1.3 (SDA), IC1.4 (GPIO2) |
| 1 | VBAT | C20.1, Q3.3 (D), U3.3 (VBAT), X1.2 |
| 3 | VBUS | CHG0.A, D4.A, Q3.1 (G), R4.2, U3.4 (VDD), X6.A4B9 (VBUS), X6.B4A9 (VBUS) |

## JP1 · Feather serial I/O

SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset. 

[Highlight B27](functional_blocks.html#B27) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 14 | +3V3 | C4.1, C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C17.1, CONN1.2 (V+), IC1.1 (IOVDD) and 16 more in the pin evidence |
| 15 | +3V3 | C4.1, C5.1, C9.1, C10.1, C11.1, C12.1, C13.1, C14.1, C15.1, C17.1, CONN1.2 (V+), IC1.1 (IOVDD) and 16 more in the pin evidence |
| 12 | A0 | IC1.38 (GPIO26/AD0) |
| 11 | A1 | IC1.39 (GPIO27/AD1) |
| 10 | A2 | IC1.40 (GPIO28/AD2) |
| 9 | A3 | IC1.41 (GPIO29/AD3) |
| 8 | D24 | IC1.36 (GPIO24) |
| 7 | D25 | IC1.37 (GPIO25) |
| 1 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, C11.2, C12.2 and 35 more in the pin evidence |
| 13 | GND | C1.2, C2.1, C3.1, C4.2, C5.2, C6.1, C7.1, C8.2, C9.2, C10.2, C11.2, C12.2 and 35 more in the pin evidence |
| 4 | MISO | IC1.11 (GPIO8), RFM1.10P (MISO) |
| 5 | MOSI | IC1.18 (GPIO15), RFM1.11P (MOSI) |
| 3 | RX | IC1.3 (GPIO1) |
| 6 | SCK | IC1.17 (GPIO14), RFM1.12P (SCK) |
| 2 | TX | IC1.2 (GPIO0) |
| 16 | ~{RESET} | IC1.26 (/RUN), R1.2, SW1.A (P), SW1.A' (P1) |

## JP4 · RF feed

RFOUT also reaches X2. Check antenna population.

[Highlight B28](functional_blocks.html#B28) · Physical role `connector/header`

| Contact | Net | Other contacts on the net |
|---|---|---|
| 1 | RFOUT | RFM1.1P (ANT), X2.3 (SIGNAL) |
